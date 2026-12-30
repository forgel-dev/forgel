from __future__ import annotations

import json
import os
import socket
import sqlite3
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

from forgel import conversation, storage
from forgel.daemon import DAEMON_STALE_SECONDS, acquire_daemon, release_daemon
from forgel.daemon_claim import DaemonClaim
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger, new_project_id


def _wait_until(predicate, timeout: float = 8.0, step: float = 0.01) -> bool:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if predicate():
            return True
        time.sleep(step)
    return bool(predicate())


def _tree_snapshot(root: Path) -> dict[str, tuple[int, int, bytes]]:
    result: dict[str, tuple[int, int, bytes]] = {}
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        stat = path.stat()
        result[str(path.relative_to(root))] = (
            stat.st_size,
            stat.st_mtime_ns,
            path.read_bytes(),
        )
    return result


def _legacy_ledger(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.executescript(
        """
        CREATE TABLE projects (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            brief TEXT NOT NULL,
            recipe_id TEXT,
            workspace TEXT NOT NULL,
            created_at TEXT NOT NULL
        );
        CREATE TABLE events (
            seq INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id TEXT NOT NULL,
            stage TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'completed',
            attempt INTEGER NOT NULL DEFAULT 1,
            idempotency_key TEXT NOT NULL UNIQUE,
            artifact_refs TEXT NOT NULL DEFAULT '[]',
            cost REAL NOT NULL DEFAULT 0,
            payload TEXT NOT NULL DEFAULT '{}',
            created_at TEXT NOT NULL
        );
        CREATE TABLE approvals (
            seq INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id TEXT NOT NULL,
            scope TEXT NOT NULL,
            decision TEXT NOT NULL,
            actor TEXT NOT NULL,
            compliance_ack INTEGER NOT NULL DEFAULT 0,
            notes TEXT NOT NULL DEFAULT '',
            release_sha TEXT NOT NULL DEFAULT '',
            created_at TEXT NOT NULL
        );
        """
    )
    conn.execute(
        "INSERT INTO projects VALUES "
        "('p1', 'Legacy', 'brief', NULL, '/tmp', 'now')"
    )
    conn.execute(
        "INSERT INTO events (project_id, stage, idempotency_key, cost, "
        "created_at) VALUES ('p1', 'agent', 'legacy-event', 1.5, 'now')"
    )
    conn.execute(
        "INSERT INTO approvals (project_id, scope, decision, actor, "
        "notes, created_at) VALUES "
        "('p1', 'task:t1', 'accepted', 'owner', 'ok', 'now')"
    )
    conn.commit()
    conn.close()


def _run_workers(target, count: int) -> list[object]:
    barrier = threading.Barrier(count)
    results: list[object] = [None] * count
    errors: list[BaseException] = []

    def wrap(index: int) -> None:
        try:
            barrier.wait(5)
            results[index] = target(index)
        except BaseException as exc:  # noqa: BLE001 - reported below
            errors.append(exc)

    threads = [
        threading.Thread(target=wrap, args=(index,))
        for index in range(count)
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(15)
        assert not thread.is_alive(), "worker thread did not finish"
    if errors:
        raise errors[0]
    return results


class ThreadSessionTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.ledger = Ledger(self.root / "home" / "ledger.sqlite3")
        self.addCleanup(self.ledger.close)
        self.project_id = new_project_id("Parallel")
        self.ledger.create_project(
            self.project_id,
            "Parallel",
            "Concurrent work.",
            str(self.root / "workspace"),
        )

    def test_every_thread_uses_only_its_own_session(self) -> None:
        main_connection = self.ledger._conn
        seen: dict[int, int] = {}
        reused: list[bool] = []
        rejected: list[bool] = []

        def work(index: int) -> None:
            self.ledger.append_event(
                self.project_id,
                f"worker-{index}",
                idempotency_key=f"worker-{index}",
            )
            first = id(self.ledger._conn)
            self.ledger.list_projects()
            reused.append(first == id(self.ledger._conn))
            seen[index] = first
            try:
                main_connection.execute("SELECT 1")
            except sqlite3.ProgrammingError:
                rejected.append(True)
            else:
                rejected.append(False)

        _run_workers(work, 6)
        self.assertTrue(all(reused))
        self.assertEqual(len(set(seen.values())), 6)
        self.assertNotIn(id(main_connection), seen.values())
        self.assertTrue(all(rejected))

    def test_concurrent_ledger_work_keeps_every_record_intact(self) -> None:
        stages = [f"stage-{index}" for index in range(5)]

        def work(index: int) -> int:
            for step in range(8):
                self.ledger.append_event(
                    self.project_id,
                    stages[index % len(stages)],
                    idempotency_key=f"w{index}-s{step}",
                    payload={"worker": index, "step": step},
                    cost=0.5,
                )
                self.ledger.append_event(
                    self.project_id,
                    "worker",
                    idempotency_key=f"w{index}-s{step}",
                    payload={"worker": index, "step": step},
                )
            return index

        _run_workers(work, 5)
        events = self.ledger.events(self.project_id)
        self.assertEqual(len(events), 40)
        keys = {event["idempotency_key"] for event in events}
        self.assertIn("w0-s0", keys)
        self.assertIn("w4-s7", keys)
        check = sqlite3.connect(str(self.ledger.path))
        try:
            self.assertEqual(
                check.execute("PRAGMA integrity_check").fetchone()[0], "ok"
            )
            self.assertEqual(
                check.execute(
                    "SELECT COUNT(*) FROM events WHERE project_id = ?",
                    (self.project_id,),
                ).fetchone()[0],
                40,
            )
        finally:
            check.close()

    def test_several_stores_opened_together_all_stay_consistent(self) -> None:
        paths = [self.root / f"store-{index}" / "ledger.sqlite3" for index in range(4)]
        opened: dict[int, str] = {}

        def work(index: int) -> int:
            ledger = Ledger(paths[index])
            try:
                project = new_project_id(f"Store {index}")
                ledger.create_project(
                    project,
                    f"Store {index}",
                    "brief",
                    str(self.root / f"workspace-{index}"),
                )
                for step in range(5):
                    ledger.append_event(
                        project,
                        "work",
                        idempotency_key=f"s{index}-e{step}",
                    )
                opened[index] = project
            finally:
                ledger.close()
            return index

        _run_workers(work, 4)
        for index, project in opened.items():
            ledger = Ledger(paths[index])
            try:
                events = ledger.events(project)
                self.assertEqual(len(events), 5)
                self.assertEqual(ledger.get_project(project)["name"], f"Store {index}")
            finally:
                ledger.close()

    def test_conversation_work_from_several_threads_is_complete(self) -> None:
        layout = ProjectLayout.detect(self.root / "conversation")
        store = conversation.prepare(layout)
        self.addCleanup(store.close)
        connections: list[int] = []

        def work(index: int) -> None:
            connections.append(id(store._sessions.connection()))
            for step in range(6):
                conversation.append(
                    layout, "user", f"worker-{index}-message-{step}"
                )

        _run_workers(work, 4)
        rows = conversation.history(layout)
        texts = [row["text"] for row in rows]
        self.assertEqual(len(texts), 24)
        self.assertEqual(len(set(connections)), 4)
        for index in range(4):
            self.assertIn(f"worker-{index}-message-0", texts)
            self.assertIn(f"worker-{index}-message-5", texts)

    def test_read_only_access_from_several_threads_leaves_a_clean_store_unchanged(
        self,
    ) -> None:
        self.ledger.append_event(
            self.project_id, "intake", cost=2.0, idempotency_key="clean"
        )
        path = self.ledger.path
        self.ledger.close()
        clean_check = sqlite3.connect(str(path))
        clean_check.execute("PRAGMA wal_checkpoint(TRUNCATE)")
        clean_check.close()
        for suffix in ("-wal", "-shm"):
            target = Path(str(path) + suffix)
            if target.exists():
                target.unlink()
        before = _tree_snapshot(path.parent)
        reader = Ledger(path, read_only=True)
        self.addCleanup(reader.close)

        def read(index: int) -> object:
            return (
                reader.cost_summary(self.project_id)["total"],
                len(reader.events(self.project_id)),
                reader.checkpoint(self.project_id),
            )

        results = _run_workers(read, 4)
        self.assertEqual(results, [(2.0, 1, None)] * 4)
        after = _tree_snapshot(path.parent)
        self.assertEqual(after, before)
        self.assertEqual(
            set(after), {path.name}
        )


class WriteDisciplineTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.ledger = Ledger(self.root / "home" / "ledger.sqlite3", timeout=5.0)
        self.addCleanup(self.ledger.close)
        self.project_id = new_project_id("Writes")
        self.ledger.create_project(
            self.project_id, "Writes", "Short writes.", str(self.root / "work")
        )

    def test_no_write_stays_open_across_a_long_step(self) -> None:
        inside_step = threading.Event()
        release = threading.Event()
        finished: dict[str, bool] = {}

        def long_step() -> None:
            try:
                self.ledger.append_event(
                    self.project_id, "long", idempotency_key="long-step"
                )
                finished["in_transaction"] = self.ledger._conn.in_transaction
                inside_step.set()
                release.wait(10)
            finally:
                release.set()

        thread = threading.Thread(target=long_step)
        thread.start()
        try:
            self.assertTrue(inside_step.wait(5))
            self.assertFalse(finished["in_transaction"])
            started = time.monotonic()
            self.ledger.append_event(
                self.project_id, "short", idempotency_key="short-step"
            )
            elapsed = time.monotonic() - started
            self.assertLess(elapsed, 1.0)
            self.assertTrue(self.ledger.has_completed(self.project_id, "short"))
            self.assertEqual(
                {event["idempotency_key"] for event in self.ledger.events(self.project_id)},
                {"long-step", "short-step"},
            )
        finally:
            release.set()
            thread.join(5)
        self.assertFalse(thread.is_alive())

    def test_conversation_write_does_not_wait_for_a_long_running_step(self) -> None:
        layout = ProjectLayout.detect(self.root / "conversation-long")
        store = conversation.ConversationStore(layout, timeout=5.0)
        self.addCleanup(store.close)
        store.prepare()
        inside_step = threading.Event()
        release = threading.Event()

        def long_step() -> None:
            try:
                store.append("user", "long-step")
                inside_step.set()
                release.wait(10)
            finally:
                release.set()

        thread = threading.Thread(target=long_step)
        thread.start()
        try:
            self.assertTrue(inside_step.wait(5))
            started = time.monotonic()
            store.append("assistant", "short-step")
            self.assertLess(time.monotonic() - started, 1.0)
            self.assertIn(
                "short-step",
                [row["text"] for row in store.history()],
            )
        finally:
            release.set()
            thread.join(5)
        self.assertFalse(thread.is_alive())

    def test_a_blocked_writer_completes_after_the_write_ends(self) -> None:
        locked = threading.Event()
        attempted = threading.Event()
        outcome: dict[str, object] = {}

        def hold_lock() -> None:
            with self.ledger._sessions.write():
                locked.set()
                attempted.wait(5)
                time.sleep(0.15)
            outcome["released"] = True

        def wait_for_write() -> None:
            attempted.set()
            outcome["event"] = self.ledger.append_event(
                self.project_id, "waiting", idempotency_key="waiting"
            )

        holder = threading.Thread(target=hold_lock)
        holder.start()
        self.assertTrue(locked.wait(5))
        waiter = threading.Thread(target=wait_for_write)
        waiter.start()
        waiter.join(10)
        self.assertFalse(waiter.is_alive())
        holder.join(5)
        self.assertFalse(holder.is_alive())
        self.assertTrue(outcome.get("released"))
        event = outcome.get("event")
        self.assertIsInstance(event, dict)
        self.assertEqual(event["idempotency_key"], "waiting")
        self.assertTrue(self.ledger.has_completed(self.project_id, "waiting"))

    def test_a_write_beyond_the_bounded_wait_reports_a_clear_error(self) -> None:
        ledger = Ledger(self.root / "bounded" / "ledger.sqlite3", timeout=0.25)
        self.addCleanup(ledger.close)
        project = new_project_id("Bounded")
        ledger.create_project(project, "Bounded", "bounded", str(self.root / "b"))
        assert ledger._write_log is not None
        state = ledger._write_log

        locked = threading.Event()
        release = threading.Event()

        def hold_lock() -> None:
            with ledger._sessions.write():
                locked.set()
                release.wait(10)

        holder = threading.Thread(target=hold_lock)
        holder.start()
        self.assertTrue(locked.wait(5))
        before = len(ledger.events(project))
        started = time.monotonic()
        try:
            with self.assertRaises(storage.StorageError) as caught:
                ledger.append_event(
                    project,
                    "review",
                    idempotency_key="blocked",
                    payload={"task_id": "t1", "actor": "owner"},
                )
        finally:
            release.set()
            holder.join(5)
        elapsed = time.monotonic() - started
        self.assertGreaterEqual(elapsed, 0.2)
        self.assertLess(elapsed, 3.0)
        message = str(caught.exception).lower()
        self.assertIn("storage", message)
        self.assertIn("lock", message)
        self.assertEqual(len(ledger.events(project)), before)
        retried = ledger.append_event(
            project,
            "review",
            idempotency_key="blocked",
            payload={"task_id": "t1", "actor": "owner"},
        )
        self.assertEqual(retried["idempotency_key"], "blocked")
        self.assertEqual(len(ledger.events(project)), before + 1)
        self.assertEqual(ledger.approvals(project), [])
        self.assertIsNotNone(state)

    def test_conversation_write_beyond_the_bounded_wait_reports_a_clear_error(
        self,
    ) -> None:
        layout = ProjectLayout.detect(self.root / "conversation-bounded")
        store = conversation.ConversationStore(layout, timeout=0.25)
        self.addCleanup(store.close)
        store.prepare()
        store.append("user", "before")

        locked = threading.Event()
        release = threading.Event()

        def hold_lock() -> None:
            with store._sessions.write():
                locked.set()
                release.wait(10)

        holder = threading.Thread(target=hold_lock)
        holder.start()
        self.assertTrue(locked.wait(5))
        try:
            with self.assertRaises(storage.StorageError) as caught:
                store.append("user", "blocked")
        finally:
            release.set()
            holder.join(5)
        self.assertIn("lock", str(caught.exception).lower())
        self.assertEqual(
            [row["text"] for row in store.history()], ["before"]
        )


class UpgradeOrderingTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)

    def test_ledger_upgrade_runs_before_workers_and_workers_never_upgrade(
        self,
    ) -> None:
        path = self.root / "legacy-ledger" / "ledger.sqlite3"
        _legacy_ledger(path)
        calls: list[int] = []
        original = Ledger._migrate

        def counting(self: Ledger, conn: sqlite3.Connection) -> None:
            calls.append(threading.get_ident())
            original(self, conn)

        main_ident = threading.get_ident()
        with mock.patch.object(Ledger, "_migrate", counting):
            ledger = Ledger(path)
            self.addCleanup(ledger.close)
            self.assertEqual(calls, [main_ident])

            def work(index: int) -> object:
                ledger.append_event("p1", f"stage-{index}", idempotency_key=f"n{index}")
                return (
                    ledger.get_project("p1")["name"],
                    ledger.has_completed("p1", f"stage-{index}"),
                    len(ledger.events("p1")),
                )

            results = _run_workers(work, 4)
            self.assertEqual(calls, [main_ident])
        self.assertTrue(all(result[0] == "Legacy" and result[1] for result in results))
        self.assertEqual(len(ledger.events("p1")), 5)
        self.assertIn(
            "legacy-event",
            {event["idempotency_key"] for event in ledger.events("p1")},
        )
        approvals = ledger.approvals("p1")
        self.assertEqual(
            [
                (
                    item["scope"],
                    item["decision"],
                    item["actor"],
                    item["notes"],
                )
                for item in approvals
            ],
            [("task:t1", "accepted", "owner", "ok")],
        )

    def test_conversation_upgrade_runs_before_workers_and_workers_never_upgrade(
        self,
    ) -> None:
        layout = ProjectLayout.detect(self.root / "legacy-conversation")
        legacy = layout.root / ".forgel" / "conversations"
        legacy.mkdir(parents=True)
        (legacy / "0.jsonl").write_text(
            json.dumps(
                {
                    "role": "user",
                    "text": "LEGACY-MARKER",
                    "at": "2026-01-01T00:00:00+00:00",
                }
            )
            + "\n",
            encoding="utf-8",
        )
        calls: list[int] = []
        original = conversation._migrate

        def counting(layout_arg, conn) -> None:
            calls.append(threading.get_ident())
            original(layout_arg, conn)

        main_ident = threading.get_ident()
        with mock.patch.object(conversation, "_migrate", counting):
            store = conversation.prepare(layout)
            self.addCleanup(store.close)
            self.assertEqual(calls, [main_ident])

            def work(index: int) -> object:
                conversation.append(layout, "assistant", f"reply-{index}")
                return conversation.history(layout)[0]["text"]

            _run_workers(work, 4)
            self.assertEqual(calls, [main_ident])
        self.assertEqual(store.load_state()["summary"], "")
        texts = [row["text"] for row in conversation.history(layout)]
        self.assertEqual(texts[0], "LEGACY-MARKER")
        self.assertEqual(len(texts), 5)

    def test_two_ledger_starts_at_once_upgrade_once_and_persist(self) -> None:
        path = self.root / "concurrent-legacy" / "ledger.sqlite3"
        _legacy_ledger(path)
        calls: list[int] = []
        original = Ledger._migrate

        def counting(self: Ledger, conn: sqlite3.Connection) -> None:
            calls.append(threading.get_ident())
            original(self, conn)

        def start(index: int) -> object:
            ledger = Ledger(path)
            try:
                return ledger.cost_summary("p1")["total"]
            finally:
                ledger.close()

        with mock.patch.object(Ledger, "_migrate", counting):
            results = _run_workers(start, 2)
        self.assertEqual(results, [1.5, 1.5])
        self.assertEqual(len(calls), 1)
        self.assertEqual(calls[0] != threading.get_ident(), True)

        reopened = Ledger(path)
        try:
            events = reopened.events("p1")
            self.assertEqual(len(events), 1)
            self.assertEqual(events[0]["idempotency_key"], "legacy-event")
            self.assertTrue(reopened._has_column("events", "generation"))
            self.assertEqual(
                reopened.approvals("p1")[0]["scope"], "task:t1"
            )
        finally:
            reopened.close()

    def test_two_conversation_starts_at_once_upgrade_once_and_persist(
        self,
    ) -> None:
        layout = ProjectLayout.detect(self.root / "concurrent-conversation")
        legacy = layout.root / ".forgel" / "conversations"
        legacy.mkdir(parents=True)
        (legacy / "0.jsonl").write_text(
            json.dumps(
                {
                    "role": "user",
                    "text": "LEGACY-ONCE",
                    "at": "2026-01-01T00:00:00+00:00",
                }
            )
            + "\n",
            encoding="utf-8",
        )
        calls: list[int] = []
        original = conversation._migrate

        def counting(layout_arg, conn) -> None:
            calls.append(threading.get_ident())
            original(layout_arg, conn)

        def start(index: int) -> object:
            store = conversation.ConversationStore(layout)
            try:
                store.prepare()
                return [row["text"] for row in store.history()]
            finally:
                store.close()

        with mock.patch.object(conversation, "_migrate", counting):
            results = _run_workers(start, 2)
        self.assertEqual(results, [["LEGACY-ONCE"], ["LEGACY-ONCE"]])
        self.assertEqual(len(calls), 1)

        restarted = conversation.ConversationStore(layout)
        try:
            restarted.prepare()
            self.assertEqual(
                [row["text"] for row in restarted.history()],
                ["LEGACY-ONCE"],
            )
        finally:
            restarted.close()
        self.assertEqual(len(calls), 1)


class WriteLogMaintainerTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)

    def test_workers_never_consolidate_and_one_maintainer_runs_at_a_time(
        self,
    ) -> None:
        ledger = Ledger(self.root / "maintained" / "ledger.sqlite3")
        self.addCleanup(ledger.close)
        project = new_project_id("Maintained")
        ledger.create_project(project, "Maintained", "log", str(self.root / "m"))
        active = 0
        max_active = 0
        service_threads: list[str] = []
        lock = threading.Lock()
        original = storage.WriteLogMaintainer._service

        def tracked(self: storage.WriteLogMaintainer, state) -> None:
            nonlocal active, max_active
            with lock:
                active += 1
                max_active = max(max_active, active)
                service_threads.append(threading.current_thread().name)
            try:
                original(self, state)
            finally:
                with lock:
                    active -= 1

        worker_autocheckpoints: list[int] = []

        def work(index: int) -> None:
            conn = ledger._conn
            row = conn.execute("PRAGMA wal_autocheckpoint").fetchone()
            worker_autocheckpoints.append(int(row[0]))
            for step in range(5):
                ledger.append_event(
                    project,
                    "work",
                    idempotency_key=f"m{index}-s{step}",
                )

        with mock.patch.object(
            storage.WriteLogMaintainer, "_service", tracked
        ):
            _run_workers(work, 4)
            assert ledger._write_log is not None
            self.assertTrue(
                _wait_until(lambda: ledger._write_log.successes >= 1)
            )
            self.assertTrue(
                _wait_until(
                    lambda: Path(str(ledger.path) + "-wal").exists()
                    and Path(str(ledger.path) + "-wal").stat().st_size == 0
                    or not Path(str(ledger.path) + "-wal").exists()
                )
            )
        self.assertTrue(worker_autocheckpoints)
        self.assertTrue(all(value == 0 for value in worker_autocheckpoints))
        self.assertEqual(max_active, 1)
        self.assertTrue(service_threads)
        self.assertTrue(
            all(name == "forgel-write-log" for name in service_threads)
        )
        self.assertEqual(len(ledger.events(project)), 20)
        check = sqlite3.connect(str(ledger.path))
        try:
            self.assertEqual(
                check.execute("PRAGMA integrity_check").fetchone()[0], "ok"
            )
        finally:
            check.close()

    def test_writes_complete_while_a_consolidation_runs_and_store_stays_intact(
        self,
    ) -> None:
        ledger = Ledger(self.root / "overlap" / "ledger.sqlite3", timeout=5.0)
        self.addCleanup(ledger.close)
        assert ledger._write_log is not None
        state = ledger._write_log
        # A quick maintainer timeout lets the blocked checkpoint report busy
        # while the held write still owns the lock.
        state.timeout = 0.1
        project = new_project_id("Overlap")
        ledger.create_project(project, "Overlap", "overlap", str(self.root / "o"))
        ledger.append_event(project, "seed", idempotency_key="seed")
        self.assertTrue(_wait_until(lambda: state.successes >= 1))
        # Keep one committed write in the log without consolidating it yet.
        state.threshold = 10**9
        ledger.append_event(project, "before", idempotency_key="before")
        wal = Path(str(ledger.path) + "-wal")
        self.assertTrue(wal.exists() and wal.stat().st_size > 0)

        locked = threading.Event()
        release = threading.Event()
        outcome: dict[str, object] = {}

        attempted = threading.Event()

        def hold_write() -> None:
            with ledger._sessions.write() as conn:
                conn.execute(
                    "INSERT INTO events "
                    "(project_id, generation, stage, status, attempt, "
                    "idempotency_key, created_at) "
                    "VALUES (?, 1, 'held', 'completed', 1, 'held', 'now')",
                    (project,),
                )
                locked.set()
                release.wait(10)

        def wait_write() -> None:
            attempted.set()
            try:
                outcome["event"] = ledger.append_event(
                    project, "during", idempotency_key="during"
                )
            except BaseException as exc:  # noqa: BLE001
                outcome["error"] = exc

        holder = threading.Thread(target=hold_write)
        holder.start()
        self.assertTrue(locked.wait(5))
        waiter = threading.Thread(target=wait_write)
        waiter.start()
        self.assertTrue(attempted.wait(5))
        before_attempts = state.checkpoints
        state.threshold = 0
        storage.request_write_log(state)
        self.assertTrue(
            _wait_until(lambda: state.checkpoints > before_attempts)
        )
        release.set()
        holder.join(5)
        waiter.join(10)
        self.assertFalse(holder.is_alive())
        self.assertFalse(waiter.is_alive())
        self.assertNotIn("error", outcome)
        self.assertEqual(
            outcome["event"]["idempotency_key"], "during"
        )
        self.assertTrue(
            _wait_until(lambda: state.successes >= 2)
        )
        keys = {event["idempotency_key"] for event in ledger.events(project)}
        self.assertEqual(keys, {"seed", "before", "held", "during"})
        check = sqlite3.connect(str(ledger.path))
        try:
            self.assertEqual(
                check.execute("PRAGMA integrity_check").fetchone()[0], "ok"
            )
        finally:
            check.close()

    def test_consolidation_runs_while_sessions_stay_open_and_reduces_the_log(
        self,
    ) -> None:
        layout = ProjectLayout.detect(self.root / "open-sessions")
        store = conversation.ConversationStore(
            layout,
            checkpoint_threshold=10**9,
            checkpoint_interval=60.0,
        )
        self.addCleanup(store.close)
        store.prepare()
        assert store._write_log is not None
        state = store._write_log
        keep_open = threading.Event()
        errors: list[BaseException] = []

        def writer(index: int) -> None:
            try:
                for step in range(15):
                    store.append(
                        "user", f"worker-{index}-step-{step}-" + "x" * 200
                    )
                keep_open.wait(10)
            except BaseException as exc:  # noqa: BLE001
                errors.append(exc)

        threads = [
            threading.Thread(target=writer, args=(index,)) for index in range(3)
        ]
        for thread in threads:
            thread.start()
        try:
            self.assertTrue(
                _wait_until(lambda: len(store.history()) == 45)
            )
            wal = Path(str(store.path) + "-wal")
            self.assertTrue(wal.exists())
            peak = wal.stat().st_size
            self.assertGreater(peak, 0)
            self.assertEqual(state.checkpoints, 0)
            state.interval = 0.05
            state.threshold = 0
            storage.request_write_log(state)
            self.assertTrue(
                _wait_until(lambda: state.successes >= 1, timeout=5)
            )
            self.assertTrue(
                _wait_until(
                    lambda: not wal.exists() or wal.stat().st_size < peak,
                    timeout=5,
                )
            )
            self.assertTrue(all(thread.is_alive() for thread in threads))
            self.assertEqual(
                wal.stat().st_size if wal.exists() else 0, 0
            )
            self.assertLess(0, peak)
        finally:
            keep_open.set()
            for thread in threads:
                thread.join(10)
                self.assertFalse(thread.is_alive())
        self.assertFalse(errors)
        self.assertEqual(len(store.history()), 45)


class DaemonClaimOwnershipTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.home = self.root / "home"
        self.ledger = Ledger(self.home / "ledger.sqlite3")
        self.addCleanup(self.ledger.close)
        self.project_id = new_project_id("Claim")
        self.ledger.create_project(
            self.project_id, "Claim", "claim", str(self.root / "workspace")
        )
        self.host = socket.gethostname()

    def test_project_work_never_touches_the_single_daemon_claim(self) -> None:
        self.assertIsNone(self.ledger._claim_store)
        # Worker work on several project stores creates no claim connection.
        layouts = [
            ProjectLayout.detect(self.root / f"project-{index}")
            for index in range(3)
        ]
        for layout in layouts:
            self.addCleanup(conversation.prepare(layout).close)

        def work(index: int) -> None:
            self.ledger.append_event(
                self.project_id, "project-work", idempotency_key=f"p{index}"
            )
            self.ledger.list_projects()
            conversation.append(layouts[index], "user", f"message-{index}")

        _run_workers(work, 3)
        self.assertIsNone(self.ledger._claim_store)
        check = sqlite3.connect(str(self.ledger.path))
        try:
            row = check.execute("SELECT COUNT(*) FROM daemon_lock").fetchone()
            self.assertEqual(row[0], 0)
        finally:
            check.close()

        # The supervising layer takes the claim; project work never renews,
        # drops or steals it.
        self.assertTrue(
            self.ledger.acquire_daemon_lock(os.getpid(), self.host, 1200.0)
        )
        owner_before = self.ledger.daemon_lock_owner(1200.0)
        assert owner_before is not None
        claim = self.ledger.claim
        with mock.patch.object(
            DaemonClaim, "acquire", side_effect=AssertionError("worker took claim")
        ), mock.patch.object(
            DaemonClaim, "heartbeat", side_effect=AssertionError("worker renewed claim")
        ), mock.patch.object(
            DaemonClaim, "release", side_effect=AssertionError("worker dropped claim")
        ), mock.patch.object(
            DaemonClaim, "owner", side_effect=AssertionError("worker inspected claim")
        ):
            _run_workers(work, 3)
        owner_after = self.ledger.daemon_lock_owner(1200.0)
        self.assertEqual(owner_after, owner_before)
        self.assertIsNotNone(claim)
        self.ledger.release_daemon_lock(os.getpid(), self.host)
        self.assertIsNone(self.ledger.daemon_lock_owner(1200.0))

    def test_several_project_stores_keep_one_supervising_claim(self) -> None:
        layouts = [
            ProjectLayout.detect(self.root / f"active-{index}")
            for index in range(3)
        ]
        stores = [conversation.ConversationStore(layout) for layout in layouts]
        for store in stores:
            store.prepare()
            self.addCleanup(store.close)
        lease = acquire_daemon(self.ledger, log=lambda _m: None)
        assert lease is not None
        try:
            self.assertIsNone(
                acquire_daemon(self.ledger, log=lambda _m: None)
            )
            owner_before = self.ledger.daemon_lock_owner()
            assert owner_before is not None

            def work(index: int) -> None:
                self.ledger.append_event(
                    self.project_id,
                    "active",
                    idempotency_key=f"a{index}",
                )
                stores[index].append("user", f"project-{index}")

            _run_workers(work, 3)
            owner_after = self.ledger.daemon_lock_owner()
            self.assertIsNotNone(owner_after)
            assert owner_after is not None
            self.assertEqual(owner_after["pid"], owner_before["pid"])
            self.assertEqual(owner_after["host"], owner_before["host"])
            check = sqlite3.connect(str(self.ledger.path))
            try:
                rows = check.execute("SELECT COUNT(*) FROM daemon_lock").fetchone()
                self.assertEqual(rows[0], 1)
            finally:
                check.close()
            self.assertEqual(DAEMON_STALE_SECONDS, 1200.0)
        finally:
            release_daemon(self.ledger, lease)
        self.assertIsNone(self.ledger.daemon_lock_owner())
        second = acquire_daemon(self.ledger, log=lambda _m: None)
        assert second is not None
        release_daemon(self.ledger, second)


class ExistingGuaranteesConcurrentTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.ledger = Ledger(self.root / "home" / "ledger.sqlite3", timeout=10.0)
        self.addCleanup(self.ledger.close)
        self.project_id = new_project_id("Guarantees")
        self.ledger.create_project(
            self.project_id,
            "Guarantees",
            "existing guarantees",
            str(self.root / "workspace"),
        )

    def test_idempotency_generation_checkpoint_decisions_and_sessions(
        self,
    ) -> None:
        # Event idempotency under concurrent appends of the same key.
        def append_same(index: int) -> int:
            row = self.ledger.append_event(
                self.project_id, "intake", idempotency_key="same-key"
            )
            return int(row["seq"])

        seqs = _run_workers(append_same, 6)
        self.assertEqual(len(set(seqs)), 1)
        self.assertEqual(len(self.ledger.events(self.project_id)), 1)

        # Generation scoping and checkpoint state.
        self.ledger.append_event(
            self.project_id, "review", status="completed", generation=1
        )
        generation = self.ledger.start_generation(self.project_id, "review")
        self.assertEqual(generation, 2)
        self.assertEqual(
            self.ledger.checkpoint_state(self.project_id), ("review", 2)
        )
        self.assertTrue(self.ledger.has_completed(self.project_id, "review", 1))
        self.assertFalse(self.ledger.has_completed(self.project_id, "review", 2))

        # Event appends and session mapping from several threads.
        def decide(index: int) -> None:
            self.ledger.append_event(
                self.project_id,
                "review",
                idempotency_key=f"accept-{index}",
                payload={"task_id": f"task-{index}", "actor": "owner"},
                generation=2,
            )
            self.ledger.set_session(1000 + index, self.project_id)
            self.assertEqual(
                self.ledger.get_session(1000 + index), self.project_id
            )
            self.ledger.set_checkpoint(
                self.project_id, f"stage-{index}", generation=2
            )

        _run_workers(decide, 4)
        self.assertEqual(
            sorted(
                event["idempotency_key"]
                for event in self.ledger.events(self.project_id, 2)
                if str(event["idempotency_key"]).startswith("accept-")
            ),
            ["accept-0", "accept-1", "accept-2", "accept-3"],
        )
        self.assertEqual(self.ledger.approvals(self.project_id), [])
        for index in range(4):
            self.assertEqual(
                self.ledger.get_session(1000 + index), self.project_id
            )
        self.ledger.set_checkpoint(self.project_id, "done", generation=2)
        self.assertEqual(
            self.ledger.checkpoint_state(self.project_id), ("done", 2)
        )
        self.ledger.clear_session(1000)
        self.assertIsNone(self.ledger.get_session(1000))

    def test_event_idempotency_is_safe_under_a_real_transaction(self) -> None:
        key = f"{self.project_id}:intake:completed"
        first = self.ledger.append_event(
            self.project_id, "intake", idempotency_key=key
        )
        second = self.ledger.append_event(
            self.project_id, "intake", idempotency_key=key
        )
        self.assertEqual(first["seq"], second["seq"])
        self.assertEqual(len(self.ledger.events(self.project_id)), 1)


if __name__ == "__main__":
    unittest.main()
