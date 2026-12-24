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
import hashlib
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
    entry,
    forwarding,
)
from forgel.config import Settings
from forgel.daemon import run_daemon
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.program_manifest import set_entries
from forgel.projects import create_project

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
        path = forwarding.socket_path(home)
        while time.monotonic() < deadline:
            path = forwarding.socket_path(home)
            if path.exists():
                break
            time.sleep(0.02)
        try:
            path = forwarding.socket_path(home)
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
    """Send one frame and collect the output frames and terminal result."""

    connection = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    connection.settimeout(60)
    connection.connect(str(path))
    try:
        line = (
            frame
            if isinstance(frame, str)
            else json.dumps(frame, ensure_ascii=False)
        )
        connection.sendall((line + "\n").encode("utf-8"))
        reader = forwarding.FrameReader(connection)
        output: list[tuple[str, str]] = []
        result: dict[str, Any] | None = None
        while True:
            try:
                reply = reader.read()
            except ValueError:
                break
            if not isinstance(reply, dict):
                break
            kind = reply.get("type")
            if kind == "output":
                output.append(
                    (str(reply.get("stream") or ""), str(reply.get("data") or ""))
                )
            elif kind == "need_stdin":
                for item in stdin_lines or []:
                    connection.sendall(
                        (
                            json.dumps({"type": "stdin", "data": item})
                            + "\n"
                        ).encode("utf-8")
                    )
                connection.sendall(
                    (json.dumps({"type": "stdin_eof"}) + "\n").encode("utf-8")
                )
            elif kind == "result":
                result = reply
                break
        return result, output
    finally:
        connection.close()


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

    def test_an_unsupported_or_malformed_request_is_structured(
        self,
    ) -> None:
        with _running_daemon(self.home) as path:
            cases = [
                ("{not json\n", "malformed_request"),
                ("[1, 2]\n", "malformed_request"),
                (
                    json.dumps(
                        {"api_version": 1, "type": "request", "params": {}}
                    )
                    + "\n",
                    "malformed_request",
                ),
                (
                    json.dumps(
                        {
                            "api_version": 1,
                            "type": "response",
                            "operation": "projects",
                        }
                    )
                    + "\n",
                    "malformed_request",
                ),
                (
                    json.dumps(
                        {
                            "api_version": 1,
                            "type": "request",
                            "operation": "projects",
                            "params": ["blue"],
                        }
                    )
                    + "\n",
                    "malformed_request",
                ),
                (
                    json.dumps(
                        {
                            "api_version": 1,
                            "type": "request",
                            "operation": "launch-rockets",
                            "params": {},
                        }
                    )
                    + "\n",
                    "unsupported_operation",
                ),
                (
                    json.dumps(
                        _request("projects", {"colour": "blue"})
                    )
                    + "\n",
                    "invalid_params",
                ),
                (
                    json.dumps(_request("projects", {"session": 7})) + "\n",
                    "invalid_params",
                ),
                (
                    json.dumps(
                        _request(
                            "projects", {}, {"unknown_context": True}
                        )
                    )
                    + "\n",
                    "invalid_params",
                ),
            ]
            for line, code in cases:
                with self.subTest(code=code, line=line.strip()[:40]):
                    result, _output = _exchange(path, line)
                    self.assertIsNotNone(result, line)
                    assert result is not None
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

            absent = _request("projects", {}, {"cwd": str(self.work)})
            del absent["api_version"]
            result, _output = _exchange(path, absent)
            assert result is not None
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
        path = forwarding.socket_path(self.home)
        server = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        server.bind(str(path))
        os.chmod(path, 0o600)
        server.listen(1)

        def legacy() -> None:
            connection, _address = server.accept()
            try:
                forwarding.FrameReader(connection).read()
                connection.sendall(
                    (
                        json.dumps(
                            {
                                "type": "done",
                                "code": 0,
                                "system_exit": False,
                                "error": "",
                            }
                        )
                        + "\n"
                    ).encode("utf-8")
                )
            finally:
                connection.close()

        thread = threading.Thread(target=legacy, daemon=True)
        thread.start()
        try:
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
        finally:
            thread.join(5)
            server.close()
            try:
                path.unlink()
            except OSError:
                pass

    def test_a_reply_naming_an_unsupported_version_is_not_used(self) -> None:
        path = forwarding.socket_path(self.home)
        server = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        server.bind(str(path))
        os.chmod(path, 0o600)
        server.listen(1)

        def wrong_version() -> None:
            connection, _address = server.accept()
            try:
                forwarding.FrameReader(connection).read()
                reply = {
                    "api_version": 2,
                    "type": "output",
                    "stream": "stdout",
                    "data": "hidden\n",
                }
                connection.sendall(
                    (json.dumps(reply) + "\n").encode("utf-8")
                )
                reply = {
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
                }
                connection.sendall(
                    (json.dumps(reply) + "\n").encode("utf-8")
                )
            except OSError:
                pass
            finally:
                connection.close()

        thread = threading.Thread(target=wrong_version, daemon=True)
        thread.start()
        try:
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
        finally:
            thread.join(5)
            server.close()
            try:
                path.unlink()
            except OSError:
                pass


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
        self.assertFalse(forwarding.socket_path(self.home).exists())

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


def _long_home(root: Path) -> Path:
    """An engine home whose standard endpoint cannot be bound."""

    home = root
    while len(str(home / "daemon.sock")) <= 160:
        home = home / "engine-home-path-segment"
    home.mkdir(parents=True, exist_ok=True)
    return home


def _documented_alternate(home: Path) -> Path:
    """The alternate endpoint exactly as the contract derives it."""

    resolved = home.resolve()
    digest = hashlib.sha256(str(resolved).encode("utf-8")).hexdigest()[:24]
    return Path(tempfile.gettempdir()) / f"forgel-{digest}.sock"


class EndpointRuleTest(unittest.TestCase):
    """A client locates the daemon endpoint from the documented rule alone."""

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

    def test_the_standard_endpoint_is_used_when_it_is_directly_usable(
        self,
    ) -> None:
        home, _work, _userhome = _fixture(self.root / "standard")
        standard, alternate = forwarding.socket_paths(home)
        self.assertEqual(standard, home.resolve() / "daemon.sock")
        self.assertEqual(alternate, _documented_alternate(home))
        with _running_daemon(home) as path:
            self.assertEqual(path, standard)
            self.assertTrue(standard.exists())
            self.assertFalse(alternate.exists())
            out, err = io.StringIO(), io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = forwarding.forward(
                    ["projects", "--json", "--home", str(home)]
                )
            self.assertEqual(code, 0, err.getvalue())
            self.assertTrue(json.loads(out.getvalue().strip())["ok"])
            self.assertTrue(standard.exists())
            self.assertFalse(alternate.exists())

    def test_the_alternate_endpoint_is_used_when_the_standard_is_not_usable(
        self,
    ) -> None:
        home = _long_home(self.root / "alternate")
        work = self.root / "alternate-work"
        userhome = self.root / "alternate-userhome"
        for folder in (work, userhome):
            folder.mkdir(parents=True, exist_ok=True)
        settings = _settings(home)
        ledger = Ledger(settings.db_path)
        try:
            create_project(settings, ledger, "demo", "A demo project.")
        finally:
            ledger.close()
        standard, alternate = forwarding.socket_paths(home)
        self.assertEqual(alternate, _documented_alternate(home))
        with _running_daemon(home) as path:
            self.assertEqual(path, alternate)
            self.assertFalse(standard.exists())
            self.assertTrue(alternate.exists())
            out, err = io.StringIO(), io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = forwarding.forward(
                    ["projects", "--json", "--home", str(home)]
                )
            self.assertEqual(code, 0, err.getvalue())
            self.assertTrue(json.loads(out.getvalue().strip())["ok"])

    def test_a_client_operation_starts_a_daemon_on_the_alternate_endpoint(
        self,
    ) -> None:
        home = _long_home(self.root / "alternate-auto")
        work = self.root / "alternate-auto-work"
        userhome = self.root / "alternate-auto-userhome"
        for folder in (work, userhome):
            folder.mkdir(parents=True, exist_ok=True)
        settings = _settings(home)
        ledger = Ledger(settings.db_path)
        try:
            create_project(settings, ledger, "demo", "A demo project.")
        finally:
            ledger.close()
        standard, alternate = forwarding.socket_paths(home)
        self.assertEqual(alternate, _documented_alternate(home))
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
        self.assertFalse(standard.exists())
        self.assertTrue(alternate.exists())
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
        self.assertFalse(alternate.exists())

    def _listener(self, path: Path, mode: int) -> socket.socket:
        path.parent.mkdir(parents=True, exist_ok=True)
        listener = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        try:
            listener.bind(str(path))
        except OSError:
            listener.close()
            raise
        os.chmod(path, mode)
        listener.listen(8)
        self.addCleanup(listener.close)
        self.addCleanup(lambda: path.unlink(missing_ok=True))
        return listener

    def _received_nothing(self, listener: socket.socket) -> None:
        self.addCleanup(listener.settimeout, None)
        listener.settimeout(0.2)
        with self.assertRaises(OSError):
            listener.accept()

    def test_a_socket_not_private_to_the_user_is_refused_and_receives_nothing(
        self,
    ) -> None:
        home = self.root / "shared-alt" / "home"
        home.mkdir(parents=True)
        shared = self.root / "shared-alt" / "shared"
        shared.mkdir(mode=0o755)
        os.chmod(shared, 0o755)
        alternate = shared / "alt.sock"
        listener = self._listener(alternate, 0o666)
        with mock.patch(
            "forgel.forwarding.alternate_socket_path",
            return_value=alternate,
        ):
            with self.assertRaises(forwarding.DaemonUnavailable) as caught:
                forwarding._connect_endpoint(home)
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

    def test_a_socket_owned_by_another_user_is_refused(self) -> None:
        home = self.root / "foreign-owner" / "home"
        home.mkdir(parents=True)
        standard, _alternate = forwarding.socket_paths(home)
        listener = self._listener(standard, 0o600)
        with mock.patch(
            "forgel.forwarding._current_uid",
            return_value=os.geteuid() + 1,
        ):
            with self.assertRaises(forwarding.DaemonUnavailable) as caught:
                forwarding._connect_endpoint(home)
        self.assertIn("not owned by the current user", str(caught.exception))
        self._received_nothing(listener)

    def test_a_stale_standard_endpoint_never_falls_back_to_the_alternate(
        self,
    ) -> None:
        home = self.root / "stale-standard" / "home"
        home.mkdir(parents=True)
        standard, _alternate = forwarding.socket_paths(home)
        stale = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        stale.bind(str(standard))
        os.chmod(standard, 0o600)
        stale.close()
        self.assertTrue(standard.exists())
        alternate = self.root / "stale-standard" / "alt" / "alt.sock"
        listener = self._listener(alternate, 0o600)
        with mock.patch(
            "forgel.forwarding.alternate_socket_path",
            return_value=alternate,
        ):
            self.assertIsNone(forwarding._connect_endpoint(home))
        self._received_nothing(listener)

    def _silent_listener(
        self, path: Path, mode: int
    ) -> tuple[socket.socket, threading.Event]:
        """A trusted listener that accepts and never answers."""

        listener = self._listener(path, mode)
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
        old_cwd = os.getcwd()
        os.chdir(self.root)
        try:
            with redirect_stdout(out), redirect_stderr(err):
                code = forwarding.forward(argv)
        finally:
            os.chdir(old_cwd)
        return code, out.getvalue(), err.getvalue(), time.monotonic() - started

    def test_a_trusted_listener_that_never_answers_fails_in_bounded_time(
        self,
    ) -> None:
        home = self.root / "silent" / "home"
        home.mkdir(parents=True)
        standard, _alternate = forwarding.socket_paths(home)
        listener, accepted = self._silent_listener(standard, 0o600)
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
        self.assertTrue(standard.exists())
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
        standard, _alternate = forwarding.socket_paths(home)
        listener = self._listener(standard, 0o600)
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
        standard, _alternate = forwarding.socket_paths(home)
        listener = self._listener(standard, 0o666)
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

    def test_an_endpoint_that_cannot_be_made_private_is_not_exposed(
        self,
    ) -> None:
        home = self.root / "chmod" / "home"
        home.mkdir(parents=True)
        standard, alternate = forwarding.socket_paths(home)
        real_chmod = os.chmod

        def refuse_standard(path: Any, mode: int) -> None:
            if Path(path) == standard:
                raise PermissionError("chmod refused")
            real_chmod(path, mode)

        with mock.patch(
            "forgel.forwarding.os.chmod", side_effect=refuse_standard
        ):
            server = forwarding.DaemonRequestServer(
                home, lambda _message: None
            )
            try:
                self.assertEqual(server.path, alternate)
                self.assertFalse(standard.exists())
                self.assertTrue(alternate.exists())
            finally:
                server.close()
        self.assertFalse(standard.exists())
        self.assertFalse(alternate.exists())

        with mock.patch(
            "forgel.forwarding.os.chmod",
            side_effect=PermissionError("chmod refused"),
        ):
            with self.assertRaises(OSError):
                forwarding.DaemonRequestServer(
                    home, lambda _message: None
                )
        self.assertFalse(standard.exists())
        self.assertFalse(alternate.exists())


class ContractSchemaTest(unittest.TestCase):
    """The contract module defines every base operation the client offers."""

    def test_every_base_client_operation_is_in_the_contract(self) -> None:
        # Interruption has no engine command surface: the daemon serves it
        # itself, named by the request it stops.
        expected = (
            ((client.CLIENT_COMMANDS - {"live"})
             | (client.JSON_COMMANDS - {"daemon"}))
            | {"interrupt"}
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
