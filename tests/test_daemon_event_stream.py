"""The daemon's live work-event stream over the versioned API contract."""

from __future__ import annotations

import contextlib
import json
import os
import select
import socket
import tempfile
import threading
import time
import unittest
from pathlib import Path
from typing import Any, Callable, Iterator
from unittest import mock

from forgel import (
    activity,
    daemon as daemon_module,
    daemon_api,
    daemon_http,
    forwarding,
    preemption,
    release_train,
    tasks,
)
from forgel.config import Settings
from forgel.daemon import run_daemon
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.program_manifest import set_entries
from forgel.projects import create_project
from tests import http_support

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = REPO_ROOT / "src"


def _settings(home: Path) -> Settings:
    return Settings(
        home=home,
        registry_path=REPO_ROOT / "registry" / "recipes.json",
        templates_path=REPO_ROOT / "src" / "forgel" / "templates",
        jurisdiction_path=REPO_ROOT / "jurisdiction",
        qa_runtime="local",
    )


def _base_env(home: Path, userhome: Path) -> dict[str, str]:
    return {
        "PATH": os.environ.get("PATH", ""),
        "HOME": str(userhome),
        "PYTHONPATH": str(SRC_ROOT),
        "FORGEL_HOME": str(home),
        "FORGEL_SANDBOX": "local",
        "FORGEL_PEAK_POLICY": "always",
        "FORGEL_PRODUCT_AGENT": "0",
        "FORGEL_TOKENIZER": "heuristic",
        "FORGEL_MODEL_API_KEY": "",
        "FORGEL_DAEMON_CONNECT": "15",
        "FORGEL_DAEMON_STOP": "10",
        "TMPDIR": tempfile.gettempdir(),
    }


class _HttpStreamReader:
    """One newline-delimited JSON line reader over an HTTP stream response."""

    def __init__(self, connection: socket.socket) -> None:
        self.response = daemon_http.HttpResponseReader(connection)

    def read(self) -> Any | None:
        while True:
            line = self.response.read_line()
            if line is None:
                return None
            if not line.strip():
                continue
            return json.loads(line.decode("utf-8"))


class _SocketConnection:
    """A frame connection over a raw socket for the stream hub unit tests."""

    def __init__(self, connection: socket.socket) -> None:
        self.connection = connection

    def send_frame(self, frame: dict[str, Any]) -> None:
        payload = (
            json.dumps(dict(frame), ensure_ascii=False) + "\n"
        ).encode("utf-8")
        self.connection.sendall(payload)

    def peer_gone(self) -> bool:
        try:
            ready, _write, _error = select.select(
                [self.connection], [], [], 0
            )
            if not ready:
                return False
            return self.connection.recv(1, socket.MSG_PEEK) == b""
        except (OSError, ValueError):
            return True

    def close(self) -> None:
        try:
            self.connection.close()
        except OSError:
            pass

    def settimeout(self, timeout: float | None) -> None:
        self.connection.settimeout(timeout)


class _LineReader:
    """A newline-delimited JSON reader over a raw socket in the unit tests."""

    def __init__(self, connection: socket.socket) -> None:
        self.connection = connection
        self.buffer = bytearray()

    def read(self) -> Any | None:
        while True:
            index = self.buffer.find(b"\n")
            if index >= 0:
                line = bytes(self.buffer[:index])
                del self.buffer[: index + 1]
                if not line.strip():
                    continue
                return json.loads(line.decode("utf-8"))
            chunk = self.connection.recv(65536)
            if not chunk:
                return None
            self.buffer.extend(chunk)


class _StreamClient:
    """One real HTTP subscriber reading event frames."""

    def __init__(
        self,
        path: Path,
        project: str = "",
        api_version: int = daemon_api.API_VERSION,
    ) -> None:
        self.connection = http_support.open_stream(
            path, project, api_version=api_version, timeout=10
        )
        self.connection.settimeout(10)
        self.reader = _HttpStreamReader(self.connection)
        self.frames: list[dict[str, Any]] = []
        self.connection.settimeout(0.2)

    def read_until(
        self,
        predicate: Callable[[list[dict[str, Any]]], bool],
        timeout: float = 20,
    ) -> list[dict[str, Any]]:
        deadline = time.monotonic() + timeout
        while not predicate(self.frames):
            if time.monotonic() >= deadline:
                raise AssertionError(
                    f"timed out waiting for stream events; got {self.frames}"
                )
            try:
                item = self.reader.read()
            except TimeoutError:
                continue
            if item is None:
                raise AssertionError(
                    f"the daemon closed the stream; got {self.frames}"
                )
            if not isinstance(item, dict):
                raise AssertionError(f"a frame was not an object: {item!r}")
            self.frames.append(item)
        return self.frames

    def read_until_event(
        self, event: str, timeout: float = 20
    ) -> list[dict[str, Any]]:
        return self.read_until(
            lambda frames: any(
                frame.get("type") == "event"
                and frame.get("event") == event
                for frame in frames
            ),
            timeout=timeout,
        )

    def drain(self, seconds: float) -> list[dict[str, Any]]:
        """Collect every frame that arrives within a short window."""

        deadline = time.monotonic() + seconds
        while time.monotonic() < deadline:
            try:
                item = self.reader.read()
            except TimeoutError:
                continue
            if item is None:
                break
            if isinstance(item, dict):
                self.frames.append(item)
        return self.frames

    def close(self) -> None:
        try:
            self.connection.close()
        except OSError:
            pass


def _events(frames: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [
        frame
        for frame in frames
        if frame.get("type") == "event"
    ]


def _find_event(
    frames: list[dict[str, Any]], **fields: Any
) -> dict[str, Any] | None:
    for frame in frames:
        if frame.get("type") != "event":
            continue
        if all(frame.get(key) == value for key, value in fields.items()):
            return frame
    return None


class _EventStreamTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.home = self.root / "home"
        self.work = self.root / "work"
        self.userhome = self.root / "userhome"
        for path in (self.home, self.work, self.userhome):
            path.mkdir(parents=True, exist_ok=True)
        self.settings = _settings(self.home)
        ledger = Ledger(self.settings.db_path)
        try:
            self.project_id = create_project(
                self.settings,
                ledger,
                "demo",
                "A demo project.",
                mode="brownfield",
            )
            project = ledger.get_project(self.project_id)
            assert project is not None
            self.project = project
        finally:
            ledger.close()
        self.layout = ProjectLayout.detect(self.project["workspace"])
        set_entries(
            self.layout,
            [
                {
                    "id": "main",
                    "role": "application",
                    "provider": "local",
                    "url": "",
                    "depends_on": [],
                }
            ],
        )
        self.release_id = "20261219000000_stream"
        task = tasks.create_task(
            self.layout,
            "Add a health endpoint",
            ["The health endpoint answers"],
            ["It is observable"],
            repo_id="main",
            task_id="20261219000001_health",
            release_id=self.release_id,
        )
        self.task_id = str(task["id"])
        release_train.save_release(
            self.layout,
            {
                "id": self.release_id,
                "title": "The stream release",
                "status": "planned",
                "project": self.project_id,
                "request": "Stream work events",
                "release_class": "minor",
                "tasks": [self.task_id],
                "repos": {},
            },
        )

    def _second_project(
        self,
    ) -> tuple[str, ProjectLayout, str, str]:
        ledger = Ledger(self.settings.db_path)
        try:
            project_id = create_project(
                self.settings,
                ledger,
                "other",
                "Another demo project.",
                mode="brownfield",
            )
            project = ledger.get_project(project_id)
            assert project is not None
        finally:
            ledger.close()
        layout = ProjectLayout.detect(project["workspace"])
        set_entries(
            layout,
            [
                {
                    "id": "main",
                    "role": "application",
                    "provider": "local",
                    "url": "",
                    "depends_on": [],
                }
            ],
        )
        release_id = "20261219000001_other_release"
        task = tasks.create_task(
            layout,
            "Add a metrics endpoint",
            ["The metrics endpoint answers"],
            ["It is observable"],
            repo_id="main",
            task_id="20261219000002_other",
            release_id=release_id,
        )
        task_id = str(task["id"])
        release_train.save_release(
            layout,
            {
                "id": release_id,
                "title": "The other release",
                "status": "planned",
                "project": project_id,
                "request": "Stream work events",
                "release_class": "minor",
                "tasks": [task_id],
                "repos": {},
            },
        )
        return project_id, layout, task_id, release_id

    def _save_release(self, status: str) -> None:
        release = release_train.load_release(
            self.layout, self.release_id
        ) or {
            "id": self.release_id,
            "title": "The stream release",
            "tasks": [self.task_id],
            "repos": {},
        }
        release["status"] = status
        release_train.save_release(self.layout, release)

    def _task_status(self) -> str:
        stored = tasks.get_task(self.layout, self.task_id) or {}
        return str(stored.get("status") or "")

    @contextlib.contextmanager
    def _daemon(
        self,
        run_once: Callable[..., list[Any]],
    ) -> Iterator[Path]:
        settings = _settings(self.home)
        stop = threading.Event()
        errors: list[BaseException] = []

        def wrapped(
            _settings: Settings,
            _ledger: Ledger,
            _log: Any,
            _client: Any = None,
        ) -> list[Any]:
            if stop.is_set():
                raise daemon_module._DaemonStopped()
            return run_once(_settings, _ledger, _log, _client)

        def loop() -> None:
            ledger = Ledger(settings.db_path)
            try:
                run_daemon(
                    settings,
                    ledger,
                    interval=0.03,
                    log=lambda _message: None,
                )
            except BaseException as exc:  # noqa: BLE001 - surfaced by test
                errors.append(exc)
            finally:
                ledger.close()

        with mock.patch("forgel.daemon.run_once", side_effect=wrapped):
            thread = threading.Thread(
                target=loop, name="forgel-stream-daemon", daemon=True
            )
            thread.start()
            path = forwarding.endpoint_record_path(self.home)
            deadline = time.monotonic() + 15
            while time.monotonic() < deadline:
                path = forwarding.endpoint_record_path(self.home)
                if path.exists():
                    break
                time.sleep(0.02)
            if not path.exists():
                stop.set()
                thread.join(15)
                self.fail("the daemon did not open its endpoint")
            try:
                yield path
            finally:
                stop.set()
                thread.join(20)
        if errors:
            raise errors[0]

    def _wait_status(self, status: str, timeout: float = 15) -> None:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            if self._task_status() == status:
                return
            time.sleep(0.02)
        self.fail(f"the task did not reach {status!r}")

    def _register(self, client: _StreamClient) -> list[dict[str, Any]]:
        self.addCleanup(client.close)
        frames = client.read_until(
            lambda seen: any(
                frame.get("type") == "subscribed" for frame in seen
            )
        )
        subscribed = next(
            frame
            for frame in frames
            if frame.get("type") == "subscribed"
        )
        self.assertEqual(frames[0], subscribed)
        self.assertEqual(subscribed["api_version"], daemon_api.API_VERSION)
        self.assertEqual(subscribed["operation"], "subscribe")
        self.assertTrue(subscribed["ok"])
        return frames


class LiveDeliveryTest(_EventStreamTest):
    def test_work_events_arrive_live_from_start_to_completion(self) -> None:
        work_ready = threading.Event()
        mid_seen = threading.Event()
        work_done = threading.Event()

        def run_once(
            _settings: Settings,
            _ledger: Ledger,
            _log: Any,
            _client: Any = None,
        ) -> list[Any]:
            if not work_ready.is_set():
                return []
            if work_done.is_set():
                return []
            tasks.update_task(
                self.layout, self.task_id, status="running"
            )
            model = activity.begin(
                self.layout,
                actor="project agent",
                stage="planning",
                action="answer the owner",
                target="demo",
                work="task",
                work_id=self.task_id,
                title="Add a health endpoint",
            )
            self._save_release("running")
            with activity.action(
                self.layout,
                actor="coding agent",
                stage="execution",
                action="read_file",
                target="app.py",
                work="task",
                work_id=self.task_id,
                title="Add a health endpoint",
            ):
                pass
            activity.step(
                self.layout,
                actor=activity.ACTOR_RUNTIME,
                stage="verification",
                action="run the verification checks",
                state=activity.STATE_COMPLETED,
                target="Add a health endpoint",
                work="task",
                work_id=self.task_id,
                title="Add a health endpoint",
            )
            mid_seen.wait(15)
            model.finish(activity.STATE_COMPLETED)
            self._save_release("ready")
            tasks.update_task(self.layout, self.task_id, status="done")
            work_done.set()
            return []

        with self._daemon(run_once) as path:
            client = _StreamClient(path, project=self.project_id)
            frames = self._register(client)
            frames = client.read_until_event("snapshot")
            snapshot = _find_event(frames, event="snapshot")
            assert snapshot is not None
            self.assertEqual(snapshot["project"], self.project_id)
            self.assertIn(self.task_id, [
                item["id"] for item in snapshot["tasks"]
            ])
            self.assertIn(self.release_id, [
                item["id"] for item in snapshot["releases"]
            ])

            work_ready.set()
            frames = client.read_until(
                lambda seen: any(
                    frame.get("event") == "progress"
                    and frame.get("work") == "task"
                    and frame.get("stage") == "running"
                    for frame in seen
                )
            )
            # The work is still suspended mid-run: the event arrived while
            # the daemon has not completed the task.
            self.assertFalse(work_done.is_set())
            self.assertEqual(self._task_status(), "running")
            mid_seen.set()
            frames = client.read_until(
                lambda seen: any(
                    frame.get("event") == "progress"
                    and frame.get("work") == "task"
                    and frame.get("stage") == "done"
                    for frame in seen
                )
                and any(
                    frame.get("event") == "activity"
                    and frame.get("action") == "answer the owner"
                    and frame.get("state") == "completed"
                    for frame in seen
                ),
                timeout=20,
            )
            deadline = time.monotonic() + 10
            while not work_done.is_set() and time.monotonic() < deadline:
                time.sleep(0.02)
            self.assertTrue(work_done.is_set())

        events = _events(frames)
        self.assertTrue(events)
        for event in events:
            self.assertEqual(event["api_version"], daemon_api.API_VERSION)
            for field in ("project", "release", "task", "stage"):
                self.assertIn(field, event, event)

        task_running = _find_event(
            events,
            event="progress",
            work="task",
            stage="running",
            task=self.task_id,
        )
        task_done = _find_event(
            events,
            event="progress",
            work="task",
            stage="done",
            task=self.task_id,
        )
        release_running = _find_event(
            events,
            event="progress",
            work="release",
            stage="running",
            release=self.release_id,
        )
        release_ready = _find_event(
            events,
            event="progress",
            work="release",
            stage="ready",
            release=self.release_id,
        )
        for item in (
            task_running,
            task_done,
            release_running,
            release_ready,
        ):
            self.assertIsNotNone(item, events)
        assert task_running and task_done and release_running and release_ready
        self.assertEqual(task_running["release"], self.release_id)
        self.assertEqual(task_running["project"], self.project_id)
        self.assertEqual(task_done["release"], self.release_id)
        self.assertEqual(task_done["project"], self.project_id)
        self.assertEqual(release_running["project"], self.project_id)
        self.assertEqual(release_ready["project"], self.project_id)

        model_running = _find_event(
            events,
            event="activity",
            actor="project agent",
            action="answer the owner",
            state="running",
        )
        model_done = _find_event(
            events,
            event="activity",
            actor="project agent",
            action="answer the owner",
            state="completed",
        )
        tool_action = _find_event(
            events,
            event="activity",
            actor="coding agent",
            action="read_file",
            state="completed",
        )
        runtime_action = _find_event(
            events,
            event="activity",
            actor="runtime",
            action="run the verification checks",
            state="completed",
        )
        for item in (
            model_running,
            model_done,
            tool_action,
            runtime_action,
        ):
            self.assertIsNotNone(item, events)
        assert (
            model_running
            and model_done
            and tool_action
            and runtime_action
        )
        self.assertEqual(model_running["id"], model_done["id"])
        for item in (model_running, model_done, tool_action, runtime_action):
            self.assertEqual(item["project"], self.project_id)
            self.assertEqual(item["task"], self.task_id)
            self.assertEqual(item["release"], self.release_id)
        self.assertEqual(model_running["stage"], "planning")
        self.assertEqual(tool_action["stage"], "execution")
        self.assertEqual(runtime_action["stage"], "verification")

        order = {id(item): index for index, item in enumerate(events)}
        self.assertLess(order[id(task_running)], order[id(task_done)])
        self.assertLess(
            order[id(release_running)], order[id(release_ready)]
        )
        self.assertLess(order[id(model_running)], order[id(model_done)])
        produced_order = [
            task_running,
            model_running,
            release_running,
            tool_action,
            runtime_action,
            model_done,
            release_ready,
            task_done,
        ]
        for earlier, later in zip(
            produced_order, produced_order[1:]
        ):
            self.assertLess(
                order[id(earlier)],
                order[id(later)],
                f"{earlier} did not precede {later} in {events}",
            )


class SubscriberLifecycleTest(_EventStreamTest):
    def test_a_late_subscriber_receives_current_state_before_live_events(
        self,
    ) -> None:
        begin_work = threading.Event()
        continue_work = threading.Event()

        def run_once(
            _settings: Settings,
            _ledger: Ledger,
            _log: Any,
            _client: Any = None,
        ) -> list[Any]:
            if not begin_work.is_set() or continue_work.is_set():
                return []
            tasks.update_task(self.layout, self.task_id, status="running")
            self._save_release("running")
            # Keep the work running while a late client subscribes; the
            # daemon takes the subscription up at a step boundary.
            deadline = time.monotonic() + 15
            while (
                not continue_work.is_set()
                and time.monotonic() < deadline
            ):
                preemption.checkpoint()
                time.sleep(0.03)
            self._save_release("ready")
            tasks.update_task(self.layout, self.task_id, status="done")
            return []

        with self._daemon(run_once) as path:
            begin_work.set()
            self._wait_status("running")
            client = _StreamClient(path, project=self.project_id)
            frames = self._register(client)
            frames = client.read_until_event("snapshot")
            events = _events(frames)
            first = events[0]
            self.assertEqual(first["event"], "snapshot")
            self.assertEqual(first["project"], self.project_id)
            self.assertEqual(first["task"], self.task_id)
            self.assertEqual(first["release"], self.release_id)
            self.assertEqual(first["stage"], "running")
            self.assertEqual(first["work"], "task")
            statuses = {
                item["id"]: item["status"] for item in first["tasks"]
            }
            self.assertEqual(statuses.get(self.task_id), "running")
            release_statuses = {
                item["id"]: item["status"]
                for item in first["releases"]
            }
            self.assertEqual(
                release_statuses.get(self.release_id), "running"
            )
            # The work is still running when the late subscriber joined.
            self.assertEqual(self._task_status(), "running")

            continue_work.set()
            frames = client.read_until(
                lambda seen: any(
                    frame.get("event") == "progress"
                    and frame.get("work") == "task"
                    and frame.get("stage") == "done"
                    for frame in seen
                ),
                timeout=20,
            )
        events = _events(frames)
        snapshot_index = next(
            index
            for index, event in enumerate(events)
            if event["event"] == "snapshot"
        )
        live = [
            (index, event)
            for index, event in enumerate(events)
            if index > snapshot_index
            and event["event"] == "progress"
            and event["work"] == "task"
        ]
        self.assertTrue(
            any(event["stage"] == "done" for _i, event in live),
            events,
        )
        self.assertTrue(
            any(
                event["event"] == "progress"
                and event["work"] == "release"
                and event["stage"] == "ready"
                for event in events[snapshot_index:]
            ),
            events,
        )

    def test_two_subscribers_and_one_disconnecting_keep_work_running(
        self,
    ) -> None:
        work_ready = threading.Event()
        continue_work = threading.Event()

        def run_once(
            _settings: Settings,
            _ledger: Ledger,
            _log: Any,
            _client: Any = None,
        ) -> list[Any]:
            if not work_ready.is_set() or continue_work.is_set():
                return []
            tasks.update_task(self.layout, self.task_id, status="running")
            self._save_release("running")
            activity.step(
                self.layout,
                actor=activity.ACTOR_RUNTIME,
                stage="execution",
                action="start the task",
                target="Add a health endpoint",
                work="task",
                work_id=self.task_id,
                title="Add a health endpoint",
            )
            deadline = time.monotonic() + 15
            while (
                not continue_work.is_set()
                and time.monotonic() < deadline
            ):
                time.sleep(0.03)
            self._save_release("ready")
            tasks.update_task(self.layout, self.task_id, status="done")
            return []

        with self._daemon(run_once) as path:
            first = _StreamClient(path, project=self.project_id)
            second = _StreamClient(path, project=self.project_id)
            self._register(first)
            self._register(second)
            first.read_until_event("snapshot")
            second.read_until_event("snapshot")
            work_ready.set()
            first.read_until(
                lambda seen: any(
                    frame.get("event") == "progress"
                    and frame.get("work") == "task"
                    and frame.get("stage") == "running"
                    for frame in seen
                )
            )
            second.read_until(
                lambda seen: any(
                    frame.get("event") == "progress"
                    and frame.get("work") == "task"
                    and frame.get("stage") == "running"
                    for frame in seen
                )
            )
            first_keys = {
                (frame.get("event"), frame.get("work"), frame.get("stage"))
                for frame in _events(first.frames)
            }
            second_keys = {
                (frame.get("event"), frame.get("work"), frame.get("stage"))
                for frame in _events(second.frames)
            }
            self.assertIn(
                ("progress", "task", "running"), first_keys
            )
            self.assertIn(
                ("progress", "task", "running"), second_keys
            )

            first.close()
            continue_work.set()
            second.read_until(
                lambda seen: any(
                    frame.get("event") == "progress"
                    and frame.get("work") == "task"
                    and frame.get("stage") == "done"
                    for frame in seen
                ),
                timeout=20,
            )
            self.assertEqual(self._task_status(), "done")
            self.assertTrue(
                any(
                    frame.get("event") == "progress"
                    and frame.get("work") == "task"
                    and frame.get("stage") == "done"
                    for frame in _events(second.frames)
                )
            )
            # The daemon still answers ordinary operations after one
            # subscriber disconnected.
            reply, _output = _request_once(
                path,
                {
                    "api_version": daemon_api.API_VERSION,
                    "type": "request",
                    "operation": "projects",
                    "params": {},
                    "context": {"cwd": str(self.work)},
                },
            )
            assert reply is not None
            self.assertTrue(reply["ok"], reply)

    def test_a_slow_subscriber_never_blocks_work_or_another_client(
        self,
    ) -> None:
        work_ready = threading.Event()
        work_done = threading.Event()

        def run_once(
            _settings: Settings,
            _ledger: Ledger,
            _log: Any,
            _client: Any = None,
        ) -> list[Any]:
            if not work_ready.is_set() or work_done.is_set():
                return []
            tasks.update_task(self.layout, self.task_id, status="running")
            for index in range(800):
                activity.step(
                    self.layout,
                    actor="coding agent",
                    stage="execution",
                    action="tool",
                    target=f"path-{index}-" + ("x" * 300),
                    detail="y" * 300,
                    work="task",
                    work_id=self.task_id,
                    title="Add a health endpoint",
                )
            self._save_release("ready")
            tasks.update_task(self.layout, self.task_id, status="done")
            work_done.set()
            return []

        with self._daemon(run_once) as path:
            fast = _StreamClient(path, project=self.project_id)
            slow = _StreamClient(path, project=self.project_id)
            self._register(fast)
            self._register(slow)
            fast.read_until_event("snapshot")
            # The slow subscriber never reads another byte from its socket.
            work_ready.set()
            fast.read_until(
                lambda seen: any(
                    frame.get("event") == "progress"
                    and frame.get("work") == "task"
                    and frame.get("stage") == "done"
                    for frame in seen
                ),
                timeout=25,
            )
            self.assertTrue(work_done.is_set())
            self.assertEqual(self._task_status(), "done")
            reply, _output = _request_once(
                path,
                {
                    "api_version": daemon_api.API_VERSION,
                    "type": "request",
                    "operation": "projects",
                    "params": {},
                    "context": {"cwd": str(self.work)},
                },
            )
            assert reply is not None
            self.assertTrue(reply["ok"], reply)


class RejoinTest(_EventStreamTest):
    def test_a_returning_client_receives_current_state_then_new_events(
        self,
    ) -> None:
        started = threading.Event()
        advance = threading.Event()
        finish = threading.Event()
        steps = {"one": False, "two": False, "three": False}

        def run_once(
            _settings: Settings,
            _ledger: Ledger,
            _log: Any,
            _client: Any = None,
        ) -> list[Any]:
            if not started.is_set():
                return []
            if not steps["one"]:
                steps["one"] = True
                tasks.update_task(
                    self.layout, self.task_id, status="running"
                )
                self._save_release("running")
                return []
            if advance.is_set() and not steps["two"]:
                steps["two"] = True
                activity.step(
                    self.layout,
                    actor="coding agent",
                    stage="execution",
                    action="work missed while disconnected",
                    target="app.py",
                    work="task",
                    work_id=self.task_id,
                    title="Add a health endpoint",
                )
                tasks.update_task(
                    self.layout, self.task_id, status="review"
                )
                return []
            if finish.is_set() and not steps["three"]:
                steps["three"] = True
                activity.step(
                    self.layout,
                    actor="coding agent",
                    stage="execution",
                    action="work after joining again",
                    target="app.py",
                    work="task",
                    work_id=self.task_id,
                    title="Add a health endpoint",
                )
                self._save_release("ready")
                tasks.update_task(
                    self.layout, self.task_id, status="done"
                )
            return []

        with self._daemon(run_once) as path:
            started.set()
            self._wait_status("running")
            first = _StreamClient(path, project=self.project_id)
            self._register(first)
            first.read_until_event("snapshot")
            first.close()

            advance.set()
            self._wait_status("review")

            returning = _StreamClient(path, project=self.project_id)
            frames = self._register(returning)
            frames = returning.read_until_event("snapshot")
            first_event = _events(frames)[0]
            self.assertEqual(first_event["event"], "snapshot")
            snapshot = _find_event(frames, event="snapshot")
            assert snapshot is not None
            self.assertEqual(snapshot["project"], self.project_id)
            self.assertEqual(snapshot["task"], self.task_id)
            self.assertEqual(snapshot["release"], self.release_id)
            self.assertEqual(snapshot["work"], "task")
            self.assertEqual(snapshot["stage"], "review")
            statuses = {
                item["id"]: item["status"]
                for item in snapshot["tasks"]
            }
            self.assertEqual(statuses.get(self.task_id), "review")

            finish.set()
            frames = returning.read_until(
                lambda seen: _find_event(
                    seen,
                    event="activity",
                    action="work after joining again",
                )
                is not None
                and any(
                    frame.get("event") == "progress"
                    and frame.get("work") == "task"
                    and frame.get("stage") == "done"
                    for frame in seen
                ),
                timeout=20,
            )

        events = _events(frames)
        self.assertEqual(events[0]["event"], "snapshot")
        after = _find_event(
            events,
            event="activity",
            action="work after joining again",
        )
        done = _find_event(
            events,
            event="progress",
            work="task",
            stage="done",
            task=self.task_id,
        )
        self.assertIsNotNone(after, events)
        self.assertIsNotNone(done, events)
        assert after and done
        self.assertNotIn("history", after)
        order = {id(item): index for index, item in enumerate(events)}
        self.assertGreater(order[id(after)], 0)
        self.assertLess(order[id(after)], order[id(done)])


class ProjectScopeTest(_EventStreamTest):
    def test_one_project_scope_sees_only_that_project_and_all_sees_every(
        self,
    ) -> None:
        other_id, other_layout, other_task, _other_release = (
            self._second_project()
        )
        work_ready = threading.Event()
        emitted: list[bool] = []

        def run_once(
            _settings: Settings,
            _ledger: Ledger,
            _log: Any,
            _client: Any = None,
        ) -> list[Any]:
            if not work_ready.is_set() or emitted:
                return []
            emitted.append(True)
            tasks.update_task(
                self.layout, self.task_id, status="running"
            )
            tasks.update_task(
                other_layout, other_task, status="running"
            )
            activity.step(
                self.layout,
                actor=activity.ACTOR_RUNTIME,
                stage="execution",
                action="work in the first project",
                target="first",
                work="task",
                work_id=self.task_id,
                title="Add a health endpoint",
            )
            activity.step(
                other_layout,
                actor=activity.ACTOR_RUNTIME,
                stage="execution",
                action="work in the second project",
                target="second",
                work="task",
                work_id=other_task,
                title="Add a metrics endpoint",
            )
            return []

        with self._daemon(run_once) as path:
            scoped = _StreamClient(path, project=self.project_id)
            every = _StreamClient(path)
            self._register(scoped)
            self._register(every)
            scoped_frames = scoped.read_until(
                lambda seen: any(
                    frame.get("event") == "snapshot"
                    for frame in seen
                )
            )
            every_frames = every.read_until(
                lambda seen: sum(
                    1
                    for frame in seen
                    if frame.get("event") == "snapshot"
                )
                >= 2
            )
            scoped_snapshots = [
                frame
                for frame in _events(scoped_frames)
                if frame.get("event") == "snapshot"
            ]
            self.assertEqual(
                [frame["project"] for frame in scoped_snapshots],
                [self.project_id],
            )
            every_snapshots = {
                frame["project"]
                for frame in _events(every_frames)
                if frame.get("event") == "snapshot"
            }
            self.assertEqual(
                every_snapshots, {self.project_id, other_id}
            )
            scoped_idle = scoped.read_until_event("idle")
            every_idle = every.read_until_event("idle")
            scoped_idle_event = _find_event(
                scoped_idle, event="idle"
            )
            every_idle_event = _find_event(
                every_idle, event="idle"
            )
            assert scoped_idle_event is not None
            assert every_idle_event is not None
            self.assertEqual(
                scoped_idle_event["project"], self.project_id
            )
            self.assertEqual(every_idle_event["project"], "")

            work_ready.set()
            scoped.read_until(
                lambda seen: _find_event(
                    seen,
                    event="activity",
                    action="work in the first project",
                )
                is not None
            )
            every.read_until(
                lambda seen: _find_event(
                    seen,
                    event="activity",
                    action="work in the first project",
                )
                is not None
                and _find_event(
                    seen,
                    event="activity",
                    action="work in the second project",
                )
                is not None
            )
            scoped.drain(0.6)

        scoped_events = _events(scoped.frames)
        self.assertTrue(
            _find_event(
                scoped_events,
                event="activity",
                action="work in the first project",
            )
        )
        self.assertEqual(
            {frame["project"] for frame in scoped_events},
            {self.project_id},
        )
        every_events = _events(every.frames)
        for action in (
            "work in the first project",
            "work in the second project",
        ):
            self.assertTrue(
                _find_event(
                    every_events, event="activity", action=action
                ),
                every_events,
            )
        self.assertTrue(
            {self.project_id, other_id}.issubset(
                {frame["project"] for frame in every_events}
            )
        )


class BoundedDeliveryTest(unittest.TestCase):
    def test_events_held_for_a_client_are_bounded_and_keep_the_newest(
        self,
    ) -> None:
        from forgel import event_stream

        with tempfile.TemporaryDirectory() as tmp:
            server, client = socket.socketpair(
                socket.AF_UNIX, socket.SOCK_STREAM
            )
            self.addCleanup(server.close)
            self.addCleanup(client.close)
            hub = event_stream.DaemonEventStream(
                Path(tmp), lambda _message: None
            )
            self.addCleanup(hub.close)

            class _QuietWatch:
                def start(self) -> None:
                    pass

                def stop(self) -> None:
                    pass

            with mock.patch.object(event_stream, "QUEUED_EVENTS", 4):
                subscriber = event_stream._Subscriber(
                    hub, _SocketConnection(server), "", _QuietWatch()
                )
                for index in range(20):
                    subscriber.enqueue(
                        daemon_api.event_frame(
                            "activity",
                            project="demo",
                            id=f"action-{index}",
                        )
                    )
                self.assertEqual(subscriber._events.qsize(), 4)
                subscriber.start()
                reader = _LineReader(client)
                client.settimeout(5)
                received = [reader.read() for _ in range(4)]
                subscriber.close()
                self.assertIsNone(reader.read())

        self.assertTrue(
            all(isinstance(item, dict) for item in received)
        )
        self.assertEqual(
            [item["id"] for item in received],
            ["action-16", "action-17", "action-18", "action-19"],
        )


class ClosedHubTest(_EventStreamTest):
    def _subscribe_frame(self) -> dict[str, Any]:
        return {
            "api_version": daemon_api.API_VERSION,
            "type": "request",
            "operation": "subscribe",
            "params": {"project": self.project_id},
        }

    def test_subscribing_to_a_closed_hub_does_not_hang(self) -> None:
        from forgel import event_stream

        hub = event_stream.DaemonEventStream(self.home, lambda _m: None)
        hub.close()
        server, client = socket.socketpair(
            socket.AF_UNIX, socket.SOCK_STREAM
        )
        self.addCleanup(server.close)
        self.addCleanup(client.close)
        finished = threading.Event()
        result: dict[str, Any] = {}

        def subscribe() -> None:
            try:
                result["owned"] = hub.subscribe(
                    _SocketConnection(server), self._subscribe_frame()
                )
            except BaseException as exc:  # noqa: BLE001 - surfaced by test
                result["error"] = exc
            finally:
                finished.set()

        thread = threading.Thread(target=subscribe, daemon=True)
        thread.start()
        self.assertTrue(
            finished.wait(10),
            "subscribing to a closed hub hung on the hub lock",
        )
        self.assertNotIn("error", result)
        self.assertTrue(result.get("owned"))
        self.assertFalse(thread.is_alive())
        self.assertEqual(hub._subscribers, [])

        # The refused subscriber's connection is closed, never left open.
        client.settimeout(5)
        reader = _LineReader(client)
        while True:
            try:
                frame = reader.read()
            except OSError:
                break
            if frame is None:
                break
        self.assertEqual(hub._subscribers, [])

    def test_closing_the_hub_while_subscribing_never_hangs_or_registers(
        self,
    ) -> None:
        from forgel import event_stream

        hub = event_stream.DaemonEventStream(self.home, lambda _m: None)
        pairs = [
            socket.socketpair(socket.AF_UNIX, socket.SOCK_STREAM)
            for _ in range(8)
        ]
        for server, client in pairs:
            self.addCleanup(server.close)
            self.addCleanup(client.close)
        results: list[Any] = []
        finished = [threading.Event() for _ in pairs]

        def subscribe(index: int, server: socket.socket) -> None:
            try:
                results.append(
                    hub.subscribe(
                        _SocketConnection(server),
                        self._subscribe_frame(),
                    )
                )
            except BaseException as exc:  # noqa: BLE001 - surfaced by test
                results.append(exc)
            finally:
                finished[index].set()

        threads = [
            threading.Thread(
                target=subscribe, args=(index, server), daemon=True
            )
            for index, (server, _client) in enumerate(pairs)
        ]
        for thread in threads:
            thread.start()
        hub.close()
        for index, event in enumerate(finished):
            self.assertTrue(
                event.wait(10),
                f"subscriber {index} hung while the hub closed",
            )
        for thread in threads:
            thread.join(5)
            self.assertFalse(thread.is_alive())
        self.assertEqual(len(results), len(pairs))
        for item in results:
            self.assertIs(item, True)
        self.assertEqual(hub._subscribers, [])
        for server, _client in pairs:
            self.assertEqual(server.fileno(), -1)


class VersionAndMainLoopTest(_EventStreamTest):
    def test_an_incompatible_version_on_the_stream_is_reported_clearly(
        self,
    ) -> None:
        begin_work = threading.Event()
        continue_work = threading.Event()

        def run_once(
            _settings: Settings,
            _ledger: Ledger,
            _log: Any,
            _client: Any = None,
        ) -> list[Any]:
            if not begin_work.is_set() or continue_work.is_set():
                return []
            tasks.update_task(self.layout, self.task_id, status="running")
            self._save_release("running")
            deadline = time.monotonic() + 15
            while (
                not continue_work.is_set()
                and time.monotonic() < deadline
            ):
                preemption.checkpoint()
                time.sleep(0.03)
            self._save_release("ready")
            tasks.update_task(self.layout, self.task_id, status="done")
            return []

        with self._daemon(run_once) as path:
            begin_work.set()
            self._wait_status("running")
            client = _StreamClient(
                path, project=self.project_id, api_version=2
            )
            self.addCleanup(client.close)
            frames = client.read_until(lambda seen: bool(seen))
            frame = frames[0]
            self.assertEqual(frame["api_version"], daemon_api.API_VERSION)
            self.assertEqual(frame["type"], "result")
            self.assertFalse(frame["ok"])
            self.assertEqual(frame["error"]["code"], "version_mismatch")
            self.assertEqual(frame["error"]["client_version"], 2)
            self.assertEqual(frame["error"]["supported_versions"], [1])
            self.assertIn(
                "daemon API version mismatch",
                frame["error"]["message"],
            )
            deadline = time.monotonic() + 5
            extra: list[dict[str, Any]] = []
            while time.monotonic() < deadline:
                try:
                    item = client.reader.read()
                except TimeoutError:
                    continue
                if item is None:
                    break
                if isinstance(item, dict):
                    extra.append(item)
            self.assertFalse(
                any(item.get("event") for item in extra), extra
            )
            # The daemon and the running work continue unaffected.
            reply, _output = _request_once(
                path,
                {
                    "api_version": daemon_api.API_VERSION,
                    "type": "request",
                    "operation": "projects",
                    "params": {},
                    "context": {"cwd": str(self.work)},
                },
            )
            assert reply is not None
            self.assertTrue(reply["ok"], reply)
            continue_work.set()
            self._wait_status("done")

    def test_main_loop_messages_and_commands_appear_in_the_stream(
        self,
    ) -> None:
        (self.home / "model-script.json").write_text(
            json.dumps(
                {
                    "responses": [
                        json.dumps(
                            {
                                "kind": "answer",
                                "reply": "Hello from the main loop.",
                            }
                        ),
                    ]
                }
            ),
            encoding="utf-8",
        )
        environment = {
            **_base_env(self.home, self.userhome),
            "FORGEL_MODEL_MODE": "script",
        }

        with self._daemon(
            lambda _settings, _ledger, _log, _client=None: []
        ) as path:
            # A task is running so every worked event can name it.
            tasks.update_task(self.layout, self.task_id, status="running")
            self._save_release("running")
            client = _StreamClient(path, project=self.project_id)
            frames = self._register(client)
            client.read_until_event("snapshot")

            say, _output = _request_once(
                path,
                {
                    "api_version": daemon_api.API_VERSION,
                    "type": "request",
                    "operation": "say",
                    "params": {
                        "project": self.project_id,
                        "text": "hello",
                        "actor": "owner",
                    },
                    "context": {
                        "cwd": str(self.layout.control),
                        "env": environment,
                        "surface": "json",
                        "stdin": {"present": False},
                    },
                },
            )
            assert say is not None
            self.assertTrue(say["ok"], say)
            self.assertTrue(say["result"]["ok"], say)

            command, _output = _request_once(
                path,
                {
                    "api_version": daemon_api.API_VERSION,
                    "type": "request",
                    "operation": "command",
                    "params": {
                        "argv": ["list", "--home", str(self.home)]
                    },
                    "context": {
                        "cwd": str(self.layout.control),
                        "env": environment,
                        "surface": "json",
                    },
                },
            )
            assert command is not None
            self.assertTrue(command["ok"], command)

            listed, _output = _request_once(
                path,
                {
                    "api_version": daemon_api.API_VERSION,
                    "type": "request",
                    "operation": "tasks",
                    "params": {"project": self.project_id},
                    "context": {
                        "cwd": str(self.layout.control),
                        "env": environment,
                        "surface": "json",
                    },
                },
            )
            assert listed is not None
            self.assertTrue(listed["ok"], listed)

            frames = client.read_until(
                lambda seen: any(
                    frame.get("event") == "activity"
                    and frame.get("actor") == "runtime"
                    and frame.get("action")
                    == "handle the owner message"
                    and frame.get("state") == "completed"
                    for frame in seen
                )
                and any(
                    frame.get("event") == "activity"
                    and frame.get("actor") == "project agent"
                    and frame.get("action") == "answer the owner"
                    and frame.get("state") == "completed"
                    for frame in seen
                )
                and any(
                    frame.get("event") == "activity"
                    and frame.get("actor") == "runtime"
                    and frame.get("action") == "run the command"
                    and frame.get("state") == "completed"
                    for frame in seen
                )
                and any(
                    frame.get("event") == "activity"
                    and frame.get("actor") == "runtime"
                    and frame.get("action")
                    == "serve the client operation"
                    and frame.get("target") == "tasks"
                    and frame.get("state") == "completed"
                    for frame in seen
                ),
                timeout=25,
            )
            projects, _output = _request_once(
                path,
                {
                    "api_version": daemon_api.API_VERSION,
                    "type": "request",
                    "operation": "projects",
                    "params": {},
                    "context": {"cwd": str(self.work)},
                },
            )
            assert projects is not None
            self.assertTrue(projects["ok"], projects)

        events = _events(frames)
        message = _find_event(
            events,
            event="activity",
            actor="runtime",
            action="handle the owner message",
            state="completed",
        )
        message_start = _find_event(
            events,
            event="activity",
            actor="runtime",
            action="handle the owner message",
            state="running",
        )
        answer = _find_event(
            events,
            event="activity",
            actor="project agent",
            action="answer the owner",
            state="completed",
        )
        command_event = _find_event(
            events,
            event="activity",
            actor="runtime",
            action="run the command",
            state="completed",
        )
        client_event = _find_event(
            events,
            event="activity",
            actor="runtime",
            action="serve the client operation",
            target="tasks",
            state="completed",
        )
        for item in (
            message,
            message_start,
            answer,
            command_event,
            client_event,
        ):
            self.assertIsNotNone(item, events)
        assert (
            message
            and message_start
            and answer
            and command_event
            and client_event
        )
        self.assertEqual(message["id"], message_start["id"])
        self.assertEqual(message["project"], self.project_id)
        self.assertEqual(message["task"], self.task_id)
        self.assertEqual(message["release"], self.release_id)
        self.assertEqual(message["stage"], "intake and control")
        self.assertEqual(answer["project"], self.project_id)
        self.assertEqual(answer["stage"], "intake and control")
        self.assertEqual(command_event["project"], self.project_id)
        self.assertIn("list", command_event["target"])
        self.assertEqual(client_event["project"], self.project_id)
        self.assertEqual(client_event["task"], self.task_id)
        self.assertEqual(client_event["release"], self.release_id)
        self.assertEqual(client_event["stage"], "intake and control")
        order = {id(item): index for index, item in enumerate(events)}
        self.assertLess(order[id(message_start)], order[id(answer)])
        self.assertLess(order[id(answer)], order[id(message)])
        self.assertLess(order[id(command_event)], order[id(client_event)])


def _request_once(
    path: Path,
    frame: dict[str, Any],
) -> tuple[dict[str, Any] | None, list[tuple[str, str]]]:
    result, output, _frames = http_support.exchange(path, frame)
    return result, output


if __name__ == "__main__":
    unittest.main()
