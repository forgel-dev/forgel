"""The daemon's supervising part routes operations, messages and events.

Every check starts from fresh projects and fresh state, holds a project at a
controlled step instead of relying on machine speed, and waits on events.
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import socket
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from forgel import (
    activity,
    daemon as daemon_module,
    daemon_api,
    daemon_http,
    forwarding,
    preemption,
    questions,
)
from forgel.config import Settings
from forgel.daemon import run_daemon, run_once
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.program_manifest import set_entries
from forgel.projects import create_project
from forgel.tasks import create_task, get_task, task_path, update_task
from tests import http_support

REPO_ROOT = Path(__file__).resolve().parents[1]


def wait_for(predicate, timeout: float = 10.0) -> bool:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if predicate():
            return True
        time.sleep(0.01)
    return predicate()


class GateClient:
    """A thread-safe model stand-in whose answers are held on events.

    The chat agent's answer for one tagged project blocks until the test
    releases it, so work, preemption and interruption are observed at a
    controlled step.
    """

    answers_local = True

    def __init__(self) -> None:
        self.lock = threading.Lock()
        self.states: dict[str, dict[str, object]] = {}
        self.calls: list[str] = []

    def state(self, tag: str) -> dict[str, object]:
        with self.lock:
            return self.states.setdefault(
                tag,
                {
                    "started": threading.Event(),
                    "release": threading.Event(),
                    "calls": 0,
                    "messages": [],
                },
            )

    def complete(self, messages, model=None) -> str:
        system = str(messages[0].content) if messages else ""
        if "You classify the owner's message" in system:
            with self.lock:
                self.calls.append("classify")
            return json.dumps({"kind": "question"})
        content = " ".join(
            str(getattr(message, "content", ""))
            for message in messages
            if getattr(message, "role", "") == "user"
        )
        if "ALPHA-TAG" in content:
            tag = "alpha"
        elif "BETA-TAG" in content:
            tag = "beta"
        else:
            tag = "other"
        state = self.state(tag)
        started = state["started"]
        release = state["release"]
        assert isinstance(started, threading.Event)
        assert isinstance(release, threading.Event)
        with self.lock:
            state["calls"] = int(state["calls"]) + 1
            self.calls.append(tag)
            messages_seen = state["messages"]
            assert isinstance(messages_seen, list)
            messages_seen.append(content)
        started.set()
        if not release.wait(10):
            raise RuntimeError("the test never released the model answer")
        return json.dumps({"kind": "answer", "reply": f"answered {tag}"})


def agent_factory(hooks: dict[str, object]):
    """Fake coding agents that run one deterministic hook per project."""

    class FakeCodingAgent:
        def __init__(self, settings, ledger, model) -> None:
            pass

        def run(self, project, task, log):
            layout = ProjectLayout.detect(project["workspace"])
            hook = hooks.get(str(project["id"]))
            summary = f"completed {task['id']}"
            if hook is not None:
                outcome = hook(project, task, layout)
                if isinstance(outcome, dict) and outcome.get("summary"):
                    summary = str(outcome["summary"])
            update_task(
                layout,
                str(task["id"]),
                status="done",
                result={"summary": summary},
            )
            return SimpleNamespace(status="done", control=None)

    return FakeCodingAgent


class _StreamConnection:
    """One HTTP event-stream subscriber read frame by frame."""

    def __init__(
        self,
        home: Path,
        project: str = "",
    ) -> None:
        self.connection = http_support.open_stream(home, project, timeout=10)
        self.reader = daemon_http.HttpResponseReader(self.connection)
        self.connection.settimeout(0.2)
        self.frames: list[dict[str, object]] = []

    def read_until(self, predicate, timeout: float = 20.0):
        deadline = time.monotonic() + timeout
        while not predicate(self.frames):
            if time.monotonic() >= deadline:
                raise AssertionError(
                    f"timed out waiting for stream frames; got {self.frames}"
                )
            try:
                line = self.reader.read_line()
            except TimeoutError:
                continue
            except OSError:
                line = None
            if line is None:
                raise AssertionError(
                    f"the daemon closed the stream; got {self.frames}"
                )
            if not line.strip():
                continue
            frame = json.loads(line.decode("utf-8"))
            if isinstance(frame, dict):
                self.frames.append(frame)
        return self.frames

    def close(self) -> None:
        try:
            self.connection.close()
        except OSError:
            pass


class SupervisorRoutingTest(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.settings = self._settings(self.home)
        self.ledger = Ledger(self.settings.db_path)
        self.addCleanup(self.ledger.close)

    def _settings(self, home: Path, **overrides: object) -> Settings:
        return Settings(
            home=home,
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
            task_qa=False,
            task_review=False,
            free_text_spec=False,
            peak_policy="always",
            **overrides,
        )

    def _project(
        self,
        name: str,
        *,
        with_task: bool = True,
        release_id: str = "",
        task_id: str = "",
    ):
        project_id = create_project(
            self.settings,
            self.ledger,
            name,
            "A brief.",
            mode="brownfield",
        )
        project = self.ledger.get_project(project_id)
        assert project is not None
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
        task = None
        if with_task:
            task = create_task(
                layout,
                f"Work for {name}",
                ["Do it"],
                ["It is done"],
                repo_id="main",
                release_id=release_id,
                task_id=task_id,
            )
        return project, layout, task

    def _context(self, cwd: Path | None = None) -> dict[str, object]:
        return {
            "cwd": str(cwd or self.home),
            "env": {
                "FORGEL_HOME": str(self.home),
                "PATH": os.environ.get("PATH", ""),
            },
            "surface": "json",
            "stdin": {
                "present": False,
                "isatty": False,
                "answerable": True,
            },
        }

    def _frame(
        self,
        operation: str,
        params: dict[str, object] | None = None,
        *,
        request_id: str = "",
        cwd: Path | None = None,
        version: int = daemon_api.API_VERSION,
    ) -> dict[str, object]:
        frame: dict[str, object] = {
            "api_version": version,
            "type": "request",
            "operation": operation,
            "params": dict(params or {}),
            "context": self._context(cwd),
        }
        if request_id:
            frame["request_id"] = request_id
        return frame

    def _request(
        self,
        operation: str,
        params: dict[str, object] | None = None,
        *,
        request_id: str = "",
    ) -> tuple[dict | None, list[tuple[str, str]], list[dict]]:
        frame = self._frame(
            operation, params, request_id=request_id
        )
        return http_support.exchange(self.home, frame, timeout=30.0)

    def _open_operation(
        self,
        operation: str,
        params: dict[str, object] | None = None,
        *,
        request_id: str = "",
    ) -> socket.socket:
        return http_support.open_operation(
            self.home,
            self._frame(operation, params, request_id=request_id),
            timeout=30.0,
        )

    def _collect(self, connection: socket.socket):
        output: list[tuple[str, str]] = []
        frames: list[dict] = []
        result: dict | None = None
        connection.settimeout(30)
        try:
            reader = daemon_http.HttpResponseReader(connection)
            while True:
                line = reader.read_line()
                if line is None:
                    break
                if not line.strip():
                    continue
                frame = json.loads(line.decode("utf-8"))
                if not isinstance(frame, dict):
                    break
                frames.append(frame)
                if frame.get("type") == "output":
                    output.append(
                        (
                            str(frame.get("stream") or ""),
                            str(frame.get("data") or ""),
                        )
                    )
                elif frame.get("type") == "result":
                    result = frame
                    break
        finally:
            connection.close()
        return result, output, frames

    def _request_async(
        self,
        operation: str,
        params: dict[str, object] | None = None,
        *,
        request_id: str = "",
    ):
        box: dict[str, object] = {}
        frame = self._frame(
            operation, params, request_id=request_id
        )

        def call() -> None:
            box["value"] = http_support.exchange(
                self.home, frame, timeout=30.0
            )

        thread = threading.Thread(target=call, daemon=True)
        thread.start()

        def wait() -> tuple[dict | None, list[tuple[str, str]], list[dict]]:
            thread.join(45)
            self.assertFalse(thread.is_alive(), "the request never returned")
            value = box.get("value")
            assert isinstance(value, tuple)
            return value

        return wait

    def _start_cycle(self, server, client):
        errors: list[BaseException] = []
        log = lambda _message: None  # noqa: E731 - silent test log

        def run() -> None:
            try:
                with preemption.daemon_scope(
                    self.settings,
                    self.ledger,
                    log,
                    server=server,
                    client=client,
                ):
                    run_once(
                        self.settings,
                        self.ledger,
                        log=log,
                        client=client,
                    )
            except BaseException as exc:  # noqa: BLE001 - surfaced by test
                errors.append(exc)

        runner = threading.Thread(
            target=run, name="forgel-supervisor-test", daemon=True
        )
        runner.start()
        return runner, errors

    @contextlib.contextmanager
    def _idle_daemon(self, client=None):
        stop = threading.Event()
        errors: list[BaseException] = []

        def run_once_stub(_settings, _ledger, _log, _client=None):
            if stop.is_set():
                raise daemon_module._DaemonStopped()
            return []

        def loop() -> None:
            ledger = Ledger(self.settings.db_path)
            try:
                run_daemon(
                    self.settings,
                    ledger,
                    interval=0.02,
                    log=lambda _message: None,
                    client=client,
                )
            except BaseException as exc:  # noqa: BLE001 - surfaced by test
                errors.append(exc)
            finally:
                ledger.close()

        with patch("forgel.daemon.run_once", side_effect=run_once_stub):
            thread = threading.Thread(
                target=loop, name="forgel-supervisor-daemon", daemon=True
            )
            thread.start()
            deadline = time.monotonic() + 15
            path = forwarding.endpoint_record_path(self.home)
            while time.monotonic() < deadline and not path.exists():
                time.sleep(0.01)
            if not path.exists():
                raise AssertionError("the daemon did not open its endpoint")
            try:
                yield path
            finally:
                stop.set()
                thread.join(20)
        self.assertFalse(thread.is_alive())
        if errors:
            raise errors[0]

    # ------------------------------------------ one surface, routed work

    def test_an_operation_addressed_to_a_project_is_its_own_work(self) -> None:
        alpha, layout_a, task_a = self._project("Supervisor Alpha")
        beta, layout_b, task_b = self._project("Supervisor Beta")
        alpha_id = str(alpha["id"])
        beta_id = str(beta["id"])
        server = forwarding.DaemonRequestServer(
            self.home, lambda _message: None
        )
        self.addCleanup(server.close)
        alpha_started = threading.Event()
        alpha_release = threading.Event()
        beta_started = threading.Event()
        served = threading.Event()
        seen: dict[str, object] = {}

        def alpha_hook(project, task, layout):
            alpha_started.set()
            if not alpha_release.wait(10):
                raise RuntimeError("the held alpha step was never released")
            return {"summary": "alpha done"}

        def beta_hook(project, task, layout):
            beta_started.set()
            deadline = time.monotonic() + 10
            while not served.is_set() and time.monotonic() < deadline:
                preemption.checkpoint()
                time.sleep(0.01)
            return {"summary": "beta done"}

        def execute(arguments):
            seen["thread"] = threading.current_thread().name
            seen["arguments"] = [str(item) for item in arguments]
            served.set()
            return 0

        hooks = {
            alpha_id: alpha_hook,
            beta_id: beta_hook,
        }
        with (
            patch("forgel.daemon.CodingAgent", agent_factory(hooks)),
            patch("forgel.daemon.handle_failure"),
            patch("forgel.entry.execute", side_effect=execute),
        ):
            runner, errors = self._start_cycle(server, GateClient())
            try:
                self.assertTrue(alpha_started.wait(10))
                self.assertTrue(beta_started.wait(10))
                ask = self._request_async("tasks", {"project": beta_id})
                self.assertTrue(
                    served.wait(5),
                    "the operation addressed to beta was not served",
                )
                result, _output, _frames = ask()
                self.assertFalse(alpha_release.is_set())
                self.assertTrue(result and result.get("ok"), result)
                thread_name = str(seen.get("thread") or "")
                self.assertIn(beta_id, thread_name)
                self.assertNotIn(alpha_id, thread_name)
                self.assertEqual(
                    get_task(layout_a, str(task_a["id"]))["status"],
                    "running",
                )
                self.assertFalse(alpha_release.is_set())
            finally:
                alpha_release.set()
                runner.join(20)
        self.assertFalse(runner.is_alive())
        self.assertEqual(errors, [])
        self.assertEqual(
            get_task(layout_a, str(task_a["id"]))["status"], "done"
        )
        self.assertEqual(
            get_task(layout_b, str(task_b["id"]))["status"], "done"
        )
        # One daemon endpoint serves both projects: one listener and record.
        self.assertEqual(server._listener.getsockname()[0], "127.0.0.1")
        self.assertTrue(forwarding.endpoint_record_path(self.home).is_file())
        self.assertFalse((self.home / "daemon.sock").exists())

    def test_global_operations_answer_while_projects_are_held(self) -> None:
        alpha, layout_a, task_a = self._project("Global Alpha")
        beta, layout_b, task_b = self._project("Global Beta")
        alpha_id = str(alpha["id"])
        beta_id = str(beta["id"])
        server = forwarding.DaemonRequestServer(
            self.home, lambda _message: None
        )
        self.addCleanup(server.close)
        started: dict[str, threading.Event] = {
            alpha_id: threading.Event(),
            beta_id: threading.Event(),
        }
        release = threading.Event()
        def make_hook(event: threading.Event):
            def hook(project, task, layout):
                event.set()
                if not release.wait(10):
                    raise RuntimeError("the held step was never released")
                return {"summary": "done"}

            return hook

        hooks = {
            project_id: make_hook(event)
            for project_id, event in started.items()
        }
        with (
            patch("forgel.daemon.CodingAgent", agent_factory(hooks)),
            patch("forgel.daemon.handle_failure"),
        ):
            runner, errors = self._start_cycle(server, GateClient())
            try:
                for event in started.values():
                    self.assertTrue(event.wait(10))
                began = time.monotonic()
                projects_result, _output, _frames = self._request(
                    "projects", {}
                )
                self.assertLess(time.monotonic() - began, 5.0)
                assert projects_result is not None
                self.assertTrue(projects_result["ok"], projects_result)
                listed = {
                    str(item["id"])
                    for item in projects_result["result"]["projects"]
                }
                self.assertEqual(listed, {alpha_id, beta_id})

                began = time.monotonic()
                status_result, _output, _frames = self._request(
                    "status", {"project": alpha_id}
                )
                self.assertLess(time.monotonic() - began, 5.0)
                assert status_result is not None
                self.assertTrue(status_result["ok"], status_result)
                status_tasks = status_result["result"]["project"]["tasks"]
                self.assertTrue(
                    any(
                        str(item.get("id")) == str(task_a["id"])
                        and str(item.get("status")) == "running"
                        for item in status_tasks
                    ),
                    status_tasks,
                )
                self.assertEqual(
                    str(status_result["result"]["project"]["state"]),
                    "task running",
                )

                began = time.monotonic()
                use_result, _output, _frames = self._request(
                    "use", {"project": beta_id}
                )
                self.assertLess(time.monotonic() - began, 5.0)
                assert use_result is not None
                self.assertTrue(use_result["ok"], use_result)
                self.assertEqual(
                    use_result["result"]["project"]["id"], beta_id
                )

                began = time.monotonic()
                session_result, _output, _frames = self._request(
                    "session", {}
                )
                self.assertLess(time.monotonic() - began, 5.0)
                assert session_result is not None
                self.assertTrue(session_result["ok"], session_result)
                self.assertEqual(
                    session_result["result"]["project"]["id"], beta_id
                )
                self.assertFalse(release.is_set())
            finally:
                release.set()
                runner.join(20)
        self.assertFalse(runner.is_alive())
        self.assertEqual(errors, [])
        self.assertEqual(
            get_task(layout_a, str(task_a["id"]))["status"], "done"
        )
        self.assertEqual(
            get_task(layout_b, str(task_b["id"]))["status"], "done"
        )

    def test_state_queries_answer_from_live_state_while_the_projects_work_is_held(
        self,
    ) -> None:
        alpha, layout_a, task_a = self._project("State Read Alpha")
        alpha_id = str(alpha["id"])
        server = forwarding.DaemonRequestServer(
            self.home, lambda _message: None
        )
        self.addCleanup(server.close)
        started = threading.Event()
        release = threading.Event()

        def hook(project, task, layout):
            started.set()
            if not release.wait(10):
                raise RuntimeError("the held step was never released")
            return {"summary": "done"}

        with (
            patch(
                "forgel.daemon.CodingAgent",
                agent_factory({alpha_id: hook}),
            ),
            patch("forgel.daemon.handle_failure"),
        ):
            runner, errors = self._start_cycle(server, GateClient())
            try:
                self.assertTrue(started.wait(10))
                began = time.monotonic()
                tasks_result, _output, _frames = self._request(
                    "tasks", {"project": alpha_id}
                )
                self.assertLess(time.monotonic() - began, 5.0)
                assert tasks_result is not None
                self.assertTrue(tasks_result["ok"], tasks_result)
                listed = tasks_result["result"]["tasks"]
                self.assertTrue(
                    any(
                        str(item.get("id")) == str(task_a["id"])
                        and str(item.get("status")) == "running"
                        and str(item.get("stage")) == "implementing the change"
                        for item in listed
                    ),
                    listed,
                )
                began = time.monotonic()
                status_result, _output, _frames = self._request(
                    "status", {"project": alpha_id}
                )
                self.assertLess(time.monotonic() - began, 5.0)
                assert status_result is not None
                self.assertTrue(status_result["ok"], status_result)
                self.assertEqual(
                    str(status_result["result"]["project"]["state"]),
                    "task running",
                )
                self.assertTrue(
                    any(
                        str(item.get("id")) == str(task_a["id"])
                        and str(item.get("stage")) == "implementing the change"
                        for item in status_result["result"]["project"]["tasks"]
                    )
                )
                self.assertFalse(release.is_set())
            finally:
                release.set()
                runner.join(20)
        self.assertFalse(runner.is_alive())
        self.assertEqual(errors, [])
        self.assertEqual(
            get_task(layout_a, str(task_a["id"]))["status"], "done"
        )

    def test_operations_of_one_project_are_serial_and_another_proceeds(
        self,
    ) -> None:
        alpha, layout_a, task_a = self._project("Serial Alpha")
        beta, layout_b, task_b = self._project("Serial Beta")
        alpha_id = str(alpha["id"])
        beta_id = str(beta["id"])
        first_started = threading.Event()
        release_first = threading.Event()
        events: list[tuple[str, str, str, str]] = []
        lock = threading.Lock()

        def execute(arguments):
            argv = [str(item) for item in arguments]
            operation = argv[0] if argv else ""
            project_id = ""
            if "--project" in argv:
                index = argv.index("--project")
                if index + 1 < len(argv):
                    project_id = argv[index + 1]
            tag = (
                "alpha"
                if project_id == alpha_id
                else "beta"
                if project_id == beta_id
                else "other"
            )
            name = threading.current_thread().name
            with lock:
                events.append(("start", tag, operation, name))
            if tag == "alpha" and operation == "tasks":
                first_started.set()
                if not release_first.wait(10):
                    raise RuntimeError("the held operation was never released")
            with lock:
                events.append(("end", tag, operation, name))
            return 0

        with self._idle_daemon(GateClient()):
            with patch("forgel.entry.execute", side_effect=execute):
                first = self._request_async("tasks", {"project": alpha_id})
                self.assertTrue(first_started.wait(10))
                second = self._request_async(
                    "task",
                    {
                        "project": alpha_id,
                        "action": "add",
                        "title": "Another task",
                    },
                )
                beta_request = self._request_async(
                    "tasks", {"project": beta_id}
                )
                beta_result, _output, _frames = beta_request()
                self.assertTrue(beta_result and beta_result.get("ok"), beta_result)
                time.sleep(0.2)
                with lock:
                    alpha_starts = [
                        item
                        for item in events
                        if item[1] == "alpha" and item[0] == "start"
                    ]
                self.assertEqual(
                    len(alpha_starts), 1, events
                )
                release_first.set()
                first_result, _output, _frames = first()
                second_result, _output, _frames = second()
                self.assertTrue(
                    first_result and first_result.get("ok"), first_result
                )
                self.assertTrue(
                    second_result and second_result.get("ok"), second_result
                )
        with lock:
            alpha_sequence = [
                (item[0], item[2]) for item in events if item[1] == "alpha"
            ]
        self.assertEqual(
            alpha_sequence,
            [
                ("start", "tasks"),
                ("end", "tasks"),
                ("start", "task"),
                ("end", "task"),
            ],
            events,
        )
        for _kind, tag, _operation, name in events:
            if tag == "alpha":
                self.assertIn(alpha_id, name)
                self.assertNotIn(beta_id, name)
            elif tag == "beta":
                self.assertIn(beta_id, name)
                self.assertNotIn(alpha_id, name)
        beta_finished = next(
            index
            for index, item in enumerate(events)
            if item[1] == "beta" and item[0] == "end"
        )
        alpha_finished = next(
            index
            for index, item in enumerate(events)
            if item[1] == "alpha" and item[0] == "end"
        )
        self.assertLess(beta_finished, alpha_finished)
        self.assertEqual(
            get_task(layout_a, str(task_a["id"]))["status"], "pending"
        )
        self.assertEqual(
            get_task(layout_b, str(task_b["id"]))["status"], "pending"
        )

    def test_a_failing_request_changes_nothing_in_another_project(self) -> None:
        alpha, layout_a, task_a = self._project("Failure Alpha")
        beta, layout_b, task_b = self._project("Failure Beta")
        alpha_id = str(alpha["id"])
        beta_id = str(beta["id"])
        before_a = get_task(layout_a, str(task_a["id"]))

        def execute(arguments):
            argv = [str(item) for item in arguments]
            project_id = ""
            if "--project" in argv:
                project_id = argv[argv.index("--project") + 1]
            if project_id == alpha_id:
                raise RuntimeError("alpha failed")
            return 0

        with self._idle_daemon(GateClient()):
            with patch("forgel.entry.execute", side_effect=execute):
                failed, _output, _frames = self._request(
                    "tasks", {"project": alpha_id}
                )
                self.assertIsNotNone(failed)
                assert failed is not None
                self.assertFalse(failed["ok"], failed)
                self.assertEqual(
                    failed["error"]["code"], daemon_api.INTERNAL_ERROR
                )
                self.assertIn("alpha failed", failed["error"]["message"])
                healthy, _output, _frames = self._request(
                    "tasks", {"project": beta_id}
                )
                self.assertIsNotNone(healthy)
                assert healthy is not None
                self.assertTrue(healthy["ok"], healthy)
        self.assertEqual(get_task(layout_a, str(task_a["id"])), before_a)
        self.assertEqual(
            get_task(layout_b, str(task_b["id"]))["status"], "pending"
        )

    # ------------------------------------ messages, answers, interruption

    def test_an_owner_message_preempts_only_the_addressed_project(
        self,
    ) -> None:
        alpha, layout_a, task_a = self._project("Message Alpha")
        beta, layout_b, task_b = self._project("Message Beta")
        alpha_id = str(alpha["id"])
        beta_id = str(beta["id"])
        server = forwarding.DaemonRequestServer(
            self.home, lambda _message: None
        )
        self.addCleanup(server.close)
        client = GateClient()
        answer_started = client.state("alpha")["started"]
        answer_release = client.state("alpha")["release"]
        assert isinstance(answer_started, threading.Event)
        assert isinstance(answer_release, threading.Event)
        alpha_ready = threading.Event()
        message_sent = threading.Event()
        alpha_steps: list[str] = []
        beta_finished = threading.Event()

        def alpha_hook(project, task, layout):
            alpha_steps.append("step1")
            alpha_ready.set()
            if not message_sent.wait(10):
                raise RuntimeError("the message was never sent")
            preemption.checkpoint()
            alpha_steps.append("step2")
            return {"summary": "alpha done"}

        def beta_hook(project, task, layout):
            if not answer_started.wait(10):
                raise RuntimeError("alpha's message was never handled")
            preemption.checkpoint()
            beta_finished.set()
            return {"summary": "beta done"}

        hooks = {alpha_id: alpha_hook, beta_id: beta_hook}
        with (
            patch("forgel.daemon.CodingAgent", agent_factory(hooks)),
            patch("forgel.daemon.handle_failure"),
        ):
            runner, errors = self._start_cycle(server, client)
            try:
                self.assertTrue(alpha_ready.wait(10))
                connection = self._open_operation(
                    "say",
                    {"project": alpha_id, "text": "ALPHA-TAG status?"},
                )
                self.addCleanup(connection.close)

                def queued() -> bool:
                    with server._project_condition:
                        return bool(
                            server._project_incoming.get(alpha_id)
                        )

                self.assertTrue(
                    wait_for(queued),
                    "the owner message was not addressed to its project",
                )
                message_sent.set()
                self.assertTrue(
                    answer_started.wait(10),
                    "alpha did not take up its owner message",
                )
                self.assertTrue(
                    beta_finished.wait(10),
                    "beta was suspended by alpha's owner message",
                )
                self.assertFalse(answer_release.is_set())
                self.assertEqual(alpha_steps, ["step1"])
                self.assertEqual(
                    get_task(layout_a, str(task_a["id"]))["status"],
                    "running",
                )
                self.assertTrue(
                    wait_for(
                        lambda: str(
                            get_task(layout_b, str(task_b["id"]))["status"]
                        )
                        == "done"
                    ),
                    "beta did not finish while alpha's message was held",
                )
            finally:
                answer_release.set()
            result, _output, _frames = self._collect(connection)
            runner.join(20)
        self.assertFalse(runner.is_alive())
        self.assertEqual(errors, [])
        self.assertTrue(result and result.get("ok"), result)
        self.assertEqual(result["result"]["kind"], "answer")
        self.assertEqual(alpha_steps, ["step1", "step2"])
        self.assertEqual(
            get_task(layout_a, str(task_a["id"]))["status"], "done"
        )

    def test_interruption_stops_only_the_named_projects_request(self) -> None:
        alpha, _layout_a, _ = self._project("Interrupt Alpha", with_task=False)
        beta, _layout_b, _ = self._project("Interrupt Beta", with_task=False)
        alpha_id = str(alpha["id"])
        beta_id = str(beta["id"])
        client = GateClient()
        alpha_started = client.state("alpha")["started"]
        alpha_release = client.state("alpha")["release"]
        beta_started = client.state("beta")["started"]
        beta_release = client.state("beta")["release"]
        assert isinstance(alpha_started, threading.Event)
        assert isinstance(alpha_release, threading.Event)
        assert isinstance(beta_started, threading.Event)
        assert isinstance(beta_release, threading.Event)
        with self._idle_daemon(client):
            alpha_say = self._request_async(
                "say",
                {"project": alpha_id, "text": "ALPHA-TAG first"},
                request_id="req-alpha",
            )
            self.assertTrue(alpha_started.wait(10))
            beta_say = self._request_async(
                "say",
                {"project": beta_id, "text": "BETA-TAG second"},
                request_id="req-beta",
            )
            self.assertTrue(beta_started.wait(10))
            interrupt = self._request_async(
                "interrupt",
                {"project": alpha_id, "request_id": "req-alpha"},
            )
            time.sleep(0.2)
            alpha_release.set()
            beta_release.set()
            interrupt_result, _output, _frames = interrupt()
            alpha_result, _output, _frames = alpha_say()
            beta_result, _output, _frames = beta_say()
        self.assertTrue(
            interrupt_result and interrupt_result["ok"], interrupt_result
        )
        self.assertTrue(interrupt_result["result"]["interrupted"])
        self.assertIsNotNone(alpha_result)
        assert alpha_result is not None
        self.assertFalse(alpha_result["ok"], alpha_result)
        self.assertEqual(alpha_result["error"]["code"], "interrupted")
        self.assertTrue(alpha_result["result"]["interrupted"])
        self.assertIsNotNone(beta_result)
        assert beta_result is not None
        self.assertTrue(beta_result["ok"], beta_result)
        self.assertEqual(beta_result["result"]["kind"], "answer")
        self.assertEqual(int(client.state("alpha")["calls"]), 1)
        self.assertEqual(int(client.state("beta")["calls"]), 1)

        # An interruption naming only the request reaches the project that
        # owns that request.
        alpha_started.clear()
        alpha_release.clear()
        with self._idle_daemon(client):
            again = self._request_async(
                "say",
                {"project": alpha_id, "text": "ALPHA-TAG third"},
                request_id="req-alpha-again",
            )
            self.assertTrue(alpha_started.wait(10))
            released, _output, _frames = self._request(
                "session", {"release": True}
            )
            self.assertTrue(released and released["ok"], released)
            targeting = self._request_async(
                "interrupt", {"request_id": "req-alpha-again"}
            )
            time.sleep(0.2)
            alpha_release.set()
            targeting_result, _output, _frames = targeting()
            again_result, _output, _frames = again()
        self.assertTrue(
            targeting_result and targeting_result["ok"], targeting_result
        )
        self.assertTrue(targeting_result["result"]["interrupted"])
        self.assertIsNotNone(again_result)
        assert again_result is not None
        self.assertEqual(again_result["error"]["code"], "interrupted")

    def test_question_listing_and_answer_reach_only_the_addressed_project(
        self,
    ) -> None:
        alpha, layout_a, _ = self._project("Question Alpha", with_task=False)
        beta, layout_b, _ = self._project("Question Beta", with_task=False)
        alpha_id = str(alpha["id"])
        beta_id = str(beta["id"])
        question_a = questions.ask(
            layout_a, questions.PLANNER, "Alpha colour?", ["Red", "Blue"]
        )
        question_b = questions.ask(
            layout_b, questions.PLANNER, "Beta colour?", ["Green", "Yellow"]
        )
        with self._idle_daemon(GateClient()):
            only_a, _output, _frames = self._request(
                "questions", {"project": alpha_id}
            )
            assert only_a is not None
            self.assertTrue(only_a["ok"], only_a)
            items_a = only_a["result"]["questions"]
            self.assertEqual(
                [str(item["id"]) for item in items_a], [question_a.id]
            )
            self.assertEqual(items_a[0]["project"]["id"], alpha_id)

            only_b, _output, _frames = self._request(
                "questions", {"project": beta_id}
            )
            assert only_b is not None
            items_b = only_b["result"]["questions"]
            self.assertEqual(
                [str(item["id"]) for item in items_b], [question_b.id]
            )
            self.assertEqual(items_b[0]["project"]["id"], beta_id)

            every, _output, _frames = self._request("questions", {})
            assert every is not None
            self.assertTrue(every["ok"], every)
            by_id = {
                str(item["id"]): item
                for item in every["result"]["questions"]
            }
            self.assertEqual(
                set(by_id), {question_a.id, question_b.id}
            )
            self.assertEqual(by_id[question_a.id]["project"]["id"], alpha_id)
            self.assertEqual(by_id[question_b.id]["project"]["id"], beta_id)

            answered, _output, _frames = self._request(
                "answer",
                {
                    "project": alpha_id,
                    "question_id": question_a.id,
                    "options": ["Red"],
                },
            )
            assert answered is not None
            self.assertTrue(answered["ok"], answered)
            self.assertEqual(
                questions.get(layout_a, question_a.id).status,
                questions.ANSWERED,
            )
            untouched = questions.get(layout_b, question_b.id)
            self.assertEqual(untouched.status, questions.PENDING)
            self.assertIsNone(untouched.answer)
            remaining, _output, _frames = self._request(
                "questions", {"project": beta_id}
            )
            assert remaining is not None
            self.assertEqual(
                [str(item["id"]) for item in remaining["result"]["questions"]],
                [question_b.id],
            )

    # ----------------------------------------- refusals and the lock

    def test_refusals_change_nothing_while_a_project_step_is_held(self) -> None:
        alpha, layout_a, task_a = self._project("Refusal Alpha")
        beta, layout_b, task_b = self._project("Refusal Beta")
        alpha_id = str(alpha["id"])
        beta_id = str(beta["id"])
        server = forwarding.DaemonRequestServer(
            self.home, lambda _message: None
        )
        self.addCleanup(server.close)
        started: dict[str, threading.Event] = {
            alpha_id: threading.Event(),
            beta_id: threading.Event(),
        }
        release = threading.Event()
        calls: dict[str, int] = {alpha_id: 0, beta_id: 0}

        def make_hook(project_id: str):
            def hook(project, task, layout):
                calls[project_id] += 1
                started[project_id].set()
                if not release.wait(10):
                    raise RuntimeError("the held step was never released")
                return {"summary": "done"}

            return hook

        hooks = {key: make_hook(key) for key in started}
        with (
            patch("forgel.daemon.CodingAgent", agent_factory(hooks)),
            patch("forgel.daemon.handle_failure"),
        ):
            runner, errors = self._start_cycle(server, GateClient())
            try:
                for event in started.values():
                    self.assertTrue(event.wait(10))
                before = {
                    str(task_a["id"]): dict(
                        get_task(layout_a, str(task_a["id"]))
                    ),
                    str(task_b["id"]): dict(
                        get_task(layout_b, str(task_b["id"]))
                    ),
                }

                malformed = http_support.open_operation(
                    self.home,
                    self._frame("status", {"project": alpha_id}),
                    raw_body=b"{not json",
                    operation="status",
                )
                malformed_result = http_support.read_result(malformed)
                self.assertIsNotNone(malformed_result)
                assert malformed_result is not None
                self.assertEqual(
                    malformed_result["error"]["code"],
                    daemon_api.MALFORMED_REQUEST,
                )

                unknown = http_support.open_operation(
                    self.home,
                    self._frame("no-such-operation"),
                    raw_body=b"{}",
                    operation="no-such-operation",
                )
                unknown_result = http_support.read_result(unknown)
                self.assertIsNotNone(unknown_result)
                assert unknown_result is not None
                self.assertEqual(
                    unknown_result["error"]["code"],
                    daemon_api.UNSUPPORTED_OPERATION,
                )

                mismatch = http_support.open_operation(
                    self.home,
                    self._frame("projects"),
                    operation="projects",
                    version=999,
                )
                mismatch_result = http_support.read_result(mismatch)
                self.assertIsNotNone(mismatch_result)
                assert mismatch_result is not None
                self.assertEqual(
                    mismatch_result["error"]["code"],
                    daemon_api.VERSION_MISMATCH,
                )

                missing = self._request(
                    "tasks", {"project": "missing-project"}
                )
                missing_result = missing[0]
                self.assertIsNotNone(missing_result)
                assert missing_result is not None
                self.assertFalse(missing_result["ok"], missing_result)
                self.assertEqual(
                    missing_result["error"]["code"],
                    daemon_api.OPERATION_FAILED,
                )
                self.assertIn(
                    "unknown project", missing_result["error"]["message"]
                )
                self.assertFalse(release.is_set())
                self.assertEqual(calls, {alpha_id: 1, beta_id: 1})
                for task_id, project_layout in (
                    (str(task_a["id"]), layout_a),
                    (str(task_b["id"]), layout_b),
                ):
                    self.assertEqual(
                        get_task(project_layout, task_id),
                        before[task_id],
                    )
            finally:
                release.set()
                runner.join(20)
        self.assertFalse(runner.is_alive())
        self.assertEqual(errors, [])
        self.assertEqual(
            get_task(layout_a, str(task_a["id"]))["status"], "done"
        )
        self.assertEqual(
            get_task(layout_b, str(task_b["id"]))["status"], "done"
        )

    def test_the_daemon_lock_stays_with_the_supervisor_while_projects_work(
        self,
    ) -> None:
        alpha, layout_a, task_a = self._project("Lock Alpha")
        beta, layout_b, task_b = self._project("Lock Beta")
        alpha_id = str(alpha["id"])
        beta_id = str(beta["id"])
        started = threading.Event()
        release = threading.Event()

        def make_hook():
            def hook(project, task, layout):
                started.set()
                if not release.wait(10):
                    raise RuntimeError("the held step was never released")
                return {"summary": "done"}

            return hook

        hooks = {alpha_id: make_hook(), beta_id: make_hook()}
        result: dict[str, object] = {}

        def run() -> None:
            ledger = Ledger(self.settings.db_path)
            try:
                result["cycles"] = run_daemon(
                    self.settings,
                    ledger,
                    interval=0.02,
                    once=True,
                    log=lambda _message: None,
                    client=GateClient(),
                )
            except BaseException as exc:  # noqa: BLE001 - surfaced by test
                result["error"] = exc
            finally:
                ledger.close()

        with (
            patch("forgel.daemon.CodingAgent", agent_factory(hooks)),
            patch("forgel.daemon.handle_failure"),
        ):
            runner = threading.Thread(
                target=run, name="forgel-lock-daemon", daemon=True
            )
            runner.start()
            try:
                self.assertTrue(started.wait(10))
                owner = self.ledger.daemon_lock_owner(3600)
                self.assertIsNotNone(owner)
                assert owner is not None
                self.assertEqual(int(owner["pid"]), os.getpid())
                recorded_started = str(owner.get("started_at") or "")
                served, _output, _frames = self._request("projects", {})
                self.assertTrue(served and served["ok"], served)
                again = self.ledger.daemon_lock_owner(3600)
                assert again is not None
                self.assertEqual(int(again["pid"]), os.getpid())
                self.assertEqual(
                    str(again.get("started_at") or ""), recorded_started
                )
                second = run_daemon(
                    self.settings,
                    self.ledger,
                    once=True,
                    log=lambda _message: None,
                    client=GateClient(),
                )
                self.assertEqual(second, 0)
            finally:
                release.set()
                runner.join(20)
        self.assertFalse(runner.is_alive())
        self.assertNotIn("error", result)
        self.assertIsNone(self.ledger.daemon_lock_owner(3600))
        self.assertEqual(
            get_task(layout_a, str(task_a["id"]))["status"], "done"
        )
        self.assertEqual(
            get_task(layout_b, str(task_b["id"]))["status"], "done"
        )

    # -------------------------------------- shared stream under concurrency

    def _daemon_with_work(self, hooks, client=None):
        stop = threading.Event()
        errors: list[BaseException] = []
        real_run_once = daemon_module.run_once

        def wrapped(settings, ledger, log, client=None):
            processed = real_run_once(settings, ledger, log, client)
            if stop.is_set():
                raise daemon_module._DaemonStopped()
            return processed

        def loop() -> None:
            ledger = Ledger(self.settings.db_path)
            try:
                run_daemon(
                    self.settings,
                    ledger,
                    interval=0.02,
                    log=lambda _message: None,
                    client=client,
                )
            except BaseException as exc:  # noqa: BLE001 - surfaced by test
                errors.append(exc)
            finally:
                ledger.close()

        patcher = patch(
            "forgel.daemon.CodingAgent", agent_factory(hooks)
        )
        patcher.start()
        self.addCleanup(patcher.stop)
        failure_patcher = patch("forgel.daemon.handle_failure")
        failure_patcher.start()
        self.addCleanup(failure_patcher.stop)
        patch_run = patch("forgel.daemon.run_once", side_effect=wrapped)
        patch_run.start()
        self.addCleanup(patch_run.stop)
        thread = threading.Thread(
            target=loop, name="forgel-stream-daemon", daemon=True
        )
        thread.start()
        deadline = time.monotonic() + 15
        path = forwarding.endpoint_record_path(self.home)
        while time.monotonic() < deadline and not path.exists():
            time.sleep(0.01)
        self.assertTrue(path.exists(), "the daemon did not open its endpoint")

        def stop_daemon() -> None:
            stop.set()
            thread.join(20)

        self.addCleanup(stop_daemon)
        return thread, errors, stop

    def test_shared_stream_attributes_concurrent_projects_events(
        self,
    ) -> None:
        alpha, layout_a, task_a = self._project(
            "Stream Alpha", release_id="stream-rel-alpha"
        )
        beta, layout_b, task_b = self._project(
            "Stream Beta", release_id="stream-rel-beta"
        )
        alpha_id = str(alpha["id"])
        beta_id = str(beta["id"])
        task_a_id = str(task_a["id"])
        task_b_id = str(task_b["id"])
        ready = {
            alpha_id: threading.Event(),
            beta_id: threading.Event(),
        }
        go = threading.Event()
        order = ["alpha", "beta"]

        def make_hook(project_id: str, tag: str, task_id: str):
            other = beta_id if project_id == alpha_id else alpha_id

            def hook(project, task, layout):
                activity.step(
                    layout,
                    actor="coding agent",
                    stage="execution",
                    action=f"{tag} step one",
                    work="task",
                    work_id=task_id,
                    title=str(task.get("title") or ""),
                )
                ready[project_id].set()
                if not ready[other].wait(10):
                    raise RuntimeError("the other project never became ready")
                if not go.wait(10):
                    raise RuntimeError("the work was never released")
                activity.step(
                    layout,
                    actor="coding agent",
                    stage="verification",
                    action=f"{tag} step two",
                    work="task",
                    work_id=task_id,
                    title=str(task.get("title") or ""),
                )
                return {"summary": f"{tag} done"}

            return hook

        hooks = {
            alpha_id: make_hook(alpha_id, "alpha", task_a_id),
            beta_id: make_hook(beta_id, "beta", task_b_id),
        }
        thread, errors, stop = self._daemon_with_work(hooks, GateClient())
        all_stream = _StreamConnection(self.home)
        self.addCleanup(all_stream.close)
        alpha_stream = _StreamConnection(self.home, project=alpha_id)
        self.addCleanup(alpha_stream.close)
        slow = http_support.open_stream(self.home, timeout=10)
        all_stream.read_until(
            lambda frames: sum(
                1
                for frame in frames
                if frame.get("type") == "event"
                and frame.get("event") == "snapshot"
            )
            >= 2
        )
        alpha_stream.read_until(
            lambda frames: any(
                frame.get("type") == "event"
                and frame.get("event") == "snapshot"
                for frame in frames
            )
        )
        go.set()
        self.assertTrue(
            wait_for(
                lambda: str(
                    get_task(layout_a, task_a_id).get("status") or ""
                )
                == "done",
                timeout=15,
            )
        )
        self.assertTrue(
            wait_for(
                lambda: str(
                    get_task(layout_b, task_b_id).get("status") or ""
                )
                == "done",
                timeout=15,
            )
        )
        wanted = {
            "alpha step one",
            "alpha step two",
            "beta step one",
            "beta step two",
        }
        frames = all_stream.read_until(
            lambda seen: all(
                any(
                    frame.get("event") == "activity"
                    and frame.get("action") == action
                    for frame in seen
                )
                for action in wanted
            )
        )
        alpha_frames = alpha_stream.read_until(
            lambda seen: sum(
                1
                for frame in seen
                if frame.get("event") == "activity"
                and frame.get("action") in wanted
            )
            >= 2
        )
        slow.close()
        stop.set()
        thread.join(20)
        self.assertFalse(thread.is_alive())
        self.assertEqual(errors, [])

        events = [
            frame for frame in frames if frame.get("type") == "event"
        ]
        snapshots = [
            frame for frame in events if frame.get("event") == "snapshot"
        ]
        self.assertEqual(
            {frame.get("project") for frame in snapshots},
            {alpha_id, beta_id},
        )
        snapshot_index = max(
            index
            for index, frame in enumerate(events)
            if frame.get("event") == "snapshot"
        )
        activity_frames = [
            frame
            for frame in events
            if frame.get("event") == "activity"
            and frame.get("action") in wanted
        ]
        for frame in activity_frames:
            index = events.index(frame)
            self.assertGreater(index, snapshot_index)
            project = str(frame.get("project") or "")
            action = str(frame.get("action") or "")
            self.assertIn(project, {alpha_id, beta_id})
            if action.startswith("alpha"):
                self.assertEqual(project, alpha_id)
                self.assertEqual(str(frame.get("task")), task_a_id)
                self.assertEqual(
                    str(frame.get("release")), "stream-rel-alpha"
                )
            else:
                self.assertEqual(project, beta_id)
                self.assertEqual(str(frame.get("task")), task_b_id)
                self.assertEqual(
                    str(frame.get("release")), "stream-rel-beta"
                )
            expected_stage = (
                "execution" if action.endswith("step one") else "verification"
            )
            self.assertEqual(str(frame.get("stage")), expected_stage)
        occurrences: dict[str, int] = {}
        for frame in activity_frames:
            action = str(frame.get("action") or "")
            occurrences[action] = occurrences.get(action, 0) + 1
        self.assertEqual(
            occurrences,
            {action: 1 for action in wanted},
        )
        alpha_actions = [
            str(frame.get("action"))
            for frame in activity_frames
            if frame.get("project") == alpha_id
        ]
        beta_actions = [
            str(frame.get("action"))
            for frame in activity_frames
            if frame.get("project") == beta_id
        ]
        self.assertLess(
            alpha_actions.index("alpha step one"),
            alpha_actions.index("alpha step two"),
        )
        self.assertLess(
            beta_actions.index("beta step one"),
            beta_actions.index("beta step two"),
        )
        for frame in alpha_frames:
            if frame.get("type") != "event":
                continue
            self.assertEqual(str(frame.get("project") or ""), alpha_id)
        self.assertFalse(
            any(
                frame.get("project") == beta_id
                for frame in alpha_frames
            )
        )

    def test_a_late_subscriber_receives_state_then_live_events(self) -> None:
        alpha, layout_a, task_a = self._project("Late Alpha")
        beta, layout_b, task_b = self._project("Late Beta")
        alpha_id = str(alpha["id"])
        beta_id = str(beta["id"])
        task_a_id = str(task_a["id"])
        task_b_id = str(task_b["id"])
        before_join = threading.Event()
        go = threading.Event()

        def alpha_hook(project, task, layout):
            activity.step(
                layout,
                actor="coding agent",
                stage="execution",
                action="alpha before joining",
                work="task",
                work_id=task_a_id,
                title=str(task.get("title") or ""),
            )
            before_join.set()
            if not go.wait(10):
                raise RuntimeError("the work was never released")
            activity.step(
                layout,
                actor="coding agent",
                stage="verification",
                action="alpha after joining",
                work="task",
                work_id=task_a_id,
                title=str(task.get("title") or ""),
            )
            return {"summary": "alpha done"}

        def beta_hook(project, task, layout):
            if not before_join.wait(10):
                raise RuntimeError("alpha never started")
            if not go.wait(10):
                raise RuntimeError("the work was never released")
            activity.step(
                layout,
                actor="coding agent",
                stage="verification",
                action="beta after joining",
                work="task",
                work_id=task_b_id,
                title=str(task.get("title") or ""),
            )
            return {"summary": "beta done"}

        hooks = {alpha_id: alpha_hook, beta_id: beta_hook}
        thread, errors, stop = self._daemon_with_work(hooks, GateClient())
        self.assertTrue(before_join.wait(10))
        late = _StreamConnection(self.home)
        self.addCleanup(late.close)
        snapshots = late.read_until(
            lambda frames: sum(
                1
                for frame in frames
                if frame.get("type") == "event"
                and frame.get("event") == "snapshot"
            )
            >= 2
        )
        snapshot_index = len(snapshots)
        self.assertEqual(
            {str(frame.get("project")) for frame in snapshots
             if frame.get("event") == "snapshot"},
            {alpha_id, beta_id},
        )
        go.set()
        frames = late.read_until(
            lambda seen: any(
                frame.get("event") == "activity"
                and frame.get("action") == "alpha after joining"
                for frame in seen
            )
            and any(
                frame.get("event") == "activity"
                and frame.get("action") == "beta after joining"
                for frame in seen
            )
        )
        stop.set()
        thread.join(20)
        self.assertFalse(thread.is_alive())
        self.assertEqual(errors, [])
        events = [
            frame for frame in frames if frame.get("type") == "event"
        ]
        first_snapshot = next(
            index
            for index, frame in enumerate(events)
            if frame.get("event") == "snapshot"
        )
        after_alpha = next(
            index
            for index, frame in enumerate(events)
            if frame.get("event") == "activity"
            and frame.get("action") == "alpha after joining"
        )
        after_beta = next(
            index
            for index, frame in enumerate(events)
            if frame.get("event") == "activity"
            and frame.get("action") == "beta after joining"
        )
        self.assertGreater(after_alpha, first_snapshot)
        self.assertGreater(after_beta, first_snapshot)
        self.assertEqual(
            str(events[after_alpha].get("project")), alpha_id
        )
        self.assertEqual(str(events[after_beta].get("project")), beta_id)
        self.assertTrue(snapshot_index > 0)

    def test_a_request_thread_watcher_reports_to_the_request_stream(
        self,
    ) -> None:
        from forgel import process_state

        class Stream:
            def __init__(self) -> None:
                self.text = ""

            def write(self, data: str) -> int:
                self.text += data
                return len(data)

            def flush(self) -> None:
                return None

        stream = Stream()
        captured = None
        with process_state.request_view(
            cwd=str(self.home), environ={}, stdout=stream, stderr=stream
        ):
            captured = process_state.capture_view()

        def report() -> None:
            with process_state.use_view(captured):
                print("release stage", file=sys.stdout)

        worker = threading.Thread(target=report)
        worker.start()
        worker.join(20)
        self.assertFalse(worker.is_alive())
        self.assertIn("release stage", stream.text)

    def test_runtime_warnings_stay_out_of_a_request_output_stream(
        self,
    ) -> None:
        import warnings

        from forgel import process_state

        request = io.StringIO()
        captured = io.StringIO()
        with contextlib.redirect_stderr(captured):
            with warnings.catch_warnings():
                warnings.simplefilter("always")
                with process_state.request_view(
                    cwd=str(self.home),
                    environ={},
                    stdout=request,
                    stderr=request,
                ):
                    warnings.warn("runtime warning probe", ResourceWarning)
        self.assertEqual(request.getvalue(), "")
        self.assertIn("runtime warning probe", captured.getvalue())

    def test_command_project_resolution_never_swaps_process_streams(
        self,
    ) -> None:
        from forgel import cli, project_resolution

        project, _layout, _task = self._project("Routed Command")
        project_id = str(project["id"])
        original_build = cli.build_parser
        observed: list[tuple[object, object]] = []

        def build():
            parser = original_build()
            parse = parser.parse_args

            def parse_args(args=None, namespace=None):
                observed.append((sys.stdout, sys.stderr))
                return parse(args, namespace)

            parser.parse_args = parse_args
            return parser

        saved_stdout, saved_stderr = sys.stdout, sys.stderr
        with patch.object(cli, "build_parser", build):
            token, session = project_resolution.request_project_target(
                "command", {"argv": ["task", "list", project_id]}
            )
        self.assertEqual(token, project_id)
        self.assertEqual(session, "")
        self.assertEqual(len(observed), 1)
        self.assertIs(observed[0][0], saved_stdout)
        self.assertIs(observed[0][1], saved_stderr)

        stdout = io.StringIO()
        stderr = io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(
            stderr
        ):
            token, _session = project_resolution.request_project_target(
                "command", {"argv": ["not-a-command"]}
            )
        self.assertEqual(token, "")
        self.assertEqual(stdout.getvalue(), "")
        self.assertEqual(stderr.getvalue(), "")

    def test_request_views_isolate_their_own_input_streams(self) -> None:
        from forgel import client_cli, process_state

        first = io.StringIO("first\n")
        second = io.StringIO("second\n")
        observed: dict[str, str] = {}
        barrier = threading.Barrier(2)
        before = process_state.stdin_stream()

        def read(label: str, stream: io.StringIO) -> None:
            with process_state.request_view(
                cwd=str(self.home),
                environ={},
                stdout=io.StringIO(),
                stderr=io.StringIO(),
                stdin=stream,
            ):
                barrier.wait(10)
                observed[label] = sys.stdin.readline()

        threads = [
            threading.Thread(target=read, args=("first", first)),
            threading.Thread(target=read, args=("second", second)),
        ]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(20)
            self.assertFalse(thread.is_alive())
        self.assertEqual(observed.get("first"), "first\n")
        self.assertEqual(observed.get("second"), "second\n")
        self.assertIs(process_state.stdin_stream(), before)

        with process_state.request_view(
            cwd=str(self.home),
            environ={},
            stdout=io.StringIO(),
            stderr=io.StringIO(),
            stdin=None,
        ):
            self.assertTrue(sys.stdin.isatty())
            self.assertEqual(sys.stdin.readline(), "")
            self.assertEqual(sys.stdin.read(), "")
            self.assertEqual(list(sys.stdin), [])
            self.assertFalse(client_cli._answer_stream())
            self.assertEqual(client_cli._decision("a proposal"), "")
        self.assertIs(process_state.stdin_stream(), before)

    def test_overlapping_requests_keep_their_own_input_streams(self) -> None:
        from forgel import process_state

        alpha, _layout_a, _task_a = self._project("Input Alpha")
        beta, _layout_b, _task_b = self._project("Input Beta")
        alpha_id = str(alpha["id"])
        beta_id = str(beta["id"])
        server = forwarding.DaemonRequestServer(
            self.home, lambda _message: None
        )
        self.addCleanup(server.close)
        entered = threading.Barrier(2)
        seen: dict[str, str] = {}
        threads: dict[str, str] = {}
        lock = threading.Lock()

        def execute(arguments):
            project_id = next(
                candidate
                for candidate in (alpha_id, beta_id)
                if candidate in arguments
            )
            with lock:
                threads[project_id] = threading.current_thread().name
            entered.wait(10)
            line = sys.stdin.readline()
            with lock:
                seen[project_id] = line
            return 0

        def frame_for(project_id: str) -> dict[str, object]:
            frame = self._frame(
                "command",
                {"argv": ["task", "list", project_id]},
                request_id=f"input-{project_id}",
            )
            context = dict(frame["context"])
            context["stdin"] = {
                "present": True,
                "isatty": False,
                "answerable": True,
            }
            frame["context"] = context
            return frame

        def call(project_id: str, line: str) -> None:
            http_support.exchange(
                self.home,
                frame_for(project_id),
                [line],
                timeout=30.0,
            )

        before_target = process_state.stdin_stream()
        with patch("forgel.entry.execute", side_effect=execute):
            first = threading.Thread(
                target=call, args=(alpha_id, "for alpha\n")
            )
            second = threading.Thread(
                target=call, args=(beta_id, "for beta\n")
            )
            first.start()
            second.start()
            first.join(20)
            second.join(20)
            self.assertFalse(first.is_alive())
            self.assertFalse(second.is_alive())
            self.assertEqual(seen.get(alpha_id), "for alpha\n")
            self.assertEqual(seen.get(beta_id), "for beta\n")
            self.assertNotEqual(threads.get(alpha_id), threads.get(beta_id))
            self.assertIs(process_state.stdin_stream(), before_target)
            self.assertNotIsInstance(
                sys.stdin, forwarding._ReplyInput
            )

    def test_task_state_writes_stay_readable_for_concurrent_readers(
        self,
    ) -> None:
        _record, layout, task = self._project("Atomic Task State")
        task_id = str(task["id"])
        path = task_path(layout, task_id)
        inodes = {path.stat().st_ino}
        stop = threading.Event()
        failures: list[str] = []

        def write_loop() -> None:
            for index in range(60):
                update_task(
                    layout, task_id, title=f"Atomic Task State {index}"
                )
                inodes.add(path.stat().st_ino)
            stop.set()

        def read_loop() -> None:
            while not stop.is_set():
                record = get_task(layout, task_id)
                if record is None or not record.get("status"):
                    failures.append("task record was unavailable")
                    return

        writer = threading.Thread(target=write_loop)
        reader = threading.Thread(target=read_loop)
        reader.start()
        writer.start()
        writer.join(20)
        stop.set()
        reader.join(20)
        self.assertFalse(writer.is_alive())
        self.assertFalse(reader.is_alive())
        self.assertEqual(failures, [])
        self.assertGreater(len(inodes), 1)


if __name__ == "__main__":
    unittest.main()
