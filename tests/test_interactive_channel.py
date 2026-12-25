"""The interactive work channel over the daemon's HTTP interface.

These checks drive a real daemon over its loopback HTTP interface: a running
operation's output arrives before its structured outcome, a work-event
subscription and a streaming operation are delivered together, another client's
operation completes while a streaming operation is still open, and an
unsupported contract version is refused without disturbing the running work.
"""

from __future__ import annotations

import contextlib
import json
import tempfile
import threading
import time
import unittest
from pathlib import Path
from typing import Any, Callable, Iterator
from unittest import mock

from forgel import (
    daemon as daemon_module,
    daemon_api,
    daemon_http,
    forwarding,
)
from forgel.config import Settings
from forgel.daemon import run_daemon
from forgel.ledger import Ledger
from forgel.projects import create_project
from tests import http_support

REPO_ROOT = Path(__file__).resolve().parents[1]


def _settings(home: Path) -> Settings:
    return Settings(
        home=home,
        registry_path=REPO_ROOT / "registry" / "recipes.json",
        templates_path=REPO_ROOT / "src" / "forgel" / "templates",
        jurisdiction_path=REPO_ROOT / "jurisdiction",
        qa_runtime="local",
        peak_policy="always",
    )


def _frame(
    operation: str,
    params: dict[str, Any] | None = None,
    context: dict[str, Any] | None = None,
    request_id: str = "",
) -> dict[str, Any]:
    frame: dict[str, Any] = {
        "api_version": daemon_api.API_VERSION,
        "type": "request",
        "operation": operation,
    }
    if params is not None:
        frame["params"] = params
    if context is not None:
        frame["context"] = context
    if request_id:
        frame["request_id"] = request_id
    return frame


class _StreamingClient:
    """A model client whose answer arrives in two pieces with a pause between."""

    answers_local = True
    supports_stream = True
    last_stream_whole = False

    def __init__(self, first: str, second: str) -> None:
        self.pieces = [
            '{"kind": "answer", "reply": "' + first,
            second + '"}',
        ]
        self.first_taken = threading.Event()
        self.hold = threading.Event()

    def complete(self, messages: Any, model: str | None = None) -> str:
        system = str(messages[0].content) if messages else ""
        if "You classify the owner's message" in system:
            return json.dumps({"kind": "question"})
        raise AssertionError("the answer must arrive through the stream")

    def stream(self, messages: Any, model: str | None = None) -> Any:
        def pieces() -> Iterator[str]:
            yield self.pieces[0]
            self.first_taken.set()
            self.hold.wait(20)
            yield self.pieces[1]

        return pieces()


class _HeldClient:
    """A model client whose answer step waits until the test releases it."""

    answers_local = True

    def __init__(self) -> None:
        self.answer_calls = 0
        self.started = threading.Event()
        self.release = threading.Event()
        self._lock = threading.Lock()

    def complete(self, messages: Any, model: str | None = None) -> str:
        system = str(messages[0].content) if messages else ""
        if "You classify the owner's message" in system:
            return json.dumps({"kind": "question"})
        with self._lock:
            self.answer_calls += 1
        self.started.set()
        self.release.wait(20)
        return json.dumps({"kind": "answer", "reply": "The answer."})


class _FrameReader:
    """Read newline-delimited JSON frames from one HTTP response."""

    def __init__(self, connection: Any) -> None:
        connection.settimeout(15)
        self.connection = connection
        self.reader = daemon_http.HttpResponseReader(connection)
        self.connection.settimeout(0.2)
        self.frames: list[dict[str, Any]] = []

    def next(self, timeout: float = 20) -> dict[str, Any] | None:
        deadline = time.monotonic() + timeout
        while True:
            try:
                line = self.reader.read_line()
            except TimeoutError:
                if time.monotonic() >= deadline:
                    raise AssertionError(
                        f"timed out waiting for a frame; got {self.frames}"
                    )
                continue
            if line is None:
                return None
            if not line.strip():
                continue
            frame = json.loads(line.decode("utf-8"))
            if not isinstance(frame, dict):
                raise AssertionError(f"a frame was not an object: {frame!r}")
            self.frames.append(frame)
            return frame

    def until(
        self,
        predicate: Callable[[dict[str, Any]], bool],
        timeout: float = 20,
    ) -> list[dict[str, Any]]:
        deadline = time.monotonic() + timeout
        while not any(predicate(frame) for frame in self.frames):
            if time.monotonic() >= deadline:
                raise AssertionError(
                    f"timed out waiting for a frame; got {self.frames}"
                )
            if self.next(timeout=max(0.1, deadline - time.monotonic())) is None:
                raise AssertionError(
                    f"the daemon closed the response; got {self.frames}"
                )
        return self.frames

    def output_text(self) -> str:
        return "".join(
            str(frame.get("data") or "")
            for frame in self.frames
            if frame.get("type") == "output"
        )

    def close(self) -> None:
        try:
            self.connection.close()
        except OSError:
            pass


class _Case(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        root = Path(self._tmp.name)
        self.home = root / "home"
        self.work = root / "work"
        self.userhome = root / "userhome"
        for path in (self.home, self.work, self.userhome):
            path.mkdir(parents=True, exist_ok=True)
        self.settings = _settings(self.home)
        self.ledger = Ledger(self.settings.db_path)
        self.addCleanup(self.ledger.close)
        self.project = create_project(
            self.settings, self.ledger, "demo", "A demo project."
        )

    @contextlib.contextmanager
    def _daemon(self, client: Any = None) -> Iterator[Path]:
        settings = self.settings
        stop = threading.Event()
        errors: list[BaseException] = []

        def run_once(
            _settings: Settings,
            _ledger: Ledger,
            _log: Any,
            _client: Any = None,
        ) -> list[Any]:
            if stop.is_set():
                raise daemon_module._DaemonStopped()
            return []

        def loop() -> None:
            ledger = Ledger(settings.db_path)
            try:
                run_daemon(
                    settings,
                    ledger,
                    interval=0.03,
                    log=lambda _message: None,
                    client=client,
                )
            except BaseException as exc:  # noqa: BLE001 - surfaced by test
                errors.append(exc)
            finally:
                ledger.close()

        with mock.patch("forgel.daemon.run_once", side_effect=run_once):
            thread = threading.Thread(
                target=loop, name="forgel-interactive-daemon", daemon=True
            )
            thread.start()
            deadline = time.monotonic() + 15
            path = forwarding.endpoint_record_path(self.home)
            while time.monotonic() < deadline:
                path = forwarding.endpoint_record_path(self.home)
                if path.exists():
                    break
                time.sleep(0.02)
            try:
                if not path.exists():
                    raise AssertionError("the daemon did not open its endpoint")
                yield path
            finally:
                stop.set()
                thread.join(20)
        if errors:
            raise errors[0]

    def _say_frame(self, text: str, request_id: str) -> dict[str, Any]:
        return _frame(
            "say",
            {
                "project": self.project,
                "text": text,
                "actor": "owner",
            },
            {
                "cwd": str(self.work),
                "env": {
                    "FORGEL_HOME": str(self.home),
                    "FORGEL_PEAK_POLICY": "always",
                    "FORGEL_TOKENIZER": "heuristic",
                },
                "surface": "json",
                "stdin": {"present": False, "isatty": False},
            },
            request_id=request_id,
        )

    def _open_operation(self, path: Path, frame: dict[str, Any]) -> _FrameReader:
        reader = _FrameReader(
            http_support.open_operation(path, frame, timeout=20)
        )
        self.addCleanup(reader.close)
        return reader

    def _open_subscription(self, path: Path, project: str) -> _FrameReader:
        reader = _FrameReader(
            http_support.open_stream(path, project, timeout=20)
        )
        self.addCleanup(reader.close)
        reader.until(lambda frame: frame.get("type") == "subscribed")
        reader.until(
            lambda frame: frame.get("type") == "event"
            and frame.get("event") == "snapshot"
        )
        return reader


class InteractiveChannelTest(_Case):
    def test_output_arrives_before_the_outcome_and_nothing_follows_it(
        self,
    ) -> None:
        client = _StreamingClient("First part, ", "second part.")
        with self._daemon(client) as path:
            operation = self._open_operation(
                path, self._say_frame("stream please", "stream-1")
            )
            operation.until(
                lambda frame: frame.get("type") == "output"
                and "First part," in str(frame.get("data") or "")
            )
            self.assertFalse(
                any(frame.get("type") == "result" for frame in operation.frames),
                "the first piece arrived before the operation's outcome",
            )
            client.hold.set()
            operation.until(lambda frame: frame.get("type") == "result")
            result_at = next(
                index
                for index, frame in enumerate(operation.frames)
                if frame.get("type") == "result"
            )
            output_after = [
                frame
                for frame in operation.frames[result_at + 1 :]
                if frame.get("type") == "output"
            ]
            self.assertEqual(output_after, [])
            result = operation.frames[result_at]
            self.assertTrue(result["ok"], result)
            self.assertEqual(result["result"]["kind"], "answer")
            self.assertIn("First part, second part.", result["result"]["text"])
            text = operation.output_text()
            self.assertLess(
                text.index("First part,"),
                text.index("second part."),
                "pieces arrived out of the order they were produced",
            )
            self.assertIsNone(
                operation.next(timeout=5),
                "the response ended after the terminal outcome",
            )

    def test_a_subscription_and_a_streaming_operation_arrive_together(
        self,
    ) -> None:
        client = _StreamingClient("Streamed ", "answer.")
        with self._daemon(client) as path:
            subscription = self._open_subscription(path, self.project)
            operation = self._open_operation(
                path, self._say_frame("tell me", "stream-2")
            )
            operation.until(
                lambda frame: frame.get("type") == "output"
                and "Streamed" in str(frame.get("data") or "")
            )
            subscription.until(
                lambda frame: frame.get("type") == "event"
                and frame.get("event") == "activity"
                and frame.get("action") == "handle the owner message"
                and frame.get("state") == "running"
            )
            self.assertFalse(
                any(frame.get("type") == "result" for frame in operation.frames),
                "the operation ended before the test released its answer",
            )
            client.hold.set()
            operation.until(lambda frame: frame.get("type") == "result")
            subscription.until(
                lambda frame: frame.get("type") == "event"
                and frame.get("event") == "activity"
                and frame.get("action") == "handle the owner message"
                and frame.get("state") == "completed"
            )
            result = next(
                frame
                for frame in operation.frames
                if frame.get("type") == "result"
            )
            self.assertTrue(result["ok"], result)
            self.assertEqual(result["result"]["kind"], "answer")
            self.assertIn("Streamed answer.", result["result"]["text"])
            events = [
                frame
                for frame in subscription.frames
                if frame.get("type") == "event"
            ]
            self.assertEqual(events[0].get("event"), "snapshot")
            self.assertTrue(
                all(frame.get("project") == self.project for frame in events[1:]),
                events,
            )

    def test_another_operation_completes_while_one_operation_streams(
        self,
    ) -> None:
        client = _HeldClient()
        completed: dict[str, float] = {}
        with self._daemon(client) as path:
            operation = self._open_operation(
                path, self._say_frame("hold please", "held-1")
            )
            self.assertTrue(client.started.wait(15))

            def read_say() -> None:
                operation.until(lambda frame: frame.get("type") == "result")
                completed["say"] = time.monotonic()

            say_thread = threading.Thread(target=read_say, daemon=True)
            say_thread.start()

            results: dict[str, dict[str, Any]] = {}

            def call(name: str, frame: dict[str, Any]) -> None:
                response = _FrameReader(
                    http_support.open_operation(path, frame, timeout=20)
                )
                try:
                    response.until(
                        lambda item: item.get("type") == "result"
                    )
                    results[name] = next(
                        item
                        for item in response.frames
                        if item.get("type") == "result"
                    )
                finally:
                    response.close()
                completed[name] = time.monotonic()

            status = threading.Thread(
                target=call,
                args=(
                    "status",
                    _frame(
                        "status",
                        {"project": self.project},
                        {"cwd": str(self.work)},
                    ),
                ),
                daemon=True,
            )
            tasks = threading.Thread(
                target=call,
                args=(
                    "tasks",
                    _frame(
                        "tasks",
                        {"project": self.project},
                        {"cwd": str(self.work)},
                    ),
                ),
                daemon=True,
            )
            status.start()
            tasks.start()
            time.sleep(0.2)
            self.assertNotIn("say", completed)
            client.release.set()
            status.join(20)
            tasks.join(20)
            say_thread.join(20)
            self.assertIn("status", results)
            self.assertIn("tasks", results)
            self.assertTrue(results["status"]["ok"], results["status"])
            self.assertTrue(results["tasks"]["ok"], results["tasks"])
            self.assertLess(
                completed["status"],
                completed["say"],
                "another client's operation waited for the streaming one",
            )
            self.assertLess(completed["tasks"], completed["say"])
            result = next(
                frame
                for frame in operation.frames
                if frame.get("type") == "result"
            )
            self.assertTrue(result["ok"], result)
            self.assertEqual(result["result"]["kind"], "answer")
            self.assertIn("The answer.", result["result"]["text"])

    def test_an_unsupported_version_on_an_operation_leaves_running_work_alone(
        self,
    ) -> None:
        client = _HeldClient()
        with self._daemon(client) as path:
            operation = self._open_operation(
                path, self._say_frame("keep running", "held-2")
            )
            self.assertTrue(client.started.wait(15))
            connection = http_support.open_operation(
                path,
                _frame("projects", {}, {"cwd": str(self.work)}),
                version=9,
                timeout=15,
            )
            response = _FrameReader(connection)
            self.addCleanup(response.close)
            response.until(lambda frame: frame.get("type") == "result")
            result = response.frames[0]
            self.assertFalse(result["ok"], result)
            self.assertEqual(result["error"]["code"], "version_mismatch")
            self.assertEqual(result["error"]["client_version"], 9)
            client.release.set()
            operation.until(lambda frame: frame.get("type") == "result")
            say_result = next(
                frame
                for frame in operation.frames
                if frame.get("type") == "result"
            )
            self.assertTrue(say_result["ok"], say_result)
            self.assertEqual(say_result["result"]["kind"], "answer")
            # The daemon keeps serving correct requests afterwards.
            served = self._open_operation(
                path, _frame("projects", {}, {"cwd": str(self.work)})
            )
            served.until(lambda frame: frame.get("type") == "result")
            self.assertTrue(served.frames[0]["ok"], served.frames[0])


if __name__ == "__main__":
    unittest.main()
