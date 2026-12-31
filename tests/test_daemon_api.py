"""The documented versioned daemon API contract.

The daemon serves every base client operation as one structured request and
answers with one structured result. These checks exercise the contract against
a running daemon: each base operation returns a structured result, an
incompatible version produces a clear mismatch report, a malformed or
unsupported request is rejected without disturbing the daemon, the daemon's
own life cycle stays direct, a client operation starts a daemon when none runs
and reuses a running one, and the existing client-visible behaviour — messages,
replies, progress updates, projects, sessions, task and release state — is
preserved through the contract.
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import socket
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from typing import Any, Iterator
from unittest import mock

from forgel import (
    client,
    daemon as daemon_module,
    daemon_api,
    daemon_http,
    entry,
    forwarding,
    secrets as secret_store,
)
from forgel.config import Settings
from forgel.daemon import run_daemon
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.program_manifest import set_entries
from forgel.projects import create_project
from forgel.tasks import create_task, get_task, update_task
from tests import http_support
from tests.model_endpoint_stub import LocalModelEndpoint

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = REPO_ROOT / "src"

BASE_CLIENT_OPERATIONS = (
    "say",
    "projects",
    "session",
    "use",
    "history",
    "tasks",
    "active",
    "project-for",
    "questions",
    "answer",
    "interrupt",
    "status",
    "task",
    "plan",
    "pause",
    "resume",
    "settings-list",
    "settings-get",
    "settings-set",
    "settings-unset",
    "settings-state",
)

ERROR_CODES = frozenset(
    {
        "version_mismatch",
        "malformed_request",
        "unsupported_operation",
        "invalid_params",
        "operation_failed",
        "internal_error",
    }
)


def _settings(home: Path) -> Settings:
    return Settings(
        home=home,
        registry_path=REPO_ROOT / "registry" / "recipes.json",
        templates_path=REPO_ROOT / "src" / "forgel" / "templates",
        jurisdiction_path=REPO_ROOT / "jurisdiction",
        qa_runtime="local",
    )


def _fixture(root: Path) -> tuple[Path, Path, Path]:
    home = root / "home"
    work = root / "work"
    userhome = root / "userhome"
    for path in (home, work, userhome):
        path.mkdir(parents=True, exist_ok=True)
    settings = _settings(home)
    ledger = Ledger(settings.db_path)
    try:
        create_project(settings, ledger, "demo", "A demo project.")
    finally:
        ledger.close()
    return home, work, userhome


def _project_id(home: Path) -> str:
    ledger = Ledger(home / "ledger.sqlite3")
    try:
        projects = ledger.list_projects()
    finally:
        ledger.close()
    assert projects, "the fixture holds a project"
    return str(projects[0]["id"])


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


class _StreamingReplyClient:
    """A model client whose answer text streams in pieces."""

    answers_local = True
    supports_stream = True
    last_stream_whole = False

    def __init__(
        self,
        first: str,
        rest: str,
        hold: threading.Event | None = None,
    ) -> None:
        self.pieces = [
            '{"kind": "answer", "reply": "' + first,
            rest + '"}',
        ]
        self.hold = hold
        self.first_taken = threading.Event()
        self.calls: list[str] = []

    def complete(self, messages: Any, model: str | None = None) -> str:
        system = str(messages[0].content) if messages else ""
        if "You classify the owner's message" in system:
            self.calls.append("classify")
            return json.dumps({"kind": "question"})
        raise AssertionError("the answer must arrive through the stream")

    def stream(self, messages: Any, model: str | None = None) -> Any:
        self.calls.append("stream")

        def pieces() -> Iterator[str]:
            yield self.pieces[0]
            self.first_taken.set()
            if self.hold is not None:
                self.hold.wait(20)
            yield self.pieces[1]

        return pieces()


@contextlib.contextmanager
def _running_daemon(home: Path, client: Any = None) -> Iterator[Path]:
    """A real daemon loop serving requests until the block ends."""

    settings = _settings(home)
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
                interval=0.05,
                log=lambda _m: None,
                client=client,
            )
        except BaseException as exc:  # noqa: BLE001 - surfaced by the check
            errors.append(exc)
        finally:
            ledger.close()

    with mock.patch("forgel.daemon.run_once", side_effect=run_once):
        thread = threading.Thread(
            target=loop, name="forgel-daemon-contract", daemon=True
        )
        thread.start()
        deadline = time.monotonic() + 15
        path = forwarding.endpoint_record_path(home)
        while time.monotonic() < deadline:
            path = forwarding.endpoint_record_path(home)
            if path.exists():
                break
            time.sleep(0.02)
        try:
            path = forwarding.endpoint_record_path(home)
            if not path.exists():
                raise AssertionError("the daemon did not open its endpoint")
            yield path
        finally:
            stop.set()
            thread.join(15)
    if errors:
        raise errors[0]


def _request(
    operation: str,
    params: dict[str, Any] | None = None,
    context: dict[str, Any] | None = None,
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
    return frame


def _exchange(
    path: Path,
    frame: dict[str, Any] | str,
    stdin_lines: list[str] | None = None,
) -> tuple[dict[str, Any] | None, list[tuple[str, str]]]:
    """Send one operation and collect the output frames and terminal result."""

    result, output, _frames = http_support.exchange(
        path, frame, stdin_lines
    )
    return result, output


def _cli_process(
    home: Path,
    userhome: Path,
    argv: list[str],
    cwd: Path,
    timeout: float = 120,
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "forgel", *argv],
        cwd=str(cwd),
        env=_base_env(home, userhome),
        input="",
        capture_output=True,
        text=True,
        timeout=timeout,
    )


class ContractOperationsTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.home, self.work, self.userhome = _fixture(self.root)
        self.project = _project_id(self.home)

    def _operation_params(self) -> dict[str, dict[str, Any]]:
        return {
            "say": {"project": self.project, "text": "hello"},
            "projects": {},
            "session": {},
            "use": {"project": self.project},
            "history": {"limit": 5},
            "tasks": {"project": self.project},
            "active": {},
            "project-for": {"folder": str(self.work)},
            "questions": {"project": self.project},
            "answer": {
                "project": self.project,
                "question_id": "no-such-question",
            },
            "interrupt": {"request_id": "no-such-request"},
            "status": {"project": self.project},
            "task": {
                "project": self.project,
                "action": "add",
                "title": "A queued task",
            },
            "plan": {"project": self.project, "status": True},
            "pause": {},
            "resume": {},
            "settings-list": {},
            "settings-get": {"key": "daemon.interval"},
            "settings-set": {"key": "daemon.max_projects", "value": "5"},
            "settings-unset": {"key": "daemon.max_projects"},
            "settings-state": {},
        }

    def test_every_base_operation_returns_a_structured_result(self) -> None:
        environment = {
            **_base_env(self.home, self.userhome),
            "FORGEL_MODEL_MODE": "script",
        }
        (self.home / "model-script.json").write_text(
            json.dumps(
                {
                    "responses": [
                        json.dumps(
                            {
                                "kind": "answer",
                                "reply": "Hello from the engine.",
                            }
                        ),
                    ]
                }
            ),
            encoding="utf-8",
        )
        self.assertEqual(
            set(self._operation_params()), set(BASE_CLIENT_OPERATIONS)
        )
        with _running_daemon(self.home) as path:
            for operation, params in self._operation_params().items():
                with self.subTest(operation=operation):
                    frame = _request(
                        operation,
                        params,
                        {
                            "cwd": str(self.work),
                            "env": environment,
                            "surface": "json",
                            "stdin": {"present": False},
                        },
                    )
                    result, _output = _exchange(path, frame)
                    self.assertIsNotNone(result, operation)
                    assert result is not None
                    self.assertEqual(result["api_version"], 1)
                    self.assertEqual(result["type"], "result")
                    self.assertEqual(result["operation"], operation)
                    self.assertIsInstance(result["ok"], bool)
                    self.assertIsInstance(result["exit_code"], int)
                    if result["ok"]:
                        self.assertEqual(result["exit_code"], 0)
                        self.assertNotIn("error", result)
                        payload = result["result"]
                        self.assertTrue(payload["ok"], payload)
                        self.assertIsInstance(payload["kind"], str)
                        self.assertIsInstance(payload["text"], str)
                        self.assertEqual(payload["error"], "")
                    else:
                        self.assertEqual(result["exit_code"], 1)
                        self.assertIn("error", result)
                        self.assertEqual(
                            result["error"]["code"], "operation_failed"
                        )
                        self.assertTrue(result["error"]["message"])
                        if "result" in result:
                            self.assertFalse(result["result"]["ok"])
                            self.assertTrue(result["result"]["error"])

    def test_successful_operations_return_their_structured_payloads(self) -> None:
        with _running_daemon(self.home) as path:
            frame = _request("projects", {}, {"cwd": str(self.work)})
            result, _output = _exchange(path, frame)
            assert result is not None
            self.assertTrue(result["ok"], result)
            payload = result["result"]
            self.assertTrue(payload["ok"])
            self.assertEqual(payload["kind"], "projects")
            self.assertEqual(payload["session"], "local")
            self.assertEqual(len(payload["projects"]), 1)
            self.assertEqual(payload["projects"][0]["id"], self.project)

            frame = _request(
                "status",
                {"project": self.project},
                {"cwd": str(self.work)},
            )
            result, _output = _exchange(path, frame)
            assert result is not None
            self.assertTrue(result["ok"], result)
            payload = result["result"]
            self.assertEqual(payload["project"]["id"], self.project)
            self.assertIn("release", payload)
            self.assertIn("tasks", payload["project"])

    def test_a_failed_operation_names_its_failure_without_free_form_parsing(
        self,
    ) -> None:
        with _running_daemon(self.home) as path:
            frame = _request(
                "status",
                {"project": "missing-project"},
                {"cwd": str(self.work)},
            )
            result, _output = _exchange(path, frame)
            assert result is not None
            self.assertFalse(result["ok"])
            self.assertEqual(result["operation"], "status")
            self.assertEqual(result["error"]["code"], "operation_failed")
            self.assertIn("unknown project", result["error"]["message"])
            self.assertIn("result", result)
            self.assertFalse(result["result"]["ok"])
            self.assertIn("unknown project", result["result"]["error"])

    def test_a_text_surface_renders_the_outcome_and_returns_the_result(
        self,
    ) -> None:
        with _running_daemon(self.home) as path:
            frame = _request(
                "projects", {}, {"cwd": str(self.work), "surface": "text"}
            )
            result, output = _exchange(path, frame)
            assert result is not None
            self.assertTrue(result["ok"], result)
            payload = result["result"]
            self.assertTrue(payload["ok"], payload)
            self.assertTrue(payload["text"])
            rendered = "".join(data for _stream, data in output)
            self.assertIn(payload["text"], rendered)

    def test_the_command_operation_returns_a_structured_result(self) -> None:
        with _running_daemon(self.home) as path:
            frame = _request(
                "command",
                {"argv": ["list", "--home", str(self.home)]},
                {"cwd": str(self.work)},
            )
            result, output = _exchange(path, frame)
            assert result is not None
            self.assertEqual(result["operation"], "command")
            self.assertTrue(result["ok"], result)
            self.assertEqual(result["exit_code"], 0)
            self.assertEqual(result["result"]["kind"], "command")
            self.assertEqual(result["result"]["exit_code"], 0)
            self.assertTrue("".join(data for _s, data in output))


class TaskAcceptanceRefusalTest(unittest.TestCase):
    """The daemon operation surface does not carry task acceptance."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.home, self.work, self.userhome = _fixture(self.root)
        self.project = _project_id(self.home)

    def test_the_daemon_refuses_a_task_accept_and_changes_nothing(self) -> None:
        settings = _settings(self.home)
        ledger = Ledger(settings.db_path)
        project = ledger.get_project(self.project)
        assert project is not None
        layout = ProjectLayout.detect(project["workspace"])
        task = create_task(
            layout,
            "Finished work",
            ["Do it"],
            ["It is done"],
            repo_id="main",
        )
        update_task(
            layout,
            str(task["id"]),
            status="done",
            started_at="2026-01-01T00:00:00+00:00",
            finished_at="2026-01-01T00:00:00+00:00",
        )
        before = get_task(layout, str(task["id"]))
        assert before is not None
        ledger.close()

        with _running_daemon(self.home) as path:
            result, _frames = http_support.exchange_result(
                path,
                _request(
                    "task",
                    {
                        "project": self.project,
                        "action": "accept",
                        "task_id": str(task["id"]),
                        "actor": "owner",
                    },
                    {"cwd": str(self.work)},
                ),
            )
        assert result is not None
        self.assertFalse(result["ok"])
        self.assertNotEqual(result["exit_code"], 0)
        self.assertTrue(result["error"]["message"])
        after = get_task(layout, str(task["id"]))
        assert after is not None
        self.assertEqual(after["status"], "done")
        self.assertEqual(after["finished_at"], before["finished_at"])
        self.assertEqual(
            after.get("state_history") or [],
            before.get("state_history") or [],
        )
        self.assertEqual(
            after.get("result") or {}, before.get("result") or {}
        )
        self.assertNotIn("acceptance", after.get("result") or {})

        ledger = Ledger(settings.db_path)
        try:
            self.assertEqual(
                ledger.approvals(self.project, f"task:{task['id']}"), []
            )
            self.assertNotIn(
                "task_accept",
                [event["stage"] for event in ledger.events(self.project)],
            )
        finally:
            ledger.close()


class ContractRejectionTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.home, self.work, self.userhome = _fixture(self.root)

    def _assert_daemon_answers(self, path: Path) -> None:
        result, _output = _exchange(
            path, _request("projects", {}, {"cwd": str(self.work)})
        )
        assert result is not None
        self.assertTrue(result["ok"], result)

    def _single_result(self, connection: socket.socket) -> dict[str, Any]:
        try:
            reader = daemon_http.HttpResponseReader(connection)
            body = reader.read_body()
        finally:
            connection.close()
        lines = [line for line in body.decode("utf-8").splitlines() if line.strip()]
        self.assertTrue(lines, body)
        return json.loads(lines[0])

    def test_an_unsupported_or_malformed_request_is_structured(
        self,
    ) -> None:
        with _running_daemon(self.home) as path:
            cases = [
                ("projects", b"{not json", "malformed_request"),
                ("projects", b"[1, 2]", "malformed_request"),
                ("projects", b'{"params": ["blue"]}', "malformed_request"),
                ("launch-rockets", b"{}", "unsupported_operation"),
                (
                    "projects",
                    json.dumps(
                        {"params": {"colour": "blue"}}
                    ).encode("utf-8"),
                    "invalid_params",
                ),
                (
                    "projects",
                    json.dumps({"params": {"session": 7}}).encode("utf-8"),
                    "invalid_params",
                ),
                (
                    "projects",
                    json.dumps(
                        {"context": {"unknown_context": True}}
                    ).encode("utf-8"),
                    "invalid_params",
                ),
            ]
            for operation, body, code in cases:
                with self.subTest(code=code, operation=operation):
                    connection = http_support.open_operation(
                        path,
                        {},
                        operation=operation,
                        raw_body=body,
                    )
                    result = self._single_result(connection)
                    self.assertEqual(result["api_version"], 1)
                    self.assertEqual(result["type"], "result")
                    self.assertFalse(result["ok"])
                    self.assertEqual(result["error"]["code"], code)
                    self.assertTrue(result["error"]["message"])
            result, _output = _exchange(
                path, _request("projects", {}, {"cwd": str(self.work)})
            )
            assert result is not None
            self.assertTrue(result["ok"], result)
            self._assert_daemon_answers(path)

    def test_the_daemon_rejects_an_unsupported_version_clearly(self) -> None:
        with _running_daemon(self.home) as path:
            frame = _request("projects", {}, {"cwd": str(self.work)})
            frame["api_version"] = 2
            result, _output = _exchange(path, frame)
            assert result is not None
            self.assertFalse(result["ok"])
            self.assertEqual(result["error"]["code"], "version_mismatch")
            self.assertEqual(result["error"]["client_version"], 2)
            self.assertEqual(result["error"]["supported_versions"], [1])
            self.assertIn(
                "daemon API version mismatch", result["error"]["message"]
            )

            connection = http_support.request_socket(
                path,
                "POST",
                daemon_http.operation_target("projects"),
                body=b"{}",
                version=None,
            )
            result = self._single_result(connection)
            self.assertFalse(result["ok"])
            self.assertEqual(result["error"]["code"], "version_mismatch")
            self.assertIsNone(result["error"]["client_version"])
            self.assertEqual(result["error"]["supported_versions"], [1])

            fractional = _request("projects", {}, {"cwd": str(self.work)})
            fractional["api_version"] = 1.0
            result, _output = _exchange(path, fractional)
            assert result is not None
            self.assertFalse(result["ok"])
            self.assertEqual(result["error"]["code"], "version_mismatch")
            self.assertEqual(result["error"]["client_version"], 1.0)
            self.assertEqual(result["error"]["supported_versions"], [1])

            self._assert_daemon_answers(path)

    def test_an_internal_failure_is_structured_and_the_daemon_keeps_serving(
        self,
    ) -> None:
        with _running_daemon(self.home) as path:
            with mock.patch.object(
                entry, "execute", side_effect=RuntimeError("boom")
            ):
                result, _output = _exchange(
                    path, _request("projects", {}, {"cwd": str(self.work)})
                )
            assert result is not None
            self.assertFalse(result["ok"])
            self.assertEqual(result["exit_code"], 1)
            self.assertEqual(result["error"]["code"], "internal_error")
            self.assertTrue(result["error"]["message"])
            self.assertIn("boom", result["error"]["message"])
            self._assert_daemon_answers(path)

    def test_an_incompatible_daemon_is_reported_clearly_to_the_client(
        self,
    ) -> None:
        with _running_daemon(self.home) as path:
            out, err = io.StringIO(), io.StringIO()
            with mock.patch.object(daemon_api, "API_VERSION", 2):
                with redirect_stdout(out), redirect_stderr(err):
                    code = forwarding.forward(
                        [
                            "projects",
                            "--json",
                            "--home",
                            str(self.home),
                        ]
                    )
            self.assertNotEqual(code, 0)
            payload = json.loads(out.getvalue().strip())
            self.assertFalse(payload["ok"], payload)
            self.assertIn("daemon API version mismatch", payload["error"])
            self.assertIn("2", payload["error"])
            self.assertIn("1", payload["error"])
            self.assertIn("daemon API version mismatch", err.getvalue())
            self.assertTrue(path.exists())
            self._assert_daemon_answers(path)

    def test_a_daemon_that_names_no_version_is_reported_as_a_mismatch(
        self,
    ) -> None:
        frames = [
            {
                "type": "done",
                "code": 0,
                "system_exit": False,
                "error": "",
            }
        ]
        with _fake_http_daemon(self.home, frames):
            out, err = io.StringIO(), io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = forwarding.forward(
                    ["projects", "--json", "--home", str(self.home)]
                )
        self.assertNotEqual(code, 0)
        payload = json.loads(out.getvalue().strip())
        self.assertFalse(payload["ok"], payload)
        self.assertIn("daemon API version mismatch", payload["error"])
        self.assertIn("daemon API version mismatch", err.getvalue())

    def test_a_reply_naming_an_unsupported_version_is_not_used(self) -> None:
        frames = [
            {
                "api_version": 2,
                "type": "output",
                "stream": "stdout",
                "data": "hidden\n",
            },
            {
                "api_version": 2,
                "type": "result",
                "operation": "projects",
                "ok": True,
                "exit_code": 0,
                "result": {
                    "ok": True,
                    "kind": "projects",
                    "text": "hidden",
                    "error": "",
                },
            },
        ]
        with _fake_http_daemon(self.home, frames):
            out, err = io.StringIO(), io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = forwarding.forward(
                    ["projects", "--json", "--home", str(self.home)]
                )
        self.assertNotEqual(code, 0)
        payload = json.loads(out.getvalue().strip())
        self.assertFalse(payload["ok"], payload)
        self.assertIn("daemon API version mismatch", payload["error"])
        self.assertNotIn("hidden", out.getvalue())
        self.assertNotIn("hidden", err.getvalue())


class DaemonLifecycleContractTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.home, self.work, self.userhome = _fixture(self.root)

    def test_lifecycle_operations_stay_direct_engine_operations(self) -> None:
        for argv in (
            ["daemon", "--status", "--json", "--home", str(self.home)],
            ["daemon", "--stop", "--json", "--home", str(self.home)],
            ["daemon", "--ensure", "--json", "--home", str(self.home)],
            ["daemon", "--home", str(self.home)],
        ):
            self.assertFalse(forwarding.should_forward(argv), argv)
        for lifecycle in daemon_api.CLIENT_OPERATIONS & {"start", "stop"}:
            self.fail(f"lifecycle operation {lifecycle} is in the contract")
        for forbidden in ("daemon", "start", "stop", "daemon-status"):
            self.assertNotIn(forbidden, daemon_api.OPERATIONS)
        with self.assertRaises(daemon_api.ApiError) as raised:
            daemon_api.validate_request(
                _request("daemon", {}, {"cwd": str(self.work)})
            )
        self.assertEqual(raised.exception.code, "unsupported_operation")

        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = entry.main(
                [
                    "daemon",
                    "--status",
                    "--json",
                    "--home",
                    str(self.home),
                ]
            )
        self.assertEqual(code, 0, err.getvalue())
        payload = json.loads(out.getvalue().strip())
        self.assertTrue(payload["ok"], payload)
        self.assertFalse(payload["running"])
        self.assertFalse((self.home / "daemon.log").exists())
        self.assertFalse(forwarding.endpoint_record_path(self.home).exists())

    def test_a_client_operation_starts_a_daemon_and_reuses_it(self) -> None:
        self.addCleanup(self._stop)
        status = _cli_process(
            self.home,
            self.userhome,
            ["daemon", "--status", "--json", "--home", str(self.home)],
            self.work,
        )
        self.assertEqual(status.returncode, 0, status.stderr)
        self.assertFalse(json.loads(status.stdout.strip())["running"])
        self.assertFalse((self.home / "daemon.log").exists())

        first = _cli_process(
            self.home,
            self.userhome,
            ["projects", "--json", "--home", str(self.home)],
            self.work,
        )
        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertTrue(json.loads(first.stdout.strip())["ok"])
        status = _cli_process(
            self.home,
            self.userhome,
            ["daemon", "--status", "--json", "--home", str(self.home)],
            self.work,
        )
        self.assertEqual(status.returncode, 0, status.stderr)
        running = json.loads(status.stdout.strip())
        self.assertTrue(running["running"], running)
        pid = int(running["pid"])
        self.assertGreater(pid, 0)

        second = _cli_process(
            self.home,
            self.userhome,
            ["active", "--json", "--home", str(self.home)],
            self.work,
        )
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertTrue(json.loads(second.stdout.strip())["ok"])
        status = _cli_process(
            self.home,
            self.userhome,
            ["daemon", "--status", "--json", "--home", str(self.home)],
            self.work,
        )
        self.assertEqual(int(json.loads(status.stdout.strip())["pid"]), pid)
        ensured = _cli_process(
            self.home,
            self.userhome,
            ["daemon", "--ensure", "--json", "--home", str(self.home)],
            self.work,
        )
        self.assertEqual(ensured.returncode, 0, ensured.stderr)
        ensured_payload = json.loads(ensured.stdout.strip())
        self.assertFalse(ensured_payload["started"], ensured_payload)
        self.assertEqual(int(ensured_payload["pid"]), pid)

    def _stop(self) -> None:
        try:
            _cli_process(
                self.home,
                self.userhome,
                ["daemon", "--stop", "--json", "--home", str(self.home)],
                self.work,
            )
        except (OSError, subprocess.SubprocessError):
            pass


class ContractBehaviourTest(unittest.TestCase):
    """Existing client-visible behaviour holds through the contract."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.home, self.work, self.userhome = _fixture(self.root)
        self.project = _project_id(self.home)

    def _script_env(self) -> dict[str, str]:
        return {
            **_base_env(self.home, self.userhome),
            "FORGEL_MODEL_MODE": "script",
        }

    def _project_repo(self) -> tuple[ProjectLayout, Path]:
        ledger = Ledger(self.home / "ledger.sqlite3")
        try:
            stored = ledger.get_project(self.project)
        finally:
            ledger.close()
        assert stored is not None
        layout = ProjectLayout.detect(stored["workspace"])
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
        repo = layout.repo_path("main")
        repo.mkdir(parents=True, exist_ok=True)
        (repo / "README.md").write_text("# app\n", encoding="utf-8")
        return layout, repo

    def test_a_message_reply_progress_and_proposal_arrive_through_the_contract(
        self,
    ) -> None:
        _layout, repo = self._project_repo()
        response = json.dumps(
            {
                "kind": "file_changes",
                "reply": "Change the readme.",
                "repo_id": "main",
                "files": [
                    {
                        "path": "README.md",
                        "content": "# app\n\nchanged\n",
                    }
                ],
            }
        )
        (self.home / "model-script.json").write_text(
            json.dumps({"responses": [response]}), encoding="utf-8"
        )
        environment = self._script_env()
        with _running_daemon(self.home) as path:
            frame = _request(
                "say",
                {"project": self.project, "text": "hello", "actor": "owner"},
                {
                    "cwd": str(repo),
                    "env": environment,
                    "surface": "json",
                    "stdin": {
                        "present": True,
                        "isatty": False,
                        "answerable": True,
                    },
                },
            )
            frame["request_id"] = "say-proposal"
            result, output = _exchange(path, frame)
            assert result is not None
            self.assertTrue(result["ok"], result)
            payload = result["result"]
            self.assertTrue(payload["ok"], payload)
            self.assertEqual(payload["kind"], "answer")
            self.assertTrue(payload["text"])
            self.assertEqual(payload["files"], 1)
            self.assertEqual(len(payload["proposal"]), 1)
            self.assertEqual(payload["proposal"][0]["decision"], "undecided")

            progress = [
                json.loads(data)
                for _stream, data in output
                if data.strip()
            ]
            self.assertTrue(
                any(item.get("kind") == "proposal" for item in progress),
                progress,
            )
            self.assertEqual(
                (repo / "README.md").read_text(encoding="utf-8"), "# app\n"
            )

    def test_a_key_endpoint_failure_reaches_a_failed_client_operation(
        self,
    ) -> None:
        _layout, repo = self._project_repo()
        with LocalModelEndpoint(expected_key="accepted-key") as endpoint:
            environment = {
                **self._script_env(),
                "FORGEL_MODEL_MODE": "auto",
                "FORGEL_MODEL_API_KEY": "wrong-key",
                "FORGEL_MODEL_BASE_URL": endpoint.base_url,
            }
            with _running_daemon(self.home) as path:
                result, output = _exchange(
                    path,
                    _request(
                        "plan",
                        {
                            "project": self.project,
                            "goal": "Ship the feature",
                        },
                        {
                            "cwd": str(repo),
                            "env": environment,
                            "surface": "json",
                            "stdin": {"present": False},
                        },
                    ),
                )
        assert result is not None
        rendered = (
            json.dumps(result)
            + "\n"
            + "\n".join(data for _stream, data in output)
        )
        self.assertIn("model key and endpoint pair does not work", rendered)
        self.assertIn("model.api_key", rendered)
        self.assertIn("models.base_url", rendered)
        self.assertNotIn("wrong-key", rendered)
        self.assertNotIn("model request failed after", rendered)
        self.assertGreaterEqual(len(endpoint.requests), 1)
        self.assertTrue(
            all(
                request["authorization"] == "Bearer wrong-key"
                for request in endpoint.requests
            )
        )

    def test_an_input_request_lets_a_running_operation_continue_to_its_outcome(
        self,
    ) -> None:
        _layout, repo = self._project_repo()
        response = json.dumps(
            {
                "kind": "file_changes",
                "reply": "Change the readme.",
                "repo_id": "main",
                "files": [
                    {
                        "path": "README.md",
                        "content": "# app\n\nchanged\n",
                    }
                ],
            }
        )
        (self.home / "model-script.json").write_text(
            json.dumps({"responses": [response]}), encoding="utf-8"
        )
        environment = self._script_env()
        with _running_daemon(self.home) as path:
            frame = _request(
                "say",
                {"project": self.project, "text": "hello", "actor": "owner"},
                {
                    "cwd": str(repo),
                    "env": environment,
                    "surface": "json",
                    "stdin": {
                        "present": True,
                        "isatty": False,
                        "answerable": True,
                    },
                },
            )
            frame["request_id"] = "say-decide"
            decision = json.dumps({"decision": "accept", "proposal": "p1"})
            result, _output, frames = http_support.exchange(
                path, frame, [decision + "\n"]
            )
            kinds = [str(item.get("type") or "") for item in frames]
            self.assertIn("need_stdin", kinds)
            self.assertIn("result", kinds)
            self.assertLess(
                kinds.index("need_stdin"),
                kinds.index("result"),
                "the input request arrived while the operation was running",
            )
            assert result is not None
            self.assertTrue(result["ok"], result)
            payload = result["result"]
            self.assertTrue(payload["ok"], payload)
            self.assertEqual(payload["kind"], "answer")
            self.assertEqual(payload["proposal"][0]["decision"], "accept")
            self.assertEqual(
                (repo / "README.md").read_text(encoding="utf-8"),
                "# app\n\nchanged\n",
            )

    def test_a_message_reply_arrives_through_the_contract(self) -> None:
        (self.home / "model-script.json").write_text(
            json.dumps(
                {
                    "responses": [
                        json.dumps(
                            {
                                "kind": "answer",
                                "reply": "Hello from the engine.",
                            }
                        ),
                    ]
                }
            ),
            encoding="utf-8",
        )
        environment = self._script_env()
        with _running_daemon(self.home) as path:
            frame = _request(
                "say",
                {"project": self.project, "text": "hello", "actor": "owner"},
                {
                    "cwd": str(self.work),
                    "env": environment,
                    "surface": "json",
                    "stdin": {"present": False},
                },
            )
            result, _output = _exchange(path, frame)
            assert result is not None
            self.assertTrue(result["ok"], result)
            payload = result["result"]
            self.assertTrue(payload["ok"], payload)
            self.assertEqual(payload["kind"], "answer")
            self.assertIn("Hello from the engine.", payload["text"])

    def test_a_message_and_a_client_operation_are_both_processed_once(
        self,
    ) -> None:
        (self.home / "model-script.json").write_text(
            json.dumps(
                {
                    "responses": [
                        json.dumps(
                            {
                                "kind": "answer",
                                "reply": "The request is noted.",
                            }
                        ),
                    ]
                }
            ),
            encoding="utf-8",
        )
        environment = self._script_env()
        with _running_daemon(self.home) as path:
            say = _request(
                "say",
                {"project": self.project, "text": "note this", "actor": "owner"},
                {
                    "cwd": str(self.work),
                    "env": environment,
                    "surface": "json",
                    "stdin": {"present": False},
                },
            )
            projects = _request("projects", {}, {"cwd": str(self.work)})
            results: dict[str, dict[str, Any] | None] = {}

            def call(name: str, frame: dict[str, Any]) -> None:
                results[name], _output = _exchange(path, frame)

            first = threading.Thread(
                target=call, args=("say", say), daemon=True
            )
            second = threading.Thread(
                target=call, args=("projects", projects), daemon=True
            )
            first.start()
            second.start()
            first.join(60)
            second.join(60)
            for name in ("say", "projects"):
                result = results.get(name)
                self.assertIsNotNone(result, name)
                assert result is not None
                self.assertTrue(result["ok"], result)
            history, _output = _exchange(
                path,
                _request("history", {"limit": 50}, {"cwd": str(self.work)}),
            )
            assert history is not None
            self.assertTrue(history["ok"], history)
            turns = history["result"]["history"]
            messages = [
                item
                for item in turns
                if item.get("role") == "user"
                and item.get("text") == "note this"
            ]
            self.assertEqual(len(messages), 1, turns)

    def test_selection_and_release_state_read_through_the_contract(self) -> None:
        with _running_daemon(self.home) as path:
            use, _output = _exchange(
                path,
                _request(
                    "use",
                    {"project": self.project},
                    {"cwd": str(self.work)},
                ),
            )
            assert use is not None
            self.assertTrue(use["ok"], use)
            self.assertEqual(use["result"]["project"]["id"], self.project)

            session, _output = _exchange(
                path,
                _request("session", {}, {"cwd": str(self.work)}),
            )
            assert session is not None
            self.assertTrue(session["ok"], session)
            self.assertEqual(session["result"]["project"]["id"], self.project)

            status, _output = _exchange(
                path,
                _request("status", {}, {"cwd": str(self.work)}),
            )
            assert status is not None
            self.assertTrue(status["ok"], status)
            payload = status["result"]
            self.assertEqual(payload["project"]["id"], self.project)
            self.assertIn("release", payload)
            self.assertIn("state", payload["project"])
            self.assertIn("tasks", payload["project"])

    def test_stopping_a_paused_daemon_clears_the_pause_through_the_contract(
        self,
    ) -> None:
        with _running_daemon(self.home) as path:
            pause, _output = _exchange(
                path, _request("pause", {}, {"cwd": str(self.work)})
            )
            assert pause is not None
            self.assertTrue(pause["ok"], pause)
            self.assertTrue(pause["result"]["paused"])
            resume, _output = _exchange(
                path, _request("resume", {}, {"cwd": str(self.work)})
            )
            assert resume is not None
            self.assertTrue(resume["ok"], resume)
            self.assertFalse(resume["result"]["paused"])


class DaemonServedSayOutputTest(unittest.TestCase):
    """A daemon-served say keeps its client-visible output clean."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.home, self.work, self.userhome = _fixture(self.root)
        self.project = _project_id(self.home)

    def _run(
        self,
        client: _StreamingReplyClient,
        extra: list[str],
        *,
        answerable: bool = True,
    ) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        if answerable:
            stdin_context = mock.patch("sys.stdin", io.StringIO(""))
        else:
            handle = open(os.devnull, encoding="utf-8")
            self.addCleanup(handle.close)
            stdin_context = mock.patch("sys.stdin", handle)
        with _running_daemon(self.home, client=client):
            with stdin_context, redirect_stdout(out), redirect_stderr(err):
                code = forwarding.forward(
                    [
                        "say",
                        "--text",
                        "hello",
                        "--project",
                        self.project,
                        *extra,
                        "--home",
                        str(self.home),
                    ]
                )
        return code, out.getvalue(), err.getvalue()

    def test_text_mode_prints_no_json_on_stdout(self) -> None:
        client = _StreamingReplyClient(
            "Part of the answer.", " The rest."
        )
        code, out, err = self._run(client, [])
        self.assertEqual(code, 0, out + err)
        self.assertEqual(out.strip(), "Part of the answer. The rest.")
        self.assertNotIn('"kind"', out)
        self.assertNotIn("{", out)

    def test_json_mode_prints_exactly_one_object_with_the_answer(
        self,
    ) -> None:
        for answerable in (True, False):
            with self.subTest(answerable=answerable):
                client = _StreamingReplyClient(
                    "Part of the answer.", " The rest."
                )
                code, out, err = self._run(
                    client, ["--json"], answerable=answerable
                )
                self.assertEqual(code, 0, out + err)
                lines = [
                    line for line in out.splitlines() if line.strip()
                ]
                self.assertEqual(len(lines), 1, out)
                payload = json.loads(lines[0])
                self.assertTrue(payload["ok"], payload)
                self.assertEqual(payload["kind"], "answer")
                self.assertEqual(
                    payload["text"], "Part of the answer. The rest."
                )
                self.assertNotIn('"kind": "text"', out)

    def _interrupted(
        self, client: _StreamingReplyClient, extra: list[str]
    ) -> tuple[int, str, str, dict[str, Any]]:
        out, err = io.StringIO(), io.StringIO()
        frames: list[dict[str, Any]] = []
        frames_lock = threading.Lock()
        real_send = forwarding._Sender.send

        def spy(sender: Any, item: dict[str, Any]) -> None:
            with frames_lock:
                frames.append(dict(item))
            real_send(sender, item)

        result: dict[str, Any] = {}
        interrupt_result: dict[str, Any] = {}

        def run_client() -> None:
            with mock.patch("sys.stdin", io.StringIO("")):
                with redirect_stdout(out), redirect_stderr(err):
                    result["code"] = forwarding.forward(
                        [
                            "say",
                            "--text",
                            "hello",
                            "--project",
                            self.project,
                            *extra,
                            "--home",
                            str(self.home),
                        ]
                    )

        with _running_daemon(self.home, client=client) as path:
            thread = threading.Thread(target=run_client, daemon=True)
            with mock.patch.object(forwarding._Sender, "send", spy):
                try:
                    thread.start()
                    request_id = ""
                    deadline = time.monotonic() + 20
                    while time.monotonic() < deadline:
                        with frames_lock:
                            for item in frames:
                                if (
                                    item.get("type") == "request"
                                    and item.get("operation") == "say"
                                ):
                                    request_id = str(
                                        item.get("request_id") or ""
                                    )
                        if request_id:
                            break
                        time.sleep(0.02)
                    self.assertTrue(
                        request_id,
                        (frames, out.getvalue(), err.getvalue()),
                    )
                    self.assertTrue(
                        client.first_taken.wait(10),
                        "the request never reached its first answer piece",
                    )
                    self.assertEqual(out.getvalue(), "")

                    def interrupt() -> None:
                        interrupt_result["value"], _output = _exchange(
                            path,
                            _request(
                                "interrupt",
                                {
                                    "request_id": request_id,
                                    "project": self.project,
                                },
                                {"cwd": str(self.work)},
                            ),
                        )

                    interrupt_thread = threading.Thread(
                        target=interrupt, daemon=True
                    )
                    interrupt_thread.start()
                    time.sleep(0.2)
                    if client.hold is not None:
                        client.hold.set()
                    interrupt_thread.join(30)
                    thread.join(30)
                finally:
                    if client.hold is not None:
                        client.hold.set()
                    thread.join(5)
        self.assertIn("value", interrupt_result)
        interrupt = interrupt_result["value"]
        assert interrupt is not None
        self.assertTrue(interrupt["ok"], interrupt)
        self.assertTrue(interrupt["result"]["interrupted"], interrupt)
        return int(result.get("code", 1)), out.getvalue(), err.getvalue(), interrupt

    def test_json_mode_interruption_carries_partial_in_one_object(
        self,
    ) -> None:
        hold = threading.Event()
        client = _StreamingReplyClient(
            "Part of the answer.", " The rest.", hold=hold
        )
        code, out, err, _interrupt = self._interrupted(client, ["--json"])
        self.assertEqual(code, 1, out + err)
        lines = [line for line in out.splitlines() if line.strip()]
        self.assertEqual(len(lines), 1, out)
        payload = json.loads(lines[0])
        self.assertFalse(payload["ok"], payload)
        self.assertEqual(payload["kind"], "interrupted")
        self.assertEqual(payload["text"], "Part of the answer.")
        self.assertTrue(payload["interrupted"], payload)
        self.assertEqual(payload["error"], "the request was interrupted")
        self.assertNotIn('"kind": "text"', out)
        self.assertNotIn("The rest.", out)

    def test_text_mode_interruption_stays_clean_text(self) -> None:
        hold = threading.Event()
        client = _StreamingReplyClient(
            "Part of the answer.", " The rest.", hold=hold
        )
        code, out, err, _interrupt = self._interrupted(client, [])
        self.assertEqual(code, 1, out + err)
        self.assertEqual(out.strip(), "Part of the answer.")
        self.assertNotIn('"kind"', out)
        self.assertNotIn("{", out)
        self.assertNotIn("The rest.", out)


@contextlib.contextmanager
def _fake_http_daemon(home: Path, frames: list[dict[str, Any]]):
    """A loopback listener recorded as the home's daemon interface."""

    listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    listener.bind(("127.0.0.1", 0))
    listener.listen(8)
    listener.settimeout(0.2)
    host, port = listener.getsockname()[:2]
    stop = threading.Event()

    def handle(connection: socket.socket) -> None:
        try:
            connection.settimeout(5)
            request = daemon_http.read_http_request(connection, 5)
            if request.path == daemon_http.HANDSHAKE_PATH:
                daemon_http.send_json(
                    connection,
                    200,
                    {
                        "api_version": daemon_api.API_VERSION,
                        "type": "daemon",
                        "ok": True,
                        "instance": daemon_http.home_instance(home),
                    },
                )
            else:
                daemon_http.send_frames(connection, frames)
        except Exception:  # noqa: BLE001 - a test listener stays simple
            pass
        finally:
            try:
                connection.close()
            except OSError:
                pass

    def serve() -> None:
        while not stop.is_set():
            try:
                connection, _address = listener.accept()
            except socket.timeout:
                continue
            except OSError:
                return
            threading.Thread(
                target=handle, args=(connection,), daemon=True
            ).start()

    thread = threading.Thread(target=serve, daemon=True)
    thread.start()
    daemon_http.write_private_file(
        daemon_http.credential_path(home), "local-token\n"
    )
    daemon_http.write_private_file(
        daemon_http.endpoint_path(home),
        json.dumps({"address": host, "port": port}) + "\n",
    )
    try:
        yield (host, port)
    finally:
        stop.set()
        try:
            listener.close()
        except OSError:
            pass
        thread.join(2)
        for path in daemon_http.local_access_paths(home):
            try:
                path.unlink()
            except OSError:
                pass


def _long_home(root: Path) -> Path:
    """A fresh engine home with a long path."""

    home = root
    while len(str(home / "daemon.endpoint")) <= 160:
        home = home / "engine-home-path-segment"
    home.mkdir(parents=True, exist_ok=True)
    return home


class EndpointRuleTest(unittest.TestCase):
    """A client locates and trusts the local HTTP interface from the rule alone."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)

    def _stop(self, home: Path, work: Path, userhome: Path) -> None:
        try:
            _cli_process(
                home,
                userhome,
                ["daemon", "--stop", "--json", "--home", str(home)],
                work,
                timeout=60,
            )
        except (OSError, subprocess.SubprocessError):
            pass

    def test_the_local_http_endpoint_is_used_and_stays_private(self) -> None:
        home, _work, _userhome = _fixture(self.root / "standard")
        with _running_daemon(home) as path:
            record = forwarding.endpoint_record_path(home)
            self.assertEqual(path, record)
            self.assertTrue(record.exists())
            self.assertFalse((home / "daemon.sock").exists())
            access = http_support.local_access(home)
            self.assertEqual(access[0], "127.0.0.1")
            self.assertTrue(0 < access[1] < 65536)
            for item in daemon_http.local_access_paths(home):
                info = os.lstat(item)
                self.assertEqual(info.st_uid, os.geteuid())
                self.assertEqual(info.st_mode & 0o077, 0)
            out, err = io.StringIO(), io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = forwarding.forward(
                    ["projects", "--json", "--home", str(home)]
                )
            self.assertEqual(code, 0, err.getvalue())
            self.assertTrue(json.loads(out.getvalue().strip())["ok"])
            self.assertTrue(record.exists())
            self.assertFalse((home / "daemon.sock").exists())

    def test_a_client_operation_starts_a_daemon_through_the_http_endpoint(
        self,
    ) -> None:
        home = _long_home(self.root / "long-path")
        work = self.root / "long-path-work"
        userhome = self.root / "long-path-userhome"
        for folder in (work, userhome):
            folder.mkdir(parents=True, exist_ok=True)
        settings = _settings(home)
        ledger = Ledger(settings.db_path)
        try:
            create_project(settings, ledger, "demo", "A demo project.")
        finally:
            ledger.close()
        self.addCleanup(self._stop, home, work, userhome)
        started = time.monotonic()
        completed = _cli_process(
            home,
            userhome,
            ["projects", "--json", "--home", str(home)],
            work,
        )
        self.assertLess(time.monotonic() - started, 20.0)
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertTrue(json.loads(completed.stdout.strip())["ok"])
        self.assertTrue(forwarding.endpoint_record_path(home).exists())
        self.assertFalse((home / "daemon.sock").exists())
        status = _cli_process(
            home,
            userhome,
            ["daemon", "--status", "--json", "--home", str(home)],
            work,
        )
        self.assertEqual(status.returncode, 0, status.stderr)
        first = json.loads(status.stdout.strip())
        self.assertTrue(first["running"], first)
        second_op = _cli_process(
            home,
            userhome,
            ["active", "--json", "--home", str(home)],
            work,
        )
        self.assertEqual(second_op.returncode, 0, second_op.stderr)
        self.assertTrue(json.loads(second_op.stdout.strip())["ok"])
        status = _cli_process(
            home,
            userhome,
            ["daemon", "--status", "--json", "--home", str(home)],
            work,
        )
        self.assertEqual(status.returncode, 0, status.stderr)
        self.assertEqual(
            int(json.loads(status.stdout.strip())["pid"]),
            int(first["pid"]),
        )
        self._stop(home, work, userhome)
        self.assertFalse(forwarding.endpoint_record_path(home).exists())
        self.assertFalse(forwarding.credential_path(home).exists())

    def _listener(self, home: Path, mode: int) -> tuple[socket.socket, int]:
        listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        listener.bind(("127.0.0.1", 0))
        listener.listen(8)
        port = int(listener.getsockname()[1])
        self.addCleanup(listener.close)
        record = json.dumps({"address": "127.0.0.1", "port": port}) + "\n"
        daemon_http.write_private_file(
            daemon_http.credential_path(home), "local-token\n"
        )
        daemon_http.write_private_file(
            daemon_http.endpoint_path(home), record
        )
        os.chmod(daemon_http.endpoint_path(home), mode)
        os.chmod(daemon_http.credential_path(home), mode)
        return listener, port

    def _received_nothing(self, listener: socket.socket) -> None:
        self.addCleanup(listener.settimeout, None)
        listener.settimeout(0.2)
        with self.assertRaises(OSError):
            listener.accept()

    def test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing(
        self,
    ) -> None:
        home = self.root / "shared" / "home"
        home.mkdir(parents=True)
        listener, _port = self._listener(home, 0o666)
        with self.assertRaises(forwarding.DaemonUnavailable) as caught:
            forwarding._connect_or_start(["projects", "--home", str(home)])
        self.assertIn("refusing to connect", str(caught.exception))
        out, err = io.StringIO(), io.StringIO()
        old_cwd = os.getcwd()
        os.chdir(self.root)
        try:
            with redirect_stdout(out), redirect_stderr(err):
                code = forwarding.forward(
                    ["projects", "--json", "--home", str(home)]
                )
        finally:
            os.chdir(old_cwd)
        self.assertEqual(code, 1)
        payload = json.loads(out.getvalue().strip())
        self.assertFalse(payload["ok"])
        self.assertIn("refusing to connect", payload["error"])
        self.assertIn("refusing to connect", err.getvalue())
        self._received_nothing(listener)
        self.assertFalse((home / "daemon.log").exists())

    def test_an_endpoint_record_owned_by_another_user_is_refused(self) -> None:
        home = self.root / "foreign-owner" / "home"
        home.mkdir(parents=True)
        listener, _port = self._listener(home, 0o600)
        with mock.patch(
            "forgel.daemon_http._current_uid",
            return_value=os.geteuid() + 1,
        ):
            with self.assertRaises(forwarding.DaemonUnavailable) as caught:
                forwarding._connect_or_start(["projects", "--home", str(home)])
        self.assertIn("not owned by the current user", str(caught.exception))
        self._received_nothing(listener)

    def test_a_stale_endpoint_record_starts_a_fresh_daemon(self) -> None:
        home, work, userhome = _fixture(self.root / "stale-record")
        stale = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        stale.bind(("127.0.0.1", 0))
        stale.listen(1)
        stale_port = int(stale.getsockname()[1])
        stale.close()
        daemon_http.write_private_file(
            daemon_http.credential_path(home), "old-token\n"
        )
        daemon_http.write_private_file(
            daemon_http.endpoint_path(home),
            json.dumps({"address": "127.0.0.1", "port": stale_port}) + "\n",
        )
        self.addCleanup(self._stop, home, work, userhome)
        code, out, err, _elapsed = self._run_forward(
            home, ["projects", "--json", "--home", str(home)]
        )
        self.assertEqual(code, 0, out + err)
        self.assertTrue(json.loads(out.strip())["ok"])
        access = http_support.local_access(home)
        self.assertNotEqual(access[2], "old-token")

    def _silent_listener(
        self, home: Path, mode: int
    ) -> tuple[socket.socket, threading.Event]:
        """A private listener that accepts and never answers as the daemon."""

        listener, _port = self._listener(home, mode)
        accepted = threading.Event()
        stop = threading.Event()

        def hold() -> None:
            listener.settimeout(5)
            try:
                connection, _address = listener.accept()
            except OSError:
                return
            accepted.set()
            try:
                stop.wait(20)
            finally:
                try:
                    connection.close()
                except OSError:
                    pass

        thread = threading.Thread(target=hold, daemon=True)
        thread.start()
        self.addCleanup(thread.join, 5)
        self.addCleanup(stop.set)
        return listener, accepted

    def _run_forward(
        self, home: Path, argv: list[str]
    ) -> tuple[int, str, str, float]:
        out, err = io.StringIO(), io.StringIO()
        started = time.monotonic()
        with redirect_stdout(out), redirect_stderr(err):
            code = forwarding.forward(argv)
        return code, out.getvalue(), err.getvalue(), time.monotonic() - started

    def test_a_trusted_listener_that_never_answers_fails_in_bounded_time(
        self,
    ) -> None:
        home = self.root / "silent" / "home"
        home.mkdir(parents=True)
        listener, accepted = self._silent_listener(home, 0o600)
        with mock.patch.object(forwarding, "REPLY_SECONDS", 0.5):
            code, out, err, elapsed = self._run_forward(
                home, ["projects", "--json", "--home", str(home)]
            )
        self.assertNotEqual(code, 0)
        self.assertLess(elapsed, 3.0)
        self.assertTrue(accepted.wait(5))
        payload = json.loads(out.strip())
        self.assertFalse(payload["ok"], payload)
        self.assertIn("did not answer", payload["error"])
        self.assertIn("refusing", payload["error"])
        self.assertIn("did not answer", err)
        self.assertTrue(forwarding.endpoint_record_path(home).exists())
        self.assertFalse((home / "daemon.log").exists())
        settings = _settings(home)
        ledger = Ledger(settings.db_path)
        try:
            self.assertFalse(
                daemon_module.daemon_status(settings, ledger)["running"]
            )
        finally:
            ledger.close()
        listener.close()

    def test_trickled_bytes_do_not_extend_the_bounded_wait(self) -> None:
        home = self.root / "trickle" / "home"
        home.mkdir(parents=True)
        listener, _port = self._listener(home, 0o600)
        stop = threading.Event()
        accepted = threading.Event()

        def trickle() -> None:
            listener.settimeout(5)
            try:
                connection, _address = listener.accept()
            except OSError:
                return
            accepted.set()
            try:
                while not stop.is_set():
                    connection.sendall(b" ")
                    if stop.wait(0.05):
                        break
            except OSError:
                pass
            finally:
                try:
                    connection.close()
                except OSError:
                    pass

        thread = threading.Thread(target=trickle, daemon=True)
        thread.start()
        self.addCleanup(thread.join, 5)
        self.addCleanup(stop.set)
        try:
            with mock.patch.object(forwarding, "REPLY_SECONDS", 0.5):
                code, out, err, elapsed = self._run_forward(
                    home, ["projects", "--json", "--home", str(home)]
                )
        finally:
            stop.set()
        self.assertNotEqual(code, 0)
        self.assertTrue(accepted.wait(5))
        self.assertLess(elapsed, 3.0)
        payload = json.loads(out.strip())
        self.assertFalse(payload["ok"], payload)
        self.assertIn("did not answer", payload["error"])
        self.assertIn("did not answer", err)
        self.assertFalse((home / "daemon.log").exists())

    def test_a_forwarded_operation_refuses_an_untrusted_listener(
        self,
    ) -> None:
        home = self.root / "untrusted" / "home"
        home.mkdir(parents=True)
        os.chmod(home, 0o755)
        listener, _port = self._listener(home, 0o666)
        code, out, err, elapsed = self._run_forward(
            home, ["projects", "--json", "--home", str(home)]
        )
        self.assertNotEqual(code, 0)
        self.assertLess(elapsed, 5.0)
        payload = json.loads(out.strip())
        self.assertFalse(payload["ok"], payload)
        self.assertIn("refusing to connect", payload["error"])
        self.assertIn("refusing to connect", err)
        self._received_nothing(listener)
        self.assertFalse((home / "daemon.log").exists())
        settings = _settings(home)
        ledger = Ledger(settings.db_path)
        try:
            self.assertFalse(
                daemon_module.daemon_status(settings, ledger)["running"]
            )
        finally:
            ledger.close()

    def test_a_credential_not_private_to_the_user_is_refused(self) -> None:
        home = self.root / "shared-credential" / "home"
        home.mkdir(parents=True)
        listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        listener.bind(("127.0.0.1", 0))
        listener.listen(8)
        self.addCleanup(listener.close)
        port = int(listener.getsockname()[1])
        daemon_http.write_private_file(
            daemon_http.endpoint_path(home),
            json.dumps({"address": "127.0.0.1", "port": port}) + "\n",
        )
        daemon_http.write_private_file(
            daemon_http.credential_path(home), "local-token\n"
        )
        os.chmod(daemon_http.credential_path(home), 0o644)
        code, out, err, elapsed = self._run_forward(
            home, ["projects", "--json", "--home", str(home)]
        )
        self.assertNotEqual(code, 0)
        self.assertLess(elapsed, 5.0)
        payload = json.loads(out.strip())
        self.assertFalse(payload["ok"], payload)
        self.assertIn("refusing to connect", payload["error"])
        self.assertIn("refusing to connect", err)
        self._received_nothing(listener)

    def test_a_listener_that_is_not_the_daemon_is_refused_without_a_start(
        self,
    ) -> None:
        home = self.root / "not-daemon" / "home"
        home.mkdir(parents=True)
        listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        listener.bind(("127.0.0.1", 0))
        listener.listen(8)
        self.addCleanup(listener.close)
        port = int(listener.getsockname()[1])
        daemon_http.write_private_file(
            daemon_http.credential_path(home), "local-token\n"
        )
        daemon_http.write_private_file(
            daemon_http.endpoint_path(home),
            json.dumps({"address": "127.0.0.1", "port": port}) + "\n",
        )

        stop = threading.Event()
        self.addCleanup(listener.settimeout, 0.2)

        def not_daemon() -> None:
            listener.settimeout(0.2)

            def handle(connection: socket.socket) -> None:
                try:
                    connection.settimeout(5)
                    daemon_http.read_http_request(connection, 5)
                    daemon_http.send_json(
                        connection, 200, {"hello": "world"}
                    )
                except Exception:  # noqa: BLE001 - a test listener stays simple
                    pass
                finally:
                    connection.close()

            while not stop.is_set():
                try:
                    connection, _address = listener.accept()
                except socket.timeout:
                    continue
                except OSError:
                    return
                threading.Thread(
                    target=handle, args=(connection,), daemon=True
                ).start()

        thread = threading.Thread(target=not_daemon, daemon=True)
        thread.start()
        self.addCleanup(thread.join, 5)
        self.addCleanup(stop.set)
        code, out, err, elapsed = self._run_forward(
            home, ["projects", "--json", "--home", str(home)]
        )
        self.assertNotEqual(code, 0)
        self.assertLess(elapsed, 5.0)
        payload = json.loads(out.strip())
        self.assertFalse(payload["ok"], payload)
        self.assertIn("does not answer as the daemon", payload["error"])
        self.assertIn("does not answer as the daemon", err)
        self.assertFalse((home / "daemon.log").exists())

    def test_a_long_operation_of_a_real_daemon_is_not_cut_short(self) -> None:
        home, work, userhome = _fixture(self.root / "long-operation")
        self.addCleanup(self._stop, home, work, userhome)
        from forgel import entry as entry_module

        real_execute = entry_module.execute

        def slow_execute(argv: list[str]) -> int:
            time.sleep(0.6)
            return real_execute(argv)

        with _running_daemon(home):
            with mock.patch.object(forwarding, "REPLY_SECONDS", 0.2):
                with mock.patch(
                    "forgel.entry.execute", side_effect=slow_execute
                ):
                    code, out, err, elapsed = self._run_forward(
                        home, ["projects", "--json", "--home", str(home)]
                    )
        self.assertEqual(code, 0, out + err)
        self.assertGreaterEqual(elapsed, 0.5)
        payload = json.loads(out.strip())
        self.assertTrue(payload["ok"], payload)
        self.assertEqual(payload["kind"], "projects")

    def test_a_server_that_cannot_keep_its_credential_private_is_not_exposed(
        self,
    ) -> None:
        home = self.root / "chmod" / "home"
        home.mkdir(parents=True)

        def refuse_chmod(_path: Any, _mode: int) -> None:
            raise PermissionError("chmod refused")

        with mock.patch(
            "forgel.daemon_http.os.chmod", side_effect=refuse_chmod
        ):
            with self.assertRaises(OSError) as caught:
                forwarding.DaemonRequestServer(
                    home, lambda _message: None
                )
        self.assertIn("could not be kept private", str(caught.exception))
        self.assertFalse(forwarding.endpoint_record_path(home).exists())
        self.assertFalse(forwarding.credential_path(home).exists())


class HttpLocalAccessTest(unittest.TestCase):
    """Automatic per-user local access over the loopback HTTP interface."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.home, self.work, self.userhome = _fixture(self.root)
        self.project = _project_id(self.home)

    def _add_frame(self, title: str) -> dict[str, Any]:
        return _request(
            "task",
            {
                "project": self.project,
                "action": "add",
                "title": title,
                "requirements": ["The task exists"],
                "acceptance": ["The task is listed"],
                "actor": "owner",
            },
            {"cwd": str(self.work)},
        )

    def test_a_request_without_a_valid_credential_is_refused_and_changes_nothing(
        self,
    ) -> None:
        other_home = self.root / "other-home"
        other_home.mkdir()
        daemon_http.write_private_file(
            daemon_http.credential_path(other_home),
            "credential-of-another-home\n",
        )
        foreign_token = "credential-of-another-home"
        with _running_daemon(self.home) as path:
            frame = self._add_frame("refused-task")
            wrong = "not-the-issued-credential"
            for label, token, headers in (
                (
                    "no credential",
                    None,
                    {daemon_http.VERSION_HEADER: str(daemon_api.API_VERSION)},
                ),
                ("wrong credential", wrong, None),
                ("foreign credential", foreign_token, None),
            ):
                with self.subTest(label=label):
                    connection = http_support.open_operation(
                        path,
                        frame,
                        token=token,
                        headers=headers,
                    )
                    status, payload = http_support.response_json(connection)
                    self.assertEqual(status, 401, payload)
                    self.assertEqual(payload["type"], "error")
                    self.assertFalse(payload["ok"])
                    self.assertEqual(payload["error"]["code"], "unauthorized")
                    self.assertTrue(payload["error"]["message"])
                    for secret in (wrong, foreign_token):
                        self.assertNotIn(secret, json.dumps(payload))
            tasks_result, _task_frames = http_support.exchange_result(
                path, _request("tasks", {"project": self.project})
            )
            assert tasks_result is not None
            self.assertTrue(tasks_result["ok"], tasks_result)
            titles = [
                str(item.get("title") or "")
                for item in tasks_result["result"]["tasks"]
            ]
            self.assertNotIn("refused-task", titles)

            accepted, _frames = http_support.exchange_result(
                path, self._add_frame("accepted-task")
            )
            assert accepted is not None
            self.assertTrue(accepted["ok"], accepted)
            after, _frames = http_support.exchange_result(
                path, _request("tasks", {"project": self.project})
            )
            assert after is not None
            titles = [
                str(item.get("title") or "")
                for item in after["result"]["tasks"]
            ]
            self.assertIn("accepted-task", titles)

    def test_a_non_loopback_recorded_address_is_refused(self) -> None:
        daemon_http.write_private_file(
            daemon_http.credential_path(self.home), "local-token\n"
        )
        daemon_http.write_private_file(
            daemon_http.endpoint_path(self.home),
            json.dumps({"address": "192.0.2.1", "port": 8080}) + "\n",
        )
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = forwarding.forward(
                ["projects", "--json", "--home", str(self.home)]
            )
        self.assertNotEqual(code, 0)
        payload = json.loads(out.getvalue().strip())
        self.assertFalse(payload["ok"])
        self.assertIn("non-loopback", payload["error"])
        self.assertIn("refusing to connect", payload["error"])
        self.assertFalse((self.home / "daemon.log").exists())

    def test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one(
        self,
    ) -> None:
        listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        listener.bind(("127.0.0.1", 0))
        listener.listen(8)
        self.addCleanup(listener.close)
        port = int(listener.getsockname()[1])
        daemon_http.write_private_file(
            daemon_http.credential_path(self.home), "local-token\n"
        )
        daemon_http.write_private_file(
            daemon_http.endpoint_path(self.home),
            json.dumps({"address": "127.0.0.1", "port": port}) + "\n",
        )
        stop = threading.Event()
        seen: list[daemon_http.HttpRequest] = []
        seen_lock = threading.Lock()

        def serve() -> None:
            listener.settimeout(0.2)

            def handle(connection: socket.socket) -> None:
                try:
                    connection.settimeout(5)
                    request = daemon_http.read_http_request(connection, 5)
                    with seen_lock:
                        seen.append(request)
                    daemon_http.send_json(
                        connection,
                        200,
                        {
                            "api_version": daemon_api.API_VERSION,
                            "type": "daemon",
                            "ok": True,
                            "instance": "another-engine-home",
                        },
                    )
                except Exception:  # noqa: BLE001 - a test listener stays simple
                    pass
                finally:
                    connection.close()

            while not stop.is_set():
                try:
                    connection, _address = listener.accept()
                except socket.timeout:
                    continue
                except OSError:
                    return
                threading.Thread(
                    target=handle, args=(connection,), daemon=True
                ).start()

        thread = threading.Thread(target=serve, daemon=True)
        thread.start()
        self.addCleanup(thread.join, 5)
        self.addCleanup(stop.set)
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = forwarding.forward(
                ["projects", "--json", "--home", str(self.home)]
            )
        self.assertNotEqual(code, 0)
        payload = json.loads(out.getvalue().strip())
        self.assertFalse(payload["ok"], payload)
        self.assertIn("does not answer as the daemon", payload["error"])
        with seen_lock:
            self.assertTrue(seen)
            self.assertEqual(
                [request.path for request in seen],
                [daemon_http.HANDSHAKE_PATH],
            )
            self.assertTrue(
                all(
                    request.header(daemon_http.AUTH_HEADER) is None
                    for request in seen
                )
            )

    def test_the_daemon_listens_only_on_the_loopback_interface(self) -> None:
        server = forwarding.DaemonRequestServer(
            self.home, lambda _message: None
        )
        self.addCleanup(server.close)
        self.assertIn(server.address, {"127.0.0.1", "::1"})
        self.assertEqual(server._listener.getsockname()[0], "127.0.0.1")
        record = json.loads(
            forwarding.endpoint_record_path(self.home).read_text(
                encoding="utf-8"
            )
        )
        self.assertEqual(record["address"], "127.0.0.1")
        self.assertEqual(int(record["port"]), server.port)
        self.assertFalse((self.home / "daemon.sock").exists())

    def test_the_daemon_serves_with_no_third_party_runtime_library(self) -> None:
        script = (
            "import json, sys, threading\n"
            "from pathlib import Path\n"
            "from forgel import daemon_api, forwarding\n"
            "from forgel.config import Settings\n"
            "from forgel.ledger import Ledger\n"
            "from forgel.projects import create_project\n"
            "from tests import http_support\n"
            "home = Path(sys.argv[1])\n"
            "settings = Settings(\n"
            "    home=home,\n"
            "    registry_path=Path(sys.argv[2]),\n"
            "    templates_path=Path(sys.argv[3]),\n"
            "    jurisdiction_path=Path(sys.argv[4]),\n"
            ")\n"
            "ledger = Ledger(settings.db_path)\n"
            "create_project(settings, ledger, 'demo', 'A demo project.')\n"
            "server = forwarding.DaemonRequestServer(home, lambda m: None)\n"
            "stop = threading.Event()\n"
            "def loop():\n"
            "    while not stop.is_set():\n"
            "        server.serve_pending()\n"
            "        server.wait(0.02)\n"
            "thread = threading.Thread(target=loop, daemon=True)\n"
            "thread.start()\n"
            "result, frames = http_support.exchange_result(\n"
            "    home,\n"
            "    {\n"
            "        'api_version': daemon_api.API_VERSION,\n"
            "        'operation': 'projects',\n"
            "        'params': {},\n"
            "        'context': {'cwd': str(home)},\n"
            "    },\n"
            ")\n"
            "print(json.dumps({\n"
            "    'ok': bool(result and result.get('ok')),\n"
            "    'kind': str(((result or {}).get('result') or {}).get('kind') or ''),\n"
            "}))\n"
            "stop.set()\n"
            "thread.join(5)\n"
            "server.close()\n"
            "ledger.close()\n"
        )
        environment = {
            **os.environ,
            "PYTHONPATH": os.pathsep.join(
                [str(REPO_ROOT), str(SRC_ROOT)]
            ),
        }
        completed = subprocess.run(
            [
                sys.executable,
                "-S",
                "-c",
                script,
                str(self.home),
                str(REPO_ROOT / "registry" / "recipes.json"),
                str(SRC_ROOT / "forgel" / "templates"),
                str(REPO_ROOT / "jurisdiction"),
            ],
            cwd=str(REPO_ROOT),
            env=environment,
            capture_output=True,
            text=True,
            timeout=60,
        )
        self.assertEqual(
            completed.returncode,
            0,
            completed.stdout + completed.stderr,
        )
        payload = json.loads(completed.stdout.strip().splitlines()[-1])
        self.assertTrue(payload["ok"], payload)
        self.assertEqual(payload["kind"], "projects")


    def test_a_gone_peer_ends_the_wait_for_answer_input(self) -> None:
        listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        listener.bind(("127.0.0.1", 0))
        listener.listen(1)
        self.addCleanup(listener.close)
        address, port = listener.getsockname()[:2]
        client = daemon_http.connect_tcp(address, port, timeout=5)
        assert client is not None
        self.addCleanup(client.close)
        listener.settimeout(5)
        server, _peer = listener.accept()
        channel = daemon_http.RequestInput()
        reply = daemon_http.HttpReply(server, on_finish=channel.close)
        self.addCleanup(reply.abort)
        reader = daemon_http.HttpResponseReader(client, time.monotonic() + 5)
        self.assertEqual(reader.status, 200)
        reply.send_frame(
            {"api_version": daemon_api.API_VERSION, "type": "need_stdin"}
        )
        line = reader.read_line()
        assert line is not None
        self.assertEqual(json.loads(line.decode("utf-8"))["type"], "need_stdin")

        box: dict[str, Any] = {}

        def wait_for_input() -> None:
            started = time.monotonic()
            box["frame"] = channel.read(deadline=time.monotonic() + 15)
            box["waited"] = time.monotonic() - started

        waiter = threading.Thread(target=wait_for_input, daemon=True)
        waiter.start()
        time.sleep(0.2)
        self.assertTrue(waiter.is_alive(), "the operation waits for input")
        client.close()
        waiter.join(10)
        self.assertFalse(waiter.is_alive(), "a gone client ends the input wait")
        self.assertIsNone(box.get("frame"))
        self.assertLess(float(box.get("waited", 15)), 5.0)

    def test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon(
        self,
    ) -> None:
        environment = _base_env(self.home, self.userhome)
        with _running_daemon(self.home) as path:
            frame = _request(
                "command",
                {"argv": ["secret", "set", "PROMPTED_KEY"]},
                {
                    "cwd": str(self.work),
                    "env": environment,
                    "surface": "json",
                    "stdin": {
                        "present": True,
                        "isatty": False,
                        "answerable": True,
                    },
                },
            )
            frame["request_id"] = "waiting-for-a-secret"
            connection = http_support.open_operation(path, frame, timeout=15)
            try:
                connection.settimeout(15)
                reader = daemon_http.HttpResponseReader(connection)
                self.assertEqual(reader.status, 200)
                kinds: list[str] = []
                while True:
                    line = reader.read_line()
                    self.assertIsNotNone(line, "the operation asks for input")
                    if not line.strip():
                        continue
                    reply = json.loads(line.decode("utf-8"))
                    kinds.append(str(reply.get("type") or ""))
                    if reply.get("type") == "need_stdin":
                        break
                self.assertIn("need_stdin", kinds)
            finally:
                connection.close()
            started = time.monotonic()
            result, _frames = http_support.exchange_result(
                path, _request("projects", {}), timeout=10
            )
            self.assertLess(time.monotonic() - started, 10.0)
            assert result is not None
            self.assertTrue(result["ok"], result)
        self.assertFalse(
            secret_store.secrets_path(self.home).exists(),
            "the abandoned prompt stored no secret",
        )


class ContractSchemaTest(unittest.TestCase):
    """The contract module defines every base operation the client offers."""

    def test_every_base_client_operation_is_in_the_contract(self) -> None:
        # Interruption and the runtime settings operations have no engine
        # command surface: the daemon serves them itself.
        expected = (
            ((client.CLIENT_COMMANDS - {"live"})
             | (client.JSON_COMMANDS - {"daemon"}))
            | {"interrupt"}
            | daemon_api.SETTINGS_OPERATIONS
        )
        self.assertEqual(set(daemon_api.CLIENT_OPERATIONS), expected)
        for operation in daemon_api.CLIENT_OPERATIONS:
            self.assertIn(operation, daemon_api.OPERATIONS)
        self.assertIn(daemon_api.COMMAND_OPERATION, daemon_api.OPERATIONS)

    def test_the_contract_version_is_one(self) -> None:
        self.assertEqual(daemon_api.API_VERSION, 1)
        self.assertEqual(daemon_api.SUPPORTED_VERSIONS, (1,))

    def test_a_structured_request_round_trips_a_command_line(self) -> None:
        argv = [
            "task",
            "add",
            "--project",
            "demo-project",
            "--title",
            "A change",
            "--require",
            "It works",
            "--accept",
            "It runs",
            "--constraint",
            "No new dependency",
            "--repo",
            "main",
            "--test-command",
            "python -m unittest",
            "--json",
            "--home",
            "/tmp/home",
        ]
        frame = daemon_api.request_from_argv(
            argv,
            cwd="/tmp/work",
            env={"FORGEL_HOME": "/tmp/home"},
            surface="json",
            stdin={"present": False, "isatty": False, "answerable": True},
        )
        self.assertEqual(frame["operation"], "task")
        self.assertEqual(
            set(frame["params"]),
            {
                "project",
                "action",
                "actor",
                "title",
                "requirements",
                "acceptance",
                "constraints",
                "repo",
                "test_command",
            },
        )
        rebuilt = daemon_api.argv_for_operation(
            frame["operation"],
            frame["params"],
            frame["context"],
            "/tmp/home",
        )
        expected = vars(client.build_parser().parse_args(rebuilt))
        expected.pop("func", None)
        self.assertEqual(expected["action"], "add")
        self.assertEqual(expected["require"], ["It works"])
        self.assertEqual(expected["accept"], ["It runs"])
        self.assertEqual(expected["constraint"], ["No new dependency"])
        self.assertEqual(expected["test_command"], "python -m unittest")
        self.assertEqual(expected["project_flag"], "demo-project")
        self.assertTrue(expected["json"])


if __name__ == "__main__":
    unittest.main()
