from __future__ import annotations

import json
import os
import socket
import tempfile
import threading
import unittest
from pathlib import Path
from unittest import mock

from forgel import daemon_api, forwarding, preemption
from forgel.config import Settings
from forgel.daemon import run_daemon
from forgel.ledger import Ledger

REPO_ROOT = Path(__file__).resolve().parents[1]


def _request_frame(
    argv: list[str], home: Path, work: Path, request_id: str
) -> dict:
    return daemon_api.request_from_argv(
        argv,
        cwd=str(work),
        env={
            "FORGEL_HOME": str(home),
            "PATH": os.environ.get("PATH", ""),
        },
        surface="json",
        stdin={"present": False, "isatty": False, "answerable": True},
        request_id=request_id,
    )


def _send(path: Path, frame: dict) -> socket.socket:
    connection = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    connection.settimeout(30)
    connection.connect(str(path))
    connection.sendall(
        (json.dumps(frame, ensure_ascii=False) + "\n").encode("utf-8")
    )
    return connection


def _outcome(connection: socket.socket) -> dict | None:
    """The closing frame of one request, or None when none arrived."""

    reader = forwarding.FrameReader(connection)
    try:
        while True:
            frame = reader.read()
            if not isinstance(frame, dict):
                return None
            if frame.get("type") == "result":
                return frame
    finally:
        connection.close()


class RequestFailureTest(unittest.TestCase):
    """A request that cannot be carried out still receives an outcome."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.home = self.root / "home"
        self.home.mkdir(parents=True)
        self.work = self.root / "work"
        self.work.mkdir()
        self.logs: list[str] = []
        self.server = forwarding.DaemonRequestServer(
            self.home, self.logs.append
        )
        self.addCleanup(self.server.close)
        self.stop = threading.Event()
        self.thread: threading.Thread | None = None

    def _start_loop(self) -> threading.Thread:
        self.thread = threading.Thread(
            target=self._loop, name="forgel-test-loop", daemon=True
        )
        self.thread.start()
        self.addCleanup(self._stop)
        return self.thread

    def _loop(self) -> None:
        while not self.stop.is_set():
            self.server.serve_pending()
            self.server.wait(0.02)

    def _stop(self) -> None:
        self.stop.set()
        if self.thread is not None:
            self.thread.join(timeout=5)

    def _argv(self) -> list[str]:
        return ["active", "--json", "--home", str(self.home)]

    def _ask(self, request_id: str) -> dict | None:
        frame = _request_frame(
            self._argv(), self.home, self.work, request_id
        )
        connection = _send(self.server.path, frame)
        return _outcome(connection)

    def test_an_internal_failure_is_reported_and_the_loop_keeps_serving(
        self,
    ) -> None:
        thread = self._start_loop()
        with mock.patch(
            "forgel.daemon_api.argv_for_operation",
            side_effect=RuntimeError("cannot build the command line"),
        ):
            failed = self._ask("req-failed")
        self.assertIsNotNone(failed)
        assert failed is not None
        self.assertFalse(failed["ok"])
        self.assertEqual(failed["error"]["code"], daemon_api.INTERNAL_ERROR)
        self.assertIn(
            "cannot build the command line", failed["error"]["message"]
        )
        self.assertEqual(failed["request_id"], "req-failed")
        self.assertEqual(failed["operation"], "active")

        with mock.patch("forgel.entry.execute", return_value=0):
            served = self._ask("req-served")
        self.assertIsNotNone(served)
        assert served is not None
        self.assertTrue(served["ok"])
        self.assertEqual(served["request_id"], "req-served")
        self.assertTrue(thread.is_alive())

    def test_an_os_error_while_serving_is_reported_not_dropped(self) -> None:
        self._start_loop()
        with mock.patch(
            "forgel.daemon_api.argv_for_operation",
            side_effect=OSError("the input device disappeared"),
        ):
            failed = self._ask("req-oserror")
        self.assertIsNotNone(failed)
        assert failed is not None
        self.assertFalse(failed["ok"])
        self.assertEqual(failed["error"]["code"], daemon_api.INTERNAL_ERROR)
        self.assertIn(
            "the input device disappeared", failed["error"]["message"]
        )

    def test_a_ledger_failure_while_tracking_still_serves_the_request(
        self,
    ) -> None:
        self._start_loop()
        with mock.patch(
            "forgel.session.get_session_project",
            side_effect=RuntimeError("database is locked"),
        ):
            with mock.patch("forgel.entry.execute", return_value=0):
                served = self._ask("req-tracked")
        self.assertIsNotNone(served)
        assert served is not None
        self.assertTrue(served["ok"])
        self.assertEqual(served["request_id"], "req-tracked")

    def test_a_request_served_at_a_step_boundary_is_answered_on_failure(
        self,
    ) -> None:
        frame = _request_frame(
            self._argv(), self.home, self.work, "req-boundary"
        )
        connection = _send(self.server.path, frame)
        with mock.patch(
            "forgel.daemon_api.argv_for_operation",
            side_effect=RuntimeError("the step boundary failed"),
        ):
            with preemption.daemon_scope(
                None, None, self.logs.append, server=self.server
            ) as controller:
                controller.drain()
        reply = _outcome(connection)
        self.assertIsNotNone(reply)
        assert reply is not None
        self.assertFalse(reply["ok"])
        self.assertEqual(reply["error"]["code"], daemon_api.INTERNAL_ERROR)
        self.assertIn("the step boundary failed", reply["error"]["message"])
        self.assertEqual(reply["request_id"], "req-boundary")


class DaemonIterationFailureTest(unittest.TestCase):
    """One failed iteration never takes the daemon down."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.settings = Settings(
            home=Path(self._tmp.name),
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
        )
        self.ledger = Ledger(self.settings.db_path)
        self.addCleanup(self.ledger.close)

    def test_a_failed_iteration_is_logged_and_the_loop_continues(self) -> None:
        logs: list[str] = []
        calls: list[int] = []

        def iterate(*_args: object, **_kwargs: object) -> list[str]:
            calls.append(1)
            if len(calls) == 1:
                raise RuntimeError("the iteration could not finish")
            return []

        with mock.patch("forgel.daemon.run_once", side_effect=iterate):
            cycles = run_daemon(
                self.settings,
                self.ledger,
                interval=0.01,
                max_cycles=2,
                log=logs.append,
            )
        self.assertEqual(cycles, 2)
        self.assertEqual(len(calls), 2)
        self.assertTrue(
            any(
                "iteration failed" in line
                and "the iteration could not finish" in line
                for line in logs
            ),
            logs,
        )


if __name__ == "__main__":
    unittest.main()
