#!/usr/bin/env python3
"""Declared end-to-end verification of the daemon API contract and progress.

The run starts, checks and stops a real local daemon only through the daemon's
own direct life-cycle operations. Every client action is an HTTP request on the
documented loopback REST interface, using the automatic local access credential,
and is built from the documented contract alone: the client below imports
nothing from the engine and never reads engine records. The daemon runs as a
real local process with its real storage and services; only the genuinely
external model provider is answered by a deterministic file bridge driven by
this script.

Every scenario starts from its own fresh engine home, so the order in which
scenarios run cannot change any outcome, and every scenario reports structured
progress through the project's scenario progress path while it runs. One
scenario proves that those progress reports reach the watchdog while the run
is still going and that a run without them, or one that loses them, is red.

The run is red whenever a scenario's documented behaviour or the structured
progress reporting does not hold.
"""

from __future__ import annotations

import base64
import json
import os
import re
import shutil
import socket
import ssl
import stat
import subprocess
import sys
import tempfile
import threading
import time
import traceback
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Sequence

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

# Used for the fixture only: the client under verification imports nothing
# from the engine and reaches the daemon through the documented contract.
from forgel import daemon_config, test_wrapper, watchdog  # noqa: E402
from forgel.config import Settings  # noqa: E402
from forgel.layout import ProjectLayout  # noqa: E402
from forgel.ledger import Ledger  # noqa: E402
from forgel.projects import create_project  # noqa: E402
import scenario_progress  # noqa: E402

# The contract version this client speaks and supports. A client author reads
# it from the documented contract; the client never imports it from the engine.
API_VERSION = 1
CLIENT_SUPPORTED_VERSIONS = (1,)

SCENARIO_ORDER: tuple[str, ...] = (
    "daemon_lifecycle",
    "endpoint_rule",
    "contract_errors",
    "live_delivery",
    "questions_and_answers",
    "interrupt_in_flight",
    "protocol_version",
    "progress_reaches_watchdog",
    "http_local_access",
    "http_remote_token_access",
    "http_access_refusals",
    "remote_target_validation",
)

# How much of the scenario time the fresh-state setup and teardown may take.
RESET_SHARE_LIMIT = 0.75

# The bounded time within which a forwarded client operation must finish or
# be refused, including process start and daemon start on a loaded machine.
FORWARD_BOUND_SECONDS = 20.0

# Markers of the model roles of the deterministic provider stand-in.
CLASSIFY_MARKER = "You classify the owner's message"
AGENT_MARKER = "You are Forgel's project agent for exactly one project."
PRODUCT_MARKER = "You are the product agent. You maintain the project's"
SIZING_MARKER = "You are the product agent sizing one new product request"
PLANNER_MARKER = "You are Forgel's planner for exactly one project."
SPEC_MARKER = "You are Forgel's requirements writer for exactly one"
GATE_MARKER = "You are Forgel's release requirements gate"


class ScenarioSelectionError(ValueError):
    """The run was asked for a scenario the gate does not declare."""


class ContractUnavailable(RuntimeError):
    """No daemon endpoint accepted a client connection."""


class ContractTimeout(RuntimeError):
    """The daemon did not return the expected frame in time."""


def scenario_selection(raw: str) -> list[str]:
    names = [item.strip() for item in raw.split(",") if item.strip()]
    if not names:
        return list(SCENARIO_ORDER)
    unknown = sorted(set(names) - set(SCENARIO_ORDER))
    if unknown:
        raise ScenarioSelectionError(
            "unknown daemon api e2e scenario(s): " + ", ".join(unknown)
        )
    return names


def _section(text: str, start: str, end: str) -> str:
    index = text.find(start)
    if index < 0:
        return ""
    rest = text[index + len(start):]
    stop = rest.find(end)
    return rest if stop < 0 else rest[:stop]


# ------------------------------------------------------------------ contract


class Exchange:
    """One client operation's frames, output stream and terminal result."""

    def __init__(
        self,
        operation: str,
        frames: list[tuple[int, dict[str, Any]]],
        output: str,
        result: dict[str, Any] | None,
    ) -> None:
        self.operation = operation
        self.frames = frames
        self.output = output
        self.result = result or {}

    @property
    def ok(self) -> bool:
        return bool(self.result.get("ok"))

    @property
    def payload(self) -> dict[str, Any]:
        value = self.result.get("result")
        return value if isinstance(value, dict) else {}

    @property
    def error(self) -> dict[str, Any]:
        value = self.result.get("error")
        return value if isinstance(value, dict) else {}

    @property
    def code(self) -> str:
        return str(self.error.get("code") or "")


VERSION_HEADER = "X-Forgel-Api-Version"
AUTH_HEADER = "Authorization"


def _file_state(path: Path) -> tuple[str, str]:
    """Whether the local daemon file at ``path`` is private to this user."""

    try:
        info = os.lstat(path)
    except FileNotFoundError:
        return "absent", ""
    except OSError as exc:
        return "refused", (
            f"the local daemon file at {path} cannot be inspected: {exc}"
        )
    if not stat.S_ISREG(info.st_mode):
        return "refused", f"the local daemon file at {path} is not a file"
    uid = os.geteuid()
    if info.st_uid == uid and (info.st_mode & 0o077) == 0:
        return "trusted", ""
    try:
        parent = os.lstat(path.parent)
    except OSError:
        parent = None
    if (
        info.st_uid == uid
        and parent is not None
        and parent.st_uid == uid
        and (parent.st_mode & 0o077) == 0
    ):
        return "trusted", ""
    return "refused", (
        f"the local daemon file at {path} is not private to the current "
        "user; refusing to connect"
    )


def _loopback(address: str) -> bool:
    import ipaddress

    try:
        return ipaddress.ip_address(address).is_loopback
    except ValueError:
        return False


class _HttpStream:
    """One HTTP response: its status, headers and newline-delimited frames."""

    def __init__(
        self,
        connection: socket.socket,
        stop: threading.Event | None = None,
    ) -> None:
        self.connection = connection
        self._stop = stop
        self.buffer = bytearray()
        while b"\r\n\r\n" not in self.buffer:
            chunk = self._recv()
            if not chunk:
                raise ContractUnavailable(
                    "the daemon closed the connection before answering"
                )
            self.buffer.extend(chunk)
        index = self.buffer.find(b"\r\n\r\n")
        head = bytes(self.buffer[:index])
        del self.buffer[: index + 4]
        lines = head.decode("iso-8859-1").split("\r\n")
        parts = lines[0].split(" ", 2)
        if len(parts) < 2 or not parts[0].startswith("HTTP/"):
            raise ContractUnavailable("the listener did not answer as HTTP")
        self.status = int(parts[1])
        self.headers: dict[str, str] = {}
        for line in lines[1:]:
            if ":" not in line:
                continue
            name, value = line.split(":", 1)
            self.headers[name.strip().lower()] = value.strip()
        self._length = (
            int(self.headers["content-length"])
            if "content-length" in self.headers
            else None
        )

    def _recv(self) -> bytes:
        while True:
            try:
                return self.connection.recv(65536)
            except socket.timeout:
                if self._stop is None:
                    raise
                if self._stop.is_set():
                    return b""

    def read_line(self) -> bytes | None:
        while True:
            index = self.buffer.find(b"\n")
            if index >= 0:
                line = bytes(self.buffer[:index])
                del self.buffer[: index + 1]
                return line.rstrip(b"\r")
            chunk = self._recv()
            if not chunk:
                return None
            self.buffer.extend(chunk)

    def read_body(self) -> bytes:
        if self._length is not None:
            while len(self.buffer) < self._length:
                chunk = self._recv()
                if not chunk:
                    break
                self.buffer.extend(chunk)
            data = bytes(self.buffer[: self._length])
            del self.buffer[: self._length]
            return data
        chunks = [bytes(self.buffer)]
        self.buffer.clear()
        while True:
            chunk = self._recv()
            if not chunk:
                break
            chunks.append(chunk)
        return b"".join(chunks)

    def close(self) -> None:
        try:
            self.connection.shutdown(socket.SHUT_RDWR)
        except OSError:
            pass
        try:
            self.connection.close()
        except OSError:
            pass


def _send_http(
    connection: socket.socket,
    host: str,
    method: str,
    target: str,
    headers: Mapping[str, str],
    body: bytes | None,
) -> None:
    lines = [
        f"{method} {target} HTTP/1.1",
        f"Host: {host}",
        "Connection: close",
    ]
    for name, value in headers.items():
        lines.append(f"{name}: {value}")
    if body is not None:
        lines.append(f"Content-Length: {len(body)}")
    head = ("\r\n".join(lines) + "\r\n\r\n").encode("iso-8859-1")
    connection.sendall(head + (body or b""))


class Connection:
    """One contract HTTP operation or stream response, read frame by frame."""

    def __init__(self, client: "ContractClient", label: str) -> None:
        self.client = client
        self.label = label
        self.connection: socket.socket | None = None
        self.stream: _HttpStream | None = None
        self.frames: list[tuple[int, dict[str, Any]]] = []
        self.condition = threading.Condition()
        self.result_frame: dict[str, Any] | None = None
        self.closed = threading.Event()
        self.sent = 0
        self._stop = threading.Event()
        self._reader: threading.Thread | None = None

    def send(self, frame: Mapping[str, Any]) -> None:
        operation = str(frame.get("operation") or "")
        version = frame.get("api_version", API_VERSION)
        self.sent += 1
        headers: dict[str, str] = {}
        if version is not None:
            headers[VERSION_HEADER] = str(version)
        if operation == "subscribe":
            params = frame.get("params") or {}
            target = "/v1/events"
            project = str(params.get("project") or "")
            if project:
                from urllib.parse import quote

                target += "?project=" + quote(project, safe="")
        else:
            body_object: dict[str, Any] = {}
            if frame.get("params") is not None:
                body_object["params"] = frame.get("params")
            if frame.get("context") is not None:
                body_object["context"] = frame.get("context")
            if frame.get("request_id"):
                body_object["request_id"] = frame.get("request_id")
            body = json.dumps(body_object, ensure_ascii=False).encode("utf-8")
            headers["Content-Type"] = "application/json"
            target = "/v1/operations/" + operation
        address, port, token = self.client.establish()
        connection = self.client.open_socket(address, port)
        headers[AUTH_HEADER] = "Bearer " + token
        host = self.client.host_header(address, port)
        if operation == "subscribe":
            _send_http(connection, host, "GET", target, headers, None)
        else:
            _send_http(connection, host, "POST", target, headers, body)
        self.connection = connection
        self.stream = _HttpStream(connection, self._stop)

    def send_body(
        self,
        operation: str,
        text: str,
        api_version: int | None = API_VERSION,
    ) -> None:
        self.sent += 1
        headers: dict[str, str] = {"Content-Type": "application/json"}
        if api_version is not None:
            headers[VERSION_HEADER] = str(api_version)
        address, port, token = self.client.establish()
        connection = self.client.open_socket(address, port)
        headers[AUTH_HEADER] = "Bearer " + token
        _send_http(
            connection,
            self.client.host_header(address, port),
            "POST",
            "/v1/operations/" + operation,
            headers,
            text.encode("utf-8"),
        )
        self.connection = connection
        self.stream = _HttpStream(connection, self._stop)

    def start(self) -> None:
        if self._reader is None:
            if self.connection is not None:
                try:
                    self.connection.settimeout(0.2)
                except OSError:
                    pass
            self._reader = threading.Thread(target=self._read, daemon=True)
            self._reader.start()

    def _read(self) -> None:
        try:
            assert self.stream is not None
            if self.stream.status != 200:
                body = self.stream.read_body()
                try:
                    payload = json.loads(body.decode("utf-8"))
                except (UnicodeDecodeError, ValueError):
                    payload = None
                if isinstance(payload, dict):
                    seq = self.client.stamp(self.label, payload)
                    with self.condition:
                        self.frames.append((seq, payload))
                        if payload.get("type") == "result":
                            self.result_frame = payload
                        self.condition.notify_all()
                return
            while True:
                line = self.stream.read_line()
                if line is None:
                    break
                if not line.strip():
                    continue
                frame = json.loads(line.decode("utf-8"))
                if not isinstance(frame, dict):
                    continue
                seq = self.client.stamp(self.label, frame)
                with self.condition:
                    self.frames.append((seq, frame))
                    if (
                        frame.get("type") == "result"
                        and self.result_frame is None
                    ):
                        self.result_frame = frame
                    self.condition.notify_all()
        except (OSError, ValueError):
            pass
        finally:
            self.closed.set()
            with self.condition:
                self.condition.notify_all()

    def wait(
        self,
        predicate: Callable[[dict[str, Any]], bool],
        timeout: float,
        start: int = 0,
    ) -> tuple[int, int, dict[str, Any]] | None:
        deadline = time.monotonic() + timeout
        with self.condition:
            while True:
                for index in range(start, len(self.frames)):
                    seq, frame = self.frames[index]
                    if predicate(frame):
                        return index, seq, frame
                if self.closed.is_set():
                    return None
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    return None
                self.condition.wait(min(remaining, 0.2))

    def wait_result(self, timeout: float = 120.0) -> dict[str, Any]:
        found = self.wait(lambda f: f.get("type") == "result", timeout)
        if found is None:
            raise ContractTimeout(f"{self.label}: no result frame arrived")
        return found[2]

    def output_text(self) -> str:
        return "".join(
            str(frame.get("data") or "")
            for _seq, frame in self.frames
            if frame.get("type") == "output"
        )

    def close(self) -> None:
        self._stop.set()
        if self._reader is not None:
            self._reader.join(timeout=5.0)
        if self.stream is not None:
            self.stream.close()
        elif self.connection is not None:
            try:
                self.connection.close()
            except OSError:
                pass


class ContractClient:
    """A client built only from the documented daemon API contract."""

    API_VERSION = API_VERSION

    def __init__(self, home: Path) -> None:
        self.home = Path(home)
        self._condition = threading.Condition()
        self._seq = 0
        self._verified: set[tuple[str, int]] = set()
        self.timeline: list[tuple[int, str, dict[str, Any]]] = []

    def _local_access(self) -> tuple[str, int, str]:
        record_path = self.home.expanduser().resolve() / "daemon.endpoint"
        token_path = self.home.expanduser().resolve() / "daemon.token"
        status, reason = _file_state(record_path)
        if status == "refused":
            raise ContractUnavailable(reason)
        token_status, token_reason = _file_state(token_path)
        if token_status == "refused":
            raise ContractUnavailable(token_reason)
        if status == "absent":
            raise ContractUnavailable(
                "the daemon recorded no local HTTP endpoint"
            )
        if token_status == "absent":
            raise ContractUnavailable(
                "the local access credential is missing"
            )
        try:
            record = json.loads(record_path.read_text(encoding="utf-8"))
            address = str(record["address"])
            port = int(record["port"])
            token = token_path.read_text(encoding="utf-8").strip()
        except (OSError, ValueError, KeyError, TypeError) as exc:
            raise ContractUnavailable(
                f"the local daemon access is unreadable: {exc}"
            ) from exc
        if not _loopback(address):
            raise ContractUnavailable(
                f"the recorded address {address!r} is not loopback"
            )
        if not token:
            raise ContractUnavailable("the local access credential is empty")
        return address, port, token

    def open_socket(
        self, address: str, port: int, timeout: float = 10.0
    ) -> socket.socket:
        """Open the transport a client of this kind uses to the daemon."""

        return socket.create_connection((address, port), timeout=timeout)

    def host_header(self, address: str, port: int) -> str:
        """The Host header a client of this kind names."""

        return f"{address}:{port}"

    def handshake_headers(
        self, address: str, port: int, token: str
    ) -> dict[str, str]:
        """The headers of the handshake that establishes the daemon."""

        return {VERSION_HEADER: str(API_VERSION)}

    def establish(self) -> tuple[str, int, str]:
        """Verify the loopback interface answers as the daemon."""

        address, port, token = self._local_access()
        key = (address, port)
        if key in self._verified:
            return address, port, token
        try:
            connection = self.open_socket(address, port)
        except (OSError, ssl.SSLError) as exc:
            raise ContractUnavailable(
                f"the daemon endpoint at {address}:{port} did not accept a "
                f"connection: {exc}"
            ) from exc
        try:
            _send_http(
                connection,
                self.host_header(address, port),
                "GET",
                "/v1/handshake",
                self.handshake_headers(address, port, token),
                None,
            )
            stream = _HttpStream(connection)
            body = stream.read_body()
            payload = json.loads(body.decode("utf-8"))
            import hashlib

            instance = hashlib.sha256(
                str(self.home.expanduser().resolve()).encode("utf-8")
            ).hexdigest()[:24]
            if (
                stream.status != 200
                or payload.get("type") != "daemon"
                or str(payload.get("instance") or "") != instance
            ):
                raise ContractUnavailable(
                    f"the listener at {address}:{port} does not answer as the "
                    "daemon of this engine home"
                )
        except (OSError, ValueError) as exc:
            raise ContractUnavailable(
                f"the listener at {address}:{port} does not answer as the "
                "daemon: {exc}"
            ) from exc
        finally:
            try:
                connection.close()
            except OSError:
                pass
        self._verified.add(key)
        return address, port, token

    def reachable(self) -> bool:
        self._verified.clear()
        try:
            self.establish()
        except ContractUnavailable:
            return False
        return True

    def stamp(self, label: str, frame: dict[str, Any]) -> int:
        with self._condition:
            self._seq += 1
            seq = self._seq
            self.timeline.append((seq, label, frame))
            return seq

    def _frame(
        self,
        operation: str,
        params: Mapping[str, Any] | None,
        request_id: str,
        api_version: int | None,
        context: Mapping[str, Any] | None,
    ) -> dict[str, Any]:
        frame: dict[str, Any] = {
            "api_version": (
                self.API_VERSION if api_version is None else api_version
            ),
            "type": "request",
            "operation": operation,
        }
        if params is not None:
            frame["params"] = dict(params)
        if context is not None:
            frame["context"] = dict(context)
        if request_id:
            frame["request_id"] = request_id
        return frame

    def call(
        self,
        operation: str,
        params: Mapping[str, Any] | None = None,
        *,
        request_id: str = "",
        api_version: int | None = None,
        context: Mapping[str, Any] | None = None,
        timeout: float = 120.0,
    ) -> Exchange:
        connection = Connection(self, f"call:{operation}")
        try:
            connection.send(
                self._frame(operation, params, request_id, api_version, context)
            )
            connection.start()
            connection.wait_result(timeout)
            output = connection.output_text()
            return Exchange(
                operation, list(connection.frames), output, connection.result_frame
            )
        finally:
            connection.close()

    def raw(
        self,
        text: str,
        timeout: float = 60.0,
        *,
        api_version: int | None = API_VERSION,
        operation: str = "projects",
    ) -> Exchange:
        connection = Connection(self, "raw")
        try:
            connection.send_body(operation, text, api_version=api_version)
            connection.start()
            connection.wait_result(timeout)
            return Exchange(
                "raw", list(connection.frames), "", connection.result_frame
            )
        finally:
            connection.close()

    def subscribe(
        self, project: str = "", api_version: int | None = None
    ) -> "Subscription":
        connection = Connection(self, "subscribe")
        frame = self._frame(
            "subscribe",
            {"project": project} if project else None,
            "",
            api_version,
            None,
        )
        connection.send(frame)
        connection.start()
        return Subscription(connection)


class Subscription:
    """The live work-event stream on one subscribed connection."""

    def __init__(self, connection: Connection) -> None:
        self.connection = connection

    def wait_ack(self, timeout: float = 20.0) -> dict[str, Any] | None:
        found = self.connection.wait(
            lambda f: f.get("type") in {"subscribed", "result"}, timeout
        )
        return found[2] if found is not None else None

    def events(self) -> list[tuple[int, dict[str, Any]]]:
        return [
            (seq, frame)
            for seq, frame in self.connection.frames
            if frame.get("type") == "event"
        ]

    def wait_event(
        self,
        predicate: Callable[[dict[str, Any]], bool],
        timeout: float = 20.0,
    ) -> tuple[int, int, dict[str, Any]] | None:
        return self.connection.wait(
            lambda f: f.get("type") == "event" and predicate(f), timeout
        )

    def close(self) -> None:
        self.connection.close()


# ------------------------------------------------------- direct life cycle


def _engine_environment(home: Path) -> dict[str, str]:
    """The environment for the real engine process of one fresh home."""

    environment = {
        key: value
        for key, value in os.environ.items()
        if not key.startswith(("FORGEL_", "GITHUB_"))
    }
    user_home = home / "user"
    user_home.mkdir(parents=True, exist_ok=True)
    path = os.pathsep.join(
        item
        for item in (str(ROOT / "src"), environment.get("PYTHONPATH", ""))
        if item
    )
    environment.update(
        {
            "HOME": str(user_home),
            "PYTHONPATH": path,
            "FORGEL_HOME": str(home),
            "FORGEL_MODEL_MODE": "bridge",
            "FORGEL_MODEL_BRIDGE_DIR": str(home / "bridge"),
            "FORGEL_MODEL_API_KEY": "",
            # The model provider is answered outside the product, so no step
            # is held by the provider's spending schedule.
            "FORGEL_PEAK_POLICY": "off_peak",
            "FORGEL_PEAK_HOURS": "0-24",
            "PYTHONIOENCODING": "utf-8",
        }
    )
    return environment


_PID_RE = re.compile(r"pid (\d+)")


class Lifecycle:
    """The daemon's own direct life-cycle operations, run as the real CLI."""

    def __init__(self, home: Path) -> None:
        self.home = Path(home)
        self.environment = _engine_environment(self.home)

    def _run(self, *flags: str, timeout: float = 90.0) -> dict[str, Any]:
        completed = subprocess.run(
            [
                sys.executable,
                "-m",
                "forgel",
                "daemon",
                *flags,
                "--home",
                str(self.home),
            ],
            cwd=str(ROOT),
            env=self.environment,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
        output = (completed.stdout or "") + (completed.stderr or "")
        match = _PID_RE.search(output)
        return {
            "exit": int(completed.returncode),
            "stdout": completed.stdout or "",
            "stderr": completed.stderr or "",
            "pid": int(match.group(1)) if match else 0,
        }

    def status(self) -> dict[str, Any]:
        outcome = self._run("--status", timeout=60.0)
        text = outcome["stdout"].lower()
        outcome["running"] = "daemon is running" in text and outcome["pid"] > 0
        outcome["stopped"] = "no daemon is running" in text
        return outcome

    def ensure(self) -> dict[str, Any]:
        outcome = self._run("--ensure", timeout=120.0)
        outcome["running"] = (
            outcome["exit"] == 0 and outcome["pid"] > 0
        )
        return outcome

    def stop(self) -> dict[str, Any]:
        outcome = self._run("--stop", timeout=120.0)
        outcome["stopped"] = (
            outcome["exit"] == 0
            and "daemon stopped" in outcome["stdout"].lower()
        )
        return outcome


def _alive(pid: int) -> bool:
    if pid <= 0:
        return False
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


# ------------------------------------------------- deterministic provider


class Answer:
    """One model answer: whole, or written in parts around a hold."""

    def __init__(
        self,
        content: str,
        parts: list[str] | None = None,
        hold: threading.Event | None = None,
        released: threading.Event | None = None,
    ) -> None:
        self.content = content
        self.parts = parts
        self.hold = hold
        self.released = released


def role_of(system: str) -> str:
    for marker, role in (
        (CLASSIFY_MARKER, "classify"),
        (SIZING_MARKER, "sizing"),
        (PRODUCT_MARKER, "product"),
        (PLANNER_MARKER, "planner"),
        (SPEC_MARKER, "spec"),
        (GATE_MARKER, "gate"),
        (AGENT_MARKER, "agent"),
    ):
        if marker in system:
            return role
    return ""


class ModelBridge(threading.Thread):
    """Deterministic stand-in for the external model provider (file bridge)."""

    def __init__(
        self,
        directory: Path,
        answer: Callable[
            [str, str, str, list[dict[str, Any]]], Answer | None
        ],
    ) -> None:
        super().__init__(daemon=True)
        self.directory = Path(directory)
        self.answer = answer
        self.prompts: list[dict[str, Any]] = []
        self.roles: list[str] = []
        self.unhandled: list[str] = []
        self.failures: list[str] = []
        self._stop_event = threading.Event()
        self._answered: set[str] = set()
        self._lock = threading.Lock()

    def stop(self) -> None:
        self._stop_event.set()

    def run(self) -> None:
        self.directory.mkdir(parents=True, exist_ok=True)
        while not self._stop_event.is_set():
            for path in sorted(self.directory.glob("*.request.json")):
                name = path.name[: -len(".request.json")]
                if name in self._answered:
                    continue
                try:
                    request = json.loads(path.read_text(encoding="utf-8"))
                except (OSError, json.JSONDecodeError):
                    continue
                with self._lock:
                    self._answered.add(name)
                threading.Thread(
                    target=self._guard, args=(name, request), daemon=True
                ).start()
            time.sleep(0.01)

    def _guard(self, name: str, request: dict[str, Any]) -> None:
        try:
            self._reply(name, request)
        except Exception:  # noqa: BLE001 - reported with the failures
            with self._lock:
                self.failures.append(
                    traceback.format_exc(limit=3).strip()
                )

    def _reply(self, name: str, request: dict[str, Any]) -> None:
        messages = list(request.get("messages") or [])
        system = str(messages[0].get("content", "")) if messages else ""
        prompt = (
            str(messages[-1].get("content", "")) if messages else ""
        )
        role = role_of(system)
        with self._lock:
            self.roles.append(role)
            self.prompts.append(
                {
                    "role": role,
                    "system": system,
                    "prompt": prompt,
                    "messages": messages,
                }
            )
        answer = self.answer(role, system, prompt, messages)
        if answer is None:
            with self._lock:
                self.unhandled.append(system[:120])
            self._write_error(name, "no deterministic answer for this role")
            return
        if answer.parts is None:
            self.write(name, json.dumps({"content": answer.content}))
            return
        text_path = self.directory / f"{name}.response.txt"
        with text_path.open("w", encoding="utf-8") as handle:
            for index, part in enumerate(answer.parts):
                if (
                    index == len(answer.parts) - 1
                    and answer.hold is not None
                ):
                    self._wait_event(answer.hold, 15.0)
                    if answer.released is not None:
                        answer.released.set()
                handle.write(part)
                handle.flush()
        self.write(name, json.dumps({"content": answer.content}))

    def _wait_event(self, event: threading.Event, timeout: float) -> None:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            if self._stop_event.is_set():
                return
            if event.wait(0.02):
                return

    def _write_error(self, name: str, detail: str) -> None:
        self.write(name, json.dumps({"error": detail}), error=True)

    def write(
        self, name: str, text: str, *, error: bool = False
    ) -> None:
        suffix = ".error.json" if error else ".response.json"
        temporary = self.directory / f"{name}.tmp"
        temporary.write_text(text, encoding="utf-8")
        os.replace(temporary, self.directory / f"{name}{suffix}")

    def prompts_for(self, role: str) -> list[str]:
        with self._lock:
            return [
                item["prompt"] for item in self.prompts if item["role"] == role
            ]


# ------------------------------------------------------------------ fixture


class ScenarioState:
    """One scenario's fresh engine home with a real project and real daemon."""

    def __init__(self, name: str) -> None:
        started = time.monotonic()
        self.name = name
        self.home = Path(
            tempfile.mkdtemp(prefix=f"forgel-daemon-api-{name}-")
        )
        self.settings = Settings(
            home=self.home,
            registry_path=ROOT / "registry" / "recipes.json",
            templates_path=ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=ROOT / "jurisdiction",
            qa_runtime="local",
            peak_policy="off_peak",
        )
        self.ledger = Ledger(self.settings.db_path)
        self.lifecycle = Lifecycle(self.home)
        self.client = ContractClient(self.home)
        self.bridge: ModelBridge | None = None
        self.projects: list[dict[str, Any]] = []
        self.pid = 0
        self.reset_seconds = time.monotonic() - started

    def start_daemon(self, paused: bool = True) -> dict[str, Any]:
        outcome = self.lifecycle.ensure()
        if not outcome["running"]:
            raise AssertionError(
                "the daemon did not start: "
                + (outcome["stdout"] + outcome["stderr"]).strip()
            )
        self.pid = int(outcome["pid"])
        record_path, _token_path = _local_access_paths(self.home)
        deadline = time.monotonic() + 15.0
        while time.monotonic() < deadline and not record_path.exists():
            time.sleep(0.02)
        if paused:
            held = self.client.call("pause")
            if not (
                held.ok
                and held.payload.get("kind") == "control"
                and held.payload.get("paused") is True
            ):
                raise AssertionError(
                    f"the daemon could not be paused: {held.result}"
                )
        return outcome

    def add_project(self, name: str, brief: str) -> dict[str, Any]:
        project_id = create_project(
            self.settings, self.ledger, name, brief
        )
        record = self.ledger.get_project(project_id)
        if record is None:
            raise AssertionError("the project is missing from the ledger")
        layout = ProjectLayout.detect(record["workspace"])
        repos = layout.metadata().get("repos")
        repo_ids = [
            str(entry["id"])
            for entry in (repos if isinstance(repos, list) else [])
            if isinstance(entry, dict) and entry.get("id")
        ]
        project = {
            "id": project_id,
            "name": name,
            "brief": brief,
            "workspace": record["workspace"],
            "layout": layout,
            "repo_ids": repo_ids,
        }
        self.projects.append(project)
        return project

    def start_bridge(self, answer: Any) -> ModelBridge:
        self.bridge = ModelBridge(self.home / "bridge", answer)
        self.bridge.start()
        return self.bridge

    def close(self) -> None:
        started = time.monotonic()
        try:
            self.lifecycle.stop()
        except Exception:  # noqa: BLE001 - teardown never hides the result
            pass
        if self.bridge is not None:
            self.bridge.stop()
            self.bridge.join(timeout=1.0)
        try:
            self.ledger.close()
        except Exception:  # noqa: BLE001 - teardown never hides the result
            pass
        shutil.rmtree(self.home, ignore_errors=True)
        self.reset_seconds += time.monotonic() - started


# ------------------------------------------------------------ shared helpers


def _projects_by_id(exchange: Exchange) -> list[dict[str, Any]]:
    items = exchange.payload.get("projects")
    return items if isinstance(items, list) else []


def _text_events(output: str) -> list[dict[str, Any]]:
    """The documented progress events of a say output stream."""

    events: list[dict[str, Any]] = []
    for line in output.splitlines():
        text = line.strip()
        if not text.startswith("{"):
            continue
        try:
            item = json.loads(text)
        except json.JSONDecodeError:
            continue
        if isinstance(item, dict):
            events.append(item)
    return events


def _project_matches(value: Any, project: Mapping[str, Any]) -> bool:
    return (
        isinstance(value, dict)
        and str(value.get("id") or "") == str(project["id"])
        and str(value.get("name") or "") == str(project["name"])
    )


# ------------------------------------------------------------------ scenario 1


def lifecycle_facts(observed: Mapping[str, Any]) -> dict[str, bool]:
    ensure = observed["ensure"]
    status = observed["status_after_start"]
    return {
        "the status operation reports no daemon before the start": (
            observed["status_before"]["exit"] == 0
            and observed["status_before"]["stopped"]
            and observed["status_before"]["running"] is False
        ),
        "the daemon starts through its own direct life-cycle operation": (
            ensure["exit"] == 0 and ensure["pid"] > 0
        ),
        "the status operation reports the running daemon and its process": (
            status["exit"] == 0
            and status["running"]
            and status["pid"] == ensure["pid"]
            and bool(observed["pid_alive"])
        ),
        "a second ensure starts no second daemon": (
            observed["ensure_again"]["exit"] == 0
            and observed["ensure_again"]["pid"] == ensure["pid"]
            and observed["status_after_ensure"]["pid"] == ensure["pid"]
        ),
        "projects lists the project with its identity and selection": (
            observed["projects"]["ok"]
            and observed["projects"]["kind"] == "projects"
            and observed["projects"]["session"] == "local"
            and observed["projects"]["has_project"]
            and observed["projects"]["selected"] is False
        ),
        "use selects the project for the session": (
            observed["use"]["ok"]
            and observed["use"]["kind"] == "use"
            and observed["use"]["project_matches"]
            and observed["use"]["session"] == "local"
        ),
        "session reads the selected project and its pending questions": (
            observed["session"]["ok"]
            and observed["session"]["kind"] == "session"
            and observed["session"]["project_matches"]
            and observed["session"]["questions_empty"]
        ),
        "projects reports the selected project": (
            observed["projects_after_use"]["ok"]
            and observed["projects_after_use"]["selected"] is True
        ),
        "project-for resolves the project that owns a folder": (
            observed["project_for"]["ok"]
            and observed["project_for"]["kind"] == "project_for"
            and observed["project_for"]["folder_matches"]
            and observed["project_for"]["project_matches"]
        ),
        "active reads the project holding active work": (
            observed["active"]["ok"]
            and observed["active"]["kind"] == "active"
            and observed["active"]["project_is_null"]
        ),
        "pause reports the paused state": (
            observed["pause"]["ok"]
            and observed["pause"]["kind"] == "control"
            and observed["pause"]["paused"] is True
        ),
        "task queues a task and reports it": (
            observed["task_add"]["ok"]
            and observed["task_add"]["kind"] == "task"
            and bool(observed["task_add"]["task_id"])
            and observed["task_add"]["title_matches"]
        ),
        "tasks lists the queued task with its documented fields": (
            observed["tasks"]["ok"]
            and observed["tasks"]["kind"] == "tasks"
            and observed["tasks"]["project_matches"]
            and observed["tasks"]["has_task"]
            and observed["tasks"]["task_fields"]
        ),
        "status reads the project and its task and release state": (
            observed["status"]["ok"]
            and observed["status"]["kind"] == "status"
            and observed["status"]["project_fields"]
            and observed["status"]["release_null"]
            and observed["status"]["task_listed"]
        ),
        "history reads the session conversation": (
            observed["history"]["ok"]
            and observed["history"]["kind"] == "history"
            and observed["history"]["session"] == "local"
            and observed["history"]["project_matches"]
            and observed["history"]["is_list"]
        ),
        "resume reports the daemon running again": (
            observed["resume"]["ok"]
            and observed["resume"]["kind"] == "control"
            and observed["resume"]["paused"] is False
            and observed["resume"]["session"] == "local"
        ),
        "session releases the selected project": (
            observed["session_release"]["ok"]
            and observed["session_release"]["project_is_null"]
        ),
        "the daemon stops through its own direct life-cycle operation": (
            observed["stop"]["exit"] == 0
            and observed["stop"]["stopped"]
            and observed["stop"]["pid"] == ensure["pid"]
        ),
        "the status operation reports the stopped daemon": (
            observed["status_after_stop"]["exit"] == 0
            and observed["status_after_stop"]["running"] is False
            and observed["status_after_stop"]["stopped"] is True
        ),
        "no endpoint accepts a client connection after the stop": (
            observed["endpoint_closed"] is True
        ),
    }


def scenario_daemon_lifecycle() -> dict[str, Any]:
    state = ScenarioState("daemon_lifecycle")
    try:
        observed: dict[str, Any] = {}
        observed["status_before"] = state.lifecycle.status()
        observed["ensure"] = state.lifecycle.ensure()
        state.pid = int(observed["ensure"].get("pid") or 0)
        observed["status_after_start"] = state.lifecycle.status()
        observed["pid_alive"] = _alive(state.pid)
        observed["ensure_again"] = state.lifecycle.ensure()
        observed["status_after_ensure"] = state.lifecycle.status()

        pause = state.client.call("pause", {"session": "local"})
        observed["pause"] = {
            "ok": pause.ok,
            "kind": str(pause.payload.get("kind") or ""),
            "paused": pause.payload.get("paused") is True,
        }
        resume = state.client.call("resume", {"session": "local"})
        observed["resume"] = {
            "ok": resume.ok,
            "kind": str(resume.payload.get("kind") or ""),
            "paused": resume.payload.get("paused"),
            "session": str(resume.payload.get("session") or ""),
        }
        held = state.client.call("pause", {"session": "local"})
        if not (held.ok and held.payload.get("paused") is True):
            raise AssertionError(
                f"the daemon could not be paused: {held.result}"
            )
        project = state.add_project("demo", "A small local tool.")

        projects = state.client.call("projects", {"session": "local"})
        items = _projects_by_id(projects)
        entry = next(
            (
                item
                for item in items
                if str(item.get("id") or "") == project["id"]
            ),
            {},
        )
        observed["projects"] = {
            "ok": projects.ok,
            "kind": str(projects.payload.get("kind") or ""),
            "session": str(projects.payload.get("session") or ""),
            "has_project": bool(entry)
            and entry.get("name") == project["name"]
            and "generation" in entry
            and "state" in entry,
            "selected": bool(entry.get("selected")),
        }

        use = state.client.call(
            "use", {"project": project["id"], "session": "local"}
        )
        observed["use"] = {
            "ok": use.ok,
            "kind": str(use.payload.get("kind") or ""),
            "session": str(use.payload.get("session") or ""),
            "project_matches": _project_matches(
                use.payload.get("project"), project
            ),
        }
        session = state.client.call("session", {"session": "local"})
        observed["session"] = {
            "ok": session.ok,
            "kind": str(session.payload.get("kind") or ""),
            "project_matches": _project_matches(
                session.payload.get("project"), project
            ),
            "questions_empty": session.payload.get("questions") == [],
        }
        projects_after = state.client.call("projects", {"session": "local"})
        observed["projects_after_use"] = {
            "ok": projects_after.ok,
            "selected": any(
                str(item.get("id") or "") == project["id"]
                and bool(item.get("selected"))
                for item in _projects_by_id(projects_after)
            ),
        }

        folder = Path(str(project["workspace"])) / "program"
        project_for = state.client.call(
            "project-for", {"folder": str(folder), "session": "local"}
        )
        observed["project_for"] = {
            "ok": project_for.ok,
            "kind": str(project_for.payload.get("kind") or ""),
            "folder_matches": str(project_for.payload.get("folder") or "")
            == str(folder),
            "project_matches": _project_matches(
                project_for.payload.get("project"), project
            ),
        }
        active = state.client.call("active", {"session": "local"})
        observed["active"] = {
            "ok": active.ok,
            "kind": str(active.payload.get("kind") or ""),
            "project_is_null": active.payload.get("project") is None,
        }

        added = state.client.call(
            "task",
            {
                "project": project["id"],
                "action": "add",
                "title": "Add the greeting",
                "requirements": ["The tool shows a greeting to the owner."],
                "acceptance": ["The owner sees the greeting when asking."],
                "repo": project["repo_ids"][0],
            },
        )
        task = added.payload.get("task")
        task_record = task if isinstance(task, dict) else {}
        observed["task_add"] = {
            "ok": added.ok,
            "kind": str(added.payload.get("kind") or ""),
            "task_id": str(task_record.get("id") or ""),
            "title_matches": task_record.get("title") == "Add the greeting",
        }
        listed = state.client.call("tasks", {"project": project["id"]})
        tasks = listed.payload.get("tasks")
        task_items = tasks if isinstance(tasks, list) else []
        listed_task = next(
            (
                item
                for item in task_items
                if str(item.get("id") or "")
                == observed["task_add"]["task_id"]
            ),
            {},
        )
        observed["tasks"] = {
            "ok": listed.ok,
            "kind": str(listed.payload.get("kind") or ""),
            "project_matches": _project_matches(
                listed.payload.get("project"), project
            ),
            "has_task": bool(listed_task),
            "task_fields": all(
                key in listed_task
                for key in (
                    "id",
                    "title",
                    "status",
                    "repo_id",
                    "plan_id",
                    "release_id",
                    "summary",
                    "requirements",
                    "acceptance",
                    "constraints",
                    "spec",
                    "created_at",
                )
            ),
        }
        status = state.client.call("status", {"project": project["id"]})
        view = status.payload.get("project")
        project_view = view if isinstance(view, dict) else {}
        observed["status"] = {
            "ok": status.ok,
            "kind": str(status.payload.get("kind") or ""),
            "project_fields": all(
                key in project_view
                for key in (
                    "id",
                    "name",
                    "layout",
                    "recipe",
                    "generation",
                    "checkpoint",
                    "state",
                    "task",
                    "tasks",
                    "staging",
                    "approvals",
                    "reconciliation",
                    "proposals",
                    "events",
                )
            ),
            "release_null": status.payload.get("release") is None,
            "task_listed": any(
                str(item.get("id") or "") == observed["task_add"]["task_id"]
                for item in (project_view.get("tasks") or [])
            ),
        }
        history = state.client.call("history", {"session": "local"})
        observed["history"] = {
            "ok": history.ok,
            "kind": str(history.payload.get("kind") or ""),
            "session": str(history.payload.get("session") or ""),
            "project_matches": _project_matches(
                history.payload.get("project"), project
            ),
            "is_list": isinstance(history.payload.get("history"), list),
        }
        released = state.client.call(
            "session", {"session": "local", "release": True}
        )
        observed["session_release"] = {
            "ok": released.ok,
            "project_is_null": released.payload.get("project") is None,
        }
        observed["stop"] = state.lifecycle.stop()
        observed["status_after_stop"] = state.lifecycle.status()
        observed["endpoint_closed"] = not state.client.reachable()

        facts = lifecycle_facts(observed)
        missing = [name for name, held in facts.items() if not held]
        checks = [
            (
                "the daemon life cycle stays direct while every project and "
                "state operation returns its documented result",
                all(facts.values()),
                "not holding: " + "; ".join(missing) if missing else "",
            )
        ]
        signature = {"facts": {key: bool(value) for key, value in facts.items()}}
        return _result(checks, signature, state.reset_seconds)
    finally:
        state.close()


# ---------------------------------------------------------- endpoint rule


def _write_local_file(path: Path, text: str, mode: int = 0o600) -> None:
    """Write one local daemon file with its documented permission mode."""

    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor = os.open(
        str(path), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, mode
    )
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as handle:
            descriptor = -1
            handle.write(text)
    finally:
        if descriptor >= 0:
            os.close(descriptor)
    os.chmod(path, mode)


def _local_access_paths(home: Path) -> tuple[Path, Path]:
    """The endpoint record and local credential files of ``home``."""

    root = home.expanduser().resolve()
    return root / "daemon.endpoint", root / "daemon.token"


def _fresh_home(root: Path) -> Path:
    home = root / "home"
    home.mkdir(parents=True, exist_ok=True)
    return home


def _client_operation(
    home: Path,
    operation: Sequence[str] | None = None,
    *,
    extra_env: Mapping[str, str] | None = None,
    timeout: float = FORWARD_BOUND_SECONDS,
) -> dict[str, Any]:
    """Run one forwarded client operation through the real product CLI."""

    environment = _engine_environment(home)
    if extra_env:
        environment.update(
            {str(key): str(value) for key, value in extra_env.items()}
        )
    command = [
        sys.executable,
        "-m",
        "forgel",
        *(operation or ["projects", "--json"]),
        "--home",
        str(home),
    ]
    started = time.monotonic()
    try:
        completed = subprocess.run(
            command,
            cwd=str(home),
            env=environment,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return {
            "code": -1,
            "stdout": "",
            "stderr": "",
            "elapsed": time.monotonic() - started,
            "timed_out": True,
            "payload": {},
        }
    stdout = completed.stdout or ""
    stderr = completed.stderr or ""
    payload: dict[str, Any] = {}
    text = stdout.strip()
    if text:
        try:
            value = json.loads(text)
        except json.JSONDecodeError:
            value = None
        if isinstance(value, dict):
            payload = value
    return {
        "code": int(completed.returncode),
        "stdout": stdout,
        "stderr": stderr,
        "elapsed": time.monotonic() - started,
        "timed_out": False,
        "payload": payload,
    }


def endpoint_rule_facts(observed: Mapping[str, Any]) -> dict[str, bool]:
    local = observed["local"]
    untrusted = observed["untrusted"]
    silent = observed["silent"]
    return {
        "the local HTTP endpoint serves the current user automatically and "
        "keeps its interface and credential private to that user": (
            local["stopped_before"]
            and local["operation_ok"]
            and local["bounded"]
            and local["daemon_running"]
            and local["endpoint_present"]
            and local["endpoint_private"]
            and local["credential_present"]
            and local["credential_private"]
            and local["contract_call_ok"]
            and local["second_operation_ok"]
            and local["second_bounded"]
            and local["single_daemon"]
            and local["stopped_after"]
            and local["endpoint_removed"]
        ),
        "a forwarded client operation with no daemon running starts a daemon "
        "and completes within a bounded time through exactly one daemon": (
            local["operation_ok"]
            and local["bounded"]
            and local["daemon_running"]
            and local["single_daemon"]
        ),
        "a local interface the client may not trust is refused clearly "
        "within a bounded time, receives nothing and starts no daemon": (
            untrusted["bounded"]
            and untrusted["refused"]
            and untrusted["message"]
            and untrusted["received_nothing"]
            and untrusted["no_daemon_started"]
        ),
        "a private listener that does not answer as the daemon fails clearly "
        "within a bounded time instead of hanging": (
            silent["bounded"]
            and silent["failed"]
            and silent["message"]
            and silent["no_daemon_started"]
        ),
    }


def _operation_code(outcome: Mapping[str, Any]) -> int:
    try:
        return int(outcome.get("code"))
    except (TypeError, ValueError):
        return 1


def _observe_forwarded_auto_start(
    lifecycle: Lifecycle,
    client: ContractClient,
    home: Path,
) -> dict[str, Any]:
    """A forwarded operation with no daemon running, then one through it."""

    record_path, token_path = _local_access_paths(home)
    before = lifecycle.status()
    first = _client_operation(home)
    after = lifecycle.status()
    first_payload = first.get("payload") or {}
    first_ok = (
        _operation_code(first) == 0
        and first_payload.get("ok") is True
        and str(first_payload.get("kind") or "") == "projects"
    )
    pid = int(after.get("pid") or 0)
    second = _client_operation(home, ["active", "--json"])
    after_second = lifecycle.status()
    second_payload = second.get("payload") or {}
    second_ok = (
        _operation_code(second) == 0
        and second_payload.get("ok") is True
        and str(second_payload.get("kind") or "") == "active"
    )
    call = client.call("projects")
    observed = {
        "stopped_before": before["stopped"] and before["running"] is False,
        "operation_ok": first_ok,
        "bounded": (
            not first["timed_out"]
            and float(first["elapsed"]) <= FORWARD_BOUND_SECONDS
        ),
        "daemon_running": (
            bool(after["running"]) and pid > 0 and _alive(pid)
        ),
        "endpoint_present": record_path.exists(),
        "endpoint_private": _file_state(record_path)[0] == "trusted",
        "credential_present": token_path.exists(),
        "credential_private": _file_state(token_path)[0] == "trusted",
        "contract_call_ok": (
            call.ok and str(call.payload.get("kind") or "") == "projects"
        ),
        "second_operation_ok": second_ok,
        "second_bounded": (
            not second["timed_out"]
            and float(second["elapsed"]) <= FORWARD_BOUND_SECONDS
        ),
        "single_daemon": (
            bool(after_second["running"])
            and int(after_second.get("pid") or 0) == pid
            and _alive(pid)
        ),
        "first_code": first["code"],
        "first_elapsed": round(float(first["elapsed"]), 2),
        "first_timed_out": first["timed_out"],
        "second_code": second["code"],
        "second_elapsed": round(float(second["elapsed"]), 2),
        "second_timed_out": second["timed_out"],
    }
    lifecycle.stop()
    observed["stopped_after"] = not lifecycle.status()["running"]
    observed["endpoint_removed"] = (
        not record_path.exists() and not token_path.exists()
    )
    return observed


def _observe_untrusted_listener(home: Path) -> dict[str, Any]:
    """A local interface whose access files are not private to the user."""

    record_path, token_path = _local_access_paths(home)
    listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        listener.bind(("127.0.0.1", 0))
        listener.listen(8)
        port = int(listener.getsockname()[1])
        _write_local_file(
            record_path,
            json.dumps({"address": "127.0.0.1", "port": port}) + "\n",
            mode=0o666,
        )
        _write_local_file(token_path, "local-token\n", mode=0o666)
        outcome = _client_operation(home)
        listener.settimeout(0.2)
        try:
            connection, _address = listener.accept()
        except OSError:
            received = False
        else:
            received = True
            connection.close()
    finally:
        try:
            listener.close()
        except OSError:
            pass
    payload = outcome.get("payload") or {}
    message = str(payload.get("error") or "")
    stderr = str(outcome.get("stderr") or "")
    status = Lifecycle(home).status()
    return {
        "bounded": (
            not outcome["timed_out"]
            and float(outcome["elapsed"]) <= FORWARD_BOUND_SECONDS
        ),
        "refused": (
            _operation_code(outcome) != 0 and payload.get("ok") is False
        ),
        "message": (
            "refusing to connect" in message
            and "refusing to connect" in stderr
        ),
        "error": message,
        "received_nothing": not received,
        "no_daemon_started": (
            not (home / "daemon.log").exists()
            and status["stopped"]
            and status["running"] is False
        ),
    }


def _observe_silent_listener(home: Path) -> dict[str, Any]:
    """A private listener that never answers as the daemon."""

    record_path, token_path = _local_access_paths(home)
    listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    stop = threading.Event()

    def hold() -> None:
        listener.settimeout(0.2)
        held: list[socket.socket] = []
        try:
            while not stop.is_set():
                try:
                    connection, _address = listener.accept()
                except socket.timeout:
                    continue
                except OSError:
                    break
                held.append(connection)
        finally:
            for connection in held:
                try:
                    connection.close()
                except OSError:
                    pass

    thread = threading.Thread(target=hold, daemon=True)
    try:
        listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        listener.bind(("127.0.0.1", 0))
        listener.listen(8)
        port = int(listener.getsockname()[1])
        _write_local_file(
            record_path,
            json.dumps({"address": "127.0.0.1", "port": port}) + "\n",
        )
        _write_local_file(token_path, "local-token\n")
        thread.start()
        outcome = _client_operation(home)
    finally:
        stop.set()
        thread.join(2)
        try:
            listener.close()
        except OSError:
            pass
    payload = outcome.get("payload") or {}
    message = str(payload.get("error") or "")
    stderr = str(outcome.get("stderr") or "")
    status = Lifecycle(home).status()
    return {
        "bounded": (
            not outcome["timed_out"]
            and float(outcome["elapsed"]) <= FORWARD_BOUND_SECONDS
        ),
        "failed": (
            _operation_code(outcome) != 0 and payload.get("ok") is False
        ),
        "message": (
            "did not answer" in message and "did not answer" in stderr
        ),
        "error": message,
        "no_daemon_started": (
            not (home / "daemon.log").exists()
            and status["stopped"]
            and status["running"] is False
        ),
    }


def scenario_endpoint_rule() -> dict[str, Any]:
    reset_seconds = 0.0
    roots: list[Path] = []
    lifecycles: list[Lifecycle] = []
    observed: dict[str, Any] = {}

    def fresh() -> Path:
        nonlocal reset_seconds
        moment = time.monotonic()
        root = Path(tempfile.mkdtemp(prefix="f-"))
        roots.append(root)
        reset_seconds += time.monotonic() - moment
        return root

    try:
        local_home = _fresh_home(fresh())
        local_lifecycle = Lifecycle(local_home)
        lifecycles.append(local_lifecycle)
        observed["local"] = _observe_forwarded_auto_start(
            local_lifecycle,
            ContractClient(local_home),
            local_home,
        )

        untrusted_home = _fresh_home(fresh())
        observed["untrusted"] = _observe_untrusted_listener(untrusted_home)

        silent_home = _fresh_home(fresh())
        observed["silent"] = _observe_silent_listener(silent_home)

        facts = endpoint_rule_facts(observed)
        missing = [name for name, held in facts.items() if not held]
        detail = "not holding: " + "; ".join(missing) if missing else ""
        if missing:
            detail += "; observed: " + json.dumps(
                observed, ensure_ascii=False, default=str
            )
        checks = [
            (
                "the local HTTP access rule holds for automatic private "
                "local access, forwarded client auto-start, an untrusted "
                "interface and a private silent listener",
                all(facts.values()),
                detail,
            )
        ]
        signature = {
            "facts": {key: bool(value) for key, value in facts.items()}
        }
    finally:
        moment = time.monotonic()
        for lifecycle in lifecycles:
            try:
                lifecycle.stop()
            except Exception:  # noqa: BLE001 - teardown never hides a result
                pass
        for root in roots:
            shutil.rmtree(root, ignore_errors=True)
        reset_seconds += time.monotonic() - moment
    return _result(checks, signature, reset_seconds)


# ------------------------------------------------------------------ scenario 2


def error_facts(observed: Mapping[str, Any]) -> dict[str, bool]:
    return {
        "an unknown parameter is rejected with the invalid-parameter error": (
            observed["unknown_param"]["ok"] is False
            and observed["unknown_param"]["code"] == "invalid_params"
            and observed["unknown_param"]["message"]
        ),
        "a wrongly typed parameter is rejected with the invalid-parameter "
        "error": (
            observed["wrong_type"]["ok"] is False
            and observed["wrong_type"]["code"] == "invalid_params"
            and observed["wrong_type"]["message"]
        ),
        "an unknown context field is rejected with the invalid-parameter "
        "error": (
            observed["unknown_context"]["ok"] is False
            and observed["unknown_context"]["code"] == "invalid_params"
            and observed["unknown_context"]["message"]
        ),
        "a malformed request is rejected with the malformed-request error": (
            observed["malformed_type"]["ok"] is False
            and observed["malformed_type"]["code"] == "malformed_request"
            and observed["malformed_type"]["message"]
        ),
        "a non-object parameter container is rejected as malformed": (
            observed["malformed_params"]["ok"] is False
            and observed["malformed_params"]["code"] == "malformed_request"
            and observed["malformed_params"]["message"]
        ),
        "an unknown operation is rejected with the unsupported-operation "
        "error naming the supported operations": (
            observed["unsupported"]["ok"] is False
            and observed["unsupported"]["code"] == "unsupported_operation"
            and observed["unsupported"]["names_operations"]
            and observed["unsupported"]["message"]
        ),
        "a failing operation is reported with the operation-failed error": (
            observed["operation_failed"]["ok"] is False
            and observed["operation_failed"]["code"] == "operation_failed"
            and observed["operation_failed"]["message"]
        ),
        "the daemon keeps running and serves later operations normally": (
            observed["recovery"]["ok"]
            and observed["recovery"]["kind"] == "projects"
            and observed["running"]
            and observed["pid_same"]
        ),
    }


def _error_summary(exchange: Exchange, **extra: Any) -> dict[str, Any]:
    return {
        "ok": exchange.ok,
        "code": exchange.code,
        "message": str(exchange.error.get("message") or ""),
        **extra,
    }


def scenario_contract_errors() -> dict[str, Any]:
    state = ScenarioState("contract_errors")
    try:
        state.start_daemon(paused=True)
        project = state.add_project("demo", "A small local tool.")
        client = state.client
        observed: dict[str, Any] = {}
        observed["unknown_param"] = _error_summary(
            client.call("say", {"text": "hello", "bogus": 1})
        )
        observed["wrong_type"] = _error_summary(
            client.call("history", {"limit": "many"})
        )
        observed["unknown_context"] = _error_summary(
            client.call(
                "projects",
                None,
                context={"cwd": str(project["workspace"]), "bogus": True},
            )
        )
        observed["malformed_type"] = _error_summary(
            client.raw(json.dumps(["not", "an", "object"]))
        )
        observed["malformed_params"] = _error_summary(
            client.raw(json.dumps({"params": ["projects"]}))
        )
        unsupported = client.call("teleport")
        supported = unsupported.error.get("supported_operations")
        names = (
            set(str(item) for item in supported)
            if isinstance(supported, list)
            else set()
        )
        observed["unsupported"] = _error_summary(
            unsupported,
            names_operations={
                "say",
                "projects",
                "questions",
                "answer",
                "interrupt",
                "subscribe",
            }.issubset(names),
        )
        observed["operation_failed"] = _error_summary(
            client.call("status", {"project": "missing-project"})
        )
        recovery = client.call("projects")
        observed["recovery"] = {
            "ok": recovery.ok,
            "kind": str(recovery.payload.get("kind") or ""),
        }
        status = state.lifecycle.status()
        observed["running"] = bool(status["running"])
        observed["pid_same"] = status["pid"] == state.pid

        facts = error_facts(observed)
        missing = [name for name, held in facts.items() if not held]
        checks = [
            (
                "every contract-invalid request yields its documented "
                "structured error and the daemon keeps serving",
                all(facts.values()),
                "not holding: " + "; ".join(missing) if missing else "",
            )
        ]
        signature = {"facts": {key: bool(value) for key, value in facts.items()}}
        return _result(checks, signature, state.reset_seconds)
    finally:
        state.close()


# ------------------------------------------------------------------ scenario 3


def live_facts(observed: Mapping[str, Any]) -> dict[str, bool]:
    stream = observed["stream"]
    return {
        "the subscribed client is acknowledged and receives the snapshot "
        "first": (
            stream["ack_type"] == "subscribed"
            and stream["ack_operation"] == "subscribe"
            and stream["ack_project_matches"]
            and stream["first_event"] == "snapshot"
            and stream["snapshot_project_matches"]
            and stream["snapshot_has_fields"]
        ),
        "the message produces the documented successful result with the "
        "reply": (
            observed["say"]["ok"]
            and observed["say"]["kind"] == "answer"
            and observed["say"]["request_id_matches"]
            and observed["say"]["text_matches"]
        ),
        "the reply's own text arrives as documented live progress events "
        "before the operation completes": (
            observed["output"]["count"] >= 1
            and observed["output"]["all_documented"]
            and observed["output"]["live_present"]
            and observed["output"]["concatenated_matches"]
            and observed["output"]["first_before_completion"]
        ),
        "the live work-event stream reports the owner-message activity "
        "while the request is in flight": (
            observed["stream_activity"]["arrived"]
            and observed["stream_activity"]["action_matches"]
            and observed["stream_activity"]["project_matches"]
            and observed["stream_activity"]["before_completion"]
        ),
        "events arrive in the order the daemon produced them": (
            stream["snapshot_first"]
            and observed["ordering"]["running_before_completed"]
            and observed["ordering"]["completed_before_next_operation"]
            and stream["all_attributed"]
        ),
        "events arrive by subscription without the client asking "
        "repeatedly": stream["client_frames"] == 1,
        "the conversation records the message and the answer": (
            observed["history"]["ok"]
            and observed["history"]["has_user_message"]
            and observed["history"]["has_answer"]
        ),
    }


def _text_progress(frame: Mapping[str, Any]) -> dict[str, Any] | None:
    if frame.get("type") != "output":
        return None
    text = str(frame.get("data") or "").strip()
    if not text.startswith("{"):
        return None
    try:
        item = json.loads(text)
    except json.JSONDecodeError:
        return None
    if (
        isinstance(item, dict)
        and item.get("kind") == "text"
        and isinstance(item.get("text"), str)
        and isinstance(item.get("live"), bool)
    ):
        return item
    return None


LIVE_MESSAGE = "Tell the owner how the work stands."
LIVE_ANSWER = "Streamed answer part one, part two."
LIVE_PARTS = [
    '{"kind": "answer", "reply": "Streamed answer part one, ',
    'part two."}',
]


def scenario_live_delivery() -> dict[str, Any]:
    state = ScenarioState("live_delivery")
    try:
        state.start_daemon(paused=True)
        project = state.add_project("demo", "A small local tool.")
        hold = threading.Event()
        released = threading.Event()

        def answer(role: str, system: str, prompt: str, messages: list[Any]):
            if role == "classify":
                return Answer(
                    json.dumps({"kind": "question", "reason": "a question"})
                )
            if role == "agent":
                return Answer(
                    json.dumps(
                        {"kind": "answer", "reply": LIVE_ANSWER},
                        ensure_ascii=False,
                    ),
                    parts=LIVE_PARTS,
                    hold=hold,
                    released=released,
                )
            return None

        state.start_bridge(answer)
        client = state.client
        observed: dict[str, Any] = {}

        subscription = client.subscribe(project["id"])
        try:
            ack = subscription.wait_ack(timeout=20.0) or {}
            first_event = subscription.wait_event(
                lambda event: True, timeout=20.0
            )
            first_frame = first_event[2] if first_event is not None else {}
            events = subscription.events()
            stream_before = subscription.connection.sent
            observed["stream"] = {
                "ack_type": str(ack.get("type") or ""),
                "ack_operation": str(ack.get("operation") or ""),
                "ack_project_matches": str(ack.get("project") or "")
                == project["id"],
                "first_event": str(first_frame.get("event") or ""),
                "snapshot_project_matches": str(first_frame.get("project") or "")
                == project["id"],
                "snapshot_has_fields": isinstance(first_frame.get("tasks"), list)
                and isinstance(first_frame.get("releases"), list)
                and "work" in first_frame,
                "snapshot_first": bool(events)
                and events[0][1].get("event") == "snapshot",
                "client_frames": 0,
                "all_attributed": False,
            }

            say_connection = Connection(client, "say")
            say_first: dict[str, Any] | None = None
            stream_running: dict[str, Any] | None = None
            try:
                say_connection.send(
                    client._frame(
                        "say",
                        {
                            "text": LIVE_MESSAGE,
                            "project": project["id"],
                            "actor": "owner",
                        },
                        "say-live-1",
                        API_VERSION,
                        None,
                    )
                )
                say_connection.start()
                found_text = say_connection.wait(
                    lambda frame: _text_progress(frame) is not None,
                    timeout=25.0,
                )
                if found_text is not None:
                    say_first = _text_progress(found_text[2])
                found_event = subscription.wait_event(
                    lambda event: (
                        event.get("event") == "activity"
                        and event.get("action") == "handle the owner message"
                        and event.get("state") == "running"
                        and event.get("target") == LIVE_MESSAGE
                        and event.get("project") == project["id"]
                    ),
                    timeout=25.0,
                )
                if found_event is not None:
                    stream_running = found_event[2]
                first_before_completion = (
                    say_first is not None
                    and say_connection.result_frame is None
                    and not released.is_set()
                )
                stream_before_completion = (
                    stream_running is not None
                    and say_connection.result_frame is None
                    and not released.is_set()
                )
                hold.set()
                result = say_connection.wait_result(timeout=60.0)
                output = say_connection.output_text()
            finally:
                say_connection.close()

            text_events = [
                item
                for item in _text_events(output)
                if item.get("kind") == "text"
            ]
            observed["output"] = {
                "count": len(text_events),
                "all_documented": all(
                    isinstance(item.get("text"), str)
                    and isinstance(item.get("live"), bool)
                    for item in text_events
                ),
                "live_present": any(bool(item.get("live")) for item in text_events),
                "concatenated_matches": "".join(
                    str(item.get("text") or "") for item in text_events
                )
                == LIVE_ANSWER,
                "first_before_completion": first_before_completion,
            }
            payload = result.get("result") if isinstance(result.get("result"), dict) else {}
            observed["say"] = {
                "ok": bool(result.get("ok")),
                "kind": str(payload.get("kind") or ""),
                "request_id_matches": result.get("request_id") == "say-live-1",
                "text_matches": payload.get("text") == LIVE_ANSWER,
            }
            observed["stream_activity"] = {
                "arrived": stream_running is not None,
                "action_matches": bool(stream_running)
                and stream_running.get("action") == "handle the owner message",
                "project_matches": bool(stream_running)
                and stream_running.get("project") == project["id"],
                "before_completion": stream_before_completion,
            }

            activity_id = (
                str(stream_running.get("id") or "") if stream_running else ""
            )
            subscription.wait_event(
                lambda event: (
                    event.get("event") == "activity"
                    and str(event.get("id") or "") == activity_id
                    and event.get("state") == "completed"
                ),
                timeout=20.0,
            )
            client.call("projects")
            subscription.wait_event(
                lambda event: (
                    event.get("event") == "activity"
                    and event.get("action") == "serve the client operation"
                    and event.get("target") == "projects"
                    and event.get("state") == "running"
                ),
                timeout=20.0,
            )
            events = subscription.events()
            positions: dict[str, int] = {}
            for index, (_seq, event) in enumerate(events):
                if event.get("event") == "snapshot" and "snapshot" not in positions:
                    positions["snapshot"] = index
                if (
                    event.get("event") == "activity"
                    and str(event.get("id") or "") == activity_id
                    and event.get("state") == "running"
                    and "running" not in positions
                ):
                    positions["running"] = index
                if (
                    event.get("event") == "activity"
                    and str(event.get("id") or "") == activity_id
                    and event.get("state") == "completed"
                    and "completed" not in positions
                ):
                    positions["completed"] = index
                if (
                    event.get("event") == "activity"
                    and event.get("action") == "serve the client operation"
                    and event.get("target") == "projects"
                    and event.get("state") == "running"
                    and "next" not in positions
                ):
                    positions["next"] = index
            observed["ordering"] = {
                "running_before_completed": (
                    "running" in positions
                    and "completed" in positions
                    and positions["running"] < positions["completed"]
                ),
                "completed_before_next_operation": (
                    "completed" in positions
                    and "next" in positions
                    and positions["completed"] < positions["next"]
                ),
            }
            observed["stream"]["snapshot_first"] = (
                "snapshot" in positions
                and positions.get("snapshot", 1) == 0
            )
            observed["stream"]["all_attributed"] = all(
                frame.get("api_version") == API_VERSION
                and frame.get("type") == "event"
                and isinstance(frame.get("project"), str)
                and isinstance(frame.get("release"), str)
                and isinstance(frame.get("task"), str)
                and isinstance(frame.get("stage"), str)
                and bool(frame.get("event"))
                for _seq, frame in events
            )
            observed["stream"]["client_frames"] = subscription.connection.sent
        finally:
            subscription.close()

        history = client.call("history", {"session": "local"})
        items = history.payload.get("history")
        turns = items if isinstance(items, list) else []
        observed["history"] = {
            "ok": history.ok,
            "has_user_message": any(
                turn.get("role") == "user" and turn.get("text") == LIVE_MESSAGE
                for turn in turns
            ),
            "has_answer": any(
                turn.get("role") == "assistant"
                and turn.get("text") == LIVE_ANSWER
                for turn in turns
            ),
        }

        facts = live_facts(observed)
        missing = [name for name, held in facts.items() if not held]
        checks = [
            (
                "the live event stream and the streamed reply reach the "
                "contract client while the work is still in progress",
                all(facts.values()),
                "not holding: " + "; ".join(missing) if missing else "",
            )
        ]
        signature = {"facts": {key: bool(value) for key, value in facts.items()}}
        return _result(checks, signature, state.reset_seconds)
    finally:
        state.close()


# ------------------------------------------------------------------ scenario 4

QUESTION_A = "Which storage does the tool use for its data?"
OPTIONS_A = [
    {"label": "Local file", "description": "One file next to the tool"},
    {"label": "Server database", "description": "A database the server owns"},
    {"label": "No storage", "description": "The tool keeps nothing"},
]
QUESTION_B = "Which output format should the tool print?"
OPTIONS_B = [
    {"label": "Plain text", "description": "Lines a person reads"},
    {"label": "Structured data", "description": "One object per answer"},
]
GOAL_A = "Give the tool an owner-facing greeting with a stored greeting."
GOAL_B = "Give the tool a summary of its recorded owner decisions."
CHOSEN_A = ["Local file", "No storage"]
FREE_TEXT_A = "keep it beside the owner's notes"
CHOSEN_B = ["Plain text"]


class QuestionsResponder:
    """Deterministic answers of the external model provider for questions."""

    def __init__(self) -> None:
        self.plan_repos = "api"

    def _question_for(self, prompt: str) -> dict[str, Any] | None:
        goal = _section(
            prompt,
            "Latest owner request:\n",
            "\n\nReal conversation history:",
        )
        if goal == GOAL_A:
            return {
                "question": QUESTION_A,
                "options": OPTIONS_A,
                "multi_select": True,
            }
        if goal == GOAL_B:
            return {
                "question": QUESTION_B,
                "options": OPTIONS_B,
                "multi_select": False,
            }
        return None

    def __call__(self, role: str, system: str, prompt: str, messages: list[Any]):
        if role == "product":
            current_text = _section(
                prompt,
                "Current product description:\n",
                "\n\nLatest owner request:",
            )
            try:
                data = json.loads(current_text)
            except (TypeError, json.JSONDecodeError):
                data = {}
            if not isinstance(data, dict):
                data = {}
            question = self._question_for(prompt)
            if question is not None and (
                "Owner decisions on your questions (binding"
                not in prompt
            ):
                asked = dict(data)
                asked["question"] = question
                asked["reason"] = "The owner has to settle this decision."
                return Answer(json.dumps(asked, ensure_ascii=False))
            data["question"] = None
            data["reason"] = "The recorded description still holds."
            return Answer(json.dumps(data, ensure_ascii=False))
        if role == "sizing":
            return Answer(
                json.dumps(
                    {
                        "sizing": {
                            "kind": "one_release",
                            "releases": [
                                {
                                    "title": "Deliver the tool",
                                    "functionality": (
                                        "The tool delivers the owner's request."
                                    ),
                                }
                            ],
                        },
                        "reason": "One small change.",
                    },
                    ensure_ascii=False,
                )
            )
        if role == "planner":
            return Answer(
                json.dumps(
                    {
                        "notes": "One task delivering the owner's request.",
                        "repositories": [],
                        "tasks": [
                            {
                                "title": "Add the greeting feature",
                                "summary": "Deliver the recorded request.",
                                "repo_id": self.plan_repos,
                                "depends_on": [],
                            }
                        ],
                    },
                    ensure_ascii=False,
                )
            )
        if role == "spec":
            return Answer(
                json.dumps(
                    {
                        "kind": "spec",
                        "problem": "The tool has no owner-facing greeting yet.",
                        "outcome": "The owner sees a greeting from the tool.",
                        "requirements": [
                            "The tool shows a greeting to the owner."
                        ],
                        "acceptance": [
                            "The owner sees the greeting when asking the tool."
                        ],
                        "constraints": [],
                        "non_goals": [],
                        "assumptions": [],
                        "risks": [],
                        "open_questions": [],
                    },
                    ensure_ascii=False,
                )
            )
        if role == "gate":
            return Answer(
                json.dumps(
                    {"sufficient": True, "findings": [], "coverage": []}
                )
            )
        return None


def questions_facts(observed: Mapping[str, Any]) -> dict[str, bool]:
    return {
        "an agent question asked during planning is recorded and reported "
        "to the caller": (
            observed["plan_a"]["failed_with"]
            == "operation_failed"
            and observed["plan_a"]["names_question"]
            and observed["plan_b"]["failed_with"] == "operation_failed"
            and observed["plan_b"]["names_question"]
        ),
        "several pending questions are listed as one ordered list with their "
        "options and project": (
            observed["questions_all"]["ok"]
            and observed["questions_all"]["kind"] == "questions"
            and observed["questions_all"]["count"] == 2
            and observed["questions_all"]["ordered"]
            and observed["questions_all"]["documented"]
            and observed["questions_all"]["options_documented"]
        ),
        "a project-scoped listing returns only that project's question": (
            observed["questions_a"]["ok"]
            and observed["questions_a"]["count"] == 1
            and observed["questions_a"]["project_matches"]
        ),
        "a single-select question is answered with one offered option and "
        "the recorded decision matches": (
            observed["answer_b"]["ok"]
            and observed["answer_b"]["kind"] == "answer"
            and observed["answer_b"]["status"] == "answered"
            and observed["answer_b"]["choices_match"]
            and observed["answer_b"]["own_text"] is False
            and observed["answer_b"]["declined"] is False
        ),
        "a multi-select question is answered with several choices and free "
        "text and the recorded decision matches": (
            observed["answer_a"]["ok"]
            and observed["answer_a"]["kind"] == "answer"
            and observed["answer_a"]["status"] == "answered"
            and observed["answer_a"]["choices_match"]
            and observed["answer_a"]["text_matches"]
            and observed["answer_a"]["own_text"] is True
            and observed["answer_a"]["declined"] is False
        ),
        "settled questions leave the pending list and a repeated answer is "
        "refused": (
            observed["questions_after"]["ok"]
            and observed["questions_after"]["count"] == 0
            and observed["answer_again"]["ok"] is False
            and observed["answer_again"]["code"] == "operation_failed"
        ),
        "the conversation history records the questions and the answers the "
        "client supplied": (
            observed["history"]["ok"]
            and observed["history"]["question_turn"]
            and observed["history"]["answer_turn"]
        ),
        "the daemon continues after the client's answer with the recorded "
        "answer reaching the agent": (
            observed["plan_continue"]["ok"]
            and observed["plan_continue"]["kind"] == "plan"
            and observed["plan_continue"]["has_plan_id"]
            and observed["plan_continue"]["not_paused"]
            and observed["plan_continue"]["has_tasks"]
            and observed["planner_prompt"]["contains_choices"]
            and observed["planner_prompt"]["contains_free_text"]
        ),
        "the continued plan records its tasks and release state": (
            observed["tasks"]["ok"]
            and observed["tasks"]["has_task"]
            and observed["status"]["ok"]
            and observed["status"]["release_present"]
            and observed["status"]["task_listed"]
        ),
    }


def _question_documented(item: Mapping[str, Any]) -> bool:
    options = item.get("options")
    return (
        bool(str(item.get("id") or ""))
        and str(item.get("agent") or "") == "product"
        and bool(str(item.get("prompt") or ""))
        and isinstance(options, list)
        and bool(options)
        and all(
            isinstance(option, dict)
            and bool(str(option.get("label") or ""))
            and isinstance(option.get("description"), str)
            for option in options
        )
        and isinstance(item.get("multi_select"), bool)
        and item.get("free_text") is True
        and bool(str(item.get("asked_at") or ""))
        and str(item.get("status") or "") == "pending"
        and item.get("answer") is None
        and isinstance(item.get("project"), dict)
        and bool(str(item["project"].get("id") or ""))
    )


def scenario_questions_and_answers() -> dict[str, Any]:
    state = ScenarioState("questions_and_answers")
    try:
        state.start_daemon(paused=True)
        alpha = state.add_project("alpha", "The first local tool.")
        beta = state.add_project("beta", "The second local tool.")
        responder = QuestionsResponder()
        responder.plan_repos = alpha["repo_ids"][0]
        bridge = state.start_bridge(responder)
        client = state.client
        observed: dict[str, Any] = {}

        first = client.call(
            "plan", {"project": alpha["id"], "goal": GOAL_A}
        )
        second = client.call(
            "plan", {"project": beta["id"], "goal": GOAL_B}
        )
        observed["plan_a"] = {
            "failed_with": "" if first.ok else first.code,
            "names_question": QUESTION_A in str(first.error.get("message") or ""),
        }
        observed["plan_b"] = {
            "failed_with": "" if second.ok else second.code,
            "names_question": QUESTION_B in str(second.error.get("message") or ""),
        }

        listing = client.call("questions")
        items = listing.payload.get("questions")
        questions = items if isinstance(items, list) else []
        observed["questions_all"] = {
            "ok": listing.ok,
            "kind": str(listing.payload.get("kind") or ""),
            "count": len(questions),
            "ordered": (
                len(questions) == 2
                and str(questions[0].get("project", {}).get("id") or "")
                == alpha["id"]
                and str(questions[1].get("project", {}).get("id") or "")
                == beta["id"]
                and questions[0].get("prompt") == QUESTION_A
                and questions[1].get("prompt") == QUESTION_B
            ),
            "documented": len(questions) == 2
            and all(_question_documented(item) for item in questions),
            "options_documented": (
                len(questions) == 2
                and [option["label"] for option in questions[0]["options"]]
                == [option["label"] for option in OPTIONS_A]
                and [option["description"] for option in questions[0]["options"]]
                == [option["description"] for option in OPTIONS_A]
                and [option["label"] for option in questions[1]["options"]]
                == [option["label"] for option in OPTIONS_B]
            ),
        }
        question_a = str(questions[0].get("id") or "") if questions else ""
        question_b = str(questions[1].get("id") or "") if len(questions) > 1 else ""

        scoped = client.call("questions", {"project": alpha["id"]})
        scoped_items = scoped.payload.get("questions")
        scoped_list = scoped_items if isinstance(scoped_items, list) else []
        observed["questions_a"] = {
            "ok": scoped.ok,
            "count": len(scoped_list),
            "project_matches": all(
                str(item.get("project", {}).get("id") or "") == alpha["id"]
                for item in scoped_list
            ),
        }

        answer_a = client.call(
            "answer",
            {
                "project": alpha["id"],
                "question_id": question_a,
                "options": CHOSEN_A,
                "text": FREE_TEXT_A,
            },
        )
        decision_a = answer_a.payload.get("decision") or {}
        recorded_a = answer_a.payload.get("question") or {}
        observed["answer_a"] = {
            "ok": answer_a.ok,
            "kind": str(answer_a.payload.get("kind") or ""),
            "status": str(recorded_a.get("status") or ""),
            "choices_match": [
                item.get("label")
                for item in (decision_a.get("choices") or [])
            ]
            == CHOSEN_A
            and [
                item.get("description")
                for item in (decision_a.get("choices") or [])
            ]
            == [
                option["description"]
                for option in OPTIONS_A
                if option["label"] in CHOSEN_A
            ],
            "text_matches": decision_a.get("text") == FREE_TEXT_A,
            "own_text": bool(decision_a.get("own_text")),
            "declined": bool(decision_a.get("declined")),
        }
        answer_b = client.call(
            "answer",
            {
                "project": beta["id"],
                "question_id": question_b,
                "options": CHOSEN_B,
            },
        )
        decision_b = answer_b.payload.get("decision") or {}
        recorded_b = answer_b.payload.get("question") or {}
        observed["answer_b"] = {
            "ok": answer_b.ok,
            "kind": str(answer_b.payload.get("kind") or ""),
            "status": str(recorded_b.get("status") or ""),
            "choices_match": [
                item.get("label")
                for item in (decision_b.get("choices") or [])
            ]
            == CHOSEN_B,
            "own_text": bool(decision_b.get("own_text")),
            "declined": bool(decision_b.get("declined")),
        }

        after = client.call("questions")
        after_items = after.payload.get("questions")
        observed["questions_after"] = {
            "ok": after.ok,
            "count": len(after_items) if isinstance(after_items, list) else -1,
        }
        again = client.call(
            "answer",
            {
                "project": alpha["id"],
                "question_id": question_a,
                "options": [CHOSEN_A[0]],
            },
        )
        observed["answer_again"] = {
            "ok": again.ok,
            "code": again.code,
        }

        client.call("use", {"project": alpha["id"], "session": "local"})
        history = client.call("history", {"session": "local"})
        turns = history.payload.get("history")
        history_items = turns if isinstance(turns, list) else []
        question_turn = next(
            (
                turn
                for turn in history_items
                if turn.get("role") == "question"
                and turn.get("question") == question_a
            ),
            {},
        )
        answer_turn = next(
            (
                turn
                for turn in history_items
                if turn.get("role") == "answer"
                and turn.get("question") == question_a
            ),
            {},
        )
        observed["history"] = {
            "ok": history.ok,
            "question_turn": bool(question_turn)
            and question_turn.get("multi_select") is True
            and [option.get("label") for option in question_turn.get("options") or []]
            == [option["label"] for option in OPTIONS_A],
            "answer_turn": bool(answer_turn)
            and list(answer_turn.get("choices") or []) == CHOSEN_A
            and answer_turn.get("own_text") is True
            and answer_turn.get("declined") is False
            and FREE_TEXT_A in str(answer_turn.get("text") or ""),
        }

        continuation = client.call(
            "plan", {"project": alpha["id"], "goal": GOAL_A}
        )
        plan_payload = continuation.payload.get("plan") or {}
        plan_tasks = plan_payload.get("tasks")
        planner_prompts = bridge.prompts_for("planner")
        decision_prompt = planner_prompts[-1] if planner_prompts else ""
        observed["plan_continue"] = {
            "ok": continuation.ok,
            "kind": str(continuation.payload.get("kind") or ""),
            "has_plan_id": bool(str(plan_payload.get("id") or "")),
            "not_paused": plan_payload.get("paused") is not True,
            "has_tasks": isinstance(plan_tasks, list) and bool(plan_tasks),
        }
        observed["planner_prompt"] = {
            "contains_choices": all(
                label in decision_prompt for label in CHOSEN_A
            ),
            "contains_free_text": FREE_TEXT_A in decision_prompt,
        }

        tasks = client.call("tasks", {"project": alpha["id"]})
        task_items = tasks.payload.get("tasks")
        observed["tasks"] = {
            "ok": tasks.ok,
            "has_task": any(
                str(item.get("title") or "") == "Add the greeting feature"
                for item in (task_items if isinstance(task_items, list) else [])
            ),
        }
        status = client.call("status", {"project": alpha["id"]})
        release = status.payload.get("release")
        view = status.payload.get("project")
        project_view = view if isinstance(view, dict) else {}
        observed["status"] = {
            "ok": status.ok,
            "release_present": (
                isinstance(release, dict)
                and bool(str(release.get("id") or ""))
                and bool(str(release.get("title") or ""))
                and bool(str(release.get("status") or ""))
            ),
            "task_listed": any(
                str(item.get("title") or "") == "Add the greeting feature"
                for item in (project_view.get("tasks") or [])
            ),
        }

        facts = questions_facts(observed)
        missing = [name for name, held in facts.items() if not held]
        checks = [
            (
                "agent questions, their answers and the agent's continuation "
                "work through the contract against the real daemon",
                all(facts.values()),
                "not holding: " + "; ".join(missing) if missing else "",
            )
        ]
        signature = {"facts": {key: bool(value) for key, value in facts.items()}}
        return _result(checks, signature, state.reset_seconds)
    finally:
        state.close()


# ------------------------------------------------------------------ scenario 5

INTERRUPT_MESSAGE = "Stream a long answer to the owner."
INTERRUPT_PARTIAL = "Partial answer before interrupt"
INTERRUPT_TEXT = "Partial answer before interrupt and text never delivered."
INTERRUPT_PARTS = [
    '{"kind": "answer", "reply": "Partial answer before interrupt ',
    'and text never delivered."}',
]
AFTER_MESSAGE = "Continue the conversation after the interrupt."
AFTER_ANSWER = "Answer after the interruption."


def interrupt_facts(observed: Mapping[str, Any]) -> dict[str, bool]:
    return {
        "the in-flight message streams part of its answer before the "
        "interrupt": (
            observed["partial"]["arrived"]
            and observed["partial"]["live"]
            and INTERRUPT_PARTIAL in observed["partial"]["text"]
            and observed["in_flight"]
        ),
        "an in-flight request is interrupted while it runs and reported as "
        "interrupted": (
            observed["interrupt"]["ok"]
            and observed["interrupt"]["kind"] == "interrupt"
            and observed["interrupt"]["request_id_matches"]
            and observed["interrupt"]["interrupted"] is True
            and observed["interrupt"]["reason"] == ""
            and observed["interrupt"]["operation"] == "say"
            and observed["interrupt"]["project_matches"]
            and observed["interrupt"]["accepted_while_running"]
        ),
        "the interrupted request delivers no further text and carries the "
        "part already delivered": (
            observed["say_result"]["ok"] is False
            and observed["say_result"]["code"] == "interrupted"
            and observed["say_result"]["kind"] == "interrupted"
            and observed["say_result"]["interrupted"] is True
            and observed["say_result"]["text_matches"]
            and observed["say_result"]["error_states_it"]
            and observed["say_result"]["no_further_text"]
        ),
        "the conversation records the interrupted answer and keeps it as "
        "the context of the next message": (
            observed["history"]["has_interrupted"]
            and observed["history"]["text_matches"]
            and observed["next_say"]["ok"]
            and observed["next_say"]["kind"] == "answer"
            and observed["next_say"]["text_matches"]
            and observed["agent_prompt"]["contains_partial"]
        ),
        "the daemon serves later operations normally after the "
        "interruption": (
            observed["still"]["projects_ok"]
            and observed["still"]["running"]
            and observed["still"]["pid_same"]
        ),
        "interrupting an unknown request reports that nothing was "
        "interrupted": (
            observed["unknown_interrupt"]["ok"]
            and observed["unknown_interrupt"]["interrupted"] is False
            and observed["unknown_interrupt"]["reason"] == "unknown"
            and observed["unknown_interrupt"]["message"]
        ),
    }


def scenario_interrupt_in_flight() -> dict[str, Any]:
    state = ScenarioState("interrupt_in_flight")
    try:
        state.start_daemon(paused=True)
        project = state.add_project("demo", "A small local tool.")
        hold = threading.Event()

        def answer(role: str, system: str, prompt: str, messages: list[Any]):
            if role == "classify":
                return Answer(
                    json.dumps({"kind": "question", "reason": "a question"})
                )
            if role == "agent":
                if AFTER_MESSAGE in prompt:
                    return Answer(
                        json.dumps(
                            {"kind": "answer", "reply": AFTER_ANSWER},
                            ensure_ascii=False,
                        )
                    )
                return Answer(
                    json.dumps(
                        {"kind": "answer", "reply": INTERRUPT_TEXT},
                        ensure_ascii=False,
                    ),
                    parts=INTERRUPT_PARTS,
                    hold=hold,
                )
            return None

        state.start_bridge(answer)
        client = state.client
        observed: dict[str, Any] = {}

        say_connection = Connection(client, "say")
        try:
            say_connection.send(
                client._frame(
                    "say",
                    {
                        "text": INTERRUPT_MESSAGE,
                        "project": project["id"],
                        "actor": "owner",
                    },
                    "say-interrupt-1",
                    API_VERSION,
                    None,
                )
            )
            say_connection.start()
            found = say_connection.wait(
                lambda frame: _text_progress(frame) is not None,
                timeout=25.0,
            )
            first = _text_progress(found[2]) if found is not None else None
            observed["partial"] = {
                "arrived": first is not None,
                "live": bool(first and first.get("live")),
                "text": str(first.get("text") or "") if first else "",
            }
            observed["in_flight"] = say_connection.result_frame is None

            interrupt_connection = Connection(client, "interrupt")
            try:
                interrupt_connection.send(
                    client._frame(
                        "interrupt",
                        {
                            "request_id": "say-interrupt-1",
                            "project": project["id"],
                        },
                        "interrupt-1",
                        API_VERSION,
                        None,
                    )
                )
                interrupt_connection.start()
                interrupt_result = interrupt_connection.wait_result(
                    timeout=60.0
                )
                interrupt_frames = list(interrupt_connection.frames)
            finally:
                interrupt_connection.close()
            say_result = say_connection.wait_result(timeout=60.0)
            output = say_connection.output_text()
            say_frames = list(say_connection.frames)
        finally:
            say_connection.close()

        def result_seq(
            frames: list[tuple[int, dict[str, Any]]],
            frame: dict[str, Any],
        ) -> int:
            for seq, item in frames:
                if item is frame:
                    return seq
            return 0

        say_result_seq = result_seq(say_frames, say_result)
        interrupt_seq = result_seq(interrupt_frames, interrupt_result)
        output_seqs = [
            seq
            for seq, frame in say_frames
            if frame.get("type") == "output"
        ]
        interrupt_payload = (
            interrupt_result.get("result")
            if isinstance(interrupt_result.get("result"), dict)
            else {}
        )
        observed["interrupt"] = {
            "ok": bool(interrupt_result.get("ok")),
            "kind": str(interrupt_payload.get("kind") or ""),
            "request_id_matches": (
                interrupt_payload.get("request_id") == "say-interrupt-1"
            ),
            "interrupted": interrupt_payload.get("interrupted"),
            "reason": str(interrupt_payload.get("reason") or ""),
            "operation": str(interrupt_payload.get("operation") or ""),
            "project_matches": _project_matches(
                interrupt_payload.get("project"), project
            ),
            "accepted_while_running": bool(interrupt_seq)
            and interrupt_seq < say_result_seq,
        }
        error = (
            say_result.get("error")
            if isinstance(say_result.get("error"), dict)
            else {}
        )
        payload = (
            say_result.get("result")
            if isinstance(say_result.get("result"), dict)
            else {}
        )
        text_events = [
            item for item in _text_events(output) if item.get("kind") == "text"
        ]
        delivered = "".join(str(item.get("text") or "") for item in text_events)
        observed["say_result"] = {
            "ok": bool(say_result.get("ok")),
            "code": str(error.get("code") or ""),
            "kind": str(payload.get("kind") or ""),
            "interrupted": payload.get("interrupted"),
            "text_matches": payload.get("text") == INTERRUPT_PARTIAL
            and delivered.strip() == INTERRUPT_PARTIAL,
            "error_states_it": bool(str(error.get("message") or "")),
            "no_further_text": "never delivered" not in output
            and (not output_seqs or max(output_seqs) < say_result_seq),
        }

        history = client.call("history", {"session": "local"})
        turns = history.payload.get("history")
        history_items = turns if isinstance(turns, list) else []
        interrupted_turn = next(
            (
                turn
                for turn in history_items
                if turn.get("role") == "assistant" and turn.get("interrupted")
            ),
            {},
        )
        observed["history"] = {
            "has_interrupted": bool(interrupted_turn),
            "text_matches": str(interrupted_turn.get("text") or "")
            == INTERRUPT_PARTIAL,
        }

        next_say = client.call(
            "say",
            {
                "text": AFTER_MESSAGE,
                "project": project["id"],
                "actor": "owner",
            },
            request_id="say-after-interrupt",
        )
        observed["next_say"] = {
            "ok": next_say.ok,
            "kind": str(next_say.payload.get("kind") or ""),
            "text_matches": next_say.payload.get("text") == AFTER_ANSWER,
        }
        agent_prompts = state.bridge.prompts_for("agent") if state.bridge else []
        observed["agent_prompt"] = {
            "contains_partial": any(
                INTERRUPT_PARTIAL in prompt for prompt in agent_prompts
            ),
        }

        unknown = client.call(
            "interrupt", {"request_id": "never-sent-request"}
        )
        observed["unknown_interrupt"] = {
            "ok": unknown.ok,
            "interrupted": unknown.payload.get("interrupted"),
            "reason": str(unknown.payload.get("reason") or ""),
            "message": str(unknown.payload.get("text") or ""),
        }
        projects = client.call("projects")
        status = state.lifecycle.status()
        observed["still"] = {
            "projects_ok": projects.ok
            and str(projects.payload.get("kind") or "") == "projects",
            "running": bool(status["running"]),
            "pid_same": status["pid"] == state.pid,
        }

        facts = interrupt_facts(observed)
        missing = [name for name, held in facts.items() if not held]
        detail = "not holding: " + "; ".join(missing) if missing else ""
        if missing:
            detail += "; observed: " + json.dumps(
                observed, ensure_ascii=False, default=str
            )
        checks = [
            (
                "an in-flight request is interrupted through the contract "
                "and the daemon keeps serving afterwards",
                all(facts.values()),
                detail,
            )
        ]
        signature = {"facts": {key: bool(value) for key, value in facts.items()}}
        return _result(checks, signature, state.reset_seconds)
    finally:
        state.close()


# ------------------------------------------------------------------ scenario 6


def version_facts(observed: Mapping[str, Any]) -> dict[str, bool]:
    return {
        "the daemon's protocol version is readable through the contract "
        "before any work begins": (
            observed["reply_version"]["api_version"] == API_VERSION
            and observed["reply_version"]["compared"]
            and observed["reply_version"]["ok"]
        ),
        "a client naming an unsupported protocol version receives a clear "
        "incompatibility statement": (
            observed["unsupported"]["ok"] is False
            and observed["unsupported"]["code"] == "version_mismatch"
            and observed["unsupported"]["client_version"] == 2
            and observed["unsupported"]["supported_versions"] == [1]
            and observed["unsupported"]["message_states_mismatch"]
        ),
        "a request naming no protocol version receives the incompatibility "
        "statement too": (
            observed["missing"]["ok"] is False
            and observed["missing"]["code"] == "version_mismatch"
            and observed["missing"]["client_version_is_null"]
            and observed["missing"]["supported_versions"] == [1]
        ),
        "a subscription naming an unsupported version is rejected and the "
        "daemon keeps running": (
            observed["subscribe_mismatch"]["ok"] is False
            and observed["subscribe_mismatch"]["code"] == "version_mismatch"
            and observed["subscribe_mismatch"]["client_version"] == 9
        ),
        "the daemon stays usable after an incompatible request": (
            observed["still_usable"]["projects_ok"]
            and observed["still_usable"]["running"]
            and observed["still_usable"]["pid_same"]
        ),
    }


def scenario_protocol_version() -> dict[str, Any]:
    state = ScenarioState("protocol_version")
    try:
        state.start_daemon(paused=True)
        state.add_project("demo", "A small local tool.")
        client = state.client
        observed: dict[str, Any] = {}

        reply = client.call("projects")
        frame = reply.result
        version = frame.get("api_version")
        observed["reply_version"] = {
            "api_version": version,
            "compared": version in CLIENT_SUPPORTED_VERSIONS,
            "ok": reply.ok and str(reply.payload.get("kind") or "") == "projects",
        }

        unsupported = client.call("projects", api_version=2)
        error = unsupported.error
        message = str(error.get("message") or "")
        observed["unsupported"] = {
            "ok": unsupported.ok,
            "code": unsupported.code,
            "client_version": error.get("client_version"),
            "supported_versions": error.get("supported_versions"),
            "message_states_mismatch": (
                "version" in message.lower()
                and "mismatch" in message.lower()
                and "2" in message
                and "1" in message
            ),
        }
        missing = client.raw(json.dumps({}), api_version=None)
        missing_error = missing.error
        observed["missing"] = {
            "ok": missing.ok,
            "code": missing.code,
            "client_version_is_null": (
                "client_version" in missing_error
                and missing_error.get("client_version") is None
            ),
            "supported_versions": missing_error.get("supported_versions"),
        }
        subscription = client.subscribe(api_version=9)
        try:
            ack = subscription.wait_ack(timeout=20.0) or {}
            observed["subscribe_mismatch"] = {
                "ok": bool(ack.get("ok")),
                "code": str((ack.get("error") or {}).get("code") or ""),
                "client_version": (ack.get("error") or {}).get(
                    "client_version"
                ),
            }
        finally:
            subscription.close()

        usable = client.call("projects")
        status = state.lifecycle.status()
        observed["still_usable"] = {
            "projects_ok": usable.ok
            and str(usable.payload.get("kind") or "") == "projects",
            "running": bool(status["running"]),
            "pid_same": status["pid"] == state.pid,
        }

        facts = version_facts(observed)
        missing_names = [name for name, held in facts.items() if not held]
        checks = [
            (
                "the protocol version is readable through the contract and "
                "an incompatible client receives a clear statement while the "
                "daemon stays usable",
                all(facts.values()),
                "not holding: " + "; ".join(missing_names)
                if missing_names
                else "",
            )
        ]
        signature = {"facts": {key: bool(value) for key, value in facts.items()}}
        return _result(checks, signature, state.reset_seconds)
    finally:
        state.close()


# ------------------------------------------------------------------ scenario 7

PROBE_SOURCE = """import sys
import time
from pathlib import Path

import scenario_progress

gate = Path(sys.argv[1])
scenario_progress.start("progress_probe.py::first")
scenario_progress.finish("progress_probe.py::first", True)
deadline = time.time() + 30
while not gate.exists() and time.time() < deadline:
    time.sleep(0.02)
scenario_progress.start("progress_probe.py::second")
scenario_progress.finish("progress_probe.py::second", True)
"""

LOST_PROBE_SOURCE = """import scenario_progress

scenario_progress.start("progress_probe.py::lost")
"""


def _wrapper_events(text: str) -> list[dict[str, Any]]:
    events: list[dict[str, Any]] = []
    for line in text.splitlines():
        event = test_wrapper.parse_event(line.strip())
        if event is not None:
            events.append(event)
    return events


def progress_facts(observed: Mapping[str, Any]) -> dict[str, bool]:
    live = observed["live_run"]
    events = live["events"]
    finishes = [item for item in events if item.get("type") == "test_finish"]
    starts = [item for item in events if item.get("type") == "test_start"]
    summary = live["summary"] or {}
    expected = {"progress_probe.py::first", "progress_probe.py::second"}
    started = {str(item.get("test") or "") for item in starts}
    finished = {str(item.get("test") or "") for item in finishes}
    return {
        "the wrapper emits structured start and finish events for every "
        "scenario report with status and duration": (
            expected.issubset(started)
            and expected.issubset(finished)
            and all(
                isinstance(item.get("duration"), (int, float))
                and item.get("duration") >= 0
                and item.get("status") == "running"
                and bool(item.get("test"))
                for item in starts
            )
            and all(
                isinstance(item.get("duration"), (int, float))
                and item.get("duration") >= 0
                and item.get("status") in {"passed", "failed", "skipped"}
                and bool(item.get("test"))
                for item in finishes
            )
            and all(
                item.get("status") == "passed"
                for item in finishes
                if item.get("test") in expected
            )
            and summary.get("status") == "passed"
            and summary.get("passed") == 2
        ),
        "the watchdog observes the structured progress events while the "
        "run is still going": (
            live["code"] == 0
            and live["judge_observed_live"]
            and live["gate_written"]
        ),
        "a run without structured progress events is not accepted as a "
        "successful verification": (
            observed["no_events"]["code"] != 0
            and observed["no_events"]["summary_status"] == "no_tests"
            and observed["no_events"]["passed"] == 0
        ),
        "losing the progress reporting during the run fails it": (
            observed["lost_finish"]["code"] != 0
            and observed["lost_finish"]["summary_status"] == "failed"
            and observed["lost_finish"]["finish_status"] == "failed"
        ),
    }


def _wrapper_command(
    child: list[str], cwd: Path
) -> tuple[list[str], dict[str, str]]:
    environment = {
        key: value
        for key, value in os.environ.items()
        if not key.startswith(("FORGEL_", "GITHUB_"))
    }
    path = os.pathsep.join(
        [
            str(ROOT / "src"),
            str(Path(__file__).resolve().parent),
            environment.get("PYTHONPATH", ""),
        ]
    )
    environment["PYTHONPATH"] = path
    environment["PYTHONIOENCODING"] = "utf-8"
    argv = [
        sys.executable,
        "-m",
        "forgel.test_wrapper",
        "--adapter",
        test_wrapper.ADAPTER_FORGEL_E2E,
        "--",
        *child,
    ]
    return argv, environment


def scenario_progress_reaches_watchdog() -> dict[str, Any]:
    started = time.monotonic()
    work = Path(tempfile.mkdtemp(prefix="forgel-daemon-api-progress-"))
    created = time.monotonic() - started
    observed: dict[str, Any] = {}
    cleanup = 0.0
    try:
        probe = work / "progress_probe.py"
        probe.write_text(PROBE_SOURCE, encoding="utf-8")
        gate = work / "release.gate"
        argv, environment = _wrapper_command(
            [sys.executable, str(probe), str(gate)], work
        )
        observations: list[dict[str, Any]] = []
        written = {"done": False}

        def judge(context: Any, evidence: Mapping[str, Any]) -> Any:
            progress = evidence.get("test_progress")
            observations.append(progress if isinstance(progress, dict) else {})
            if isinstance(progress, dict) and not written["done"]:
                finished = [
                    item
                    for item in progress.get("recent", [])
                    if item.get("type") == "test_finish"
                    and item.get("test") == "progress_probe.py::first"
                    and item.get("status") == "passed"
                    and isinstance(item.get("duration"), (int, float))
                    and item.get("duration") >= 0
                ]
                if progress.get("status") == "running" and finished:
                    written["done"] = True
                    gate.write_text("released", encoding="utf-8")
            return watchdog.Verdict(
                hung=False, reason="the run reports structured progress"
            )

        previous = {
            name: os.environ.get(name)
            for name in ("FORGEL_WATCHDOG_AFTER", "FORGEL_WATCHDOG_INTERVAL")
        }
        os.environ["FORGEL_WATCHDOG_AFTER"] = "0.3"
        os.environ["FORGEL_WATCHDOG_INTERVAL"] = "0.3"
        try:
            code, output = watchdog.run_command(
                argv,
                cwd=work,
                env=environment,
                context=watchdog.CallContext(
                    kind="command",
                    caller="daemon-api-e2e",
                    detail="wrapped scenario progress run",
                    cwd=str(work),
                ),
                diagnoser=judge,
            )
        finally:
            for name, value in previous.items():
                if value is None:
                    os.environ.pop(name, None)
                else:
                    os.environ[name] = value
        events = _wrapper_events(output)
        summaries = [item for item in events if item.get("type") == "summary"]
        observed["live_run"] = {
            "code": int(code),
            "events": events,
            "summary": summaries[-1] if summaries else {},
            "judge_observed_live": any(
                item.get("status") == "running"
                and int(item.get("finished") or 0) >= 1
                for item in observations
            ),
            "gate_written": written["done"],
        }

        silent = subprocess.run(
            _wrapper_command(
                [sys.executable, "-c", "print('no scenario reports here')"],
                work,
            )[0],
            cwd=str(work),
            env=environment,
            capture_output=True,
            text=True,
            timeout=60,
            check=False,
        )
        silent_events = _wrapper_events(silent.stdout or "")
        silent_summaries = [
            item for item in silent_events if item.get("type") == "summary"
        ]
        silent_summary = silent_summaries[-1] if silent_summaries else {}
        observed["no_events"] = {
            "code": int(silent.returncode),
            "summary_status": str(silent_summary.get("status") or ""),
            "passed": int(silent_summary.get("passed") or 0),
        }

        lost_probe = work / "lost_probe.py"
        lost_probe.write_text(LOST_PROBE_SOURCE, encoding="utf-8")
        lost = subprocess.run(
            _wrapper_command([sys.executable, str(lost_probe)], work)[0],
            cwd=str(work),
            env=environment,
            capture_output=True,
            text=True,
            timeout=60,
            check=False,
        )
        lost_events = _wrapper_events(lost.stdout or "")
        lost_finishes = [
            item for item in lost_events if item.get("type") == "test_finish"
        ]
        lost_summaries = [
            item for item in lost_events if item.get("type") == "summary"
        ]
        observed["lost_finish"] = {
            "code": int(lost.returncode),
            "finish_status": str(
                lost_finishes[-1].get("status") if lost_finishes else ""
            ),
            "summary_status": str(
                lost_summaries[-1].get("status") if lost_summaries else ""
            ),
        }

        facts = progress_facts(observed)
        missing = [name for name, held in facts.items() if not held]
        detail = "not holding: " + "; ".join(missing) if missing else ""
        if missing:
            detail += "; observed: " + json.dumps(
                observed, ensure_ascii=False, default=str
            )
        checks = [
            (
                "structured test progress reaches the watchdog while the run "
                "is still going and its absence or loss turns the run red",
                all(facts.values()),
                detail,
            )
        ]
        signature = {"facts": {key: bool(value) for key, value in facts.items()}}
    finally:
        removed = time.monotonic()
        shutil.rmtree(work, ignore_errors=True)
        cleanup = time.monotonic() - removed
    return _result(checks, signature, created + cleanup)


# ---------------------------------------------------- HTTP access proof tools

# A non-loopback address a reverse proxy reports as the client's origin.
REMOTE_ORIGIN = "198.51.100.7"
TLS_FIXTURE = ROOT / "tests" / "fixtures" / "remote_tls.json"
TOKEN_NAME = "laptop"
SECOND_TOKEN_NAME = "tablet"
REFUSED_MESSAGE = "Report the work of the project to the owner."
REFUSAL_ANSWER = "The request was served although it had to be refused."


def _tls_material(directory: Path) -> tuple[Path, Path]:
    """Write the repository's end-to-end certificate material for one proxy."""

    data = json.loads(TLS_FIXTURE.read_text(encoding="utf-8"))
    certificate = directory / "proxy-certificate.pem"
    key = directory / "proxy-key.pem"
    certificate.write_bytes(base64.b64decode(str(data["certificate"])))
    key.write_bytes(base64.b64decode(str(data["key"])))
    os.chmod(key, 0o600)
    return certificate, key


def _json_body(raw: bytes) -> dict[str, Any]:
    try:
        payload = json.loads(raw.decode("utf-8")) if raw.strip() else {}
    except (UnicodeDecodeError, ValueError):
        return {}
    return payload if isinstance(payload, dict) else {}


def _error_code(payload: Mapping[str, Any]) -> str:
    error = payload.get("error")
    if isinstance(error, dict):
        return str(error.get("code") or "")
    return ""


def _error_message(payload: Mapping[str, Any]) -> str:
    error = payload.get("error")
    if isinstance(error, dict):
        return str(error.get("message") or "")
    return ""


def _read_http_request(
    connection: socket.socket,
) -> tuple[str, str, dict[str, str], bytes] | None:
    """Read one HTTP request from a proxy connection."""

    buffer = bytearray()
    while b"\r\n\r\n" not in buffer:
        chunk = connection.recv(65536)
        if not chunk:
            return None
        buffer.extend(chunk)
    index = buffer.find(b"\r\n\r\n")
    head = bytes(buffer[:index]).decode("iso-8859-1")
    del buffer[: index + 4]
    lines = head.split("\r\n")
    parts = lines[0].split(" ")
    if len(parts) != 3:
        return None
    headers: dict[str, str] = {}
    for line in lines[1:]:
        if ":" not in line:
            continue
        name, value = line.split(":", 1)
        headers[name.strip().lower()] = value.strip()
    try:
        length = int(headers.get("content-length") or 0)
    except ValueError:
        length = 0
    while len(buffer) < length:
        chunk = connection.recv(65536)
        if not chunk:
            break
        buffer.extend(chunk)
    return parts[0], parts[1], headers, bytes(buffer[:length])


class TlsTerminatingProxy(threading.Thread):
    """A real TLS-terminating reverse proxy placed in front of the daemon."""

    def __init__(
        self,
        backend: tuple[str, int],
        certificate: Path,
        key: Path,
        origin: str = REMOTE_ORIGIN,
    ) -> None:
        super().__init__(daemon=True)
        self.backend = (str(backend[0]), int(backend[1]))
        self.origin = origin
        self.address = "127.0.0.1"
        listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        listener.bind((self.address, 0))
        listener.listen(64)
        listener.settimeout(0.2)
        self.port = int(listener.getsockname()[1])
        self._listener = listener
        self._ssl_context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        self._ssl_context.load_cert_chain(str(certificate), str(key))
        self._stop_event = threading.Event()
        self._lock = threading.Lock()
        self.records: dict[str, Any] = {
            "connections": 0,
            "handshakes": 0,
            "tls_versions": [],
            "handshake_errors": [],
            "requests": [],
            "forwarded": 0,
        }

    def stop(self) -> None:
        self._stop_event.set()
        try:
            self._listener.close()
        except OSError:
            pass
        self.join(timeout=2.0)

    def run(self) -> None:
        while not self._stop_event.is_set():
            try:
                raw, _peer = self._listener.accept()
            except socket.timeout:
                continue
            except OSError:
                break
            with self._lock:
                self.records["connections"] += 1
            threading.Thread(
                target=self._serve, args=(raw,), daemon=True
            ).start()

    def _serve(self, raw: socket.socket) -> None:
        raw.settimeout(10.0)
        try:
            connection = self._ssl_context.wrap_socket(raw, server_side=True)
        except (OSError, ssl.SSLError) as exc:
            with self._lock:
                self.records["handshake_errors"].append(str(exc))
            try:
                raw.close()
            except OSError:
                pass
            return
        with self._lock:
            self.records["handshakes"] += 1
            self.records["tls_versions"].append(str(connection.version() or ""))
        try:
            parsed = _read_http_request(connection)
            if parsed is None:
                return
            method, target, headers, body = parsed
            with self._lock:
                self.records["requests"].append(
                    {"method": method, "target": target}
                )
            lines = [f"{method} {target} HTTP/1.1"]
            for name, value in headers.items():
                if name in {
                    "host",
                    "connection",
                    "forwarded",
                    "x-forwarded-for",
                    "x-forwarded-proto",
                    "content-length",
                }:
                    continue
                lines.append(f"{name}: {value}")
            lines.append(f"Host: {self.backend[0]}:{self.backend[1]}")
            lines.append(f"X-Forwarded-For: {self.origin}")
            lines.append("X-Forwarded-Proto: https")
            lines.append("Connection: close")
            if body or "content-length" in headers:
                lines.append(f"Content-Length: {len(body)}")
            head = ("\r\n".join(lines) + "\r\n\r\n").encode("iso-8859-1")
            upstream = socket.create_connection(self.backend, timeout=10.0)
            try:
                upstream.sendall(head + body)
                with self._lock:
                    self.records["forwarded"] += 1
                while True:
                    chunk = upstream.recv(65536)
                    if not chunk:
                        break
                    connection.sendall(chunk)
            finally:
                upstream.close()
        except OSError:
            pass
        finally:
            try:
                connection.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
            try:
                connection.close()
            except OSError:
                pass


class RemoteContractClient(ContractClient):
    """A client on another machine reaching the daemon through its proxy."""

    def __init__(
        self,
        address: str,
        port: int,
        token: str,
        home: Path,
        ca_file: Path,
        *,
        host: str = "localhost",
        verify: bool = True,
    ) -> None:
        super().__init__(home)
        self.address = str(address)
        self.port = int(port)
        self.token = str(token)
        self.ca_file = Path(ca_file)
        self.host = host
        self.verify = verify

    def _local_access(self) -> tuple[str, int, str]:
        return self.address, self.port, self.token

    def host_header(self, address: str, port: int) -> str:
        return self.host

    def handshake_headers(
        self, address: str, port: int, token: str
    ) -> dict[str, str]:
        return {
            VERSION_HEADER: str(API_VERSION),
            AUTH_HEADER: "Bearer " + token,
        }

    def open_socket(
        self, address: str, port: int, timeout: float = 10.0
    ) -> socket.socket:
        raw = socket.create_connection((address, port), timeout=timeout)
        context = ssl.create_default_context(cafile=str(self.ca_file))
        context.check_hostname = True
        context.verify_mode = ssl.CERT_REQUIRED
        try:
            return context.wrap_socket(raw, server_hostname=self.host)
        except BaseException:
            try:
                raw.close()
            except OSError:
                pass
            raise

    def establish(self) -> tuple[str, int, str]:
        if not self.verify:
            return self.address, self.port, self.token
        return super().establish()


def _plain_http(
    address: str,
    port: int,
    method: str,
    target: str,
    headers: Mapping[str, str],
    body: bytes | None = None,
    timeout: float = 20.0,
) -> tuple[int, dict[str, Any]]:
    """One request over a plain connection to the daemon's own listener."""

    connection = socket.create_connection((address, port), timeout=timeout)
    try:
        _send_http(connection, f"{address}:{port}", method, target, headers, body)
        stream = _HttpStream(connection)
        return stream.status, _json_body(stream.read_body())
    finally:
        connection.close()


def _protected_http(
    address: str,
    port: int,
    ca_file: Path,
    method: str,
    target: str,
    headers: Mapping[str, str],
    body: bytes | None = None,
    timeout: float = 20.0,
) -> tuple[int, dict[str, Any]]:
    """One request over the verified protected channel of the proxy."""

    raw = socket.create_connection((address, port), timeout=timeout)
    context = ssl.create_default_context(cafile=str(ca_file))
    context.check_hostname = True
    context.verify_mode = ssl.CERT_REQUIRED
    connection = context.wrap_socket(raw, server_hostname="localhost")
    try:
        _send_http(connection, "localhost", method, target, headers, body)
        stream = _HttpStream(connection)
        return stream.status, _json_body(stream.read_body())
    finally:
        try:
            connection.close()
        except OSError:
            pass


def _daemon_tls_handshake(address: str, port: int) -> dict[str, Any]:
    """Try one TLS handshake directly against the daemon's own listener."""

    try:
        raw = socket.create_connection((address, port), timeout=5.0)
    except OSError as exc:
        return {"connected": False, "handshake": False, "error": str(exc)}
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    try:
        wrapped = context.wrap_socket(raw, server_hostname="daemon")
    except (OSError, ssl.SSLError) as exc:
        try:
            raw.close()
        except OSError:
            pass
        return {"connected": True, "handshake": False, "error": str(exc)}
    try:
        wrapped.close()
    except OSError:
        pass
    return {"connected": True, "handshake": True, "error": ""}


def _refusal_summary(
    status: int, payload: Mapping[str, Any], project: Mapping[str, Any]
) -> dict[str, Any]:
    message = _error_message(payload)
    text = json.dumps(payload, ensure_ascii=False, default=str)
    return {
        "status": int(status),
        "code": _error_code(payload),
        "message": message,
        "structured": (
            payload.get("type") == "error"
            and payload.get("ok") is False
            and payload.get("api_version") == API_VERSION
            and bool(message)
            and set(payload.keys()) <= {"api_version", "type", "ok", "error"}
        ),
        "reveals_nothing": (
            str(project["id"]) not in text
            and str(project["name"]) not in text
            and "result" not in payload
            and "projects" not in payload
            and "history" not in payload
            and "session" not in payload
        ),
    }


def _secret_in_tree(
    root: Path, secret: str, excluded: Sequence[Path]
) -> bool:
    """Whether ``secret`` appears in any file below ``root``."""

    if not secret:
        return True
    needle = secret.encode("utf-8")
    skip = {path.resolve() for path in excluded}
    for path in root.rglob("*"):
        try:
            if not path.is_file() or path.resolve() in skip:
                continue
            if needle in path.read_bytes():
                return True
        except OSError:
            continue
    return False


def _file_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def _processes_for(marker: str) -> list[str]:
    """The command lines of local processes naming ``marker``."""

    try:
        completed = subprocess.run(
            ["ps", "-eo", "pid=,command="],
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return ["<process listing unavailable>"]
    return [
        line.strip()
        for line in (completed.stdout or "").splitlines()
        if marker in line
    ]


class RealtimeResponder(QuestionsResponder):
    """Deterministic answers for streamed replies, interruption and questions."""

    def __init__(self) -> None:
        super().__init__()
        self.live_hold = threading.Event()
        self.live_released = threading.Event()
        self.interrupt_hold = threading.Event()

    def __call__(
        self, role: str, system: str, prompt: str, messages: list[Any]
    ):
        if role == "classify":
            return Answer(
                json.dumps({"kind": "question", "reason": "a question"})
            )
        if role == "agent":
            if INTERRUPT_MESSAGE in prompt:
                return Answer(
                    json.dumps(
                        {"kind": "answer", "reply": INTERRUPT_TEXT},
                        ensure_ascii=False,
                    ),
                    parts=INTERRUPT_PARTS,
                    hold=self.interrupt_hold,
                )
            return Answer(
                json.dumps(
                    {"kind": "answer", "reply": LIVE_ANSWER},
                    ensure_ascii=False,
                ),
                parts=LIVE_PARTS,
                hold=self.live_hold,
                released=self.live_released,
            )
        return super().__call__(role, system, prompt, messages)


def _exercise_realtime(
    client: ContractClient,
    project: Mapping[str, Any],
    responder: RealtimeResponder,
) -> dict[str, Any]:
    """Read the stream, the live events, an interruption and a result over HTTP."""

    observed: dict[str, Any] = {}
    subscription = client.subscribe(project["id"])
    try:
        ack = subscription.wait_ack(timeout=20.0) or {}
        first_event = subscription.wait_event(
            lambda event: True, timeout=20.0
        )
        first_frame = first_event[2] if first_event is not None else {}
        events = subscription.events()
        observed["stream"] = {
            "ack_type": str(ack.get("type") or ""),
            "ack_operation": str(ack.get("operation") or ""),
            "ack_project_matches": str(ack.get("project") or "")
            == project["id"],
            "first_event": str(first_frame.get("event") or ""),
            "snapshot_project_matches": str(first_frame.get("project") or "")
            == project["id"],
            "snapshot_has_fields": isinstance(first_frame.get("tasks"), list)
            and isinstance(first_frame.get("releases"), list)
            and "work" in first_frame,
            "snapshot_first": bool(events)
            and events[0][1].get("event") == "snapshot",
            "all_attributed": False,
            "client_frames": 0,
        }

        say_connection = Connection(client, "say")
        say_first: dict[str, Any] | None = None
        stream_running: dict[str, Any] | None = None
        try:
            say_connection.send(
                client._frame(
                    "say",
                    {
                        "text": LIVE_MESSAGE,
                        "project": project["id"],
                        "actor": "owner",
                    },
                    "say-live-1",
                    API_VERSION,
                    None,
                )
            )
            say_connection.start()
            found_text = say_connection.wait(
                lambda frame: _text_progress(frame) is not None,
                timeout=25.0,
            )
            if found_text is not None:
                say_first = _text_progress(found_text[2])
            found_event = subscription.wait_event(
                lambda event: (
                    event.get("event") == "activity"
                    and event.get("action") == "handle the owner message"
                    and event.get("state") == "running"
                    and event.get("target") == LIVE_MESSAGE
                    and event.get("project") == project["id"]
                ),
                timeout=25.0,
            )
            if found_event is not None:
                stream_running = found_event[2]
            first_before_completion = (
                say_first is not None
                and say_connection.result_frame is None
                and not responder.live_released.is_set()
            )
            stream_before_completion = (
                stream_running is not None
                and say_connection.result_frame is None
                and not responder.live_released.is_set()
            )
            responder.live_hold.set()
            result = say_connection.wait_result(timeout=60.0)
            output = say_connection.output_text()
        finally:
            say_connection.close()

        text_events = [
            item for item in _text_events(output) if item.get("kind") == "text"
        ]
        observed["output"] = {
            "count": len(text_events),
            "all_documented": all(
                isinstance(item.get("text"), str)
                and isinstance(item.get("live"), bool)
                for item in text_events
            ),
            "live_present": any(bool(item.get("live")) for item in text_events),
            "concatenated_matches": "".join(
                str(item.get("text") or "") for item in text_events
            )
            == LIVE_ANSWER,
            "first_before_completion": first_before_completion,
        }
        payload = (
            result.get("result") if isinstance(result.get("result"), dict) else {}
        )
        observed["say"] = {
            "ok": bool(result.get("ok")),
            "kind": str(payload.get("kind") or ""),
            "request_id_matches": result.get("request_id") == "say-live-1",
            "text_matches": payload.get("text") == LIVE_ANSWER,
        }
        observed["stream_activity"] = {
            "arrived": stream_running is not None,
            "action_matches": bool(stream_running)
            and stream_running.get("action") == "handle the owner message",
            "project_matches": bool(stream_running)
            and stream_running.get("project") == project["id"],
            "before_completion": stream_before_completion,
        }

        activity_id = (
            str(stream_running.get("id") or "") if stream_running else ""
        )
        subscription.wait_event(
            lambda event: (
                event.get("event") == "activity"
                and str(event.get("id") or "") == activity_id
                and event.get("state") == "completed"
            ),
            timeout=20.0,
        )
        client.call("projects")
        subscription.wait_event(
            lambda event: (
                event.get("event") == "activity"
                and event.get("action") == "serve the client operation"
                and event.get("target") == "projects"
                and event.get("state") == "running"
            ),
            timeout=20.0,
        )
        events = subscription.events()
        positions: dict[str, int] = {}
        for index, (_seq, event) in enumerate(events):
            if event.get("event") == "snapshot" and "snapshot" not in positions:
                positions["snapshot"] = index
            if (
                event.get("event") == "activity"
                and str(event.get("id") or "") == activity_id
                and event.get("state") == "running"
                and "running" not in positions
            ):
                positions["running"] = index
            if (
                event.get("event") == "activity"
                and str(event.get("id") or "") == activity_id
                and event.get("state") == "completed"
                and "completed" not in positions
            ):
                positions["completed"] = index
            if (
                event.get("event") == "activity"
                and event.get("action") == "serve the client operation"
                and event.get("target") == "projects"
                and event.get("state") == "running"
                and "next" not in positions
            ):
                positions["next"] = index
        observed["ordering"] = {
            "running_before_completed": (
                "running" in positions
                and "completed" in positions
                and positions["running"] < positions["completed"]
            ),
            "completed_before_next_operation": (
                "completed" in positions
                and "next" in positions
                and positions["completed"] < positions["next"]
            ),
        }
        observed["stream"]["snapshot_first"] = (
            "snapshot" in positions and positions.get("snapshot", 1) == 0
        )
        observed["stream"]["all_attributed"] = all(
            frame.get("api_version") == API_VERSION
            and frame.get("type") == "event"
            and isinstance(frame.get("project"), str)
            and isinstance(frame.get("release"), str)
            and isinstance(frame.get("task"), str)
            and isinstance(frame.get("stage"), str)
            and bool(frame.get("event"))
            for _seq, frame in events
        )
        observed["stream"]["client_frames"] = subscription.connection.sent
    finally:
        subscription.close()

    history = client.call("history", {"session": "local"})
    items = history.payload.get("history")
    turns = items if isinstance(items, list) else []
    observed["history"] = {
        "ok": history.ok,
        "has_user_message": any(
            turn.get("role") == "user" and turn.get("text") == LIVE_MESSAGE
            for turn in turns
        ),
        "has_answer": any(
            turn.get("role") == "assistant"
            and turn.get("text") == LIVE_ANSWER
            for turn in turns
        ),
    }

    interrupted_say = Connection(client, "say")
    try:
        interrupted_say.send(
            client._frame(
                "say",
                {
                    "text": INTERRUPT_MESSAGE,
                    "project": project["id"],
                    "actor": "owner",
                },
                "say-interrupt-1",
                API_VERSION,
                None,
            )
        )
        interrupted_say.start()
        found = interrupted_say.wait(
            lambda frame: _text_progress(frame) is not None,
            timeout=25.0,
        )
        first = _text_progress(found[2]) if found is not None else None
        observed["partial"] = {
            "arrived": first is not None,
            "live": bool(first and first.get("live")),
            "text": str(first.get("text") or "") if first else "",
        }
        observed["in_flight"] = interrupted_say.result_frame is None

        interrupt_connection = Connection(client, "interrupt")
        try:
            interrupt_connection.send(
                client._frame(
                    "interrupt",
                    {
                        "request_id": "say-interrupt-1",
                        "project": project["id"],
                    },
                    "interrupt-1",
                    API_VERSION,
                    None,
                )
            )
            interrupt_connection.start()
            interrupt_result = interrupt_connection.wait_result(timeout=60.0)
            interrupt_frames = list(interrupt_connection.frames)
        finally:
            interrupt_connection.close()
        say_result = interrupted_say.wait_result(timeout=60.0)
        interrupt_output = interrupted_say.output_text()
        say_frames = list(interrupted_say.frames)
    finally:
        interrupted_say.close()

    def result_seq(
        frames: list[tuple[int, dict[str, Any]]], frame: dict[str, Any]
    ) -> int:
        for seq, item in frames:
            if item is frame:
                return seq
        return 0

    say_result_seq = result_seq(say_frames, say_result)
    interrupt_seq = result_seq(interrupt_frames, interrupt_result)
    output_seqs = [
        seq for seq, frame in say_frames if frame.get("type") == "output"
    ]
    interrupt_payload = (
        interrupt_result.get("result")
        if isinstance(interrupt_result.get("result"), dict)
        else {}
    )
    observed["interrupt"] = {
        "ok": bool(interrupt_result.get("ok")),
        "kind": str(interrupt_payload.get("kind") or ""),
        "request_id_matches": (
            interrupt_payload.get("request_id") == "say-interrupt-1"
        ),
        "interrupted": interrupt_payload.get("interrupted"),
        "reason": str(interrupt_payload.get("reason") or ""),
        "operation": str(interrupt_payload.get("operation") or ""),
        "project_matches": _project_matches(
            interrupt_payload.get("project"), project
        ),
        "accepted_while_running": bool(interrupt_seq)
        and interrupt_seq < say_result_seq,
    }
    error = (
        say_result.get("error")
        if isinstance(say_result.get("error"), dict)
        else {}
    )
    say_payload = (
        say_result.get("result")
        if isinstance(say_result.get("result"), dict)
        else {}
    )
    text_events = [
        item
        for item in _text_events(interrupt_output)
        if item.get("kind") == "text"
    ]
    delivered = "".join(str(item.get("text") or "") for item in text_events)
    observed["say_result"] = {
        "ok": bool(say_result.get("ok")),
        "code": str(error.get("code") or ""),
        "kind": str(say_payload.get("kind") or ""),
        "interrupted": say_payload.get("interrupted"),
        "text_matches": say_payload.get("text") == INTERRUPT_PARTIAL
        and delivered.strip() == INTERRUPT_PARTIAL,
        "error_states_it": bool(str(error.get("message") or "")),
        "no_further_text": "never delivered" not in interrupt_output
        and (not output_seqs or max(output_seqs) < say_result_seq),
    }

    history = client.call("history", {"session": "local"})
    items = history.payload.get("history")
    turns = items if isinstance(items, list) else []
    interrupted_turn = next(
        (
            turn
            for turn in turns
            if turn.get("role") == "assistant" and turn.get("interrupted")
        ),
        {},
    )
    observed["interrupted_history"] = {
        "has_interrupted": bool(interrupted_turn),
        "text_matches": str(interrupted_turn.get("text") or "")
        == INTERRUPT_PARTIAL,
    }
    return observed


def _exercise_question(
    client: ContractClient,
    project: Mapping[str, Any],
    bridge: ModelBridge,
    responder: QuestionsResponder,
) -> dict[str, Any]:
    """Receive an owner question, answer it and read the continued work."""

    responder.plan_repos = project["repo_ids"][0]
    observed: dict[str, Any] = {}
    first = client.call("plan", {"project": project["id"], "goal": GOAL_A})
    observed["plan"] = {
        "failed_with": "" if first.ok else first.code,
        "names_question": QUESTION_A in str(first.error.get("message") or ""),
    }
    listing = client.call("questions", {"project": project["id"]})
    items = listing.payload.get("questions")
    questions = items if isinstance(items, list) else []
    observed["questions"] = {
        "ok": listing.ok,
        "kind": str(listing.payload.get("kind") or ""),
        "count": len(questions),
        "documented": len(questions) == 1
        and all(_question_documented(item) for item in questions),
        "options_documented": len(questions) == 1
        and [
            option.get("label")
            for option in questions[0].get("options") or []
        ]
        == [option["label"] for option in OPTIONS_A],
    }
    question_id = str(questions[0].get("id") or "") if questions else ""
    answer = client.call(
        "answer",
        {
            "project": project["id"],
            "question_id": question_id,
            "options": CHOSEN_A,
            "text": FREE_TEXT_A,
        },
    )
    decision = answer.payload.get("decision") or {}
    recorded = answer.payload.get("question") or {}
    observed["answer"] = {
        "ok": answer.ok,
        "kind": str(answer.payload.get("kind") or ""),
        "status": str(recorded.get("status") or ""),
        "choices_match": [
            item.get("label") for item in (decision.get("choices") or [])
        ]
        == CHOSEN_A,
        "text_matches": decision.get("text") == FREE_TEXT_A,
        "own_text": bool(decision.get("own_text")),
        "declined": bool(decision.get("declined")),
    }
    after = client.call("questions", {"project": project["id"]})
    after_items = after.payload.get("questions")
    observed["questions_after"] = {
        "ok": after.ok,
        "count": len(after_items) if isinstance(after_items, list) else -1,
    }
    continuation = client.call(
        "plan", {"project": project["id"], "goal": GOAL_A}
    )
    plan_payload = continuation.payload.get("plan") or {}
    plan_tasks = plan_payload.get("tasks")
    planner_prompts = bridge.prompts_for("planner")
    decision_prompt = planner_prompts[-1] if planner_prompts else ""
    observed["continuation"] = {
        "ok": continuation.ok,
        "kind": str(continuation.payload.get("kind") or ""),
        "has_plan_id": bool(str(plan_payload.get("id") or "")),
        "not_paused": plan_payload.get("paused") is not True,
        "has_tasks": isinstance(plan_tasks, list) and bool(plan_tasks),
    }
    observed["planner_prompt"] = {
        "contains_choices": all(
            label in decision_prompt for label in CHOSEN_A
        ),
        "contains_free_text": FREE_TEXT_A in decision_prompt,
    }
    tasks = client.call("tasks", {"project": project["id"]})
    task_items = tasks.payload.get("tasks")
    observed["tasks"] = {
        "ok": tasks.ok,
        "has_task": any(
            str(item.get("title") or "") == "Add the greeting feature"
            for item in (task_items if isinstance(task_items, list) else [])
        ),
    }
    status = client.call("status", {"project": project["id"]})
    release = status.payload.get("release")
    view = status.payload.get("project")
    project_view = view if isinstance(view, dict) else {}
    observed["status"] = {
        "ok": status.ok,
        "release_present": (
            isinstance(release, dict)
            and bool(str(release.get("id") or ""))
            and bool(str(release.get("title") or ""))
            and bool(str(release.get("status") or ""))
        ),
        "task_listed": any(
            str(item.get("title") or "") == "Add the greeting feature"
            for item in (project_view.get("tasks") or [])
        ),
    }
    return observed


def _protected_operation(
    address: str,
    port: int,
    ca_file: Path,
    operation: str,
    request: Mapping[str, Any],
    *,
    token: str | None = None,
) -> tuple[int, dict[str, Any]]:
    headers = {
        VERSION_HEADER: str(API_VERSION),
        "Content-Type": "application/json",
    }
    if token is not None:
        headers[AUTH_HEADER] = "Bearer " + token
    return _protected_http(
        address,
        port,
        ca_file,
        "POST",
        "/v1/operations/" + operation,
        headers,
        json.dumps(request, ensure_ascii=False).encode("utf-8"),
    )


def _plain_operation(
    address: str,
    port: int,
    operation: str,
    request: Mapping[str, Any],
    *,
    token: str | None = None,
    headers: Mapping[str, str] | None = None,
) -> tuple[int, dict[str, Any]]:
    sent = {
        VERSION_HEADER: str(API_VERSION),
        "Content-Type": "application/json",
    }
    if token is not None:
        sent[AUTH_HEADER] = "Bearer " + token
    if headers:
        sent.update({str(key): str(value) for key, value in headers.items()})
    return _plain_http(
        address,
        port,
        "POST",
        "/v1/operations/" + operation,
        sent,
        json.dumps(request, ensure_ascii=False).encode("utf-8"),
    )


def realtime_delivery_facts(observed: Mapping[str, Any]) -> dict[str, bool]:
    """The real-time over HTTP properties one client's delivery must hold."""

    stream = observed["stream"]
    return {
        "a subscribed client receives the snapshot first and every live "
        "event is attributed": (
            stream["ack_type"] == "subscribed"
            and stream["ack_operation"] == "subscribe"
            and stream["ack_project_matches"]
            and stream["first_event"] == "snapshot"
            and stream["snapshot_project_matches"]
            and stream["snapshot_has_fields"]
            and stream["snapshot_first"]
            and stream["all_attributed"]
        ),
        "the operation streams its documented text progress before the "
        "operation ends": (
            observed["output"]["count"] >= 1
            and observed["output"]["all_documented"]
            and observed["output"]["live_present"]
            and observed["output"]["concatenated_matches"]
            and observed["output"]["first_before_completion"]
        ),
        "the live work-event stream reports the running activity while the "
        "request is in flight": (
            observed["stream_activity"]["arrived"]
            and observed["stream_activity"]["action_matches"]
            and observed["stream_activity"]["project_matches"]
            and observed["stream_activity"]["before_completion"]
        ),
        "events arrive in the order the daemon produced them and by "
        "subscription alone": (
            observed["ordering"]["running_before_completed"]
            and observed["ordering"]["completed_before_next_operation"]
            and stream["client_frames"] == 1
        ),
        "the operation delivers its documented result when the work ends": (
            observed["say"]["ok"]
            and observed["say"]["kind"] == "answer"
            and observed["say"]["request_id_matches"]
            and observed["say"]["text_matches"]
        ),
        "the conversation records the message and the answer": (
            observed["history"]["ok"]
            and observed["history"]["has_user_message"]
            and observed["history"]["has_answer"]
        ),
        "an in-flight request streams its partial answer and is interrupted "
        "at the client's request": (
            observed["partial"]["arrived"]
            and observed["partial"]["live"]
            and INTERRUPT_PARTIAL in observed["partial"]["text"]
            and observed["in_flight"]
            and observed["interrupt"]["ok"]
            and observed["interrupt"]["kind"] == "interrupt"
            and observed["interrupt"]["request_id_matches"]
            and observed["interrupt"]["interrupted"] is True
            and observed["interrupt"]["reason"] == ""
            and observed["interrupt"]["operation"] == "say"
            and observed["interrupt"]["project_matches"]
            and observed["interrupt"]["accepted_while_running"]
        ),
        "the interrupted request ends interrupted with the delivered part and "
        "no further text": (
            observed["say_result"]["ok"] is False
            and observed["say_result"]["code"] == "interrupted"
            and observed["say_result"]["kind"] == "interrupted"
            and observed["say_result"]["interrupted"] is True
            and observed["say_result"]["text_matches"]
            and observed["say_result"]["error_states_it"]
            and observed["say_result"]["no_further_text"]
        ),
        "the conversation records the interrupted answer": (
            observed["interrupted_history"]["has_interrupted"]
            and observed["interrupted_history"]["text_matches"]
        ),
    }


def access_question_facts(observed: Mapping[str, Any]) -> dict[str, bool]:
    """The owner question, its answer and the continued work over HTTP."""

    return {
        "an owner question asked during planning is delivered to the client "
        "with its options": (
            observed["plan"]["failed_with"] == "operation_failed"
            and observed["plan"]["names_question"]
            and observed["questions"]["ok"]
            and observed["questions"]["kind"] == "questions"
            and observed["questions"]["count"] == 1
            and observed["questions"]["documented"]
            and observed["questions"]["options_documented"]
        ),
        "the answer the client gives is applied and the question leaves the "
        "pending list": (
            observed["answer"]["ok"]
            and observed["answer"]["kind"] == "answer"
            and observed["answer"]["status"] == "answered"
            and observed["answer"]["choices_match"]
            and observed["answer"]["text_matches"]
            and observed["answer"]["own_text"]
            and observed["answer"]["declined"] is False
            and observed["questions_after"]["ok"]
            and observed["questions_after"]["count"] == 0
        ),
        "the daemon continues after the client's answer with the answer "
        "reaching the agent": (
            observed["continuation"]["ok"]
            and observed["continuation"]["kind"] == "plan"
            and observed["continuation"]["has_plan_id"]
            and observed["continuation"]["not_paused"]
            and observed["continuation"]["has_tasks"]
            and observed["planner_prompt"]["contains_choices"]
            and observed["planner_prompt"]["contains_free_text"]
        ),
        "the continued plan records its task and release": (
            observed["tasks"]["ok"]
            and observed["tasks"]["has_task"]
            and observed["status"]["ok"]
            and observed["status"]["release_present"]
            and observed["status"]["task_listed"]
        ),
    }


def http_local_facts(observed: Mapping[str, Any]) -> dict[str, bool]:
    fresh = observed["fresh"]
    access = observed["access"]
    facts: dict[str, bool] = {
        "every scenario starts from freshly reset state with its own daemon, "
        "credential, tokens and project state": (
            fresh["daemon_started"]
            and fresh["no_endpoint_before_start"]
            and fresh["projects_after_add"] == 1
            and fresh["history_empty"]
            and fresh["tokens_empty"]
            and fresh["credential_created_by_daemon"]
        ),
        "the local credential and its endpoint are kept private to the current "
        "user on the loopback interface": (
            access["endpoint_private"]
            and access["credential_private"]
            and access["endpoint_loopback"]
            and access["credential_created_by_daemon"]
            and access["daemon_pid_alive"]
        ),
        "a client with nothing configured performs client operations over HTTP "
        "and receives the documented results": (
            access["projects_ok"]
            and access["projects_kind"]
            and access["projects_count"] == 1
            and access["use_ok"]
            and access["use_project_matches"]
            and access["selected_after_use"]
            and access["session_ok"]
            and access["cli_operation_ok"]
        ),
        "the local credential appears in no client output, in no command "
        "output and in no project record": (
            access["credential_absent_from_replies"]
            and access["credential_absent_from_command_output"]
            and access["credential_absent_from_records"]
        ),
        "an access without the local credential, with another credential or "
        "through a file the current user cannot trust is not served as "
        "trusted local access": (
            access["anonymous_status"] == 401
            and access["anonymous_code"] == "unauthorized"
            and access["anonymous_structured"]
            and access["wrong_status"] == 401
            and access["wrong_code"] == "unauthorized"
            and access["untrusted_refused"]
            and access["untrusted_message"]
            and access["recovered_after_refusals"]
        ),
        "the daemon keeps running and serves later operations normally": (
            access["still_ok"]
            and access["still_running"]
            and access["pid_same"]
        ),
    }
    facts.update(realtime_delivery_facts(observed["realtime"]))
    facts.update(access_question_facts(observed["question"]))
    return facts


def scenario_http_local_access() -> dict[str, Any]:
    state = ScenarioState("http_local_access")
    try:
        record_path, token_path = _local_access_paths(state.home)
        fresh: dict[str, Any] = {
            "no_endpoint_before_start": (
                not record_path.exists() and not token_path.exists()
            ),
        }
        state.start_daemon(paused=True)
        project = state.add_project("demo", "A small local tool.")
        responder = RealtimeResponder()
        bridge = state.start_bridge(responder)
        client = state.client
        address, port, credential = client.establish()
        startup = client.call("projects")
        first_history = client.call("history", {"session": "local"})
        fresh.update(
            {
                "daemon_started": state.pid > 0 and _alive(state.pid),
                "projects_after_add": len(_projects_by_id(startup)),
                "history_empty": first_history.payload.get("history") == [],
                "tokens_empty": not (
                    state.home / "daemon.access_tokens.json"
                ).exists(),
                "credential_created_by_daemon": bool(credential)
                and token_path.exists(),
            }
        )
        observed: dict[str, Any] = {"fresh": fresh}

        record_state, _record_reason = _file_state(record_path)
        token_state, _token_reason = _file_state(token_path)
        try:
            record = json.loads(record_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            record = {}
        projects = client.call("projects")
        use = client.call("use", {"project": project["id"], "session": "local"})
        session = client.call("session", {"session": "local"})
        selected = client.call("projects")
        selected_items = _projects_by_id(selected)
        command = _client_operation(state.home, ["projects", "--json"])

        anonymous_status, anonymous_payload = _plain_operation(
            address, port, "projects", {}
        )
        wrong_status, wrong_payload = _plain_operation(
            address,
            port,
            "projects",
            {},
            token="not-the-local-credential",
        )
        recovered = client.call("projects")

        untrusted = {"refused": False, "message": False, "restored": False}
        try:
            os.chmod(token_path, 0o644)
            os.chmod(state.home, 0o755)
            probe = ContractClient(state.home)
            try:
                probe.establish()
            except ContractUnavailable as exc:
                untrusted["refused"] = True
                untrusted["message"] = (
                    "not private to the current user" in str(exc)
                )
        finally:
            os.chmod(token_path, 0o600)
            os.chmod(state.home, 0o700)
        untrusted["restored"] = ContractClient(state.home).reachable()

        observed["realtime"] = _exercise_realtime(client, project, responder)
        observed["question"] = _exercise_question(
            client, project, bridge, responder
        )
        still = client.call("projects")
        status = state.lifecycle.status()

        observed["access"] = {
            "endpoint_private": record_state == "trusted",
            "credential_private": token_state == "trusted",
            "endpoint_loopback": _loopback(str(record.get("address") or "")),
            "credential_created_by_daemon": fresh[
                "credential_created_by_daemon"
            ],
            "daemon_pid_alive": state.pid > 0 and _alive(state.pid),
            "projects_ok": projects.ok,
            "projects_kind": str(projects.payload.get("kind") or ""),
            "projects_count": len(_projects_by_id(projects)),
            "use_ok": use.ok and str(use.payload.get("kind") or "") == "use",
            "use_project_matches": _project_matches(
                use.payload.get("project"), project
            ),
            "selected_after_use": any(
                str(item.get("id") or "") == project["id"]
                and item.get("selected") is True
                for item in selected_items
            ),
            "session_ok": (
                session.ok
                and _project_matches(session.payload.get("project"), project)
                and session.payload.get("questions") == []
            ),
            "cli_operation_ok": (
                command.get("code") == 0
                and (command.get("payload") or {}).get("ok") is True
                and str((command.get("payload") or {}).get("kind") or "")
                == "projects"
            ),
            "credential_absent_from_replies": credential
            not in json.dumps(client.timeline, ensure_ascii=False, default=str),
            "credential_absent_from_command_output": credential
            not in (
                str(command.get("stdout") or "")
                + str(command.get("stderr") or "")
            ),
            "credential_absent_from_records": not _secret_in_tree(
                state.home, credential, [token_path, record_path]
            )
            and not _secret_in_tree(
                Path(str(project["workspace"])), credential, []
            ),
            "anonymous_status": anonymous_status,
            "anonymous_code": _error_code(anonymous_payload),
            "anonymous_structured": (
                anonymous_payload.get("type") == "error"
                and anonymous_payload.get("ok") is False
                and anonymous_payload.get("api_version") == API_VERSION
                and bool(_error_message(anonymous_payload))
                and set(anonymous_payload.keys())
                <= {"api_version", "type", "ok", "error"}
            ),
            "wrong_status": wrong_status,
            "wrong_code": _error_code(wrong_payload),
            "untrusted_refused": untrusted["refused"],
            "untrusted_message": untrusted["message"],
            "recovered_after_refusals": bool(recovered.ok)
            and bool(untrusted["restored"]),
            "still_ok": still.ok,
            "still_running": bool(status.get("running")),
            "pid_same": int(status.get("pid") or 0) == state.pid,
        }

        facts = http_local_facts(observed)
        missing = [name for name, held in facts.items() if not held]
        detail = "not holding: " + "; ".join(missing) if missing else ""
        if missing:
            detail += "; observed: " + json.dumps(
                observed, ensure_ascii=False, default=str
            )
        checks = [
            (
                "a same-machine client reaches the daemon over HTTP with "
                "nothing configured, receives the streamed output, live "
                "events, an owner question and its answer, interruption and "
                "the result in real time while other access is refused",
                all(facts.values()),
                detail,
            )
        ]
        signature = {"facts": {key: bool(value) for key, value in facts.items()}}
        return _result(checks, signature, state.reset_seconds)
    finally:
        state.close()


def _token_entries(payload: Mapping[str, Any]) -> list[dict[str, Any]]:
    items = payload.get("tokens")
    if not isinstance(items, list):
        return []
    return [item for item in items if isinstance(item, dict)]


def http_remote_facts(observed: Mapping[str, Any]) -> dict[str, bool]:
    token = observed["token"]
    proxy = observed["proxy"]
    remote = observed["remote"]
    facts: dict[str, bool] = {
        "the owner creates a token whose secret is shown only at creation and "
        "is never stored in the clear": (
            token["create_ok"]
            and token["secret_present"]
            and token["created_at_present"]
            and token["last_used_null_before_use"]
            and token["store_private"]
            and token["secret_absent_from_store"]
        ),
        "a later listing shows the token's name, creation time and last use "
        "with no secret": (
            token["list_ok"]
            and token["list_count"] == 1
            and token["list_name_matches"]
            and token["list_created_matches"]
            and token["list_last_used_null"]
            and token["list_secret_absent"]
            and token["list_text_secret_absent"]
        ),
        "no operation and no reply returns the secret again": (
            token["second_create_refused"]
            and token["secret_absent_from_replies"]
            and token["secret_absent_from_store_after_use"]
            and token["secret_absent_from_listing_after_use"]
            and token["last_used_recorded_after_use"]
        ),
        "the remote request reaches the daemon through a TLS-terminating "
        "reverse proxy while the daemon terminates no TLS connection": (
            proxy["handshakes"] >= 1
            and proxy["forwarded"] >= 1
            and bool(proxy["tls_versions"])
            and all(
                version.startswith("TLS")
                for version in proxy["tls_versions"]
            )
            and proxy["daemon_handshake"]["connected"]
            and proxy["daemon_handshake"]["handshake"] is False
            and proxy["endpoint_loopback"]
            and proxy["network_reported_enabled"]
        ),
        "the forwarded remote request carrying a valid owner-created token is "
        "served by the daemon of this engine home": (
            remote["established"]
            and remote["instance_matches"]
            and remote["projects_ok"]
            and remote["projects_kind"]
            and remote["projects_count"] == 1
        ),
        "a same-machine client with no token keeps being served while the "
        "remote token is in use": (
            remote["local_ok"] and remote["local_kind"] == "projects"
        ),
    }
    facts.update(realtime_delivery_facts(observed["realtime"]))
    facts.update(access_question_facts(observed["question"]))
    return facts


def scenario_http_remote_token_access() -> dict[str, Any]:
    state = ScenarioState("http_remote_token_access")
    proxy: TlsTerminatingProxy | None = None
    material = Path(tempfile.mkdtemp(prefix="f-tls-"))
    try:
        daemon_config.set_value(
            state.home, "daemon.network_access", "true"
        )
        state.start_daemon(paused=True)
        project = state.add_project("demo", "A small local tool.")
        responder = RealtimeResponder()
        bridge = state.start_bridge(responder)
        local = state.client
        address, port, _credential = local.establish()
        status = state.lifecycle.status()

        store = state.home / "daemon.access_tokens.json"
        created = _client_operation(
            state.home, ["token", "create", TOKEN_NAME, "--json"]
        )
        created_payload = created.get("payload") or {}
        secret = str(created_payload.get("secret") or "")
        listed = _client_operation(
            state.home, ["token", "list", "--json"]
        )
        listed_payload = listed.get("payload") or {}
        entries = _token_entries(listed_payload)

        certificate, key = _tls_material(material)
        proxy = TlsTerminatingProxy((address, port), certificate, key)
        proxy.start()
        remote = RemoteContractClient(
            proxy.address, proxy.port, secret, state.home, certificate
        )
        established = True
        try:
            remote.establish()
        except ContractUnavailable:
            established = False
        remote_projects = remote.call("projects")
        remote_items = _projects_by_id(remote_projects)
        local_projects = local.call("projects")
        daemon_handshake = _daemon_tls_handshake(address, port)

        observed: dict[str, Any] = {}
        observed["token"] = {
            "create_ok": (
                created.get("code") == 0
                and created_payload.get("ok") is True
                and str(created_payload.get("operation") or "") == "create"
            ),
            "secret_present": bool(secret),
            "created_at_present": bool(
                str(created_payload.get("created_at") or "")
            ),
            "last_used_null_before_use": (
                created_payload.get("last_used_at") is None
            ),
            "store_private": _file_state(store)[0] == "trusted",
            "secret_absent_from_store": secret
            not in _file_text(store),
            "list_ok": (
                listed.get("code") == 0
                and listed_payload.get("ok") is True
                and str(listed_payload.get("operation") or "") == "list"
            ),
            "list_count": len(entries),
            "list_name_matches": len(entries) == 1
            and str(entries[0].get("name") or "") == TOKEN_NAME,
            "list_created_matches": len(entries) == 1
            and str(entries[0].get("created_at") or "")
            == str(created_payload.get("created_at") or ""),
            "list_last_used_null": len(entries) == 1
            and entries[0].get("last_used_at") is None,
            "list_secret_absent": len(entries) == 1
            and "secret" not in entries[0]
            and secret not in json.dumps(entries, ensure_ascii=False),
            "list_text_secret_absent": secret
            not in (
                str(listed.get("stdout") or "")
                + str(listed.get("stderr") or "")
            ),
        }
        observed["proxy"] = {
            "handshakes": int(proxy.records["handshakes"]),
            "forwarded": int(proxy.records["forwarded"]),
            "tls_versions": list(proxy.records["tls_versions"]),
            "endpoint_loopback": _loopback(address),
            "daemon_handshake": daemon_handshake,
            "network_reported_enabled": (
                "network access is enabled" in str(status.get("stdout") or "").lower()
            ),
        }
        observed["remote"] = {
            "established": established,
            "instance_matches": remote.reachable(),
            "projects_ok": remote_projects.ok,
            "projects_kind": str(remote_projects.payload.get("kind") or ""),
            "projects_count": len(remote_items),
            "local_ok": local_projects.ok,
            "local_kind": str(local_projects.payload.get("kind") or ""),
        }

        observed["realtime"] = _exercise_realtime(
            remote, project, responder
        )
        observed["question"] = _exercise_question(
            remote, project, bridge, responder
        )

        after = _client_operation(
            state.home, ["token", "list", "--json"]
        )
        after_payload = after.get("payload") or {}
        after_entries = _token_entries(after_payload)
        again = _client_operation(
            state.home, ["token", "create", TOKEN_NAME, "--json"]
        )
        local_after = local.call("projects")
        observed["token"].update(
            {
                "second_create_refused": (
                    again.get("code") != 0
                    and (again.get("payload") or {}).get("ok") is False
                    and str((again.get("payload") or {}).get("secret") or "")
                    == ""
                ),
                "secret_absent_from_replies": secret
                not in json.dumps(
                    remote.timeline, ensure_ascii=False, default=str
                ),
                "secret_absent_from_store_after_use": secret
                not in _file_text(store),
                "secret_absent_from_listing_after_use": secret
                not in (
                    str(after.get("stdout") or "")
                    + str(after.get("stderr") or "")
                    + json.dumps(after_entries, ensure_ascii=False)
                ),
                "last_used_recorded_after_use": len(after_entries) == 1
                and bool(str(after_entries[0].get("last_used_at") or "")),
            }
        )
        observed["remote"]["local_ok"] = local_after.ok

        facts = http_remote_facts(observed)
        missing = [name for name, held in facts.items() if not held]
        detail = "not holding: " + "; ".join(missing) if missing else ""
        if missing:
            detail += "; observed: " + json.dumps(
                observed, ensure_ascii=False, default=str
            )
        checks = [
            (
                "a client from another machine reaches the daemon through a "
                "TLS-terminating reverse proxy with an owner-created token and "
                "receives the same real-time service as a local client",
                all(facts.values()),
                detail,
            )
        ]
        signature = {"facts": {key: bool(value) for key, value in facts.items()}}
        return _result(checks, signature, state.reset_seconds)
    finally:
        if proxy is not None:
            proxy.stop()
        shutil.rmtree(material, ignore_errors=True)
        state.close()


def http_refusal_facts(observed: Mapping[str, Any]) -> dict[str, bool]:
    revoked = observed["revoked"]
    missing = observed["missing"]
    plaintext = observed["plaintext"]
    default = observed["default"]
    enabled = observed["enabled"]
    coexist = observed["coexistence"]
    return {
        "the same remote token is served before its revocation": (
            revoked["served_before"]
            and revoked["served_kind"] == "projects"
            and revoked["revoke_ok"]
        ),
        "a revoked token is refused with a clear structured error naming the "
        "refusal": (
            revoked["status"] == 401
            and revoked["code"] == "unauthorized"
            and revoked["structured"]
            and bool(revoked["message"])
        ),
        "the revoked-token refusal happens before any work starts and "
        "discloses no work, project or session information": (
            revoked["no_work_started"]
            and revoked["history_unchanged"]
            and revoked["state_unchanged"]
            and revoked["reveals_nothing"]
        ),
        "a remote request with no token is refused with a clear structured "
        "error and starts no work": (
            missing["status"] == 401
            and missing["code"] == "unauthorized"
            and missing["structured"]
            and bool(missing["message"])
            and missing["no_work_started"]
            and missing["history_unchanged"]
            and missing["reveals_nothing"]
        ),
        "a direct plaintext request claiming a non-local origin without the "
        "protected channel is refused, serves nothing and produces no access "
        "token": (
            plaintext["status"] == 403
            and plaintext["code"] == "unprotected_channel"
            and plaintext["structured"]
            and plaintext["no_work_started"]
            and plaintext["history_unchanged"]
            and plaintext["reveals_nothing"]
            and plaintext["http_proto_refused"]
            and plaintext["store_unchanged"]
            and plaintext["no_token_in_reply"]
        ),
        "a daemon with its default configuration listens only on the local "
        "interface and refuses remote access with a clear structured error": (
            default["network_reported_disabled"]
            and default["endpoint_loopback"]
            and default["local_ok"]
            and default["remote_status"] == 403
            and default["remote_code"] == "remote_access_disabled"
            and default["remote_structured"]
            and default["remote_no_work"]
        ),
        "a remote client is served only after the owner explicitly enables "
        "network access": (
            enabled["network_reported_enabled"]
            and enabled["endpoint_loopback"]
            and enabled["served"]
            and enabled["served_kind"] == "projects"
        ),
        "a same-machine client with no token keeps being served after the "
        "remote token is revoked": (
            coexist["local_ok"] and coexist["local_kind"] == "projects"
        ),
    }


def scenario_http_access_refusals() -> dict[str, Any]:
    state = ScenarioState("http_access_refusals")
    default_state = ScenarioState("http_access_refusals_default")
    proxy: TlsTerminatingProxy | None = None
    default_proxy: TlsTerminatingProxy | None = None
    enabled_proxy: TlsTerminatingProxy | None = None
    material = Path(tempfile.mkdtemp(prefix="f-tls-"))
    try:
        daemon_config.set_value(
            state.home, "daemon.network_access", "true"
        )
        state.start_daemon(paused=True)
        project = state.add_project("demo", "A small local tool.")

        def answer(
            role: str, system: str, prompt: str, messages: list[Any]
        ):
            if role == "classify":
                return Answer(
                    json.dumps({"kind": "question", "reason": "a question"})
                )
            if role == "agent":
                return Answer(
                    json.dumps(
                        {"kind": "answer", "reply": REFUSAL_ANSWER},
                        ensure_ascii=False,
                    )
                )
            return None

        state.start_bridge(answer)
        address, port, _credential = state.client.establish()
        certificate, key = _tls_material(material)

        created = _client_operation(
            state.home, ["token", "create", TOKEN_NAME, "--json"]
        )
        secret = str((created.get("payload") or {}).get("secret") or "")
        second = _client_operation(
            state.home, ["token", "create", SECOND_TOKEN_NAME, "--json"]
        )
        second_secret = str(
            (second.get("payload") or {}).get("secret") or ""
        )

        proxy = TlsTerminatingProxy((address, port), certificate, key)
        proxy.start()
        served_before = RemoteContractClient(
            proxy.address, proxy.port, secret, state.home, certificate
        ).call("projects")

        history_before = state.client.call("history", {"session": "local"})
        tasks_before = state.client.call("tasks", {"project": project["id"]})
        revoked_command = _client_operation(
            state.home, ["token", "revoke", TOKEN_NAME, "--json"]
        )
        refused_request = {
            "params": {
                "text": REFUSED_MESSAGE,
                "project": project["id"],
                "actor": "owner",
            },
            "request_id": "refused-say-1",
        }
        revoked_status, revoked_payload = _protected_operation(
            proxy.address,
            proxy.port,
            certificate,
            "say",
            refused_request,
            token=secret,
        )
        missing_status, missing_payload = _protected_operation(
            proxy.address,
            proxy.port,
            certificate,
            "say",
            refused_request,
        )
        history_after = state.client.call("history", {"session": "local"})
        tasks_after = state.client.call("tasks", {"project": project["id"]})

        store = state.home / "daemon.access_tokens.json"
        store_before = _file_text(store)
        plaintext_status, plaintext_payload = _plain_operation(
            address,
            port,
            "say",
            refused_request,
            token=second_secret,
            headers={"X-Forwarded-For": REMOTE_ORIGIN},
        )
        http_proto_status, http_proto_payload = _plain_operation(
            address,
            port,
            "say",
            refused_request,
            token=second_secret,
            headers={
                "X-Forwarded-For": REMOTE_ORIGIN,
                "X-Forwarded-Proto": "http",
            },
        )
        store_after = _file_text(store)
        local_after_revoke = state.client.call("projects")

        def same_view(
            before: Exchange, after: Exchange
        ) -> bool:
            return (
                before.ok
                and after.ok
                and before.payload.get("history") == after.payload.get("history")
            )

        def unchanged(a: Exchange, b: Exchange, key: str) -> bool:
            return a.ok and b.ok and a.payload.get(key) == b.payload.get(key)

        served_work = any(
            REFUSED_MESSAGE in str(item)
            for item in (state.bridge.prompts if state.bridge else [])
        )
        observed: dict[str, Any] = {}
        observed["revoked"] = {
            "served_before": bool(served_before.ok),
            "served_kind": str(served_before.payload.get("kind") or ""),
            "revoke_ok": (
                revoked_command.get("code") == 0
                and (revoked_command.get("payload") or {}).get("ok") is True
            ),
            **_refusal_summary(revoked_status, revoked_payload, project),
            "no_work_started": not served_work,
            "history_unchanged": same_view(history_before, history_after),
            "state_unchanged": unchanged(tasks_before, tasks_after, "tasks"),
        }
        observed["missing"] = {
            **_refusal_summary(missing_status, missing_payload, project),
            "no_work_started": not served_work,
            "history_unchanged": same_view(history_before, history_after),
        }
        observed["plaintext"] = {
            **_refusal_summary(plaintext_status, plaintext_payload, project),
            "http_proto_refused": (
                http_proto_status == 403
                and _error_code(http_proto_payload) == "unprotected_channel"
            ),
            "no_work_started": not served_work,
            "history_unchanged": same_view(history_before, history_after),
            "store_unchanged": store_before == store_after,
            "no_token_in_reply": (
                "secret" not in json.dumps(plaintext_payload, default=str)
                and second_secret not in json.dumps(plaintext_payload)
            ),
        }
        observed["coexistence"] = {
            "local_ok": local_after_revoke.ok,
            "local_kind": str(local_after_revoke.payload.get("kind") or ""),
        }

        default_state.start_daemon(paused=True)
        default_project = default_state.add_project(
            "demo", "A small local tool."
        )
        default_status = default_state.lifecycle.status()
        default_address, default_port, _default_credential = (
            default_state.client.establish()
        )
        default_created = _client_operation(
            default_state.home,
            ["token", "create", TOKEN_NAME, "--json"],
        )
        default_secret = str(
            (default_created.get("payload") or {}).get("secret") or ""
        )
        default_local = default_state.client.call("projects")
        default_proxy = TlsTerminatingProxy(
            (default_address, default_port), certificate, key
        )
        default_proxy.start()
        default_remote_status, default_remote_payload = _protected_operation(
            default_proxy.address,
            default_proxy.port,
            certificate,
            "say",
            {
                "params": {
                    "text": REFUSED_MESSAGE,
                    "project": default_project["id"],
                    "actor": "owner",
                },
                "request_id": "refused-default-1",
            },
            token=default_secret,
        )
        default_summary = _refusal_summary(
            default_remote_status, default_remote_payload, default_project
        )
        observed["default"] = {
            **default_summary,
            "network_reported_disabled": (
                "network access is disabled"
                in str(default_status.get("stdout") or "").lower()
            ),
            "endpoint_loopback": _loopback(default_address),
            "local_ok": default_local.ok,
            "remote_status": default_remote_status,
            "remote_code": _error_code(default_remote_payload),
            "remote_structured": default_summary["structured"],
            "remote_no_work": not any(
                REFUSED_MESSAGE in str(item)
                for item in (
                    default_state.bridge.prompts if default_state.bridge else []
                )
            ),
        }

        default_state.lifecycle.stop()
        daemon_config.set_value(
            default_state.home, "daemon.network_access", "true"
        )
        default_state.start_daemon(paused=True)
        enabled_status = default_state.lifecycle.status()
        enabled_address, enabled_port, _enabled_credential = (
            default_state.client.establish()
        )
        enabled_proxy = TlsTerminatingProxy(
            (enabled_address, enabled_port), certificate, key
        )
        enabled_proxy.start()
        enabled_client = RemoteContractClient(
            enabled_proxy.address,
            enabled_proxy.port,
            default_secret,
            default_state.home,
            certificate,
        )
        served = enabled_client.call("projects")
        observed["enabled"] = {
            "network_reported_enabled": (
                "network access is enabled"
                in str(enabled_status.get("stdout") or "").lower()
            ),
            "endpoint_loopback": _loopback(enabled_address),
            "served": served.ok,
            "served_kind": str(served.payload.get("kind") or ""),
        }

        facts = http_refusal_facts(observed)
        missing_names = [name for name, held in facts.items() if not held]
        detail = (
            "not holding: " + "; ".join(missing_names) if missing_names else ""
        )
        if missing_names:
            detail += "; observed: " + json.dumps(
                observed, ensure_ascii=False, default=str
            )
        checks = [
            (
                "a revoked token, a missing token and a direct plaintext "
                "remote attempt are refused with clear structured errors, the "
                "default daemon refuses remote access until the owner enables "
                "network access, and the local client keeps being served",
                all(facts.values()),
                detail,
            )
        ]
        signature = {"facts": {key: bool(value) for key, value in facts.items()}}
        return _result(
            checks, signature, state.reset_seconds + default_state.reset_seconds
        )
    finally:
        for active in (proxy, default_proxy, enabled_proxy):
            if active is not None:
                active.stop()
        shutil.rmtree(material, ignore_errors=True)
        default_state.close()
        state.close()


def remote_target_facts(observed: Mapping[str, Any]) -> dict[str, bool]:
    address_only = observed["address_only"]
    token_only = observed["token_only"]
    local = observed["local"]
    return {
        "a remote target with no token fails clearly naming the missing token "
        "and starts nothing locally": (
            address_only["code"] != 0
            and address_only["bounded"]
            and address_only["names_missing_token"]
            and address_only["no_daemon"]
            and address_only["no_endpoint"]
            and address_only["no_process"]
        ),
        "a remote target with no address fails clearly naming the missing "
        "address, discloses no supplied token and starts nothing locally": (
            token_only["code"] != 0
            and token_only["bounded"]
            and token_only["names_missing_address"]
            and token_only["token_not_disclosed"]
            and token_only["no_daemon"]
            and token_only["no_endpoint"]
            and token_only["no_process"]
        ),
        "the same invocation with nothing configured still reaches the "
        "same-machine daemon path": (
            local["code"] == 0
            and local["ok"]
            and local["kind"] == "projects"
        ),
    }


def scenario_remote_target_validation() -> dict[str, Any]:
    state = ScenarioState("remote_target_validation")
    supplied_token = "remote-token-value-1234567890"
    try:
        record_path, token_path = _local_access_paths(state.home)
        before = state.lifecycle.status()

        address_only = _client_operation(
            state.home,
            ["projects", "--json"],
            extra_env={"FORGEL_DAEMON_ADDRESS": "https://daemon.example:443"},
        )
        after_address = state.lifecycle.status()
        address_processes = _processes_for(str(state.home))
        address_error = str((address_only.get("payload") or {}).get("error") or "")

        token_only = _client_operation(
            state.home,
            ["projects", "--json"],
            extra_env={"FORGEL_DAEMON_TOKEN": supplied_token},
        )
        after_token = state.lifecycle.status()
        token_processes = _processes_for(str(state.home))
        token_error = str((token_only.get("payload") or {}).get("error") or "")
        token_output = (
            str(token_only.get("stdout") or "") + str(token_only.get("stderr") or "")
        )

        local = _client_operation(state.home, ["projects", "--json"])
        local_payload = local.get("payload") or {}
        state.lifecycle.stop()

        observed = {
            "address_only": {
                "code": int(address_only.get("code") or 0),
                "bounded": (
                    not address_only.get("timed_out")
                    and float(address_only.get("elapsed") or 0.0)
                    <= FORWARD_BOUND_SECONDS
                ),
                "names_missing_token": (
                    "token" in address_error.lower()
                    and "missing" in address_error.lower()
                ),
                "no_daemon": not (
                    bool(before.get("running"))
                    or bool(after_address.get("running"))
                ),
                "no_endpoint": not record_path.exists()
                and not token_path.exists(),
                "no_process": not address_processes,
            },
            "token_only": {
                "code": int(token_only.get("code") or 0),
                "bounded": (
                    not token_only.get("timed_out")
                    and float(token_only.get("elapsed") or 0.0)
                    <= FORWARD_BOUND_SECONDS
                ),
                "names_missing_address": (
                    "address" in token_error.lower()
                    and "missing" in token_error.lower()
                ),
                "token_not_disclosed": supplied_token not in token_output,
                "no_daemon": not (
                    bool(before.get("running"))
                    or bool(after_token.get("running"))
                ),
                "no_endpoint": not record_path.exists()
                and not token_path.exists(),
                "no_process": not token_processes,
            },
            "local": {
                "code": int(local.get("code") or 0),
                "ok": local_payload.get("ok") is True,
                "kind": str(local_payload.get("kind") or ""),
            },
        }
        facts = remote_target_facts(observed)
        missing = [name for name, held in facts.items() if not held]
        detail = "not holding: " + "; ".join(missing) if missing else ""
        if missing:
            detail += "; observed: " + json.dumps(
                observed, ensure_ascii=False, default=str
            )
        checks = [
            (
                "a remote target missing its address or its token fails "
                "clearly naming what is missing and starts nothing on the "
                "local machine",
                all(facts.values()),
                detail,
            )
        ]
        signature = {"facts": {key: bool(value) for key, value in facts.items()}}
        return _result(checks, signature, state.reset_seconds)
    finally:
        state.close()


# ----------------------------------------------------------- progress guard


def progress_coverage_facts(
    selected: Iterable[str], reported: Mapping[str, Mapping[str, int]]
) -> dict[str, bool]:
    """Whether every executed scenario reported structured progress."""

    names = list(selected)
    expected = [f"{Path(__file__).name}::{name}" for name in names]
    counts = {
        key: {
            "started": int((reported.get(key) or {}).get("started", 0)),
            "finished": int((reported.get(key) or {}).get("finished", 0)),
        }
        for key in expected
    }
    total = sum(
        item["started"] + item["finished"] for item in counts.values()
    )
    return {
        "the run produced structured test-progress events": total > 0,
        "every executed scenario reported its start and its finish": bool(names)
        and all(
            item["started"] >= 1 and item["finished"] >= 1
            for item in counts.values()
        ),
        "no scenario progress report was lost during the run": all(
            item["started"] == item["finished"]
            for item in counts.values()
        ),
    }


# --------------------------------------------------------------- the driver

_REPORTED: dict[str, dict[str, int]] = {}
_REPORTED_LOCK = threading.Lock()


def _report_start(test: str) -> None:
    scenario_progress.start(test)
    with _REPORTED_LOCK:
        entry = _REPORTED.setdefault(test, {"started": 0, "finished": 0})
        entry["started"] += 1


def _report_finish(test: str, passed: bool) -> None:
    scenario_progress.finish(test, passed)
    with _REPORTED_LOCK:
        entry = _REPORTED.setdefault(test, {"started": 0, "finished": 0})
        entry["finished"] += 1


SCENARIO_RUNNERS: dict[str, Callable[[], dict[str, Any]]] = {
    "daemon_lifecycle": scenario_daemon_lifecycle,
    "endpoint_rule": scenario_endpoint_rule,
    "contract_errors": scenario_contract_errors,
    "live_delivery": scenario_live_delivery,
    "questions_and_answers": scenario_questions_and_answers,
    "interrupt_in_flight": scenario_interrupt_in_flight,
    "protocol_version": scenario_protocol_version,
    "progress_reaches_watchdog": scenario_progress_reaches_watchdog,
    "http_local_access": scenario_http_local_access,
    "http_remote_token_access": scenario_http_remote_token_access,
    "http_access_refusals": scenario_http_access_refusals,
    "remote_target_validation": scenario_remote_target_validation,
}


def _scenario_passed(checks: list[tuple[str, bool, str]]) -> bool:
    return bool(checks) and all(ok for _name, ok, _detail in checks)


def _result(
    checks: list[tuple[str, bool, str]],
    signature: dict[str, Any],
    reset_seconds: float,
) -> dict[str, Any]:
    return {
        "checks": checks,
        "signature": signature,
        "reset_seconds": reset_seconds,
        "elapsed": 0.0,
    }


def _run_scenario(name: str) -> dict[str, Any]:
    started = time.monotonic()
    runner = SCENARIO_RUNNERS.get(name)
    if runner is None:
        raise ScenarioSelectionError(f"unknown scenario: {name}")
    try:
        result = runner()
    except Exception as exc:  # noqa: BLE001 - reported as a failed scenario
        return {
            "checks": [
                (
                    f"{name}: the scenario could be exercised",
                    False,
                    "the scenario could not be exercised: "
                    f"{type(exc).__name__}: {exc}",
                )
            ],
            "signature": {"error": type(exc).__name__},
            "reset_seconds": 0.0,
            "elapsed": time.monotonic() - started,
        }
    result["elapsed"] = time.monotonic() - started
    return result


def _run_scenarios(
    selected: list[str],
) -> tuple[list[tuple[str, bool, str]], str]:
    checks: list[tuple[str, bool, str]] = []
    failure = ""
    first_signatures: dict[str, dict[str, Any]] = {}
    script = Path(__file__).name
    scenario_seconds = 0.0
    reset_seconds = 0.0
    for name in selected:
        test = f"{script}::{name}"
        _report_start(test)
        result = _run_scenario(name)
        passed = _scenario_passed(result["checks"])
        _report_finish(test, passed)
        checks.extend(result["checks"])
        first_signatures[name] = result["signature"]
        reset_seconds += float(result.get("reset_seconds") or 0.0)
        scenario_seconds += float(result.get("elapsed") or 0.0)
    if len(selected) > 1:
        replay: dict[str, dict[str, Any]] = {}
        for name in reversed(selected):
            test = f"{script}::{name}"
            _report_start(test)
            result = _run_scenario(name)
            passed = _scenario_passed(result["checks"])
            _report_finish(test, passed)
            checks.extend(result["checks"])
            replay[name] = result["signature"]
            reset_seconds += float(result.get("reset_seconds") or 0.0)
            scenario_seconds += float(result.get("elapsed") or 0.0)
        for name in selected:
            same = first_signatures[name] == replay[name]
            checks.append(
                (
                    f"{name}: repeated in another order gives the same outcome",
                    same,
                    f"first run: {first_signatures[name]}; repeated run: "
                    f"{replay[name]}",
                )
            )
        allowed = max(2.0, scenario_seconds * RESET_SHARE_LIMIT)
        checks.append(
            (
                "state reset: every scenario starts from a fresh engine home "
                "and the reset stays proportionate",
                reset_seconds <= allowed,
                f"the scenarios ran {len(selected)} time(s) in two orders "
                f"taking {scenario_seconds:.1f}s and their fresh-state reset "
                f"took {reset_seconds:.2f}s (limit {allowed:.2f}s)",
            )
        )
    coverage = progress_coverage_facts(selected, _REPORTED)
    missing = [name for name, held in coverage.items() if not held]
    checks.append(
        (
            "structured progress events were produced for every scenario "
            "and none was lost",
            all(coverage.values()),
            "not holding: " + "; ".join(missing) if missing else "",
        )
    )
    return checks, failure


def report(checks: list[tuple[str, bool, str]], failure: str = "") -> int:
    """Print every judged step and return the run's exit code."""

    print("=== DAEMON API E2E ===")
    for name, ok, detail in checks:
        suffix = f" [{detail}]" if detail else ""
        print(f"{'PASS' if ok else 'FAIL'} {name}{suffix}")
    if failure:
        print(f"FAIL the verification could not be carried out: {failure}")
    if failure:
        return 1
    if not checks:
        print("FAIL no behaviour was exercised")
        return 1
    failed = [name for name, ok, _detail in checks if not ok]
    if failed:
        print(
            "FAIL daemon api e2e is red; missing behaviour: "
            + ", ".join(failed)
        )
        return 1
    print("PASS daemon api e2e is green")
    return 0


def main() -> int:
    checks: list[tuple[str, bool, str]] = []
    failure = ""
    try:
        selected = scenario_selection(
            os.environ.get("FORGEL_E2E_SCENARIOS", "")
        )
        checks, failure = _run_scenarios(selected)
    except Exception as exc:  # noqa: BLE001 - report the failure, never crash
        failure = f"{type(exc).__name__}: {exc}"
    return report(checks, failure=failure)


if __name__ == "__main__":
    raise SystemExit(main())
