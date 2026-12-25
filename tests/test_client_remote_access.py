"""Client-side remote daemon addressing over a protected channel.

These checks exercise the engine client path with an explicit remote address
and an access token supplied for one invocation: a real daemon in another
home behind a TLS-terminating reverse proxy, the unchanged same-machine path
when no remote settings are supplied, clear failures for incomplete,
malformed, unprotected, unverified, refused and unreachable remote settings,
and the rule that a remote address never starts, stops or falls back to the
local daemon and never reveals the supplied token.
"""

from __future__ import annotations

import base64
import contextlib
import json
import os
import socket
import ssl
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from typing import Any, Iterator, Mapping
from unittest import mock

from forgel import (
    access_tokens,
    daemon as daemon_module,
    daemon_config,
    daemon_http,
    forwarding,
    remote_client,
)
from forgel.config import Settings
from forgel.daemon import run_daemon
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.program_manifest import set_entries
from forgel.projects import create_project

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = REPO_ROOT / "src"
TLS_FIXTURE = REPO_ROOT / "tests" / "fixtures" / "remote_tls.json"
TOKEN = "remote-token-secret-value-1234567890"


def _settings(home: Path) -> Settings:
    return Settings(
        home=home,
        registry_path=REPO_ROOT / "registry" / "recipes.json",
        templates_path=REPO_ROOT / "src" / "forgel" / "templates",
        jurisdiction_path=REPO_ROOT / "jurisdiction",
        qa_runtime="local",
    )


def _fixture(root: Path, project_name: str) -> tuple[Path, Path, Path]:
    home = root / "home"
    work = root / "work"
    userhome = root / "userhome"
    for path in (home, work, userhome):
        path.mkdir(parents=True, exist_ok=True)
    settings = _settings(home)
    ledger = Ledger(settings.db_path)
    try:
        create_project(settings, ledger, project_name, "A test project.")
    finally:
        ledger.close()
    return home, work, userhome


def _project_id(home: Path) -> str:
    ledger = Ledger(home / "ledger.sqlite3")
    try:
        return str(ledger.list_projects()[0]["id"])
    finally:
        ledger.close()


def _base_env(
    home: Path,
    userhome: Path,
    extra: Mapping[str, str] | None = None,
) -> dict[str, str]:
    values = {
        "PATH": os.environ.get("PATH", ""),
        "HOME": str(userhome),
        "PYTHONPATH": str(SRC_ROOT),
        "FORGEL_HOME": str(home),
        "FORGEL_SANDBOX": "local",
        "FORGEL_PEAK_POLICY": "always",
        "FORGEL_PRODUCT_AGENT": "0",
        "FORGEL_TOKENIZER": "heuristic",
        "FORGEL_MODEL_API_KEY": "",
        "FORGEL_DAEMON_CONNECT": "5",
        "FORGEL_DAEMON_STOP": "10",
        "TMPDIR": tempfile.gettempdir(),
    }
    if extra:
        values.update({str(k): str(v) for k, v in extra.items()})
    return values


def _cli(
    home: Path,
    userhome: Path,
    argv: list[str],
    cwd: Path,
    *,
    extra: Mapping[str, str] | None = None,
    input_text: str = "",
    timeout: float = 40,
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "forgel", *argv],
        cwd=str(cwd),
        env=_base_env(home, userhome, extra),
        input=input_text,
        capture_output=True,
        text=True,
        timeout=timeout,
    )


@contextlib.contextmanager
def _running_daemon(home: Path) -> Iterator[list[str]]:
    settings = _settings(home)
    stop = threading.Event()
    errors: list[BaseException] = []
    logs: list[str] = []

    def log(message: str) -> None:
        logs.append(str(message))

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
                client=None,
            )
        except BaseException as exc:  # noqa: BLE001 - surfaced by the check
            errors.append(exc)
        finally:
            ledger.close()

    with mock.patch("forgel.daemon.run_once", side_effect=run_once):
        thread = threading.Thread(
            target=loop, name="forgel-remote-daemon", daemon=True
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
            if not path.exists():
                raise AssertionError("the daemon did not open its endpoint")
            yield logs
        finally:
            stop.set()
            thread.join(20)
    if errors:
        raise errors[0]


@contextlib.contextmanager
def _tls_proxy(
    backend_home: Path,
    certificate: Path,
    key: Path,
) -> Iterator[tuple[str, dict[str, Any]]]:
    address, port, _credential = daemon_http.read_local_access(
        backend_home
    ) or ("", 0, "")
    if not address:
        raise AssertionError("the backend daemon has no endpoint")
    listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    listener.bind(("127.0.0.1", 0))
    listener.listen(64)
    listener.settimeout(0.2)
    _host, proxy_port = listener.getsockname()[:2]
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(str(certificate), str(key))
    stop = threading.Event()
    lock = threading.Lock()
    records: dict[str, Any] = {
        "connections": 0,
        "handshakes": 0,
        "requests": [],
        "handshake_errors": [],
    }

    def handle(raw: socket.socket) -> None:
        raw.settimeout(5)
        with lock:
            records["connections"] += 1
        try:
            connection = context.wrap_socket(raw, server_side=True)
        except (OSError, ssl.SSLError) as exc:
            with lock:
                records["handshake_errors"].append(str(exc))
            try:
                raw.close()
            except OSError:
                pass
            return
        with lock:
            records["handshakes"] += 1
        try:
            request = daemon_http.read_http_request(connection, 10)
            with lock:
                records["requests"].append(
                    {
                        "method": request.method,
                        "path": request.path,
                        "authorization": request.header(
                            daemon_http.AUTH_HEADER
                        )
                        or "",
                    }
                )
            headers = {
                name: value
                for name, value in request.headers.items()
                if name not in {"host", "connection", "content-length"}
            }
            headers["X-Forwarded-For"] = "203.0.113.9"
            headers["X-Forwarded-Proto"] = "https"
            backend = daemon_http.connect_tcp(address, port, timeout=5)
            if backend is None:
                raise OSError("the backend daemon is unavailable")
            try:
                body = request.body if request.method == "POST" else None
                daemon_http.send_http_request(
                    backend,
                    address,
                    port,
                    request.method,
                    request.target,
                    headers,
                    body,
                )
                while True:
                    chunk = backend.recv(65536)
                    if not chunk:
                        break
                    connection.sendall(chunk)
            finally:
                backend.close()
        except (
            OSError,
            ValueError,
            TimeoutError,
            daemon_http.HttpProtocolError,
        ):
            pass
        finally:
            try:
                connection.close()
            except OSError:
                pass

    def serve() -> None:
        while not stop.is_set():
            try:
                raw, _peer = listener.accept()
            except socket.timeout:
                continue
            except OSError:
                break
            threading.Thread(
                target=handle, args=(raw,), daemon=True
            ).start()

    thread = threading.Thread(
        target=serve, name="forgel-remote-tls-proxy", daemon=True
    )
    thread.start()
    try:
        yield f"https://localhost:{proxy_port}", records
    finally:
        stop.set()
        try:
            listener.close()
        except OSError:
            pass
        thread.join(2)


@contextlib.contextmanager
def _listen_spy() -> Iterator[tuple[socket.socket, int]]:
    listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    listener.bind(("127.0.0.1", 0))
    listener.listen(8)
    port = int(listener.getsockname()[1])
    try:
        yield listener, port
    finally:
        try:
            listener.close()
        except OSError:
            pass


def _assert_silent(listener: socket.socket) -> None:
    listener.settimeout(0.2)
    with _expect_timeout():
        listener.accept()


@contextlib.contextmanager
def _expect_timeout() -> Iterator[None]:
    try:
        yield
    except socket.timeout:
        return
    raise AssertionError("a connection arrived when none was expected")


@contextlib.contextmanager
def _environment(
    values: Mapping[str, str],
    remove: tuple[str, ...] = (),
) -> Iterator[None]:
    keys = set(values) | set(remove)
    saved = {key: os.environ.get(key) for key in keys}
    try:
        for key in remove:
            os.environ.pop(key, None)
        for key, value in values.items():
            os.environ[key] = value
        yield
    finally:
        for key, old in saved.items():
            if old is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = old


def _home_state(home: Path) -> dict[str, tuple[int, int]]:
    state: dict[str, tuple[int, int]] = {}
    for path in home.rglob("*"):
        if not path.is_file():
            continue
        info = path.stat()
        state[str(path.relative_to(home))] = (
            int(info.st_size),
            int(info.st_mtime_ns),
        )
    return state


def _forward(
    argv: list[str],
) -> tuple[int, str, str]:
    import io
    from contextlib import redirect_stderr, redirect_stdout

    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        code = forwarding.forward(argv)
    return code, out.getvalue(), err.getvalue()


class RemoteSettingsTest(unittest.TestCase):
    def test_remote_settings_validation_and_address_shape(self) -> None:
        self.assertIsNone(remote_client.settings_from_env({}))
        self.assertIsNone(
            remote_client.settings_from_env(
                {
                    remote_client.ADDRESS_VARIABLE: "   ",
                    remote_client.TOKEN_VARIABLE: " ",
                }
            )
        )
        with self.assertRaises(remote_client.RemoteConfigError) as missing:
            remote_client.settings_from_env(
                {remote_client.ADDRESS_VARIABLE: "https://example.com"}
            )
        self.assertIn("token", str(missing.exception))
        self.assertIn(remote_client.TOKEN_VARIABLE, str(missing.exception))

        with self.assertRaises(remote_client.RemoteConfigError) as address:
            remote_client.settings_from_env(
                {remote_client.TOKEN_VARIABLE: TOKEN}
            )
        self.assertIn("address", str(address.exception))
        self.assertIn(remote_client.ADDRESS_VARIABLE, str(address.exception))

        empty_address = "   "
        with self.assertRaises(remote_client.RemoteConfigError) as empty:
            remote_client.settings_from_env(
                {
                    remote_client.ADDRESS_VARIABLE: empty_address,
                    remote_client.TOKEN_VARIABLE: TOKEN,
                }
            )
        self.assertIn("address", str(empty.exception))

        for bad in (
            "not a url",
            "https://",
            "https://host:badport",
            "https://user:pass@host",
            "https://host/path",
            "https://host?x=1",
            "https://host:0",
            "https://host:70000",
        ):
            with self.subTest(address=bad):
                with self.assertRaises(
                    remote_client.RemoteConfigError
                ) as caught:
                    remote_client.settings_from_env(
                        {
                            remote_client.ADDRESS_VARIABLE: bad,
                            remote_client.TOKEN_VARIABLE: TOKEN,
                        }
                    )
                self.assertIn("address", str(caught.exception))
                self.assertNotIn(TOKEN, str(caught.exception))

        with self.assertRaises(remote_client.RemoteConfigError) as malformed:
            remote_client.settings_from_env(
                {remote_client.ADDRESS_VARIABLE: "not a url"}
            )
        self.assertIn("address", str(malformed.exception))
        self.assertIn("valid network address", str(malformed.exception))

        with self.assertRaises(remote_client.RemoteConfigError) as clear:
            remote_client.settings_from_env(
                {
                    remote_client.ADDRESS_VARIABLE: "http://example.com:8080",
                    remote_client.TOKEN_VARIABLE: TOKEN,
                }
            )
        message = str(clear.exception).lower()
        self.assertIn("protected channel", message)
        self.assertIn("https", message)
        self.assertNotIn(TOKEN, str(clear.exception))

        for unusable in (TOKEN + " with space", "token\nvalue", "токен"):
            with self.subTest(token=unusable):
                with self.assertRaises(
                    remote_client.RemoteConfigError
                ) as caught:
                    remote_client.settings_from_env(
                        {
                            remote_client.ADDRESS_VARIABLE: (
                                "https://example.com"
                            ),
                            remote_client.TOKEN_VARIABLE: unusable,
                        }
                    )
                self.assertIn("unusable", str(caught.exception))
                self.assertNotIn(TOKEN, str(caught.exception))

        parsed = remote_client.settings_from_env(
            {
                remote_client.ADDRESS_VARIABLE: "https://example.com/",
                remote_client.TOKEN_VARIABLE: TOKEN,
            }
        )
        assert parsed is not None
        self.assertEqual(parsed.host, "example.com")
        self.assertEqual(parsed.port, 443)
        self.assertEqual(parsed.host_header, "example.com")
        self.assertEqual(parsed.token, TOKEN)
        with self.assertRaises(remote_client.RemoteConfigError):
            remote_client.settings_from_env(
                {
                    remote_client.ADDRESS_VARIABLE: (
                        "https://example.com:8443/x"
                    ),
                    remote_client.TOKEN_VARIABLE: TOKEN,
                }
            )
        custom = remote_client.settings_from_env(
            {
                remote_client.ADDRESS_VARIABLE: "https://[::1]:8443",
                remote_client.TOKEN_VARIABLE: TOKEN,
            }
        )
        assert custom is not None
        self.assertEqual(custom.host, "::1")
        self.assertEqual(custom.port, 8443)
        self.assertEqual(custom.host_header, "[::1]:8443")

    def test_incomplete_or_malformed_remote_settings_fail_without_contact(
        self,
    ) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        root = Path(self._tmp.name)
        home, work, userhome = _fixture(root, "local-demo")
        before = _home_state(home)
        argv = ["projects", "--json", "--home", str(home)]
        cases: list[tuple[str, dict[str, str], str]] = [
            (
                "address without token",
                {remote_client.ADDRESS_VARIABLE: "https://localhost:9"},
                "token",
            ),
            (
                "token without address",
                {remote_client.TOKEN_VARIABLE: TOKEN},
                "address",
            ),
            (
                "malformed address",
                {
                    remote_client.ADDRESS_VARIABLE: "not a url",
                    remote_client.TOKEN_VARIABLE: TOKEN,
                },
                "address",
            ),
        ]
        for label, values, expected in cases:
            with self.subTest(case=label):
                with _environment(
                    values,
                    remove=(
                        remote_client.ADDRESS_VARIABLE,
                        remote_client.TOKEN_VARIABLE,
                    ),
                ):
                    import io
                    from contextlib import redirect_stderr, redirect_stdout

                    out, err = io.StringIO(), io.StringIO()
                    started = time.monotonic()
                    with redirect_stdout(out), redirect_stderr(err):
                        code = forwarding.forward(argv)
                    elapsed = time.monotonic() - started
                self.assertNotEqual(code, 0)
                self.assertLess(elapsed, 3.0)
                payload = json.loads(out.getvalue().strip())
                self.assertFalse(payload["ok"], payload)
                self.assertIn(expected, payload["error"].lower())
                self.assertNotIn(TOKEN, out.getvalue())
                self.assertNotIn(TOKEN, err.getvalue())
                self.assertFalse((home / "daemon.log").exists())
                self.assertFalse(
                    forwarding.endpoint_record_path(home).exists()
                )
                self.assertEqual(_home_state(home), before)

    def test_an_unknown_remote_host_fails_within_the_bounded_wait(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        root = Path(self._tmp.name)
        home, _work, _userhome = _fixture(root, "local-demo")
        address = "https://no-such-host.invalid"
        with _environment(
            {
                remote_client.ADDRESS_VARIABLE: address,
                remote_client.TOKEN_VARIABLE: TOKEN,
                "FORGEL_DAEMON_CONNECT": "0.4",
            },
            remove=(),
        ):
            with mock.patch(
                "forgel.remote_client.socket.getaddrinfo",
                side_effect=socket.gaierror(
                    -2, "Name or service not known"
                ),
            ):
                started = time.monotonic()
                code, out, err = _forward(
                    ["projects", "--json", "--home", str(home)]
                )
                elapsed = time.monotonic() - started
        self.assertNotEqual(code, 0)
        self.assertLess(elapsed, 3.0)
        payload = json.loads(out.strip())
        self.assertFalse(payload["ok"], payload)
        self.assertIn("no-such-host.invalid", payload["error"])
        self.assertIn("resolved", payload["error"].lower())
        self.assertNotIn(TOKEN, out)
        self.assertNotIn(TOKEN, err)
        self.assertFalse((home / "daemon.log").exists())
        self.assertFalse(forwarding.endpoint_record_path(home).exists())

    def test_an_unprotected_address_is_refused_before_connecting(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        root = Path(self._tmp.name)
        home, _work, _userhome = _fixture(root, "local-demo")
        with _listen_spy() as (listener, port):
            with _environment(
                {
                    remote_client.ADDRESS_VARIABLE: (
                        f"http://127.0.0.1:{port}"
                    ),
                    remote_client.TOKEN_VARIABLE: TOKEN,
                },
                remove=(),
            ):
                code, out, err = _forward(
                    ["projects", "--json", "--home", str(home)]
                )
            _assert_silent(listener)
        self.assertNotEqual(code, 0)
        payload = json.loads(out.strip())
        self.assertFalse(payload["ok"], payload)
        self.assertIn("protected channel", payload["error"].lower())
        self.assertIn("https", payload["error"].lower())
        self.assertNotIn(TOKEN, out)
        self.assertNotIn(TOKEN, err)
        self.assertFalse((home / "daemon.log").exists())


class RemoteClientTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        material = json.loads(TLS_FIXTURE.read_text(encoding="utf-8"))
        tls = self.root / "tls"
        tls.mkdir()
        self.certificate = tls / "certificate.pem"
        self.key = tls / "key.pem"
        self.certificate.write_bytes(
            base64.b64decode(material["certificate"])
        )
        self.key.write_bytes(base64.b64decode(material["key"]))

    @contextlib.contextmanager
    def _stack(self) -> Iterator[dict[str, Any]]:
        remote_home, remote_work, remote_userhome = _fixture(
            self.root / "remote", "remote-demo"
        )
        local_home, local_work, local_userhome = _fixture(
            self.root / "local", "local-demo"
        )
        daemon_config.set_value(
            remote_home, "daemon.network_access", "true"
        )
        with _running_daemon(remote_home) as logs:
            created = access_tokens.create_token(remote_home, "laptop")
            token = str(created["secret"])
            with _tls_proxy(
                remote_home, self.certificate, self.key
            ) as (url, records):
                yield {
                    "remote_home": remote_home,
                    "remote_work": remote_work,
                    "remote_userhome": remote_userhome,
                    "local_home": local_home,
                    "local_work": local_work,
                    "local_userhome": local_userhome,
                    "url": url,
                    "token": token,
                    "records": records,
                    "logs": logs,
                }

    def _remote_env(
        self, stack: Mapping[str, Any], token: str | None = None
    ) -> dict[str, str]:
        return {
            "FORGEL_DAEMON_ADDRESS": str(stack["url"]),
            "FORGEL_DAEMON_TOKEN": str(
                stack["token"] if token is None else token
            ),
            "SSL_CERT_FILE": str(self.certificate),
        }

    def test_remote_operation_uses_only_the_addressed_daemon(self) -> None:
        with self._stack() as stack:
            local_home = stack["local_home"]
            with _listen_spy() as (local_listener, local_port):
                daemon_http.write_private_file(
                    daemon_http.credential_path(local_home),
                    "local-credential-value\n",
                )
                daemon_http.write_private_file(
                    daemon_http.endpoint_path(local_home),
                    json.dumps(
                        {"address": "127.0.0.1", "port": local_port}
                    )
                    + "\n",
                )
                completed = _cli(
                    local_home,
                    stack["local_userhome"],
                    ["projects", "--json", "--home", str(local_home)],
                    stack["local_work"],
                    extra=self._remote_env(stack),
                )
                _assert_silent(local_listener)
            self.assertEqual(completed.returncode, 0, completed.stderr)
            payload = json.loads(completed.stdout.strip())
            self.assertTrue(payload["ok"], payload)
            self.assertEqual(payload["kind"], "projects")
            names = [item["name"] for item in payload["projects"]]
            self.assertIn("remote-demo", names)
            self.assertNotIn("local-demo", names)
            self.assertNotIn(stack["token"], completed.stdout)
            self.assertNotIn(stack["token"], completed.stderr)
            requests = stack["records"]["requests"]
            self.assertTrue(
                any(
                    item["path"].endswith("/operations/projects")
                    and item["authorization"]
                    == "Bearer " + stack["token"]
                    for item in requests
                ),
                requests,
            )
            self.assertFalse((local_home / "daemon.log").exists())
            self.assertFalse(
                (local_home / "daemon.lock").exists()
            )

    def test_remote_operation_streams_past_the_connect_wait(self) -> None:
        with self._stack() as stack:
            local_home = stack["local_home"]
            from forgel import entry as entry_module

            real_execute = entry_module.execute

            def slow_execute(argv: list[str]) -> int:
                import sys as _sys

                _sys.stdout.write("first-chunk\n")
                _sys.stdout.flush()
                time.sleep(1.2)
                _sys.stdout.write("second-chunk\n")
                _sys.stdout.flush()
                return real_execute(argv)

            env = _base_env(
                local_home,
                stack["local_userhome"],
                {
                    **self._remote_env(stack),
                    "FORGEL_DAEMON_CONNECT": "0.2",
                },
            )
            with mock.patch(
                "forgel.entry.execute", side_effect=slow_execute
            ):
                process = subprocess.Popen(
                    [
                        sys.executable,
                        "-m",
                        "forgel",
                        "projects",
                        "--json",
                        "--home",
                        str(local_home),
                    ],
                    cwd=str(stack["local_work"]),
                    env=env,
                    stdin=subprocess.DEVNULL,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                )
                try:
                    started = time.monotonic()
                    assert process.stdout is not None
                    first = process.stdout.readline()
                    first_elapsed = time.monotonic() - started
                    self.assertEqual(first.strip(), "first-chunk")
                    self.assertLess(first_elapsed, 0.9)
                    self.assertIsNone(
                        process.poll(),
                        "the remote operation ended before its result",
                    )
                    out, err = process.communicate(timeout=20)
                finally:
                    if process.poll() is None:
                        process.kill()
                        process.wait(timeout=5)
                    if process.stdout is not None:
                        process.stdout.close()
                    if process.stderr is not None:
                        process.stderr.close()
            self.assertEqual(process.returncode, 0, out + err)
            text = first + out
            self.assertIn("second-chunk", text)
            json_lines = [
                line
                for line in text.splitlines()
                if line.strip().startswith("{")
            ]
            self.assertTrue(json_lines, text)
            payload = json.loads(json_lines[-1])
            self.assertTrue(payload["ok"], payload)
            self.assertEqual(payload["kind"], "projects")

    def test_remote_refusals_are_access_failures_without_token_leak(
        self,
    ) -> None:
        with self._stack() as stack:
            local_home = stack["local_home"]
            wrong = "wrong-token-secret-value-0987654321"
            for label, token in (
                ("wrong token", wrong),
                ("revoked token", stack["token"]),
            ):
                with self.subTest(case=label):
                    if label == "revoked token":
                        self.assertTrue(
                            access_tokens.revoke_token(
                                stack["remote_home"], "laptop"
                            )
                        )
                    completed = _cli(
                        local_home,
                        stack["local_userhome"],
                        [
                            "projects",
                            "--json",
                            "--home",
                            str(local_home),
                        ],
                        stack["local_work"],
                        extra=self._remote_env(stack, token),
                    )
                    self.assertNotEqual(completed.returncode, 0)
                    payload = json.loads(completed.stdout.strip())
                    self.assertFalse(payload["ok"], payload)
                    error = payload["error"].lower()
                    self.assertIn("access refused", error)
                    self.assertIn("token", error)
                    self.assertNotIn(token, completed.stdout)
                    self.assertNotIn(token, completed.stderr)
                    self.assertFalse(
                        (local_home / "daemon.log").exists()
                    )

    def test_unverified_peer_identity_is_refused_without_a_token(self) -> None:
        with self._stack() as stack:
            local_home = stack["local_home"]
            env = {
                "FORGEL_DAEMON_ADDRESS": str(stack["url"]),
                "FORGEL_DAEMON_TOKEN": str(stack["token"]),
            }
            completed = _cli(
                local_home,
                stack["local_userhome"],
                ["projects", "--json", "--home", str(local_home)],
                stack["local_work"],
                extra=env,
            )
            self.assertNotEqual(completed.returncode, 0)
            payload = json.loads(completed.stdout.strip())
            self.assertFalse(payload["ok"], payload)
            error = payload["error"].lower()
            self.assertIn("could not be verified", error)
            self.assertIn("identity", error)
            self.assertNotIn(stack["token"], completed.stdout)
            self.assertNotIn(stack["token"], completed.stderr)
            self.assertEqual(stack["records"]["requests"], [])
            self.assertFalse((local_home / "daemon.log").exists())

    def test_unreachable_remote_address_fails_bounded_without_local_start(
        self,
    ) -> None:
        with self._stack() as stack:
            local_home = stack["local_home"]
            closed = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            closed.bind(("127.0.0.1", 0))
            closed_port = int(closed.getsockname()[1])
            closed.close()
            address = f"https://127.0.0.1:{closed_port}"
            started = time.monotonic()
            completed = _cli(
                local_home,
                stack["local_userhome"],
                ["projects", "--json", "--home", str(local_home)],
                stack["local_work"],
                extra={
                    "FORGEL_DAEMON_ADDRESS": address,
                    "FORGEL_DAEMON_TOKEN": str(stack["token"]),
                    "FORGEL_DAEMON_CONNECT": "1",
                    "SSL_CERT_FILE": str(self.certificate),
                },
            )
            elapsed = time.monotonic() - started
            self.assertNotEqual(completed.returncode, 0)
            self.assertLess(elapsed, 5.0)
            payload = json.loads(completed.stdout.strip())
            self.assertFalse(payload["ok"], payload)
            self.assertIn(address, payload["error"])
            self.assertIn("refused", payload["error"].lower())
            self.assertNotIn(stack["token"], completed.stdout)
            self.assertNotIn(stack["token"], completed.stderr)
            self.assertFalse((local_home / "daemon.log").exists())
            self.assertFalse(
                forwarding.endpoint_record_path(local_home).exists()
            )

    def test_a_silent_remote_endpoint_fails_within_the_bounded_wait(
        self,
    ) -> None:
        with _listen_spy() as (listener, port):
            accepted = threading.Event()
            stop = threading.Event()

            def hold() -> None:
                listener.settimeout(5)
                try:
                    connection, _peer = listener.accept()
                except OSError:
                    return
                accepted.set()
                stop.wait(5)
                try:
                    connection.close()
                except OSError:
                    pass

            thread = threading.Thread(target=hold, daemon=True)
            thread.start()
            address = f"https://127.0.0.1:{port}"
            with self._stack() as stack:
                local_home = stack["local_home"]
                started = time.monotonic()
                completed = _cli(
                    local_home,
                    stack["local_userhome"],
                    ["projects", "--json", "--home", str(local_home)],
                    stack["local_work"],
                    extra={
                        "FORGEL_DAEMON_ADDRESS": address,
                        "FORGEL_DAEMON_TOKEN": str(stack["token"]),
                        "FORGEL_DAEMON_CONNECT": "0.3",
                        "SSL_CERT_FILE": str(self.certificate),
                    },
                )
                elapsed = time.monotonic() - started
                self.assertNotEqual(completed.returncode, 0)
                self.assertLess(elapsed, 4.0)
                self.assertTrue(accepted.wait(2))
                payload = json.loads(completed.stdout.strip())
                self.assertFalse(payload["ok"], payload)
                self.assertIn(address, payload["error"])
                self.assertIn("did not answer", payload["error"].lower())
                self.assertFalse((local_home / "daemon.log").exists())
            stop.set()
            thread.join(2)

    def test_remote_settings_do_not_change_a_later_local_operation(self) -> None:
        with self._stack() as stack:
            local_home = stack["local_home"]
            local_work = stack["local_work"]
            local_userhome = stack["local_userhome"]
            first = _cli(
                local_home,
                local_userhome,
                ["projects", "--json", "--home", str(local_home)],
                local_work,
                extra=self._remote_env(stack),
            )
            self.assertEqual(first.returncode, 0, first.stderr)
            self.assertIn(
                "remote-demo", first.stdout
            )
            self.assertFalse((local_home / "daemon.log").exists())
            self.addCleanup(
                lambda: _cli(
                    local_home,
                    local_userhome,
                    [
                        "daemon",
                        "--stop",
                        "--json",
                        "--home",
                        str(local_home),
                    ],
                    local_work,
                )
            )
            second = _cli(
                local_home,
                local_userhome,
                ["projects", "--json", "--home", str(local_home)],
                local_work,
            )
            self.assertEqual(second.returncode, 0, second.stderr)
            payload = json.loads(second.stdout.strip())
            self.assertTrue(payload["ok"], payload)
            names = [item["name"] for item in payload["projects"]]
            self.assertIn("local-demo", names)
            self.assertNotIn("remote-demo", names)
            self.assertTrue(
                forwarding.endpoint_record_path(local_home).exists()
            )

    def test_remote_incompatible_version_is_reported_clearly(self) -> None:
        with self._stack() as stack:
            local_home = stack["local_home"]
            with mock.patch("forgel.daemon_api.API_VERSION", 2):
                completed = _cli(
                    local_home,
                    stack["local_userhome"],
                    ["projects", "--json", "--home", str(local_home)],
                    stack["local_work"],
                    extra=self._remote_env(stack),
                )
            self.assertNotEqual(completed.returncode, 0)
            payload = json.loads(completed.stdout.strip())
            self.assertFalse(payload["ok"], payload)
            self.assertIn(
                "daemon API version mismatch", payload["error"]
            )
            self.assertNotIn(stack["token"], completed.stdout)
            self.assertNotIn(stack["token"], completed.stderr)

    def test_remote_question_answer_round_trip(self) -> None:
        with self._stack() as stack:
            remote_home = stack["remote_home"]
            project_id = _project_id(remote_home)
            ledger = Ledger(remote_home / "ledger.sqlite3")
            try:
                stored = ledger.get_project(project_id)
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
            (remote_home / "model-script.json").write_text(
                json.dumps({"responses": [response]}), encoding="utf-8"
            )
            decision = json.dumps(
                {"decision": "accept", "proposal": "p1"}
            )
            completed = _cli(
                stack["local_home"],
                stack["local_userhome"],
                [
                    "say",
                    "--project",
                    project_id,
                    "--text",
                    "hello",
                    "--json",
                    "--home",
                    str(stack["local_home"]),
                ],
                repo,
                extra={
                    **self._remote_env(stack),
                    "FORGEL_MODEL_MODE": "script",
                },
                input_text=decision + "\n",
            )
            self.assertEqual(completed.returncode, 0, completed.stderr)
            lines = [
                line
                for line in completed.stdout.splitlines()
                if line.strip().startswith("{")
            ]
            self.assertTrue(lines, completed.stdout)
            payload = json.loads(lines[-1])
            self.assertTrue(payload["ok"], payload)
            self.assertEqual(payload["kind"], "answer")
            self.assertEqual(
                payload["proposal"][0]["decision"], "accept"
            )
            self.assertEqual(
                (repo / "README.md").read_text(encoding="utf-8"),
                "# app\n\nchanged\n",
            )
            requests = stack["records"]["requests"]
            self.assertTrue(
                any(
                    item["path"].endswith("/input")
                    and item["method"] == "POST"
                    and item["authorization"]
                    == "Bearer " + stack["token"]
                    for item in requests
                ),
                requests,
            )
            self.assertNotIn(stack["token"], completed.stdout)
            self.assertNotIn(stack["token"], completed.stderr)


if __name__ == "__main__":
    unittest.main()
