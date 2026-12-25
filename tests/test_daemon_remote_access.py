"""Revocable remote access tokens and opt-in network exposure.

The owner administers named access tokens on the machine that runs the daemon:
the secret appears once, metadata is listed afterwards and revocation takes
effect at once. Network exposure is off by default; when it is enabled the
daemon still listens only on the loopback interface, serves a request from
another machine only over a protected channel confirmed by a reverse proxy and
with an active token, and refuses every other remote request with a structured
error while trusted same-machine access keeps working without a token.
"""

from __future__ import annotations

import contextlib
import json
import os
import stat
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from typing import Any, Iterator
from unittest import mock

from forgel import (
    access_tokens,
    daemon as daemon_module,
    daemon_api,
    daemon_config,
    daemon_http,
    forwarding,
    questions,
)
from forgel.config import Settings
from forgel.daemon import run_daemon
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.projects import create_project
from tests import http_support

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = REPO_ROOT / "src"
REMOTE_ADDRESS = "203.0.113.9"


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


def _cli_process(
    home: Path,
    userhome: Path,
    argv: list[str],
    cwd: Path,
    timeout: float = 60,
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


@contextlib.contextmanager
def _running_daemon(
    home: Path, client: Any = None
) -> Iterator[tuple[Path, list[str]]]:
    """A real daemon loop serving requests; its log lines are collected."""

    settings = _settings(home)
    stop = threading.Event()
    errors: list[BaseException] = []
    log_lines: list[str] = []

    def log(message: str) -> None:
        log_lines.append(str(message))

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
                log=log,
                client=client,
            )
        except BaseException as exc:  # noqa: BLE001 - surfaced by the check
            errors.append(exc)
        finally:
            ledger.close()

    with mock.patch("forgel.daemon.run_once", side_effect=run_once):
        thread = threading.Thread(
            target=loop, name="forgel-daemon-remote-access", daemon=True
        )
        thread.start()
        path = forwarding.endpoint_record_path(home)
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            path = forwarding.endpoint_record_path(home)
            if path.exists():
                break
            time.sleep(0.02)
        try:
            if not path.exists():
                raise AssertionError("the daemon did not open its endpoint")
            yield path, log_lines
        finally:
            stop.set()
            thread.join(20)
    if errors:
        raise errors[0]


def _request(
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


def _exchange(
    path: Path,
    frame: dict[str, Any],
    *,
    headers: dict[str, str] | None = None,
    timeout: float = 30,
) -> tuple[int, Any, list[tuple[str, str]], list[dict[str, Any]]]:
    connection = http_support.open_operation(
        path, frame, headers=headers, timeout=timeout
    )
    try:
        reader = daemon_http.HttpResponseReader(connection)
        if reader.status != 200:
            body = reader.read_body()
            try:
                payload = json.loads(body.decode("utf-8"))
            except (UnicodeDecodeError, ValueError):
                payload = None
            return reader.status, payload, [], []
        frames: list[dict[str, Any]] = []
        output: list[tuple[str, str]] = []
        result: dict[str, Any] | None = None
        while True:
            line = reader.read_line()
            if line is None:
                break
            if not line.strip():
                continue
            reply = json.loads(line.decode("utf-8"))
            frames.append(reply)
            if reply.get("type") == "output":
                output.append(
                    (
                        str(reply.get("stream") or ""),
                        str(reply.get("data") or ""),
                    )
                )
            elif reply.get("type") == "result":
                result = reply
                break
        return 200, result, output, frames
    finally:
        connection.close()


def _output_text(output: list[tuple[str, str]]) -> str:
    return "".join(data for _stream, data in output)


def _local_command(
    path: Path, home: Path, *argv: str
) -> tuple[dict[str, Any] | None, str]:
    frame = _request(
        "command",
        {"argv": [*argv, "--home", str(home)]},
        {"cwd": str(home), "surface": "json"},
    )
    status, result, output, _frames = _exchange(path, frame)
    assert status == 200, (status, result)
    return result, _output_text(output)


def _create_token(path: Path, home: Path, name: str) -> str:
    result, output = _local_command(path, home, "token", "create", name)
    assert result is not None and result.get("ok"), (result, output)
    marker = "Secret (shown once): "
    for line in output.splitlines():
        if line.startswith(marker):
            return line[len(marker):].strip()
    raise AssertionError(f"no token secret in the creation outcome: {output!r}")


def _remote_headers(
    *,
    token: str | None = None,
    origin: str | None = REMOTE_ADDRESS,
    protocol: str | None = "https",
    version: Any = daemon_api.API_VERSION,
) -> dict[str, str]:
    headers = {"Content-Type": "application/json"}
    if version is not None:
        headers[daemon_http.VERSION_HEADER] = str(version)
    if token is not None:
        headers[daemon_http.AUTH_HEADER] = "Bearer " + token
    if origin is not None:
        headers["X-Forwarded-For"] = origin
    if protocol is not None:
        headers["X-Forwarded-Proto"] = protocol
    return headers


_FROM_FRAME = object()


def _remote_exchange(
    path: Path,
    frame: dict[str, Any],
    *,
    token: str | None = None,
    origin: str | None = REMOTE_ADDRESS,
    protocol: str | None = "https",
    version: Any = _FROM_FRAME,
) -> tuple[int, Any, list[tuple[str, str]], list[dict[str, Any]]]:
    if version is _FROM_FRAME:
        version = frame.get("api_version", daemon_api.API_VERSION)
    headers = _remote_headers(
        token=token, origin=origin, protocol=protocol, version=version
    )
    return _exchange(path, frame, headers=headers)


def _local_projects(path: Path) -> dict[str, Any]:
    status, result, _output, _frames = _exchange(
        path, _request("projects", {}, {"cwd": str(Path(path).parent)})
    )
    assert status == 200 and result is not None
    return result


class TokenStoreTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.home = Path(self._tmp.name) / "home"
        self.home.mkdir()

    def _home_text(self) -> str:
        chunks: list[str] = []
        for path in self.home.rglob("*"):
            if path.is_file():
                chunks.append(path.read_text(encoding="utf-8", errors="ignore"))
        return "\n".join(chunks)

    def test_a_secret_is_shown_once_and_only_metadata_is_stored(self) -> None:
        created = access_tokens.create_token(self.home, "laptop")
        secret = str(created["secret"])
        self.assertTrue(secret)
        self.assertEqual(created["name"], "laptop")
        self.assertIsNone(created["last_used_at"])

        stored = access_tokens.tokens_path(self.home)
        self.assertTrue(stored.exists())
        self.assertEqual(stat.S_IMODE(stored.stat().st_mode), 0o600)
        self.assertNotIn(secret, self._home_text())

        listed = access_tokens.list_tokens(self.home)
        self.assertEqual(len(listed), 1)
        self.assertEqual(
            set(listed[0].keys()),
            {"name", "created_at", "last_used_at"},
        )
        self.assertEqual(listed[0]["name"], "laptop")
        self.assertEqual(listed[0]["created_at"], created["created_at"])
        self.assertIsNone(listed[0]["last_used_at"])
        self.assertNotIn(secret, json.dumps(listed))

        used = access_tokens.authenticate_token(self.home, secret)
        assert used is not None
        self.assertEqual(used["name"], "laptop")
        after = access_tokens.list_tokens(self.home)[0]
        self.assertIsNotNone(after["last_used_at"])
        self.assertEqual(after["created_at"], created["created_at"])
        self.assertNotIn(secret, json.dumps(after))

    def test_duplicate_names_are_refused_and_revocation_is_immediate(self) -> None:
        first = access_tokens.create_token(self.home, "alpha")
        second = access_tokens.create_token(self.home, "beta")
        with self.assertRaises(access_tokens.AccessTokenError):
            access_tokens.create_token(self.home, "alpha")
        self.assertIsNotNone(
            access_tokens.authenticate_token(self.home, first["secret"])
        )
        self.assertIsNotNone(
            access_tokens.authenticate_token(self.home, second["secret"])
        )

        self.assertFalse(access_tokens.revoke_token(self.home, "missing"))
        self.assertTrue(access_tokens.revoke_token(self.home, "alpha"))
        self.assertIsNone(
            access_tokens.authenticate_token(self.home, first["secret"])
        )
        self.assertIsNotNone(
            access_tokens.authenticate_token(self.home, second["secret"])
        )
        names = [item["name"] for item in access_tokens.list_tokens(self.home)]
        self.assertEqual(names, ["beta"])

        recreated = access_tokens.create_token(self.home, "alpha")
        self.assertNotEqual(recreated["secret"], first["secret"])
        self.assertIsNone(
            access_tokens.authenticate_token(self.home, first["secret"])
        )
        self.assertIsNotNone(
            access_tokens.authenticate_token(self.home, recreated["secret"])
        )


class ForwardedOriginTest(unittest.TestCase):
    def test_remote_origin_and_protocol_are_read_from_standard_headers(
        self,
    ) -> None:
        self.assertFalse(daemon_http.request_from_another_machine({}))
        self.assertFalse(
            daemon_http.request_from_another_machine(
                {"x-forwarded-for": "127.0.0.1"}
            )
        )
        self.assertTrue(
            daemon_http.request_from_another_machine(
                {"x-forwarded-for": "203.0.113.9"}
            )
        )
        self.assertTrue(
            daemon_http.request_from_another_machine(
                {"forwarded": "for=203.0.113.9;proto=https"}
            )
        )
        self.assertTrue(
            daemon_http.request_from_another_machine(
                {"x-forwarded-for": "127.0.0.1, 203.0.113.9"}
            )
        )
        self.assertTrue(
            daemon_http.request_from_another_machine(
                {"x-forwarded-for": "not-an-address"}
            )
        )
        self.assertTrue(
            daemon_http.confirmed_protected_channel(
                {"x-forwarded-proto": "https"}
            )
        )
        self.assertTrue(
            daemon_http.confirmed_protected_channel(
                {"forwarded": "for=203.0.113.9;proto=https"}
            )
        )
        self.assertFalse(
            daemon_http.confirmed_protected_channel(
                {"x-forwarded-proto": "http"}
            )
        )
        self.assertFalse(daemon_http.confirmed_protected_channel({}))


class RemoteAccessTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.home, self.work, self.userhome = _fixture(self.root)
        self.project = _project_id(self.home)

    def _enable_network(self) -> None:
        daemon_config.set_value(
            self.home, "daemon.network_access", "true"
        )

    def _status_report(self) -> dict[str, Any]:
        completed = _cli_process(
            self.home,
            self.userhome,
            ["daemon", "--status", "--json", "--home", str(self.home)],
            self.work,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        return json.loads(completed.stdout.strip())

    def test_default_network_access_is_off_and_local_access_needs_no_token(
        self,
    ) -> None:
        with _running_daemon(self.home) as (path, _log):
            self.assertEqual(
                Path(daemon_http.endpoint_path(self.home)).exists(), True
            )
            endpoint = json.loads(
                Path(daemon_http.endpoint_path(self.home)).read_text(
                    encoding="utf-8"
                )
            )
            self.assertEqual(endpoint["address"], "127.0.0.1")
            status = self._status_report()
            self.assertTrue(status["running"])
            self.assertFalse(status["network_access"])
            self.assertIn("disabled", status["text"].lower())

            local = _local_projects(path)
            self.assertTrue(local["ok"])

            secret = _create_token(path, self.home, "alpha")
            self.assertTrue(_local_projects(path)["ok"])
            status, payload, _output, _frames = _remote_exchange(
                path,
                _request("projects", {}, {"cwd": str(self.work)}),
                token=secret,
            )
            self.assertEqual(status, 403, payload)
            self.assertFalse(payload["ok"])
            self.assertEqual(
                payload["error"]["code"], "remote_access_disabled"
            )

            refusal, _out, _frames, _ = _remote_exchange(
                path,
                _request(
                    "command",
                    {"argv": ["token", "create", "remote-made"]},
                    {"cwd": str(self.home), "surface": "json"},
                ),
                token=secret,
            )
            self.assertEqual(refusal, 403)
            names = [
                item["name"]
                for item in access_tokens.list_tokens(self.home)
            ]
            self.assertEqual(names, ["alpha"])

    def test_enabled_network_requires_a_confirmed_protected_channel(self) -> None:
        self._enable_network()
        with _running_daemon(self.home) as (path, _log):
            status = self._status_report()
            self.assertTrue(status["running"])
            self.assertTrue(status["network_access"])
            self.assertIn("enabled", status["text"].lower())
            secret = _create_token(path, self.home, "alpha")

            for label, protocol, token in (
                ("no confirmation with token", None, secret),
                ("no confirmation without token", None, None),
                ("plain channel with token", "http", secret),
                ("plain channel without token", "http", None),
            ):
                with self.subTest(label=label):
                    code, payload, _output, _frames = _remote_exchange(
                        path,
                        _request("projects", {}, {"cwd": str(self.work)}),
                        token=token,
                        protocol=protocol,
                    )
                    self.assertEqual(code, 403, payload)
                    self.assertFalse(payload["ok"])
                    self.assertEqual(
                        payload["error"]["code"], "unprotected_channel"
                    )
                    self.assertIn(
                        "protected channel",
                        payload["error"]["message"].lower(),
                    )

            for label, token in (
                ("no token", None),
                ("unknown token", "not-a-real-token"),
                ("wrong token", "another-wrong-token"),
            ):
                with self.subTest(label=label):
                    code, payload, _output, _frames = _remote_exchange(
                        path,
                        _request("projects", {}, {"cwd": str(self.work)}),
                        token=token,
                    )
                    self.assertEqual(code, 401, payload)
                    self.assertFalse(payload["ok"])
                    self.assertEqual(payload["error"]["code"], "unauthorized")
                    if token:
                        self.assertNotIn(token, json.dumps(payload))

            local = _local_projects(path)
            served_status, served, _output, _frames = _remote_exchange(
                path,
                _request("projects", {}, {"cwd": str(self.work)}),
                token=secret,
            )
            self.assertEqual(served_status, 200, served)
            assert served is not None
            self.assertTrue(served["ok"], served)
            self.assertEqual(served["result"], local["result"])

    def test_disabling_network_access_returns_to_local_only_on_restart(
        self,
    ) -> None:
        self._enable_network()
        with _running_daemon(self.home) as (path, _log):
            secret = _create_token(path, self.home, "alpha")
            code, result, _output, _frames = _remote_exchange(
                path,
                _request("projects", {}, {"cwd": str(self.work)}),
                token=secret,
            )
            self.assertEqual(code, 200, result)
            self.assertTrue(self._status_report()["network_access"])
            # A setting change takes effect on the next daemon start; the
            # status report names the exposure actually in force.
            daemon_config.set_value(
                self.home, "daemon.network_access", "false"
            )
            self.assertTrue(self._status_report()["network_access"])
            code, result, _output, _frames = _remote_exchange(
                path,
                _request("projects", {}, {"cwd": str(self.work)}),
                token=secret,
            )
            self.assertEqual(code, 200, result)

        with _running_daemon(self.home) as (path, _log):
            endpoint = json.loads(
                Path(daemon_http.endpoint_path(self.home)).read_text(
                    encoding="utf-8"
                )
            )
            self.assertEqual(endpoint["address"], "127.0.0.1")
            status = self._status_report()
            self.assertFalse(status["network_access"])
            self.assertIn("disabled", status["text"].lower())
            code, payload, _output, _frames = _remote_exchange(
                path,
                _request("projects", {}, {"cwd": str(self.work)}),
                token=secret,
            )
            self.assertEqual(code, 403, payload)
            self.assertEqual(
                payload["error"]["code"], "remote_access_disabled"
            )
            self.assertTrue(_local_projects(path)["ok"])

    def test_token_administration_is_refused_from_another_machine(self) -> None:
        self._enable_network()
        with _running_daemon(self.home) as (path, _log):
            secret = _create_token(path, self.home, "alpha")
            for argv in (
                ["token", "create", "remote-made"],
                ["token", "list"],
                ["token", "revoke", "alpha"],
            ):
                with self.subTest(argv=argv):
                    _code, result, _output, _frames = _remote_exchange(
                        path,
                        _request(
                            "command",
                            {"argv": argv},
                            {"cwd": str(self.home), "surface": "json"},
                        ),
                        token=secret,
                    )
                    assert result is not None
                    self.assertFalse(result["ok"])
                    self.assertEqual(
                        result["error"]["code"], "forbidden"
                    )
            names = [
                item["name"]
                for item in access_tokens.list_tokens(self.home)
            ]
            self.assertEqual(names, ["alpha"])
            self.assertIsNotNone(
                access_tokens.authenticate_token(self.home, secret)
            )

    def test_revocation_is_immediate_and_tokens_survive_restart(self) -> None:
        self._enable_network()
        with _running_daemon(self.home) as (path, _log):
            alpha = _create_token(path, self.home, "alpha")
            beta = _create_token(path, self.home, "beta")
            listed = {
                item["name"]: item
                for item in access_tokens.list_tokens(self.home)
            }
            self.assertIsNone(listed["alpha"]["last_used_at"])
            self.assertIsNone(listed["beta"]["last_used_at"])

            code, result, _output, _frames = _remote_exchange(
                path,
                _request("projects", {}, {"cwd": str(self.work)}),
                token=alpha,
            )
            self.assertEqual(code, 200, result)
            listed = {
                item["name"]: item
                for item in access_tokens.list_tokens(self.home)
            }
            used_alpha = listed["alpha"]["last_used_at"]
            self.assertIsNotNone(used_alpha)
            self.assertIsNone(listed["beta"]["last_used_at"])
            created_alpha = listed["alpha"]["created_at"]

        with _running_daemon(self.home) as (path, _log):
            listed = {
                item["name"]: item
                for item in access_tokens.list_tokens(self.home)
            }
            self.assertEqual(listed["alpha"]["created_at"], created_alpha)
            self.assertEqual(listed["alpha"]["last_used_at"], used_alpha)
            code, result, _output, _frames = _remote_exchange(
                path,
                _request("projects", {}, {"cwd": str(self.work)}),
                token=alpha,
            )
            self.assertEqual(code, 200, result)
            assert result is not None and result["ok"]
            code, result, _output, _frames = _remote_exchange(
                path,
                _request("projects", {}, {"cwd": str(self.work)}),
                token=beta,
            )
            self.assertEqual(code, 200, result)
            assert result is not None and result["ok"]

            result, output = _local_command(
                path, self.home, "token", "revoke", "alpha"
            )
            assert result is not None and result["ok"], (result, output)
            code, payload, _output, _frames = _remote_exchange(
                path,
                _request("projects", {}, {"cwd": str(self.work)}),
                token=alpha,
            )
            self.assertEqual(code, 401, payload)
            self.assertEqual(payload["error"]["code"], "unauthorized")
            code, result, _output, _frames = _remote_exchange(
                path,
                _request("projects", {}, {"cwd": str(self.work)}),
                token=beta,
            )
            self.assertEqual(code, 200, result)
            assert result is not None and result["ok"]
            self.assertTrue(_local_projects(path)["ok"])

            _local_command(path, self.home, "token", "revoke", "beta")
            self.assertTrue(_local_projects(path)["ok"])
            code, payload, _output, _frames = _remote_exchange(
                path,
                _request("projects", {}, {"cwd": str(self.work)}),
                token=beta,
            )
            self.assertEqual(code, 401, payload)

    def test_token_authenticated_requests_match_same_machine_behaviour(
        self,
    ) -> None:
        self._enable_network()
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
        environment = {
            **_base_env(self.home, self.userhome),
            "FORGEL_MODEL_MODE": "script",
        }
        with _running_daemon(self.home) as (path, _log):
            secret = _create_token(path, self.home, "alpha")

            local = _local_projects(path)
            code, remote, _output, _frames = _remote_exchange(
                path,
                _request("projects", {}, {"cwd": str(self.work)}),
                token=secret,
            )
            self.assertEqual(code, 200, remote)
            assert remote is not None
            self.assertEqual(remote["result"], local["result"])

            status_frame = _request(
                "status", {"project": self.project}, {"cwd": str(self.work)}
            )
            _local_code, local_status, _output, _frames = _exchange(
                path, status_frame
            )
            code, remote_status, _output, _frames = _remote_exchange(
                path, status_frame, token=secret
            )
            self.assertEqual(code, 200, remote_status)
            assert remote_status is not None and local_status is not None
            self.assertEqual(
                remote_status["result"], local_status["result"]
            )

            bad_version = _request(
                "projects", {}, {"cwd": str(self.work)}
            )
            bad_version["api_version"] = 2
            _local_code, local_mismatch, _output, _frames = _exchange(
                path, bad_version
            )
            code, remote_mismatch, _output, _frames = _remote_exchange(
                path, bad_version, token=secret
            )
            self.assertEqual(code, 200, remote_mismatch)
            assert remote_mismatch is not None
            assert local_mismatch is not None
            self.assertEqual(
                remote_mismatch["error"]["code"], "version_mismatch"
            )
            self.assertEqual(
                remote_mismatch["error"]["code"],
                local_mismatch["error"]["code"],
            )
            self.assertEqual(
                remote_mismatch["error"]["supported_versions"], [1]
            )

            bad_params = _request("history", {"limit": "many"})
            _local_code, local_invalid, _output, _frames = _exchange(
                path, bad_params
            )
            code, remote_invalid, _output, _frames = _remote_exchange(
                path, bad_params, token=secret
            )
            assert remote_invalid is not None and local_invalid is not None
            self.assertEqual(
                remote_invalid["error"]["code"], "invalid_params"
            )
            self.assertEqual(
                remote_invalid["error"]["message"],
                local_invalid["error"]["message"],
            )

            questions = _request(
                "questions", {"project": self.project}, {"cwd": str(self.work)}
            )
            _local_code, local_questions, _output, _frames = _exchange(
                path, questions
            )
            code, remote_questions, _output, _frames = _remote_exchange(
                path, questions, token=secret
            )
            assert (
                remote_questions is not None and local_questions is not None
            )
            self.assertEqual(
                remote_questions["result"], local_questions["result"]
            )

            interrupt = _request(
                "interrupt", {"request_id": "no-such-request"}
            )
            _local_code, local_interrupt, _output, _frames = _exchange(
                path, interrupt
            )
            code, remote_interrupt, _output, _frames = _remote_exchange(
                path, interrupt, token=secret
            )
            assert remote_interrupt is not None and local_interrupt is not None
            self.assertEqual(remote_interrupt["ok"], local_interrupt["ok"])
            self.assertEqual(
                remote_interrupt.get("error"), local_interrupt.get("error")
            )
            self.assertEqual(
                remote_interrupt.get("result"),
                local_interrupt.get("result"),
            )

            say = _request(
                "say",
                {"project": self.project, "text": "hello", "actor": "owner"},
                {
                    "cwd": str(self.work),
                    "env": environment,
                    "surface": "json",
                    "stdin": {"present": False},
                },
            )
            _local_code, local_say, _output, _frames = _exchange(path, say)
            code, remote_say, _output, _frames = _remote_exchange(
                path, say, token=secret
            )
            assert remote_say is not None and local_say is not None
            self.assertTrue(remote_say["ok"], remote_say)
            self.assertEqual(remote_say["result"], local_say["result"])

            command = _request(
                "command",
                {"argv": ["projects", "--json", "--home", str(self.home)]},
                {"cwd": str(self.work), "surface": "json"},
            )
            _local_code, local_command, local_output, _frames = _exchange(
                path, command
            )
            code, remote_command, remote_output, _frames = _remote_exchange(
                path, command, token=secret
            )
            assert remote_command is not None and local_command is not None
            self.assertEqual(remote_command["ok"], local_command["ok"])
            self.assertEqual(
                _output_text(remote_output), _output_text(local_output)
            )

    def test_a_remote_token_lists_and_answers_owner_questions(self) -> None:
        self._enable_network()
        ledger = Ledger(self.home / "ledger.sqlite3")
        try:
            stored = ledger.get_project(self.project)
        finally:
            ledger.close()
        assert stored is not None
        layout = ProjectLayout.detect(stored["workspace"])
        asked = questions.ask(
            layout,
            questions.PRODUCT,
            "Where does the data live?",
            [{"label": "Local file", "description": "One file next to it"}],
        )
        with _running_daemon(self.home) as (path, _log):
            secret = _create_token(path, self.home, "alpha")
            code, listed, _output, _frames = _remote_exchange(
                path,
                _request(
                    "questions",
                    {"project": self.project},
                    {"cwd": str(self.work)},
                ),
                token=secret,
            )
            self.assertEqual(code, 200, listed)
            assert listed is not None
            self.assertTrue(listed["ok"], listed)
            self.assertEqual(
                [item["id"] for item in listed["result"]["questions"]],
                [asked.id],
            )

            code, answered, _output, _frames = _remote_exchange(
                path,
                _request(
                    "answer",
                    {
                        "project": self.project,
                        "question_id": asked.id,
                        "options": ["Local file"],
                        "actor": "owner",
                    },
                    {"cwd": str(self.work)},
                ),
                token=secret,
            )
            self.assertEqual(code, 200, answered)
            assert answered is not None
            self.assertTrue(answered["ok"], answered)
            self.assertEqual(list(questions.pending(layout)), [])
            _code, local_list, _output, _frames = _exchange(
                path,
                _request(
                    "questions",
                    {"project": self.project},
                    {"cwd": str(self.work)},
                ),
            )
            assert local_list is not None
            self.assertEqual(local_list["result"]["questions"], [])

    def test_the_owner_manages_tokens_from_the_local_command_line(self) -> None:
        self.addCleanup(self._stop_background_daemon)
        created = _cli_process(
            self.home,
            self.userhome,
            ["token", "create", "laptop", "--home", str(self.home)],
            self.work,
        )
        self.assertEqual(created.returncode, 0, created.stderr)
        marker = "Secret (shown once): "
        secret = ""
        for line in created.stdout.splitlines():
            if line.startswith(marker):
                secret = line[len(marker):].strip()
        self.assertTrue(secret, created.stdout)
        self.assertNotIn(secret, created.stderr)

        listed = _cli_process(
            self.home,
            self.userhome,
            ["token", "list", "--json", "--home", str(self.home)],
            self.work,
        )
        self.assertEqual(listed.returncode, 0, listed.stderr)
        payload = json.loads(listed.stdout.strip())
        self.assertTrue(payload["ok"], payload)
        self.assertEqual(payload["kind"], "token")
        self.assertEqual(
            [item["name"] for item in payload["tokens"]], ["laptop"]
        )
        self.assertIsNone(payload["tokens"][0]["last_used_at"])
        self.assertNotIn(secret, listed.stdout)

        status = _cli_process(
            self.home,
            self.userhome,
            ["daemon", "--status", "--json", "--home", str(self.home)],
            self.work,
        )
        self.assertEqual(status.returncode, 0, status.stderr)
        self.assertTrue(json.loads(status.stdout.strip())["running"])

        duplicate = _cli_process(
            self.home,
            self.userhome,
            [
                "token",
                "create",
                "laptop",
                "--json",
                "--home",
                str(self.home),
            ],
            self.work,
        )
        self.assertNotEqual(duplicate.returncode, 0)
        failure = json.loads(duplicate.stdout.strip())
        self.assertFalse(failure["ok"])
        self.assertEqual(failure["kind"], "token")
        self.assertIn("already exists", failure["error"])
        self.assertIsNotNone(
            access_tokens.authenticate_token(self.home, secret)
        )

        revoked = _cli_process(
            self.home,
            self.userhome,
            ["token", "revoke", "laptop", "--home", str(self.home)],
            self.work,
        )
        self.assertEqual(revoked.returncode, 0, revoked.stderr)
        self.assertIn("revoked", revoked.stdout.lower())
        self.assertIsNone(
            access_tokens.authenticate_token(self.home, secret)
        )
        empty = _cli_process(
            self.home,
            self.userhome,
            ["token", "list", "--home", str(self.home)],
            self.work,
        )
        self.assertEqual(empty.returncode, 0, empty.stderr)
        self.assertEqual(empty.stdout.strip(), "No access tokens.")

    def _stop_background_daemon(self) -> None:
        try:
            _cli_process(
                self.home,
                self.userhome,
                ["daemon", "--stop", "--home", str(self.home)],
                self.work,
            )
        except (OSError, subprocess.SubprocessError):
            pass

    def test_remote_token_opens_the_live_work_event_stream(self) -> None:
        self._enable_network()
        with _running_daemon(self.home) as (path, _log):
            secret = _create_token(path, self.home, "alpha")
            headers = _remote_headers(token=secret)
            connection = http_support.request_socket(
                path,
                "GET",
                daemon_http.EVENTS_PATH,
                headers=headers,
                timeout=10,
            )
            try:
                reader = daemon_http.HttpResponseReader(connection)
                self.assertEqual(reader.status, 200)
                line = reader.read_line()
                self.assertIsNotNone(line)
                assert line is not None
                frame = json.loads(line.decode("utf-8"))
                self.assertEqual(frame.get("type"), "subscribed")
                self.assertTrue(frame.get("ok"))
            finally:
                connection.close()

            refused = http_support.request_socket(
                path,
                "GET",
                daemon_http.EVENTS_PATH,
                headers=_remote_headers(token=None),
                timeout=10,
            )
            try:
                reader = daemon_http.HttpResponseReader(refused)
                self.assertEqual(reader.status, 401)
            finally:
                refused.close()

    def test_a_secret_never_appears_in_records_logs_events_or_refusals(
        self,
    ) -> None:
        self._enable_network()
        with _running_daemon(self.home) as (path, log_lines):
            secret = _create_token(path, self.home, "alpha")
            _remote_exchange(
                path,
                _request("projects", {}, {"cwd": str(self.work)}),
                token=secret,
            )
            _remote_exchange(
                path,
                _request("projects", {}, {"cwd": str(self.work)}),
                token="wrong-" + secret,
            )
            _local_command(path, self.home, "token", "list")
            _local_command(path, self.home, "token", "revoke", "alpha")
            refused_code, refused, _output, _frames = _remote_exchange(
                path,
                _request("projects", {}, {"cwd": str(self.work)}),
                token=secret,
            )
            self.assertEqual(refused_code, 401)
            self.assertNotIn(secret, json.dumps(refused))
            self.assertNotIn(secret, "\n".join(log_lines))

            for root in (self.home, self.work):
                for path_item in root.rglob("*"):
                    if not path_item.is_file():
                        continue
                    text = path_item.read_text(
                        encoding="utf-8", errors="ignore"
                    )
                    self.assertNotIn(
                        secret,
                        text,
                        f"the secret appeared in {path_item}",
                    )


if __name__ == "__main__":
    unittest.main()
