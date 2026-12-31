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
import hashlib
import importlib.util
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
from forgel import (  # noqa: E402
    daemon_config,
    release_train,
    specs,
    tasks,
    test_wrapper,
    watchdog,
)
from forgel import transcripts  # noqa: E402
from forgel.adopt import adopt_repository  # noqa: E402
from forgel.config import Settings  # noqa: E402
from forgel.layout import ProjectLayout  # noqa: E402
from forgel.ledger import Ledger  # noqa: E402
from forgel.project_config import render_project_config  # noqa: E402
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
    "sdk_real_daemon",
    "parallel_projects",
    "parallel_invariants",
    "sqlite_version_refusal",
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
CODING_MARKER = "You are Forgel's coding agent for exactly one repository."
REVIEW_MARKER = "You are an independent reviewer."
VERDICT_GATE_MARKER = "You review one returned task review verdict"
COMPLETION_MARKER = "You are the completion step, not the coding agent"

# The minimum SQLite library the engine runs on, and where the declared
# end-to-end stack keeps the genuinely older library beside the compliant one.
# The environment image carries it at the fixed stack path; on a local host the
# gate's stack build compiles the same pinned older release into the stack
# directory under the repository before any scenario runs.
SQLITE_MINIMUM_VERSION = "3.51.3"
SQLITE_OLD_LIB_DIR = Path("/opt/forgel-e2e/sqlite-old/lib")
SQLITE_OLD_LOCAL_ROOT = ROOT / "tmp" / "forgel-e2e" / "sqlite-old"
SQLITE_OLD_LOCAL_LIB_DIR = SQLITE_OLD_LOCAL_ROOT / "lib"

# The driving client of the SDK end-to-end scenario and the base client
# operations the published daemon API contract defines.
SDK_SCENARIO_NAME = "sdk_real_daemon"
SDK_PROBE_SCRIPT = Path(__file__).resolve().parent / "sdk_probe_client.py"
SDK_BASE_OPERATIONS: tuple[str, ...] = (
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
SDK_OPERATION_EXPECTATIONS: dict[str, tuple[str, tuple[str, ...]]] = {
    "say": ("answer", ()),
    "projects": ("projects", ("session", "projects")),
    "session": ("session", ("session", "project", "questions")),
    "use": ("use", ("session", "project")),
    "history": ("history", ("session", "project", "history")),
    "tasks": ("tasks", ("project", "tasks")),
    "active": ("active", ("project",)),
    "project-for": ("project_for", ("folder", "project")),
    "questions": ("questions", ("project", "questions")),
    "answer": ("answer", ("project", "question", "decision")),
    "interrupt": (
        "interrupt",
        ("request_id", "interrupted", "reason", "operation"),
    ),
    "status": ("status", ("project", "release")),
    "task": ("task", ("project", "task")),
    "plan": ("plan", ("project", "plan")),
    "pause": ("control", ("paused",)),
    "resume": ("control", ("paused", "session")),
    "command": ("command", ("exit_code",)),
}

SDK_TASK_TITLE = "SDK scenario task"
SDK_TASK_REQUIREMENT = "The tool proves the SDK operation against the daemon."
SDK_TASK_ACCEPTANCE = "The SDK scenario sees the added task."
SDK_GOAL_CHOICE = "Give the tool a greeting with a chosen output format."
SDK_QUESTION_CHOICE = "Which output format should the tool print?"
SDK_OPTIONS_CHOICE = [
    {"label": "Structured JSON lines", "description": "Lines for a program"},
    {"label": "Plain text lines", "description": "Lines a person reads"},
]
SDK_CHOICE_LABEL = "Structured JSON lines"
SDK_GOAL_FREE = "Give the tool a summary with the owner's own note."
SDK_QUESTION_FREE = "Which note should the tool record for its owner?"
SDK_OPTIONS_FREE = [
    {"label": "Default note", "description": "The note the tool picks"}
]
SDK_FREE_TEXT = "keep the SDK note beside the owner's own notes"

SDK_LIVE_MESSAGE = "SDK-STREAM: report how the work stands."
SDK_LIVE_ANSWER = "SDK streamed answer part one, part two."
SDK_LIVE_PARTS = [
    '{"kind": "answer", "reply": "SDK streamed answer part one, ',
    'part two."}',
]
SDK_LIVE_REQUEST_ID = "sdk-live-1"
SDK_INTERRUPT_MESSAGE = "SDK-INTERRUPT: stream a long answer to the owner."
SDK_INTERRUPT_PARTIAL = "SDK partial answer before interrupt"
SDK_INTERRUPT_TEXT = (
    "SDK partial answer before interrupt and text never delivered."
)
SDK_INTERRUPT_PARTS = [
    '{"kind": "answer", "reply": "SDK partial answer before interrupt ',
    'and text never delivered."}',
]
SDK_INTERRUPT_REQUEST_ID = "sdk-interrupt-1"
SDK_AFTER_MESSAGE = "SDK-AFTER: continue the conversation after the interrupt."
SDK_AFTER_ANSWER = "SDK answer after the interruption."
SDK_REMOTE_MESSAGE = "SDK-REMOTE: report the work of the project to the owner."
SDK_REMOTE_ANSWER = "SDK remote answer through the proxy."
SDK_DEFAULT_ANSWER = "SDK probe answer."
SDK_WRONG_TOKEN = "sdk-wrong-token-value-0123456789"
SDK_MISSING_PROJECT = "sdk-missing-project"


class SdkUnavailable(RuntimeError):
    """A real component the SDK scenario needs is not available."""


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
        hold_seconds: float = 15.0,
    ) -> None:
        self.content = content
        self.parts = parts
        self.hold = hold
        self.released = released
        self.hold_seconds = hold_seconds


def role_of(system: str) -> str:
    for marker, role in (
        (CLASSIFY_MARKER, "classify"),
        (SIZING_MARKER, "sizing"),
        (PRODUCT_MARKER, "product"),
        (PLANNER_MARKER, "planner"),
        (SPEC_MARKER, "spec"),
        (GATE_MARKER, "gate"),
        (CODING_MARKER, "coding"),
        (REVIEW_MARKER, "review"),
        (VERDICT_GATE_MARKER, "verdict_gate"),
        (COMPLETION_MARKER, "completion"),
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
                    self._wait_event(answer.hold, answer.hold_seconds)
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

    def add_adopted_project(self, name: str, brief: str) -> dict[str, Any]:
        """A real project adopted from a local fixture repository."""

        fixture = self.home / "fixtures" / name
        _write_fixture_repository(fixture, name)
        adopted = adopt_repository(
            self.settings,
            self.ledger,
            str(fixture),
            brief=brief,
            name=name,
        )
        record = self.ledger.get_project(adopted.project_id)
        if record is None:
            raise AssertionError("the adopted project is missing from the ledger")
        layout = ProjectLayout.detect(record["workspace"])
        project = {
            "id": adopted.project_id,
            "name": name,
            "brief": brief,
            "workspace": record["workspace"],
            "layout": layout,
            "repo_ids": [adopted.repo_id],
            "repo": layout.repo_path(adopted.repo_id),
            "fixture": fixture,
            "task_id": "",
        }
        self.projects.append(project)
        return project

    def add_pending_task(
        self,
        project: Mapping[str, Any],
        task_id: str,
        title: str,
        statement: str,
    ) -> dict[str, Any]:
        """A real pending task with its formal specification already written."""

        layout = project["layout"]
        repo_id = str(project["repo_ids"][0])
        spec_ref = f"docs/program/specs/{task_id}.md"
        path = layout.artifact(spec_ref)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            specs.render_spec(_task_spec(title, statement), task_id, "", repo_id),
            encoding="utf-8",
        )
        task = tasks.create_task(
            layout,
            title,
            [statement],
            [statement],
            repo_id=repo_id,
            test_command=list(TASK_TEST_COMMAND),
            plan_goal=title,
            order=1,
            spec=spec_ref,
            task_id=task_id,
            summary=statement,
        )
        project["task_id"] = task_id
        return task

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


# ------------------------------------------------ parallel project fixture


TASK_TEST_COMMAND = ["python", "-c", "print('ok')"]

LONG_COMMAND_SOURCE = (
    "import os, sys, time\n"
    "started, gate = sys.argv[1], sys.argv[2]\n"
    "os.makedirs(started, exist_ok=True)\n"
    "while not os.path.exists(gate):\n"
    "    time.sleep(0.05)\n"
    "print('the held command finished')\n"
)


def _git(repo: Path, *args: str) -> None:
    completed = subprocess.run(
        ["git", *args],
        cwd=str(repo),
        capture_output=True,
        text=True,
        check=False,
    )
    if completed.returncode != 0:
        raise AssertionError(
            "git " + " ".join(args) + " failed: "
            + (completed.stderr or completed.stdout).strip()
        )


def _write_fixture_repository(root: Path, name: str) -> None:
    """A small real git repository adopted as one project's repository."""

    root.mkdir(parents=True, exist_ok=True)
    (root / "README.md").write_text(
        f"# {name}\n\nA small local tool.\n", encoding="utf-8"
    )
    (root / "environment.yaml").write_text(
        "image: python:3.12-slim\n"
        "setup:\n"
        '  - "python -c \\"print(\'setup ok\')\\""\n'
        "e2e:\n"
        '  - "python -c \\"print(\'e2e ok\')\\""\n',
        encoding="utf-8",
    )
    (root / "forgel.toml").write_text(
        render_project_config(name), encoding="utf-8"
    )
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(
        root,
        "-c",
        "user.name=Fix",
        "-c",
        "user.email=f@example.com",
        "commit",
        "-q",
        "-m",
        "initial",
    )
    origin = root.parent / f"{root.name}-origin.git"
    _git(root.parent, "init", "--bare", "-q", "-b", "main", str(origin))
    _git(root, "remote", "add", "origin", str(origin))
    _git(root, "push", "-q", "origin", "main")


def _task_spec(title: str, statement: str) -> dict[str, Any]:
    return {
        "problem": f"The tool does not offer: {title}.",
        "outcome": f"The tool offers: {title}.",
        "scope": [f"Offer: {title}."],
        "non_goals": [],
        "requirements": [statement],
        "acceptance": [statement],
        "constraints": ["Python standard library only."],
        "assumptions": [],
        "risks": [],
        "open_questions": [],
        "checks": [
            {
                "criterion": "The tool reports its state",
                "verification": "command",
                "command": ["python", "-c", "print('ok')"],
            }
        ],
        "test_command": list(TASK_TEST_COMMAND),
    }


def _long_command(started: Path, gate: Path) -> list[str]:
    """A real command that runs until the scenario releases its gate file."""

    return [
        "python",
        "-c",
        LONG_COMMAND_SOURCE,
        str(started),
        str(gate),
    ]


def _write_action(filename: str, tag: str) -> dict[str, Any]:
    return {
        "action": "write_file",
        "path": filename,
        "content": f"{tag.replace('-', '_')} = True\n",
        "reason": "write the task's product file",
    }


def _done_action(filename: str, tag: str) -> dict[str, Any]:
    return {
        "action": "done",
        "summary": f"Implemented the feature for {tag}.",
        "files": [filename],
        "assumptions": [],
        "test_command": list(TASK_TEST_COMMAND),
    }


def _messages_text(messages: Sequence[Any]) -> str:
    parts: list[str] = []
    for item in messages:
        if isinstance(item, Mapping):
            parts.append(str(item.get("content", "")))
        else:
            parts.append(str(getattr(item, "content", "")))
    return "\n".join(parts)


def _completion_paths(prompt: str) -> list[str]:
    block = _section(prompt, "Uncommitted product files:\n", "\n\n")
    paths: list[str] = []
    for line in block.splitlines():
        text = line.strip()
        if not text.startswith("- "):
            continue
        name = text[2:].split(" (", 1)[0].strip()
        if name and name != "none":
            paths.append(name)
    return paths


def _completion_decision(prompt: str) -> dict[str, Any]:
    return {
        "commit": _completion_paths(prompt),
        "revert": [],
        "ignore": [],
        "escalate": [],
    }


def _review_gate_decision() -> dict[str, Any]:
    return {
        "decision": "agree",
        "reason": "The returned review verdict matches the recorded evidence.",
        "findings": [],
        "errors": [],
    }


def _acceptance_items(prompt: str) -> list[str]:
    body = _section(prompt, "## Acceptance", "\n## ")
    if not body:
        body = _section(prompt, "Acceptance criteria:\n", "\n\n")
    return [
        line.strip()[2:].strip()
        for line in body.splitlines()
        if line.strip().startswith("- ")
        and "see the task specification" not in line
    ]


def _required_criteria(prompt: str) -> int:
    body = _section(
        prompt, "must cover every acceptance criterion: ", " criteria"
    )
    try:
        return int(body.strip())
    except ValueError:
        return 0


def _review_verdict(prompt: str) -> dict[str, Any]:
    items = _acceptance_items(prompt)
    required = _required_criteria(prompt)
    while len(items) < required:
        items.append(f"Acceptance criterion {len(items) + 1} of the task")
    if not items:
        items = ["the task's acceptance criteria"]
    return {
        "verdict": "pass",
        "summary": (
            "The task's own change meets its requirements and its checks "
            "passed."
        ),
        "requirements": [
            {
                "requirement": item,
                "verdict": "pass",
                "note": "met by the task's own change",
            }
            for item in items
        ],
        "blocking": [],
    }


class TaskWorkBridge:
    """Deterministic answers for the model roles of real project task work."""

    def __init__(
        self,
        projects: Mapping[str, Mapping[str, Any]],
        extra: Callable[
            [str, str, str, list[Any]], Answer | None
        ]
        | None = None,
    ) -> None:
        self.projects = {
            str(tag): dict(value) for tag, value in projects.items()
        }
        self.extra = extra
        self.calls: dict[str, int] = {tag: 0 for tag in self.projects}
        self.order: list[tuple[str, str]] = []
        self.unexpected: list[str] = []
        self.lock = threading.Lock()

    def _tag_for(self, messages: Sequence[Any]) -> str:
        text = _messages_text(messages)
        for tag in self.projects:
            if tag in text:
                return tag
        return ""

    def _record(self, role: str, tag: str) -> None:
        with self.lock:
            self.order.append((role, tag))

    def _coding_action(self, tag: str) -> dict[str, Any]:
        actions = list(self.projects[tag].get("actions") or [])
        with self.lock:
            index = self.calls.get(tag, 0)
            self.calls[tag] = index + 1
        if index < len(actions):
            return dict(actions[index])
        return {
            "action": "fail",
            "reason": "the coding agent asked for an unexpected extra step",
        }

    def answer(
        self,
        role: str,
        system: str,
        prompt: str,
        messages: list[Any],
    ) -> Answer | None:
        if role == "coding":
            tag = self._tag_for(messages)
            self._record("coding", tag)
            if not tag:
                with self.lock:
                    self.unexpected.append(
                        "coding without a known project task"
                    )
                return Answer(
                    json.dumps(
                        {
                            "action": "fail",
                            "reason": (
                                "the coding agent task is not recognised"
                            ),
                        }
                    )
                )
            return Answer(
                json.dumps(self._coding_action(tag), ensure_ascii=False)
            )
        if role == "review":
            self._record("review", self._tag_for(messages))
            return Answer(
                json.dumps(_review_verdict(prompt), ensure_ascii=False)
            )
        if role == "verdict_gate":
            self._record("verdict_gate", self._tag_for(messages))
            return Answer(
                json.dumps(_review_gate_decision(), ensure_ascii=False)
            )
        if role == "completion":
            self._record("completion", self._tag_for(messages))
            return Answer(
                json.dumps(_completion_decision(prompt), ensure_ascii=False)
            )
        if self.extra is not None:
            return self.extra(role, system, prompt, messages)
        return None


def _bounded_call(
    client: ContractClient,
    operation: str,
    params: Mapping[str, Any] | None = None,
    timeout: float = 20.0,
    **kwargs: Any,
) -> Exchange | None:
    try:
        return client.call(operation, params, timeout=timeout, **kwargs)
    except (ContractTimeout, ContractUnavailable):
        return None


def _wait_until(
    predicate: Callable[[], bool],
    timeout: float = 90.0,
    interval: float = 0.05,
) -> bool:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if predicate():
            return True
        time.sleep(interval)
    return predicate()


def _project_tasks(exchange: Exchange | None) -> dict[str, dict[str, Any]]:
    if exchange is None or not exchange.ok:
        return {}
    project = exchange.payload.get("project")
    view = project if isinstance(project, dict) else {}
    items = view.get("tasks")
    return {
        str(item.get("id") or ""): item
        for item in (items if isinstance(items, list) else [])
        if isinstance(item, dict)
    }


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
        "a settings request naming an unknown setting, an override name or an "
        "invalid value is refused with its structured error and changes "
        "nothing": (
            observed["settings_unknown"]["ok"] is False
            and observed["settings_unknown"]["code"] == "invalid_params"
            and observed["settings_unknown"]["setting"] == "no.such.setting"
            and observed["settings_unknown"]["reason"] == "unknown_setting"
            and observed["settings_unknown"]["message"]
            and observed["settings_override"]["ok"] is False
            and observed["settings_override"]["code"] == "invalid_params"
            and observed["settings_override"]["setting"] == "FORGEL_SANDBOX"
            and observed["settings_override"]["reason"] == "override_name"
            and observed["settings_override"]["message"]
            and observed["settings_invalid"]["ok"] is False
            and observed["settings_invalid"]["code"] == "invalid_params"
            and observed["settings_invalid"]["setting"]
            == "daemon.max_projects"
            and observed["settings_invalid"]["reason"] == "invalid_value"
            and "daemon.max_projects"
            in observed["settings_invalid"]["message"]
            and "whole number" in observed["settings_invalid"]["message"]
            and observed["settings_unchanged"]["ok"]
            and observed["settings_unchanged"]["kind"] == "setting"
            and observed["settings_unchanged"]["stored"] is False
            and observed["settings_unchanged"]["value"] == 4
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


def _settings_error_summary(exchange: Exchange) -> dict[str, Any]:
    return {
        "ok": exchange.ok,
        "code": exchange.code,
        "message": str(exchange.error.get("message") or ""),
        "setting": str(exchange.error.get("setting") or ""),
        "reason": str(exchange.error.get("reason") or ""),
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
        observed["settings_unknown"] = _settings_error_summary(
            client.call("settings-get", {"key": "no.such.setting"})
        )
        observed["settings_override"] = _settings_error_summary(
            client.call(
                "settings-set", {"key": "FORGEL_SANDBOX", "value": "docker"}
            )
        )
        observed["settings_invalid"] = _settings_error_summary(
            client.call(
                "settings-set",
                {"key": "daemon.max_projects", "value": "many"},
            )
        )
        settings_after = client.call(
            "settings-get", {"key": "daemon.max_projects"}
        )
        settings_item = settings_after.payload.get("setting") or {}
        observed["settings_unchanged"] = {
            "ok": settings_after.ok,
            "kind": str(settings_after.payload.get("kind") or ""),
            "stored": bool(settings_item.get("stored")),
            "value": settings_item.get("value"),
        }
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
    work = observed.get("work") or {}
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
        "the live stream reports the release stage and task counts as the "
        "release moves": (
            work.get("release_planning")
            and work.get("release_execution")
            and work.get("release_verification")
            and work.get("release_audit")
            and work.get("release_finalization")
            and work.get("counts_updated")
            and work.get("counts_between_tasks")
            and work.get("counts_truthful")
            and work.get("task_done_truthful")
        ),
        "the live stream reports the concrete stage of the task being "
        "worked and never a coarse state alone": (
            work.get("task_execution")
            and work.get("task_verification")
            and work.get("task_review")
            and work.get("task_done")
            and work.get("active_never_coarse")
        ),
        "the live stream reports concrete actions as they begin and end at "
        "every stage": (
            work.get("action_running")
            and work.get("action_completed")
            and work.get("action_model")
            and work.get("action_tool")
            and work.get("action_verification")
            and work.get("action_review")
            and work.get("action_audit")
            and work.get("action_finalization")
        ),
        "a subscriber joining mid-way receives the current state, counts and "
        "release history before later changes": (
            work.get("midway_snapshot_first")
            and work.get("midway_current")
            and work.get("midway_history")
            and work.get("midway_before_later")
        ),
        "every reported work report names its project": work.get(
            "all_work_events_attributed"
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
LIVE_WORK_TAG = "LIVE-WORK-REPORT"
LIVE_FOLLOW_TAG = "LIVE-WORK-FOLLOW"
LIVE_WORK_TASK = "T-LIVE-WORK-1"
LIVE_WORK_SECOND = "T-LIVE-WORK-2"
LIVE_WORK_RELEASE = "20261227000000_live-work-release"


def scenario_live_delivery() -> dict[str, Any]:
    state = ScenarioState("live_delivery")
    try:
        state.start_daemon(paused=True)
        project = state.add_adopted_project("demo", "A small local tool.")
        hold = threading.Event()
        released = threading.Event()
        gates = state.home / "gates"
        gates.mkdir(parents=True, exist_ok=True)
        work_started = gates / "live-work-started"
        work_gate = gates / "live-work-release"
        state.add_pending_task(
            project,
            LIVE_WORK_TASK,
            f"{LIVE_WORK_TAG} live work",
            "Deliver the live work feature.",
        )
        state.add_pending_task(
            project,
            LIVE_WORK_SECOND,
            f"{LIVE_FOLLOW_TAG} follow-up",
            "Deliver the follow-up feature.",
        )
        layout = project["layout"]
        tasks.update_task(
            layout,
            LIVE_WORK_TASK,
            release_id=LIVE_WORK_RELEASE,
            release_class="minor",
            order=1,
        )
        tasks.update_task(
            layout,
            LIVE_WORK_SECOND,
            release_id=LIVE_WORK_RELEASE,
            release_class="minor",
            order=2,
        )
        work_projects = {
            LIVE_WORK_TAG: {
                "actions": [
                    {
                        "action": "run",
                        "command": _long_command(work_started, work_gate),
                        "reason": "run the held live work command",
                    },
                    _write_action("live_work_feature.py", LIVE_WORK_TAG),
                    _done_action("live_work_feature.py", LIVE_WORK_TAG),
                ]
            },
            LIVE_FOLLOW_TAG: {
                "actions": [
                    _write_action("live_follow_feature.py", LIVE_FOLLOW_TAG),
                    _done_action("live_follow_feature.py", LIVE_FOLLOW_TAG),
                ]
            },
        }

        def work_extra(
            role: str, system: str, prompt: str, messages: list[Any]
        ) -> Answer | None:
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
            if "You audit a completed release" in system:
                return Answer(
                    json.dumps(
                        {
                            "verdict": "pass",
                            "summary": "The release holds.",
                            "findings": [],
                        }
                    )
                )
            if "You review one release audit result" in system:
                return Answer(
                    json.dumps(
                        {
                            "decision": "agree",
                            "reason": "The audit result is correct.",
                            "errors": [],
                        }
                    )
                )
            return None

        task_bridge = TaskWorkBridge(work_projects, extra=work_extra)
        state.start_bridge(task_bridge.answer)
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

            def live_events() -> list[dict[str, Any]]:
                return [
                    frame for _seq, frame in subscription.events()
                ]

            release = {
                "id": LIVE_WORK_RELEASE,
                "project": project["id"],
                "title": "Live work release",
                "request": "Deliver and report the live work truthfully.",
                "release_class": "minor",
                "plan_id": "",
                "created_at": "2026-12-27T00:00:00+00:00",
                "status": "planned",
                "tasks": [LIVE_WORK_TASK, LIVE_WORK_SECOND],
                "repos": {},
                "audit": {
                    "rounds": 0,
                    "verdict": "",
                    "summary": "",
                    "report": "",
                    "task_ids": [],
                },
                "control_push": {},
                "finalized_at": "",
                "detail": "",
            }
            release_train.save_release(layout, release)
            observed["work"] = {}
            work = observed["work"]
            work["release_planning"] = _wait_until(
                lambda: any(
                    frame.get("event") == "progress"
                    and frame.get("work") == "release"
                    and frame.get("stage") == "planned"
                    and frame.get("release_stage") == "planning"
                    and frame.get("tasks_finished") == 0
                    and frame.get("tasks_total") == 2
                    for frame in live_events()
                ),
                30.0,
            )
            release = (
                release_train.load_release(layout, LIVE_WORK_RELEASE)
                or release
            )
            release["status"] = "running"
            release_train.save_release(layout, release)
            work["release_execution"] = _wait_until(
                lambda: any(
                    frame.get("event") == "progress"
                    and frame.get("work") == "release"
                    and frame.get("stage") == "running"
                    and frame.get("release_stage") == "execution"
                    and frame.get("tasks_finished") == 0
                    and frame.get("tasks_total") == 2
                    for frame in live_events()
                ),
                30.0,
            )
            resumed = client.call("resume", {"session": "local"}, timeout=20.0)
            resumed_ok = bool(
                resumed.ok and resumed.payload.get("paused") is False
            )
            _bounded_call(client, "projects", timeout=20.0)
            work_ran = _wait_until(lambda: work_started.exists(), 60.0)
            work["task_execution"] = _wait_until(
                lambda: any(
                    frame.get("event") == "progress"
                    and frame.get("work") == "task"
                    and frame.get("id") == LIVE_WORK_TASK
                    and frame.get("stage") == "running"
                    and frame.get("task_stage") == "execution"
                    and frame.get("tasks_finished") == 0
                    and frame.get("tasks_total") == 2
                    for frame in live_events()
                ),
                30.0,
            )
            midway = client.subscribe(project["id"])
            try:
                midway.wait_ack(timeout=20.0)
                midway_snapshot_ready = _wait_until(
                    lambda: any(
                        frame.get("event") == "snapshot"
                        for _seq, frame in midway.events()
                    ),
                    20.0,
                )
                midway_first = [
                    frame for _seq, frame in midway.events()
                ]
                midway_snapshot = next(
                    (
                        frame
                        for frame in midway_first
                        if frame.get("event") == "snapshot"
                    ),
                    {},
                )
                work["midway_snapshot_first"] = bool(
                    midway_snapshot_ready
                    and midway_first
                    and midway_first[0].get("event") == "snapshot"
                )
                history = midway_snapshot.get("history")
                history_items = (
                    history if isinstance(history, list) else []
                )
                work["midway_current"] = (
                    midway_snapshot.get("project") == project["id"]
                    and midway_snapshot.get("release") == LIVE_WORK_RELEASE
                    and midway_snapshot.get("task") == LIVE_WORK_TASK
                    and midway_snapshot.get("stage") == "running"
                    and midway_snapshot.get("release_stage") == "execution"
                    and midway_snapshot.get("task_stage") == "execution"
                    and midway_snapshot.get("tasks_finished") == 0
                    and midway_snapshot.get("tasks_total") == 2
                )
                def _first_history_index(predicate: Any) -> int:
                    return next(
                        (
                            index
                            for index, item in enumerate(history_items)
                            if predicate(item)
                        ),
                        -1,
                    )

                history_order = [
                    _first_history_index(
                        lambda item: item.get("event") == "progress"
                        and item.get("work") == "release"
                        and item.get("release_stage") == "planning"
                    ),
                    _first_history_index(
                        lambda item: item.get("event") == "progress"
                        and item.get("work") == "release"
                        and item.get("release_stage") == "execution"
                    ),
                    _first_history_index(
                        lambda item: item.get("event") == "progress"
                        and item.get("work") == "task"
                        and item.get("id") == LIVE_WORK_TASK
                        and item.get("stage") == "running"
                    ),
                    _first_history_index(
                        lambda item: item.get("event") == "activity"
                        and item.get("actor") == "coding agent"
                        and item.get("action") in {"run", "write_file"}
                        and item.get("state") == "running"
                    ),
                ]
                work["midway_history"] = (
                    bool(history_items)
                    and any(
                        item.get("event") == "progress"
                        and item.get("work") == "release"
                        and item.get("release_stage")
                        in {"planning", "execution"}
                        for item in history_items
                    )
                    and any(
                        item.get("event") == "activity"
                        for item in history_items
                    )
                    and any(
                        item.get("event") == "progress"
                        and item.get("work") == "task"
                        and item.get("id") == LIVE_WORK_TASK
                        for item in history_items
                    )
                    and -1 not in history_order
                    and history_order == sorted(history_order)
                )
                work_gate.write_text("release\n", encoding="utf-8")
                work["task_verification"] = _wait_until(
                    lambda: any(
                        frame.get("event") == "progress"
                        and frame.get("work") == "task"
                        and frame.get("id") == LIVE_WORK_TASK
                        and frame.get("stage") == "running"
                        and frame.get("task_stage") == "verification"
                        for frame in live_events()
                    )
                    and any(
                        frame.get("event") == "progress"
                        and frame.get("work") == "release"
                        and frame.get("release_stage") == "verification"
                        for frame in live_events()
                    ),
                    30.0,
                )
                work["task_review"] = _wait_until(
                    lambda: any(
                        frame.get("event") == "progress"
                        and frame.get("work") == "task"
                        and frame.get("id") == LIVE_WORK_TASK
                        and frame.get("stage") == "running"
                        and frame.get("task_stage") == "review"
                        for frame in live_events()
                    ),
                    30.0,
                )
                work["task_done"] = _wait_until(
                    lambda: _task_status(
                        client, project["id"], LIVE_WORK_TASK
                    )
                    == "done",
                    120.0,
                )

                work["counts_updated"] = _wait_until(
                    lambda: any(
                        frame.get("event") == "progress"
                        and frame.get("work") == "release"
                        and frame.get("tasks_finished") == 1
                        and frame.get("tasks_total") == 2
                        for frame in live_events()
                    )
                    and _task_status(client, project["id"], LIVE_WORK_TASK)
                    == "done",
                    30.0,
                )
                work["midway_before_later"] = _wait_until(
                    lambda: any(
                        frame.get("event") == "progress"
                        and frame.get("work") == "task"
                        and frame.get("id") == LIVE_WORK_TASK
                        and frame.get("stage") == "done"
                        for _seq, frame in midway.events()
                    ),
                    30.0,
                )
                midway_events = [
                    frame for _seq, frame in midway.events()
                ]
                work["midway_before_later"] = bool(
                    work["midway_before_later"]
                    and midway_events
                    and midway_events[0].get("event") == "snapshot"
                )
            finally:
                midway.close()
            work["second_task_done"] = _wait_until(
                lambda: _task_status(
                    client, project["id"], LIVE_WORK_SECOND
                )
                == "done",
                120.0,
            )
            work["release_finished"] = _wait_until(
                lambda: str(
                    (
                        release_train.load_release(
                            layout, LIVE_WORK_RELEASE
                        )
                        or {}
                    ).get("status")
                    or ""
                )
                in {"released", "tagged", "failed", "blocked", "cancelled"},
                120.0,
            )
            work["release_events_observed"] = _wait_until(
                lambda: any(
                    frame.get("event") == "progress"
                    and frame.get("work") == "release"
                    and frame.get("release_stage") == "finalization"
                    for frame in live_events()
                )
                and any(
                    frame.get("event") == "progress"
                    and frame.get("work") == "task"
                    and frame.get("id") == LIVE_WORK_SECOND
                    and frame.get("stage") == "done"
                    for frame in live_events()
                ),
                30.0,
            )
            all_live = live_events()
            status_call = _bounded_call(
                client, "status", {"project": project["id"]}, timeout=20.0
            )
            status_tasks = _project_tasks(status_call)
            finished = sum(
                1
                for item in status_tasks.values()
                if str(item.get("status") or "") == "done"
            )
            total = len(status_tasks)
            task_done_frame = next(
                (
                    frame
                    for frame in all_live
                    if frame.get("event") == "progress"
                    and frame.get("work") == "task"
                    and frame.get("id") == LIVE_WORK_TASK
                    and frame.get("stage") == "done"
                ),
                {},
            )
            second_done_frame = next(
                (
                    frame
                    for frame in all_live
                    if frame.get("event") == "progress"
                    and frame.get("work") == "task"
                    and frame.get("id") == LIVE_WORK_SECOND
                    and frame.get("stage") == "done"
                ),
                {},
            )
            counts_frame = next(
                (
                    frame
                    for frame in all_live
                    if frame.get("event") == "progress"
                    and frame.get("work") == "release"
                    and frame.get("tasks_finished") == 1
                    and frame.get("tasks_total") == 2
                ),
                {},
            )
            final_counts_frame = next(
                (
                    frame
                    for frame in all_live
                    if frame.get("event") == "progress"
                    and frame.get("work") == "release"
                    and frame.get("tasks_finished") == 2
                    and frame.get("tasks_total") == 2
                ),
                {},
            )
            task1_done_index = next(
                (
                    index
                    for index, frame in enumerate(all_live)
                    if frame.get("event") == "progress"
                    and frame.get("work") == "task"
                    and frame.get("id") == LIVE_WORK_TASK
                    and frame.get("stage") == "done"
                ),
                -1,
            )
            second_done_index = next(
                (
                    index
                    for index, frame in enumerate(all_live)
                    if frame.get("event") == "progress"
                    and frame.get("work") == "task"
                    and frame.get("id") == LIVE_WORK_SECOND
                    and frame.get("stage") == "done"
                ),
                -1,
            )
            counts_one_index = next(
                (
                    index
                    for index, frame in enumerate(all_live)
                    if frame.get("event") == "progress"
                    and frame.get("work") == "release"
                    and frame.get("tasks_finished") == 1
                    and frame.get("tasks_total") == 2
                ),
                -1,
            )
            audit_index = next(
                (
                    index
                    for index, frame in enumerate(all_live)
                    if frame.get("event") == "progress"
                    and frame.get("work") == "release"
                    and frame.get("release_stage") == "audit"
                ),
                -1,
            )
            finalization_index = next(
                (
                    index
                    for index, frame in enumerate(all_live)
                    if frame.get("event") == "progress"
                    and frame.get("work") == "release"
                    and frame.get("release_stage") == "finalization"
                ),
                -1,
            )
            audit_frames = [
                frame
                for frame in all_live
                if frame.get("event") == "progress"
                and frame.get("work") == "release"
                and frame.get("release_stage") == "audit"
            ]
            release_record = (
                release_train.load_release(layout, LIVE_WORK_RELEASE) or {}
            )
            audit_record = release_record.get("audit")
            audit_record = audit_record if isinstance(audit_record, dict) else {}
            release_states = {
                str(item.get("status") or "")
                for item in (release_record.get("state_history") or [])
                if isinstance(item, dict)
            }
            work["release_verification"] = any(
                frame.get("event") == "progress"
                and frame.get("work") == "release"
                and frame.get("release_stage") == "verification"
                for frame in all_live
            )
            work["counts_between_tasks"] = (
                counts_one_index >= 0
                and task1_done_index >= 0
                and second_done_index >= 0
                and task1_done_index <= counts_one_index < second_done_index
            )
            work["release_audit"] = (
                audit_index >= 0
                and second_done_index >= 0
                and audit_index > second_done_index
                and bool(audit_frames)
                and all(
                    frame.get("tasks_finished") == 2
                    and frame.get("tasks_total") == 2
                    for frame in audit_frames
                )
                and str(audit_record.get("verdict") or "") == "pass"
            )
            work["release_finalization"] = (
                finalization_index >= 0
                and audit_index >= 0
                and finalization_index > audit_index
                and bool({"ready", "finalizing"} & release_states)
                and str(release_record.get("status") or "")
                in {"tagged", "released", "failed", "partial"}
            )
            work["counts_truthful"] = (
                finished == 2
                and total == 2
                and counts_frame.get("tasks_finished") == 1
                and counts_frame.get("tasks_total") == 2
                and final_counts_frame.get("tasks_finished") == finished
                and final_counts_frame.get("tasks_total") == total
            )
            work["task_done_truthful"] = (
                task_done_frame.get("tasks_finished") == 1
                and task_done_frame.get("tasks_total") == 2
                and second_done_frame.get("tasks_finished") == 2
                and second_done_frame.get("tasks_total") == 2
            )
            work["active_never_coarse"] = all(
                str(frame.get("task_stage") or "")
                in {"planning", "execution", "verification", "review"}
                for frame in all_live
                if frame.get("event") == "progress"
                and frame.get("work") == "task"
                and frame.get("stage") in {"running", "review"}
            )
            work["action_running"] = any(
                frame.get("event") == "activity"
                and frame.get("state") == "running"
                and frame.get("project") == project["id"]
                and bool(frame.get("actor"))
                and bool(frame.get("target"))
                for frame in all_live
            )
            work["action_completed"] = any(
                frame.get("event") == "activity"
                and frame.get("state") == "completed"
                and frame.get("project") == project["id"]
                and bool(frame.get("actor"))
                and bool(frame.get("target"))
                for frame in all_live
            )
            work["action_model"] = any(
                frame.get("event") == "activity"
                and frame.get("actor") == "coding agent"
                and frame.get("stage") == "execution"
                and frame.get("state") in {"running", "completed"}
                and frame.get("project") == project["id"]
                for frame in all_live
            )
            work["action_tool"] = any(
                frame.get("event") == "activity"
                and frame.get("actor") == "coding agent"
                and frame.get("action") in {"run", "write_file"}
                and frame.get("state") in {"running", "completed"}
                and bool(frame.get("target"))
                for frame in all_live
            )
            work["action_verification"] = any(
                frame.get("event") == "activity"
                and frame.get("stage") == "verification"
                and frame.get("actor") == "runtime"
                and frame.get("project") == project["id"]
                for frame in all_live
            )
            work["action_review"] = any(
                frame.get("event") == "activity"
                and frame.get("stage") == "review"
                and bool(frame.get("actor"))
                and frame.get("project") == project["id"]
                for frame in all_live
            )
            audit_actions = {
                "start the release audit",
                "audit the release",
                "examine the change set",
                "audit the change set",
                "conclude the release audit",
                "review the audit result",
            }
            audit_activity = [
                frame
                for frame in all_live
                if frame.get("event") == "activity"
                and frame.get("project") == project["id"]
                and bool(frame.get("actor"))
                and bool(frame.get("target"))
                and frame.get("action") in audit_actions
            ]
            work["action_audit"] = any(
                frame.get("state") == "running"
                for frame in audit_activity
            ) and any(
                frame.get("state") == "completed"
                for frame in audit_activity
            )
            finalization_actions = {
                "finalize the release versions",
                "inspect the version files",
                "conclude the release finalization",
                "replace the internal release versions",
                "publish repository main",
                "publish the release",
                "publish the release control records",
            }
            finalization_activity = [
                frame
                for frame in all_live
                if frame.get("event") == "activity"
                and frame.get("project") == project["id"]
                and bool(frame.get("actor"))
                and bool(frame.get("target"))
                and frame.get("action") in finalization_actions
            ]
            work["action_finalization"] = any(
                frame.get("state") == "running"
                for frame in finalization_activity
            ) and any(
                frame.get("state") == "completed"
                for frame in finalization_activity
            )
            work["all_work_events_attributed"] = all(
                frame.get("project") == project["id"]
                for frame in all_live
                if frame.get("event") != "idle"
            )
            work["resumed"] = resumed_ok
            work["work_ran"] = work_ran
            observed["stream"]["all_attributed"] = all(
                frame.get("api_version") == API_VERSION
                and frame.get("type") == "event"
                and isinstance(frame.get("project"), str)
                and isinstance(frame.get("release"), str)
                and isinstance(frame.get("task"), str)
                and isinstance(frame.get("stage"), str)
                and bool(frame.get("event"))
                for _seq, frame in subscription.events()
            )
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
QUESTION_C1 = "Which layout should the summary use?"
OPTIONS_C1 = [
    {"label": "One line", "description": "The whole summary on one line"},
    {"label": "Several lines", "description": "One section per line"},
]
QUESTION_C2 = "Which sections should the summary include?"
OPTIONS_C2 = [
    {"label": "Decisions", "description": "The recorded owner decisions"},
    {"label": "Roadmap", "description": "The recorded roadmap entries"},
]
GOAL_A = "Give the tool an owner-facing greeting with a stored greeting."
GOAL_B = "Give the tool a summary of its recorded owner decisions."
GOAL_C = "Give the tool a release summary with a chosen layout."
CHOSEN_A = ["Local file", "No storage"]
FREE_TEXT_A = "keep it beside the owner's notes"
CHOSEN_B = ["Plain text"]
CHOSEN_C1 = ["Several lines"]
CHOSEN_C2 = ["Decisions", "Roadmap"]


class QuestionsResponder:
    """Deterministic answers of the external model provider for questions."""

    def __init__(self) -> None:
        self.plan_repos = "api"
        self.asked: set[str] = set()

    def _goal_for(self, prompt: str) -> str:
        return _section(
            prompt,
            "Latest owner request:\n",
            "\n\nReal conversation history:",
        )

    def _question_for(self, prompt: str) -> dict[str, Any] | None:
        goal = self._goal_for(prompt)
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
        if goal == GOAL_C:
            return {
                "questions": [
                    {
                        "question": QUESTION_C1,
                        "options": OPTIONS_C1,
                        "multi_select": False,
                    },
                    {
                        "question": QUESTION_C2,
                        "options": OPTIONS_C2,
                        "multi_select": True,
                    },
                ]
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
            goal = self._goal_for(prompt)
            question = self._question_for(prompt)
            if question is not None and goal and goal not in self.asked:
                self.asked.add(goal)
                asked = dict(data)
                if "questions" in question:
                    asked.pop("question", None)
                    asked["questions"] = question["questions"]
                else:
                    asked["question"] = question
                asked["reason"] = "The owner has to settle this decision."
                return Answer(json.dumps(asked, ensure_ascii=False))
            data["question"] = None
            data.pop("questions", None)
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
        "the settings operations belong to the supported contract version and "
        "answer with it, and an incompatible version changes nothing": (
            observed["settings_version"]["api_version"] == API_VERSION
            and observed["settings_version"]["compared"]
            and observed["settings_version"]["ok"]
            and observed["settings_mismatch"]["ok"] is False
            and observed["settings_mismatch"]["code"] == "version_mismatch"
            and observed["settings_mismatch"]["client_version"] == 2
            and observed["settings_mismatch"]["supported_versions"] == [1]
            and observed["settings_unchanged"]["ok"]
            and observed["settings_unchanged"]["stored"] is False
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

        settings_reply = client.call("settings-list")
        settings_frame = settings_reply.result
        settings_version = settings_frame.get("api_version")
        observed["settings_version"] = {
            "api_version": settings_version,
            "compared": settings_version in CLIENT_SUPPORTED_VERSIONS,
            "ok": settings_reply.ok
            and str(settings_reply.payload.get("kind") or "") == "settings",
        }
        settings_unsupported = client.call(
            "settings-set",
            {"key": "daemon.max_projects", "value": "9"},
            api_version=2,
        )
        observed["settings_mismatch"] = {
            "ok": settings_unsupported.ok,
            "code": settings_unsupported.code,
            "client_version": settings_unsupported.error.get("client_version"),
            "supported_versions": settings_unsupported.error.get(
                "supported_versions"
            ),
        }
        settings_after = client.call(
            "settings-get", {"key": "daemon.max_projects"}
        )
        observed["settings_unchanged"] = {
            "ok": settings_after.ok
            and str(settings_after.payload.get("kind") or "") == "setting",
            "stored": bool(
                (settings_after.payload.get("setting") or {}).get("stored")
            ),
        }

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
    settings = observed["settings"]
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
        "the runtime settings operations are served over the local HTTP "
        "interface like every other client operation": (
            settings["list_ok"]
            and settings["get_matches_list"]
            and settings["set_applied"]
            and settings["unset_falls_back"]
            and settings["refused_invalid_value"]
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
        settings_list = client.call(
            "settings-list", {"project": project["id"]}
        )
        settings_set = client.call(
            "settings-set",
            {
                "key": "daemon.max_projects",
                "value": "6",
                "project": project["id"],
            },
        )
        settings_get = client.call(
            "settings-get",
            {"key": "daemon.max_projects", "project": project["id"]},
        )
        settings_unset = client.call(
            "settings-unset",
            {"key": "daemon.max_projects", "project": project["id"]},
        )
        settings_refused = client.call(
            "settings-set",
            {"key": "daemon.max_projects", "value": "many"},
        )
        listed_items = settings_list.payload.get("settings") or []
        listed_by_key = {
            str(item.get("key") or ""): item
            for item in listed_items
            if isinstance(item, dict)
        }
        get_item = settings_get.payload.get("setting") or {}
        set_item = settings_set.payload.get("setting") or {}
        unset_item = settings_unset.payload.get("setting") or {}
        refusal_error = settings_refused.error
        observed["settings"] = {
            "list_ok": (
                settings_list.ok
                and str(settings_list.payload.get("kind") or "") == "settings"
                and "daemon.max_projects" in listed_by_key
                and all(
                    {
                        "key",
                        "kind",
                        "validation",
                        "scope",
                        "description",
                        "secret",
                        "restart",
                        "aliases",
                        "default",
                        "has_default",
                        "value",
                        "source",
                        "stored",
                        "override",
                        "stored_value",
                        "present",
                    }
                    <= set(item)
                    for item in listed_by_key.values()
                )
            ),
            "get_matches_list": (
                settings_get.ok
                and str(settings_get.payload.get("kind") or "") == "setting"
                and get_item.get("key") == "daemon.max_projects"
                and get_item.get("value") == 6
                and get_item.get("source") == "stored"
            ),
            "set_applied": (
                settings_set.ok
                and str(settings_set.payload.get("kind") or "") == "setting"
                and settings_set.payload.get("changed") is True
                and settings_set.payload.get("restart_required") is False
                and set_item.get("value") == 6
                and set_item.get("source") == "stored"
            ),
            "unset_falls_back": (
                settings_unset.ok
                and str(settings_unset.payload.get("kind") or "") == "setting"
                and settings_unset.payload.get("removed") is True
                and unset_item.get("value") == 4
                and unset_item.get("source") == "default"
            ),
            "refused_invalid_value": (
                settings_refused.ok is False
                and settings_refused.code == "invalid_params"
                and str(refusal_error.get("setting") or "")
                == "daemon.max_projects"
                and str(refusal_error.get("reason") or "") == "invalid_value"
                and bool(refusal_error.get("message"))
            ),
        }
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
    settings = observed["settings"]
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
        "the remote client receives the same settings content and the same "
        "settings refusal as a same-machine client, and a remote change is "
        "visible locally": (
            settings["list_identical"]
            and settings["get_identical"]
            and settings["refusal_identical"]
            and settings["remote_change_seen_locally"]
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
        remote_settings = remote.call("settings-list")
        local_settings = local.call("settings-list")
        remote_get = remote.call("settings-get", {"key": "daemon.max_projects"})
        local_get = local.call("settings-get", {"key": "daemon.max_projects"})
        remote_refusal = remote.call(
            "settings-set", {"key": "daemon.max_projects", "value": "many"}
        )
        local_refusal = local.call(
            "settings-set", {"key": "daemon.max_projects", "value": "many"}
        )
        remote_set = remote.call(
            "settings-set", {"key": "daemon.max_projects", "value": "6"}
        )
        local_after_remote_set = local.call(
            "settings-get", {"key": "daemon.max_projects"}
        )
        remote_unset = remote.call(
            "settings-unset", {"key": "daemon.max_projects"}
        )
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
        observed["settings"] = {
            "list_identical": (
                remote_settings.ok
                and local_settings.ok
                and remote_settings.result.get("api_version") == API_VERSION
                and remote_settings.payload == local_settings.payload
                and "daemon.max_projects"
                in {
                    str(item.get("key") or "")
                    for item in (remote_settings.payload.get("settings") or [])
                }
            ),
            "get_identical": (
                remote_get.ok
                and local_get.ok
                and remote_get.payload == local_get.payload
                and str(
                    (remote_get.payload.get("setting") or {}).get("key") or ""
                )
                == "daemon.max_projects"
            ),
            "refusal_identical": (
                remote_refusal.ok is False
                and local_refusal.ok is False
                and remote_refusal.error == local_refusal.error
                and remote_refusal.code == "invalid_params"
            ),
            "remote_change_seen_locally": (
                remote_set.ok
                and bool(remote_set.payload.get("changed"))
                and local_after_remote_set.ok
                and (local_after_remote_set.payload.get("setting") or {}).get(
                    "value"
                )
                == 6
                and (
                    local_after_remote_set.payload.get("setting") or {}
                ).get("source")
                == "stored"
                and remote_unset.ok
                and bool(remote_unset.payload.get("removed"))
            ),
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


# ---------------------------------------------------------- sdk gate


class SdkResponder(RealtimeResponder):
    """Deterministic answers of the external model provider for the SDK gate."""

    def _question_for(self, prompt: str) -> dict[str, Any] | None:
        goal = self._goal_for(prompt)
        if goal == SDK_GOAL_CHOICE:
            return {
                "question": SDK_QUESTION_CHOICE,
                "options": SDK_OPTIONS_CHOICE,
                "multi_select": False,
            }
        if goal == SDK_GOAL_FREE:
            return {
                "question": SDK_QUESTION_FREE,
                "options": SDK_OPTIONS_FREE,
                "multi_select": False,
            }
        return super()._question_for(prompt)

    def __call__(
        self, role: str, system: str, prompt: str, messages: list[Any]
    ):
        if role == "classify":
            return Answer(
                json.dumps({"kind": "question", "reason": "a question"})
            )
        if role == "agent":
            if SDK_REMOTE_MESSAGE in prompt:
                return Answer(
                    json.dumps(
                        {"kind": "answer", "reply": SDK_REMOTE_ANSWER},
                        ensure_ascii=False,
                    )
                )
            if SDK_AFTER_MESSAGE in prompt:
                return Answer(
                    json.dumps(
                        {"kind": "answer", "reply": SDK_AFTER_ANSWER},
                        ensure_ascii=False,
                    )
                )
            if SDK_INTERRUPT_MESSAGE in prompt:
                return Answer(
                    json.dumps(
                        {"kind": "answer", "reply": SDK_INTERRUPT_TEXT},
                        ensure_ascii=False,
                    ),
                    parts=list(SDK_INTERRUPT_PARTS),
                    hold=self.interrupt_hold,
                    hold_seconds=12.0,
                )
            if SDK_LIVE_MESSAGE in prompt:
                return Answer(
                    json.dumps(
                        {"kind": "answer", "reply": SDK_LIVE_ANSWER},
                        ensure_ascii=False,
                    ),
                    parts=list(SDK_LIVE_PARTS),
                    hold=self.live_hold,
                    released=self.live_released,
                    hold_seconds=20.0,
                )
            return Answer(
                json.dumps(
                    {"kind": "answer", "reply": SDK_DEFAULT_ANSWER},
                    ensure_ascii=False,
                )
            )
        return QuestionsResponder.__call__(
            self, role, system, prompt, messages
        )


def _sdk_repository() -> Path:
    """The real SDK repository made available to the end-to-end run."""

    raw = os.environ.get("FORGEL_REPO_SDK", "").strip()
    root = Path(raw).expanduser() if raw else ROOT.parent / "sdk"
    root = root.resolve()
    if not (root / "sdk" / "__init__.py").is_file():
        raise SdkUnavailable(
            "the SDK repository is not available; set FORGEL_REPO_SDK or "
            f"place it at {ROOT.parent / 'sdk'}"
        )
    return root


def _sdk_probe_environment(
    sdk_root: Path,
    *,
    user_home: Path,
    engine_home: Path | None = None,
    certificate: Path | None = None,
) -> dict[str, str]:
    """The environment of the separate client: only the SDK is importable."""

    environment = {
        key: value
        for key, value in os.environ.items()
        if not key.startswith(("FORGEL_", "GITHUB_"))
        and key
        not in {
            "SSL_CERT_FILE",
            "SSL_CERT_DIR",
            "PYTHONPATH",
            "PYTHONHOME",
        }
    }
    environment["PYTHONPATH"] = str(sdk_root)
    environment["PYTHONIOENCODING"] = "utf-8"
    environment["HOME"] = str(user_home)
    if engine_home is not None:
        environment["FORGEL_HOME"] = str(engine_home)
    if certificate is not None:
        environment["SSL_CERT_FILE"] = str(certificate)
    return environment


class _SignalWatcher(threading.Thread):
    """Releases a held deterministic model answer when the client is ready."""

    def __init__(self, path: Path, event: threading.Event) -> None:
        super().__init__(daemon=True)
        self.path = Path(path)
        self.event = event
        self._stop = threading.Event()

    def run(self) -> None:
        deadline = time.monotonic() + 90.0
        while time.monotonic() < deadline and not self._stop.is_set():
            if self.path.exists():
                self.event.set()
                return
            self._stop.wait(0.02)

    def stop(self) -> None:
        self._stop.set()
        self.join(timeout=2.0)


def _run_sdk_probe(
    sdk_root: Path,
    config: Mapping[str, Any],
    *,
    material: Path,
    tag: str,
    environment: Mapping[str, str],
    timeout: float = 180.0,
) -> dict[str, Any]:
    config_path = material / f"{tag}-config.json"
    output_path = material / f"{tag}-output.json"
    config_path.write_text(
        json.dumps(config, ensure_ascii=False), encoding="utf-8"
    )
    os.chmod(config_path, 0o600)
    started = time.monotonic()
    timed_out = False
    exit_code = -1
    stdout = ""
    stderr = ""
    try:
        completed = subprocess.run(
            [
                sys.executable,
                str(SDK_PROBE_SCRIPT),
                str(config_path),
                str(output_path),
            ],
            cwd=str(material),
            env=dict(environment),
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
        exit_code = int(completed.returncode)
        stdout = completed.stdout or ""
        stderr = completed.stderr or ""
    except subprocess.TimeoutExpired:
        timed_out = True
    raw_output = ""
    if output_path.exists():
        try:
            raw_output = output_path.read_text(encoding="utf-8")
        except OSError:
            raw_output = ""
    observations: dict[str, Any] = {}
    if raw_output:
        try:
            parsed = json.loads(raw_output)
        except json.JSONDecodeError:
            parsed = {}
        if isinstance(parsed, dict):
            observations = parsed
    return {
        "tag": tag,
        "exit": exit_code,
        "timed_out": timed_out,
        "stdout": stdout,
        "stderr": stderr,
        "raw_output": raw_output,
        "observations": observations,
        "elapsed": time.monotonic() - started,
    }


def _sdk_process_summary(run: Mapping[str, Any]) -> dict[str, Any]:
    observations = run.get("observations")
    obs = observations if isinstance(observations, Mapping) else {}
    return {
        "mode": str(obs.get("mode") or ""),
        "exit": int(run.get("exit") or 0),
        "timed_out": bool(run.get("timed_out")),
        "fatal": str(obs.get("fatal") or ""),
        "stdout": str(run.get("stdout") or ""),
        "stderr": str(run.get("stderr") or ""),
        "elapsed": round(float(run.get("elapsed") or 0.0), 3),
    }


def _proxy_snapshot(proxy: TlsTerminatingProxy) -> dict[str, Any]:
    return {
        "connections": int(proxy.records["connections"]),
        "handshakes": int(proxy.records["handshakes"]),
        "forwarded": int(proxy.records["forwarded"]),
        "tls_versions": list(proxy.records["tls_versions"]),
        "handshake_errors": list(proxy.records["handshake_errors"]),
        "requests": [dict(item) for item in proxy.records["requests"]],
    }


def _proxy_delta(before: Mapping[str, Any], after: Mapping[str, Any]) -> dict[str, Any]:
    before_requests = list(before.get("requests") or [])
    after_requests = list(after.get("requests") or [])
    before_errors = list(before.get("handshake_errors") or [])
    after_errors = list(after.get("handshake_errors") or [])
    return {
        "connections": int(after.get("connections") or 0)
        - int(before.get("connections") or 0),
        "handshakes": int(after.get("handshakes") or 0)
        - int(before.get("handshakes") or 0),
        "forwarded": int(after.get("forwarded") or 0)
        - int(before.get("forwarded") or 0),
        "requests": after_requests[len(before_requests):],
        "handshake_errors": after_errors[len(before_errors):],
    }


def _scrub_text(text: str, secrets: Sequence[str]) -> str:
    result = str(text)
    for secret in secrets:
        if secret:
            result = result.replace(secret, "[redacted]")
    return result


def _scrub(value: Any, secrets: Sequence[str]) -> Any:
    if isinstance(value, str):
        return _scrub_text(value, secrets)
    if isinstance(value, Mapping):
        return {
            str(key): _scrub(item, secrets) for key, item in value.items()
        }
    if isinstance(value, list):
        return [_scrub(item, secrets) for item in value]
    if isinstance(value, tuple):
        return [_scrub(item, secrets) for item in value]
    return value


def _sdk_operation_success(
    summary: Any,
    operation: str,
    expected_kind: str,
    required_fields: Sequence[str],
) -> bool:
    if not isinstance(summary, Mapping):
        return False
    result = summary.get("result")
    if not isinstance(result, Mapping):
        return False
    fields = summary.get("fields")
    field_set = set(fields) if isinstance(fields, list) else set()
    common = ("ok", "kind", "text", "error")
    return (
        summary.get("structured") is True
        and summary.get("ok") is True
        and str(summary.get("operation_name") or "") == operation
        and str(summary.get("kind") or "") == expected_kind
        and str(summary.get("error") or "") == ""
        and all(name in field_set for name in common)
        and all(name in field_set for name in required_fields)
        and result.get("ok") is True
        and str(result.get("kind") or "") == expected_kind
        and isinstance(result.get("text"), str)
    )


def sdk_daemon_facts(observed: Mapping[str, Any]) -> dict[str, bool]:
    fresh = observed["fresh"]
    stack = observed["stack"]
    local = observed["local"]
    remote = observed["remote"]
    probes = observed["probes"]
    daemon = observed["daemon"]
    secrets_obs = observed["secrets"]
    local_obs = local.get("observations") or {}
    live = local_obs.get("live") or {}
    questions = local_obs.get("questions") or {}
    interrupt = local_obs.get("interrupt") or {}
    refusal = local_obs.get("structured_refusal") or {}
    operations = local.get("operations") or {}
    connection = local.get("connection") or {}
    alpha_id = str(observed.get("alpha_id") or "")

    process_runs = [local.get("process") or {}, remote.get("process") or {}]
    process_runs.extend(
        (probes.get(name) or {}).get("process") or {}
        for name in (
            "missing_token",
            "plaintext",
            "wrong_token",
            "untrusted_peer",
        )
    )
    sdk_ok = (
        stack.get("sdk_probe_present") is True
        and stack.get("sdk_from_repository") is True
        and stack.get("sdk_api_version") == 1
        and bool(stack.get("sdk_version"))
        and all(
            run.get("timed_out") is False
            and int(run.get("exit") or 0) == 0
            and not run.get("fatal")
            for run in process_runs
        )
        and not list(local.get("engine_modules") or [])
        and not list(remote.get("engine_modules") or [])
        and all(
            not list((probes.get(name) or {}).get("engine_modules") or [])
            for name in (
                "missing_token",
                "plaintext",
                "wrong_token",
                "untrusted_peer",
            )
        )
    )

    base_operations = local.get("base_operations") or {}
    invoked = set(base_operations.get("invoked") or [])
    missing_base = set(base_operations.get("missing") or []) & set(
        SDK_BASE_OPERATIONS
    )
    operation_results_ok = all(
        _sdk_operation_success(
            operations.get(name),
            name,
            SDK_OPERATION_EXPECTATIONS[name][0],
            SDK_OPERATION_EXPECTATIONS[name][1],
        )
        for name in SDK_BASE_OPERATIONS
    )
    refusal_ok = (
        refusal.get("raised") is True
        and refusal.get("class") == "OperationFailedError"
        and refusal.get("code") == "operation_failed"
        and bool(refusal.get("message"))
        and isinstance(refusal.get("details"), Mapping)
    )
    command_observation = local_obs.get("command") or {}
    command_result = command_observation.get("result") or {}
    command_ok = (
        command_observation.get("structured") is True
        and command_result.get("kind") == "command"
        and command_result.get("exit_code") == 0
    )

    live_say = live.get("say") or {}
    text_pieces = [
        piece
        for piece in (live_say.get("pieces") or [])
        if isinstance(piece, Mapping) and piece.get("progress_kind") == "text"
    ]
    delivered_text = "".join(
        str(piece.get("text") or "") for piece in text_pieces
    )
    live_result = live_say.get("result") or {}
    live_ok = (
        live_say.get("partial_seen") is True
        and live_say.get("partial_before_result") is True
        and live_say.get("partial_while_held") is True
        and live_say.get("stream_in_flight") is True
        and live_say.get("pieces_count", 0) >= 1
        and any(piece.get("live") is True for piece in text_pieces)
        and delivered_text == SDK_LIVE_ANSWER
        and live_result.get("structured") is True
        and live_result.get("ok") is True
        and live_result.get("kind") == "answer"
        and str((live_result.get("result") or {}).get("text") or "")
        == SDK_LIVE_ANSWER
    )

    version = live.get("version") or {}
    version_error = version.get("error") or {}
    version_details = version_error.get("details") or {}
    daemon_version = version.get("daemon_reported_api_version")
    supported_versions = version_error.get("supported_versions")
    version_ok = (
        version_error.get("raised") is True
        and version_error.get("class") == "VersionMismatchError"
        and version_error.get("code") == "version_mismatch"
        and version_error.get("client_version") == 2
        and isinstance(supported_versions, list)
        and supported_versions == [daemon_version]
        and version_details.get("client_version") == 2
        and version_details.get("supported_versions")
        == [daemon_version]
        and daemon_version == connection.get("api_version")
        and daemon_version == 1
        and bool(version_error.get("message"))
        and "daemon API version mismatch" in str(version_error.get("message"))
        and "request names" in str(version_error.get("message"))
        and "2" in str(version_error.get("message"))
        and str(daemon_version) in str(version_error.get("message"))
        and "2" in str(version_error.get("incompatibility_text") or "")
        and str(daemon_version)
        in str(version_error.get("incompatibility_text") or "")
        and version.get("still_in_flight_after_mismatch") is True
        and version.get("say_completed_after_mismatch") is True
        and str(
            (version.get("valid_after_mismatch") or {}).get("kind") or ""
        )
        == "projects"
        and (version.get("valid_after_mismatch") or {}).get("ok") is True
    )

    subscription = live.get("subscription") or {}
    rejoined = live.get("rejoined") or {}
    rejoined_sub = rejoined.get("subscription") or {}
    sub_events = [
        item
        for item in (subscription.get("events") or [])
        if isinstance(item, Mapping)
    ]
    joined_events = [
        item
        for item in (rejoined_sub.get("events") or [])
        if isinstance(item, Mapping)
    ]
    live_activity = any(
        item.get("kind") == "activity"
        and item.get("action") == "handle the owner message"
        and item.get("target") == SDK_LIVE_MESSAGE
        and item.get("state") == "running"
        and item.get("project") == alpha_id
        for item in sub_events
    )
    further_activity = any(
        item.get("kind") == "activity"
        and item.get("action") == "serve the client operation"
        and item.get("target") == "projects"
        and item.get("state") == "running"
        and item.get("project") == alpha_id
        for item in joined_events
    )
    order1 = list(subscription.get("order") or [])
    order2 = list(rejoined_sub.get("order") or [])
    snapshot1 = subscription.get("snapshot") or {}
    snapshot2 = rejoined_sub.get("snapshot") or {}
    events_ok = (
        str((subscription.get("ack") or {}).get("type") or "") == "subscribed"
        and str((subscription.get("ack") or {}).get("operation") or "")
        == "subscribe"
        and (subscription.get("ack") or {}).get("project") == alpha_id
        and snapshot1.get("project") == alpha_id
        and snapshot1.get("has_work_field") is True
        and snapshot1.get("tasks_is_list") is True
        and snapshot1.get("releases_is_list") is True
        and order1[:2] == ["ack", "snapshot"]
        and live_activity
        and live.get("event_before_result") is True
        and all(item.get("project") == alpha_id for item in sub_events)
        and not subscription.get("error")
        and str((rejoined_sub.get("ack") or {}).get("type") or "")
        == "subscribed"
        and (rejoined_sub.get("ack") or {}).get("project") == alpha_id
        and snapshot2.get("project") == alpha_id
        and snapshot2.get("has_work_field") is True
        and snapshot2.get("tasks_is_list") is True
        and snapshot2.get("releases_is_list") is True
        and snapshot2.get("tasks_count", 0) >= 1
        and any(
            title in {SDK_TASK_TITLE, "Add the greeting feature"}
            for title in (snapshot2.get("task_titles") or [])
        )
        and order2[:2] == ["ack", "snapshot"]
        and rejoined.get("snapshot_before_further_events") is True
        and rejoined.get("further_event_after_snapshot") is True
        and rejoined.get("history_requested_on_rejoin") is False
        and further_activity
        and all(item.get("project") == alpha_id for item in joined_events)
        and not rejoined_sub.get("error")
    )

    choice = questions.get("choice") or {}
    free = questions.get("free") or {}

    def _question_ok(
        observation: Mapping[str, Any],
        prompt: str,
        options: list[str],
        expected_choices: list[str],
        expected_text: str,
        expected_own_text: bool,
    ) -> bool:
        attempt = observation.get("plan_attempt") or {}
        listing = observation.get("questions") or {}
        answer = observation.get("answer") or {}
        call = answer.get("call") or {}
        after = observation.get("questions_after") or {}
        continuation = observation.get("continuation") or {}
        cont_call = continuation.get("call") or {}
        return (
            attempt.get("raised") is True
            and attempt.get("class") == "OperationFailedError"
            and attempt.get("code") == "operation_failed"
            and listing.get("names_question_in_attempt") is True
            and listing.get("ok") is True
            and listing.get("kind") == "questions"
            and listing.get("count") == 1
            and listing.get("prompt") == prompt
            and list(listing.get("options") or []) == options
            and listing.get("free_text") is True
            and listing.get("status") == "pending"
            and listing.get("project_matches") is True
            and call.get("structured") is True
            and call.get("ok") is True
            and call.get("kind") == "answer"
            and call.get("operation_name") == "answer"
            and answer.get("question_status") == "answered"
            and list(answer.get("choices") or []) == expected_choices
            and str(answer.get("text") or "") == expected_text
            and answer.get("own_text") is expected_own_text
            and answer.get("declined") is False
            and after.get("ok") is True
            and after.get("count") == 0
            and cont_call.get("structured") is True
            and cont_call.get("ok") is True
            and cont_call.get("kind") == "plan"
            and continuation.get("has_plan_id") is True
            and continuation.get("paused") is not True
            and continuation.get("tasks_count", 0) >= 1
        )

    questions_ok = (
        _question_ok(
            choice,
            SDK_QUESTION_CHOICE,
            [item["label"] for item in SDK_OPTIONS_CHOICE],
            [SDK_CHOICE_LABEL],
            "",
            False,
        )
        and _question_ok(
            free,
            SDK_QUESTION_FREE,
            [item["label"] for item in SDK_OPTIONS_FREE],
            [],
            SDK_FREE_TEXT,
            True,
        )
        and (daemon.get("question_answer_reached_agent") or {}).get(
            "choice"
        )
        is True
        and (daemon.get("question_answer_reached_agent") or {}).get("free")
        is True
    )

    interrupt_pieces = [
        piece
        for piece in (interrupt.get("pieces") or [])
        if isinstance(piece, Mapping)
    ]
    interrupt_piece_text = "".join(
        str(piece.get("text") or "") for piece in interrupt_pieces
    )
    interrupt_call = interrupt.get("interrupt_result") or {}
    interrupt_payload = interrupt_call.get("result") or {}
    interrupt_error = interrupt.get("error") or {}
    interrupt_result = interrupt_error.get("result") or {}
    interrupt_history = interrupt.get("history") or {}
    interrupt_after = interrupt.get("after") or {}
    interrupt_ok = (
        interrupt.get("request_id") == SDK_INTERRUPT_REQUEST_ID
        and interrupt.get("partial_before_interrupt") is True
        and SDK_INTERRUPT_PARTIAL in interrupt_piece_text
        and interrupt_call.get("structured") is True
        and interrupt_call.get("ok") is True
        and interrupt_call.get("kind") == "interrupt"
        and str(interrupt_payload.get("request_id") or "")
        == SDK_INTERRUPT_REQUEST_ID
        and interrupt_payload.get("interrupted") is True
        and str(interrupt_payload.get("reason") or "") == ""
        and str(interrupt_payload.get("operation") or "") == "say"
        and isinstance(interrupt_payload.get("project"), Mapping)
        and str(
            (interrupt_payload.get("project") or {}).get("id") or ""
        )
        == alpha_id
        and interrupt_error.get("raised") is True
        and interrupt_error.get("class") == "OperationInterruptedError"
        and interrupt_error.get("code") == "interrupted"
        and bool(interrupt_error.get("message"))
        and str(interrupt_result.get("kind") or "") == "interrupted"
        and interrupt_result.get("interrupted") is True
        and SDK_INTERRUPT_PARTIAL
        in str(interrupt_result.get("text") or "")
        and "never delivered" not in interrupt_piece_text
        and "never delivered"
        not in str(interrupt_result.get("text") or "")
        and interrupt_history.get("ok") is True
        and interrupt_history.get("has_interrupted") is True
        and SDK_INTERRUPT_PARTIAL
        in str(interrupt_history.get("text") or "")
        and interrupt_after.get("structured") is True
        and interrupt_after.get("ok") is True
        and interrupt_after.get("kind") == "answer"
        and str((interrupt_after.get("result") or {}).get("text") or "")
        == SDK_AFTER_ANSWER
        and (interrupt.get("still_serving") or {}).get("ok") is True
        and (interrupt.get("still_serving") or {}).get("kind")
        == "projects"
    )

    remote_connection = remote.get("connection") or {}
    remote_operations = remote.get("operations") or {}
    proxy = remote.get("proxy") or {}
    daemon_handshake = remote.get("daemon_handshake") or {}
    client_home = remote.get("client_home") or {}
    proxy_requests = list(proxy.get("requests") or [])
    proxy_targets = [
        f"{item.get('method')} {item.get('target')}"
        for item in proxy_requests
        if isinstance(item, Mapping)
    ]
    remote_operations_ok = (
        _sdk_operation_success(
            remote_operations.get("projects"), "projects", "projects", ("session", "projects")
        )
        and _sdk_operation_success(
            remote_operations.get("use"), "use", "use", ("session", "project")
        )
        and _sdk_operation_success(
            remote_operations.get("session"),
            "session",
            "session",
            ("session", "project", "questions"),
        )
        and _sdk_operation_success(
            remote_operations.get("status"),
            "status",
            "status",
            ("project", "release"),
        )
        and _sdk_operation_success(
            remote_operations.get("say"), "say", "answer", ()
        )
        and str(
            (
                (remote_operations.get("say") or {}).get("result") or {}
            ).get("text")
            or ""
        )
        == SDK_REMOTE_ANSWER
    )
    remote_access_ok = (
        remote_connection.get("mode") == "remote"
        and remote_connection.get("is_remote") is True
        and remote_connection.get("engine_home") is None
        and str(remote_connection.get("base_url") or "").startswith(
            "https://localhost:"
        )
        and remote_connection.get("instance") == connection.get("instance")
        and remote_connection.get("api_version") == connection.get("api_version")
        and remote_operations_ok
        and int(proxy.get("handshakes") or 0) >= 1
        and int(proxy.get("forwarded") or 0) >= 1
        and bool(proxy.get("tls_versions"))
        and all(
            str(version).startswith("TLS")
            for version in (proxy.get("tls_versions") or [])
        )
        and "GET /v1/handshake" in proxy_targets
        and "POST /v1/operations/projects" in proxy_targets
        and "POST /v1/operations/say" in proxy_targets
        and not list(proxy.get("handshake_errors") or [])
        and daemon_handshake.get("connected") is True
        and daemon_handshake.get("handshake") is False
        and client_home.get("no_endpoint") is True
        and client_home.get("no_token") is True
        and client_home.get("no_process") is True
        and not list(client_home.get("files") or [])
    )

    plaintext = probes.get("plaintext") or {}
    plaintext_error = (plaintext.get("observations") or {}).get("error") or {}
    plaintext_delta = plaintext.get("delta") or {}
    untrusted = probes.get("untrusted_peer") or {}
    untrusted_error = (untrusted.get("observations") or {}).get("error") or {}
    untrusted_delta = untrusted.get("delta") or {}
    peer_protection_ok = (
        (plaintext.get("observations") or {}).get("connected") is False
        and plaintext_error.get("class") == "InvalidRemoteAddressFailure"
        and plaintext_error.get("category") == "invalid_remote_address"
        and bool(plaintext_error.get("message"))
        and int(plaintext_delta.get("connections") or 0) == 0
        and int(plaintext_delta.get("handshakes") or 0) == 0
        and int(plaintext_delta.get("forwarded") or 0) == 0
        and not list(plaintext_delta.get("requests") or [])
        and (untrusted.get("observations") or {}).get("connected") is False
        and untrusted_error.get("class") == "UnverifiedPeerFailure"
        and untrusted_error.get("category") == "unverified_peer"
        and bool(untrusted_error.get("message"))
        and int(untrusted_delta.get("forwarded") or 0) == 0
        and not list(untrusted_delta.get("requests") or [])
    )

    missing = probes.get("missing_token") or {}
    missing_obs = missing.get("observations") or {}
    missing_error = missing_obs.get("error") or {}
    missing_delta = missing.get("delta") or {}
    wrong = probes.get("wrong_token") or {}
    wrong_obs = wrong.get("observations") or {}
    wrong_error = wrong_obs.get("error") or {}
    wrong_delta = wrong.get("delta") or {}
    wrong_requests = [
        f"{item.get('method')} {item.get('target')}"
        for item in (wrong_delta.get("requests") or [])
        if isinstance(item, Mapping)
    ]
    refusals_ok = (
        missing_obs.get("connected") is False
        and missing_error.get("class") == "MissingRemoteSettingFailure"
        and missing_error.get("category") == "missing_remote_setting"
        and bool(missing_error.get("message"))
        and int(missing_delta.get("connections") or 0) == 0
        and int(missing_delta.get("handshakes") or 0) == 0
        and int(missing_delta.get("forwarded") or 0) == 0
        and not list(missing_delta.get("requests") or [])
        and wrong_obs.get("connected") is False
        and wrong_error.get("class") == "DaemonRefusedFailure"
        and wrong_error.get("category") == "daemon_refused"
        and wrong_error.get("daemon_code") == "unauthorized"
        and bool(wrong_error.get("message"))
        and int(wrong_delta.get("forwarded") or 0) == 1
        and wrong_requests == ["GET /v1/handshake"]
        and probes.get("history_unchanged") is True
        and probes.get("tasks_unchanged") is True
        and daemon.get("still_serving", {}).get("ok") is True
        and secrets_obs.get("secret_absent_from_outputs") is True
        and secrets_obs.get("credential_absent_from_outputs") is True
        and secrets_obs.get("wrong_token_absent_from_outputs") is True
        and secrets_obs.get("secret_absent_from_observations") is True
        and secrets_obs.get("secret_absent_from_tree") is True
        and secrets_obs.get("credential_absent_from_tree") is True
        and secrets_obs.get("token_store_private") is True
        and secrets_obs.get("token_created") is True
        and secrets_obs.get("token_list_ok") is True
        and secrets_obs.get("token_list_count") == 1
        and secrets_obs.get("token_list_name_matches") is True
        and secrets_obs.get("token_list_secret_absent") is True
        and secrets_obs.get("token_list_last_used_recorded") is True
        and secrets_obs.get("token_store_secret_absent") is True
    )

    facts: dict[str, bool] = {
        "the declared scenario drives the real daemon through the real SDK "
        "from a separate client program whose only path is the SDK": sdk_ok,
        "the scenario begins from fresh engine state, a fresh project and "
        "fresh fixture repositories": (
            fresh.get("no_endpoint_before_start") is True
            and fresh.get("no_tokens_before_start") is True
            and fresh.get("daemon_started") is True
            and fresh.get("projects_after_add") == 2
            and fresh.get("fresh_workspaces_under_home") is True
            and fresh.get("fixture_repos_are_git") is True
            and fresh.get("history_empty_initially") is True
            and fresh.get("reset_seconds_recorded") is True
        ),
        "the real daemon, the real SDK repository and the real TLS-terminating "
        "proxy are used with no substitute": (
            stack.get("sdk_probe_present") is True
            and stack.get("sdk_from_repository") is True
            and stack.get("proxy_fixture_present") is True
            and stack.get("daemon_started") is True
            and stack.get("endpoint_private") is True
            and stack.get("credential_private") is True
            and stack.get("endpoint_loopback") is True
            and stack.get("daemon_status_running") is True
            and stack.get("network_access_enabled") is True
            and int(proxy.get("handshakes") or 0) >= 1
            and daemon_handshake.get("connected") is True
            and daemon_handshake.get("handshake") is False
        ),
        "a same-machine client reaches the daemon through the SDK with "
        "nothing configured for access": (
            connection.get("mode") == "local"
            and connection.get("is_remote") is False
            and connection.get("engine_home") is not None
            and connection.get("called_without_access_configuration") is True
            and connection.get("connect_call") == "sdk.connect()"
            and str(connection.get("base_url") or "").startswith(
                "http://127.0.0.1:"
            )
            and stack.get("credential_private") is True
            and fresh.get("no_tokens_before_start") is True
            and str((operations.get("projects") or {}).get("kind") or "")
            == "projects"
            and str((operations.get("use") or {}).get("kind") or "") == "use"
            and str((operations.get("session") or {}).get("kind") or "")
            == "session"
        ),
        "every base client operation invoked through the SDK returns a "
        "structured result and at least one structured refusal is recorded": (
            set(SDK_BASE_OPERATIONS).issubset(invoked)
            and not missing_base
            and operation_results_ok
            and command_ok
            and refusal_ok
        ),
        "an unsupported caller-stated protocol version reaches the real "
        "daemon and raises the incompatibility error naming carried and "
        "supported versions while the daemon keeps serving": version_ok,
        "a running operation delivers partial output through the SDK before "
        "its final result": live_ok,
        "the live work-event feed delivers events as work happens and a "
        "rejoined subscription begins with a fresh snapshot before further "
        "events": events_ok,
        "owner questions reach the client through the SDK and both option "
        "and free-text answers continue the work to its result": questions_ok,
        "an in-flight request is interrupted through the SDK with its "
        "delivered part recorded and the daemon still serving": interrupt_ok,
        "a remote client reaches the daemon through the real proxy with an "
        "explicit protected address and owner-created token without starting "
        "a local daemon": remote_access_ok,
        "the remote token is sent only over a verified protected channel and "
        "never over an unprotected one": peer_protection_ok,
        "remote attempts with a missing or wrong token are refused with "
        "structured errors while the daemon keeps serving and no recorded "
        "observation reveals a token secret": refusals_ok,
    }
    return facts


def _sdk_evidence(observed: Mapping[str, Any]) -> dict[str, dict[str, Any]]:
    fresh = observed.get("fresh") or {}
    stack = observed.get("stack") or {}
    local = observed.get("local") or {}
    local_obs = local.get("observations") or {}
    remote = observed.get("remote") or {}
    probes = observed.get("probes") or {}
    daemon = observed.get("daemon") or {}
    secrets_obs = observed.get("secrets") or {}
    operations = local.get("operations") or {}
    live = local_obs.get("live") or {}
    questions = local_obs.get("questions") or {}
    interrupt = local_obs.get("interrupt") or {}
    return {
        "the declared scenario drives the real daemon through the real SDK "
        "from a separate client program whose only path is the SDK": {
            "sdk_file": stack.get("sdk_file"),
            "sdk_version": stack.get("sdk_version"),
            "sdk_api_version": stack.get("sdk_api_version"),
            "sdk_from_repository": stack.get("sdk_from_repository"),
            "client_program": stack.get("sdk_probe_program"),
            "local_process": local.get("process"),
            "remote_process": remote.get("process"),
            "probe_modes": {
                name: (probes.get(name) or {}).get("process", {}).get("mode")
                for name in probes
                if isinstance(probes.get(name), Mapping)
            },
            "engine_modules": local.get("engine_modules"),
        },
        "the scenario begins from fresh engine state, a fresh project and "
        "fresh fixture repositories": fresh,
        "the real daemon, the real SDK repository and the real TLS-terminating "
        "proxy are used with no substitute": {
            "sdk_from_repository": stack.get("sdk_from_repository"),
            "daemon_started": stack.get("daemon_started"),
            "endpoint_private": stack.get("endpoint_private"),
            "credential_private": stack.get("credential_private"),
            "endpoint_loopback": stack.get("endpoint_loopback"),
            "network_access_enabled": stack.get("network_access_enabled"),
            "proxy": (remote.get("proxy") or {}).get("requests"),
            "daemon_handshake": remote.get("daemon_handshake"),
        },
        "a same-machine client reaches the daemon through the SDK with "
        "nothing configured for access": {
            "connection": local.get("connection"),
            "credential_private": stack.get("credential_private"),
            "no_tokens_before_start": fresh.get("no_tokens_before_start"),
            "projects_kind": (operations.get("projects") or {}).get("kind"),
            "use_kind": (operations.get("use") or {}).get("kind"),
            "session_kind": (operations.get("session") or {}).get("kind"),
        },
        "every base client operation invoked through the SDK returns a "
        "structured result and at least one structured refusal is recorded": {
            "base_operations": local.get("base_operations"),
            "operations": {
                name: {
                    "ok": (operations.get(name) or {}).get("ok"),
                    "kind": (operations.get(name) or {}).get("kind"),
                    "fields": (operations.get(name) or {}).get("fields"),
                }
                for name in SDK_BASE_OPERATIONS
            },
            "command": local_obs.get("command"),
            "structured_refusal": local_obs.get("structured_refusal"),
        },
        "an unsupported caller-stated protocol version reaches the real "
        "daemon and raises the incompatibility error naming carried and "
        "supported versions while the daemon keeps serving": live.get(
            "version"
        )
        or {},
        "a running operation delivers partial output through the SDK before "
        "its final result": live.get("say") or {},
        "the live work-event feed delivers events as work happens and a "
        "rejoined subscription begins with a fresh snapshot before further "
        "events": {
            "subscription": live.get("subscription"),
            "event_before_result": live.get("event_before_result"),
            "rejoined": live.get("rejoined"),
        },
        "owner questions reach the client through the SDK and both option "
        "and free-text answers continue the work to its result": {
            "choice": questions.get("choice"),
            "free": questions.get("free"),
            "answer_reached_agent": daemon.get(
                "question_answer_reached_agent"
            ),
        },
        "an in-flight request is interrupted through the SDK with its "
        "delivered part recorded and the daemon still serving": interrupt,
        "a remote client reaches the daemon through the real proxy with an "
        "explicit protected address and owner-created token without starting "
        "a local daemon": {
            "connection": remote.get("connection"),
            "operations": {
                name: {
                    "ok": (remote.get("operations") or {}).get(name, {}).get(
                        "ok"
                    ),
                    "kind": (remote.get("operations") or {}).get(name, {}).get(
                        "kind"
                    ),
                }
                for name in ("projects", "use", "session", "status", "say")
            },
            "proxy": remote.get("proxy"),
            "daemon_handshake": remote.get("daemon_handshake"),
            "client_home": remote.get("client_home"),
        },
        "the remote token is sent only over a verified protected channel and "
        "never over an unprotected one": {
            "plaintext": (probes.get("plaintext") or {}).get("observations", {})
            .get("error"),
            "plaintext_delta": (probes.get("plaintext") or {}).get("delta"),
            "untrusted_peer": (
                probes.get("untrusted_peer") or {}
            ).get("observations", {}).get("error"),
            "untrusted_delta": (probes.get("untrusted_peer") or {}).get(
                "delta"
            ),
        },
        "remote attempts with a missing or wrong token are refused with "
        "structured errors while the daemon keeps serving and no recorded "
        "observation reveals a token secret": {
            "missing_token": {
                "error": (probes.get("missing_token") or {})
                .get("observations", {})
                .get("error"),
                "delta": (probes.get("missing_token") or {}).get("delta"),
            },
            "wrong_token": {
                "error": (probes.get("wrong_token") or {})
                .get("observations", {})
                .get("error"),
                "delta": (probes.get("wrong_token") or {}).get("delta"),
            },
            "history_unchanged": probes.get("history_unchanged"),
            "tasks_unchanged": probes.get("tasks_unchanged"),
            "still_serving": daemon.get("still_serving"),
            "secrets": secrets_obs,
        },
    }


def scenario_sdk_real_daemon() -> dict[str, Any]:
    sdk_root = _sdk_repository()
    if not SDK_PROBE_SCRIPT.is_file():
        raise SdkUnavailable(
            "the SDK driving client program is missing: "
            + str(SDK_PROBE_SCRIPT)
        )
    if not TLS_FIXTURE.is_file():
        raise SdkUnavailable(
            "the TLS proxy certificate fixture is missing: "
            + str(TLS_FIXTURE)
        )
    state = ScenarioState("sdk_real_daemon")
    proxy: TlsTerminatingProxy | None = None
    material = Path(tempfile.mkdtemp(prefix="f-sdk-e2e-"))
    remote_home = Path(
        tempfile.mkdtemp(prefix="forgel-sdk-remote-client-")
    )
    watcher: _SignalWatcher | None = None
    try:
        record_path, token_path = _local_access_paths(state.home)
        fresh: dict[str, Any] = {
            "no_endpoint_before_start": not record_path.exists()
            and not token_path.exists(),
            "no_tokens_before_start": not (
                state.home / "daemon.access_tokens.json"
            ).exists(),
        }
        daemon_config.set_value(
            state.home, "daemon.network_access", "true"
        )
        state.start_daemon(paused=True)
        alpha = state.add_adopted_project("alpha", "The first local tool.")
        beta = state.add_adopted_project("beta", "The second local tool.")
        responder = SdkResponder()
        responder.plan_repos = alpha["repo_ids"][0]
        bridge = state.start_bridge(responder)
        initial_projects = state.client.call("projects", {"session": "local"})
        initial_history = state.client.call("history", {"session": "local"})
        record_state, _record_reason = _file_state(record_path)
        token_state, _token_reason = _file_state(token_path)
        try:
            record = json.loads(record_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            record = {}
        status_initial = state.lifecycle.status()
        fresh.update(
            {
                "daemon_started": state.pid > 0 and _alive(state.pid),
                "projects_after_add": len(_projects_by_id(initial_projects)),
                "fresh_workspaces_under_home": all(
                    Path(str(project["workspace"]))
                    .resolve()
                    .is_relative_to(state.home.resolve())
                    for project in (alpha, beta)
                ),
                "fixture_repos_are_git": all(
                    (Path(str(project["fixture"])) / ".git").is_dir()
                    for project in (alpha, beta)
                ),
                "history_empty_initially": (
                    initial_history.payload.get("history") == []
                ),
                "reset_seconds_recorded": state.reset_seconds >= 0.0,
                "reset_seconds": round(state.reset_seconds, 4),
            }
        )
        address, port, credential = state.client.establish()
        alpha_config = {
            "id": alpha["id"],
            "name": alpha["name"],
            "workspace": str(alpha["workspace"]),
            "repo_id": alpha["repo_ids"][0],
        }
        beta_config = {
            "id": beta["id"],
            "name": beta["name"],
            "workspace": str(beta["workspace"]),
            "repo_id": beta["repo_ids"][0],
        }
        live_signal = material / "sdk-live-release.signal"
        local_config: dict[str, Any] = {
            "mode": "local_full",
            "alpha": alpha_config,
            "beta": beta_config,
            "task": {
                "title": SDK_TASK_TITLE,
                "requirement": SDK_TASK_REQUIREMENT,
                "acceptance": SDK_TASK_ACCEPTANCE,
            },
            "questions": {
                "choice": {
                    "project": "alpha",
                    "goal": SDK_GOAL_CHOICE,
                    "answer": {"options": [SDK_CHOICE_LABEL]},
                },
                "free": {
                    "project": "beta",
                    "goal": SDK_GOAL_FREE,
                    "answer": {"text": SDK_FREE_TEXT},
                },
            },
            "live": {
                "message": SDK_LIVE_MESSAGE,
                "request_id": SDK_LIVE_REQUEST_ID,
                "signal": str(live_signal),
            },
            "interrupt": {
                "message": SDK_INTERRUPT_MESSAGE,
                "request_id": SDK_INTERRUPT_REQUEST_ID,
            },
            "after": {"message": SDK_AFTER_MESSAGE},
            "missing_project": SDK_MISSING_PROJECT,
        }
        watcher = _SignalWatcher(live_signal, responder.live_hold)
        watcher.start()
        local_env = _sdk_probe_environment(
            sdk_root,
            user_home=state.home / "user",
            engine_home=state.home,
        )
        local_run = _run_sdk_probe(
            sdk_root,
            local_config,
            material=material,
            tag="local",
            environment=local_env,
            timeout=150.0,
        )
        watcher.stop()
        responder.live_released.set()
        local_obs = local_run["observations"]

        created = _client_operation(
            state.home, ["token", "create", TOKEN_NAME, "--json"]
        )
        created_payload = created.get("payload") or {}
        secret = str(created_payload.get("secret") or "")
        store = state.home / "daemon.access_tokens.json"
        certificate, key = _tls_material(material)
        proxy = TlsTerminatingProxy((address, port), certificate, key)
        proxy.start()
        daemon_handshake = _daemon_tls_handshake(address, port)
        remote_address = f"https://localhost:{proxy.port}"
        baseline = _proxy_snapshot(proxy)

        remote_config: dict[str, Any] = {
            "mode": "remote_operations",
            "remote_address": remote_address,
            "token": secret,
            "alpha": alpha_config,
            "remote": {"message": SDK_REMOTE_MESSAGE},
        }
        remote_env = _sdk_probe_environment(
            sdk_root,
            user_home=remote_home,
            engine_home=remote_home,
            certificate=certificate,
        )
        remote_run = _run_sdk_probe(
            sdk_root,
            remote_config,
            material=material,
            tag="remote",
            environment=remote_env,
            timeout=180.0,
        )
        remote_obs = remote_run["observations"]
        after_remote = _proxy_snapshot(proxy)

        history_before_refusals = state.client.call(
            "history", {"session": "local"}
        )
        tasks_before_refusals = state.client.call(
            "tasks", {"project": alpha["id"]}
        )
        probe_runs: dict[str, dict[str, Any]] = {}
        probe_specs: list[tuple[str, dict[str, Any], dict[str, str]]] = [
            (
                "missing_token",
                {
                    "mode": "remote_missing_token",
                    "remote_address": remote_address,
                },
                _sdk_probe_environment(
                    sdk_root,
                    user_home=remote_home,
                    engine_home=remote_home,
                    certificate=certificate,
                ),
            ),
            (
                "plaintext",
                {
                    "mode": "remote_plaintext",
                    "remote_address": f"http://localhost:{proxy.port}",
                    "token": secret,
                },
                _sdk_probe_environment(
                    sdk_root,
                    user_home=remote_home,
                    engine_home=remote_home,
                    certificate=certificate,
                ),
            ),
            (
                "wrong_token",
                {
                    "mode": "remote_wrong_token",
                    "remote_address": remote_address,
                    "wrong_token": SDK_WRONG_TOKEN,
                },
                _sdk_probe_environment(
                    sdk_root,
                    user_home=remote_home,
                    engine_home=remote_home,
                    certificate=certificate,
                ),
            ),
            (
                "untrusted_peer",
                {
                    "mode": "remote_untrusted_peer",
                    "remote_address": remote_address,
                    "token": secret,
                },
                _sdk_probe_environment(
                    sdk_root,
                    user_home=remote_home,
                    engine_home=remote_home,
                    certificate=None,
                ),
            ),
        ]
        for tag, config, environment in probe_specs:
            before = _proxy_snapshot(proxy)
            run = _run_sdk_probe(
                sdk_root,
                config,
                material=material,
                tag=tag,
                environment=environment,
                timeout=90.0,
            )
            after = _proxy_snapshot(proxy)
            probe_runs[tag] = {
                "run": run,
                "delta": _proxy_delta(before, after),
            }
        history_after_refusals = state.client.call(
            "history", {"session": "local"}
        )
        tasks_after_refusals = state.client.call(
            "tasks", {"project": alpha["id"]}
        )
        still = state.client.call("projects", {"session": "local"})
        status_after = state.lifecycle.status()
        listed = _client_operation(
            state.home, ["token", "list", "--json"]
        )
        listed_payload = listed.get("payload") or {}
        entries = _token_entries(listed_payload)
        token_list_text = (
            str(listed.get("stdout") or "")
            + str(listed.get("stderr") or "")
            + json.dumps(listed_payload, ensure_ascii=False)
        )
        planner_prompts = (
            bridge.prompts_for("planner") if state.bridge is not None else []
        )
        agent_prompts = (
            bridge.prompts_for("agent") if state.bridge is not None else []
        )
        remote_client_files = sorted(
            str(path.relative_to(remote_home))
            for path in remote_home.rglob("*")
            if path.is_file()
        )
        remote_record_path, remote_token_path = _local_access_paths(
            remote_home
        )

        # Collect raw output so secret leaks are observed, then scrub every
        # recorded observation before it can reach the report.
        all_runs = [local_run, remote_run] + [
            item["run"] for item in probe_runs.values()
        ]
        output_texts: dict[str, str] = {}
        for run in all_runs:
            tag = str(run.get("tag") or "")
            output_texts[tag] = (
                str(run.get("stdout") or "")
                + str(run.get("stderr") or "")
                + str(run.get("raw_output") or "")
            )
        proxy_text = json.dumps(proxy.records, ensure_ascii=False, default=str)
        state_tree_secret = _secret_in_tree(state.home, secret, [])
        state_tree_credential = _secret_in_tree(
            state.home, credential, [token_path, record_path]
        )
        secret_sources = [
            tag
            for tag, text in output_texts.items()
            if secret and secret in text
        ]
        credential_sources = [
            tag
            for tag, text in output_texts.items()
            if credential and credential in text
        ]
        wrong_sources = [
            tag
            for tag, text in output_texts.items()
            if SDK_WRONG_TOKEN and SDK_WRONG_TOKEN in text
        ]
        if secret and secret in proxy_text:
            secret_sources.append("proxy")
        if SDK_WRONG_TOKEN and SDK_WRONG_TOKEN in proxy_text:
            wrong_sources.append("proxy")
        if secret and secret in token_list_text:
            secret_sources.append("token_list")

        sdk_info = local_obs.get("sdk") or {}
        remote_sdk_info = remote_obs.get("sdk") or {}
        sdk_file = str(sdk_info.get("file") or "")
        remote_sdk_file = str(remote_sdk_info.get("file") or "")
        sdk_root_resolved = sdk_root.resolve()
        sdk_from_repository = False
        try:
            sdk_from_repository = (
                Path(sdk_file).resolve().is_relative_to(sdk_root_resolved)
                and Path(remote_sdk_file)
                .resolve()
                .is_relative_to(sdk_root_resolved)
                and Path(sdk_file).resolve()
                == (sdk_root_resolved / "sdk" / "__init__.py").resolve()
            )
        except (OSError, ValueError):
            sdk_from_repository = False

        observed: dict[str, Any] = {
            "alpha_id": alpha["id"],
            "fresh": fresh,
            "stack": {
                "sdk_repository": str(sdk_root),
                "sdk_probe_program": SDK_PROBE_SCRIPT.name,
                "sdk_probe_present": SDK_PROBE_SCRIPT.is_file(),
                "proxy_fixture_present": TLS_FIXTURE.is_file(),
                "sdk_file": sdk_file,
                "sdk_version": str(sdk_info.get("version") or ""),
                "sdk_api_version": sdk_info.get("api_version"),
                "sdk_supported_api_versions": sdk_info.get(
                    "supported_api_versions"
                ),
                "sdk_from_repository": sdk_from_repository,
                "daemon_started": state.pid > 0 and _alive(state.pid),
                "endpoint_private": record_state == "trusted",
                "credential_private": token_state == "trusted",
                "endpoint_loopback": _loopback(
                    str(record.get("address") or "")
                ),
                "daemon_status_running": bool(status_initial.get("running")),
                "network_access_enabled": (
                    "network access is enabled"
                    in str(status_initial.get("stdout") or "").lower()
                ),
            },
            "local": {
                "process": _sdk_process_summary(local_run),
                "sdk": sdk_info,
                "engine_modules": local_obs.get("engine_modules") or [],
                "connection": local_obs.get("connection") or {},
                "operations": local_obs.get("operations") or {},
                "base_operations": local_obs.get("base_operations") or {},
                "calls": local_obs.get("calls") or [],
                "observations": local_obs.get("observations") or {},
            },
            "remote": {
                "process": _sdk_process_summary(remote_run),
                "sdk": remote_sdk_info,
                "engine_modules": remote_obs.get("engine_modules") or [],
                "connection": remote_obs.get("connection") or {},
                "operations": remote_obs.get("operations") or {},
                "calls": remote_obs.get("calls") or [],
                "observations": remote_obs.get("observations") or {},
                "proxy": {
                    "handshakes": int(after_remote["handshakes"]),
                    "connections": int(after_remote["connections"]),
                    "forwarded": int(after_remote["forwarded"]),
                    "tls_versions": list(after_remote["tls_versions"]),
                    "handshake_errors": list(after_remote["handshake_errors"]),
                    "requests": list(after_remote["requests"]),
                },
                "daemon_handshake": daemon_handshake,
                "client_home": {
                    "no_endpoint": not remote_record_path.exists(),
                    "no_token": not remote_token_path.exists(),
                    "no_process": not _processes_for(str(remote_home)),
                    "files": remote_client_files,
                },
            },
            "probes": {
                name: {
                    "process": _sdk_process_summary(item["run"]),
                    "observations": item["run"]["observations"],
                    "engine_modules": item["run"]["observations"].get(
                        "engine_modules"
                    )
                    or [],
                    "delta": item["delta"],
                }
                for name, item in probe_runs.items()
            },
            "daemon": {
                "status": {
                    "running": bool(status_after.get("running")),
                    "pid_same": int(status_after.get("pid") or 0)
                    == state.pid,
                },
                "still_serving": {
                    "ok": bool(still.ok),
                    "kind": str(still.payload.get("kind") or ""),
                },
                "question_answer_reached_agent": {
                    "choice": any(
                        SDK_CHOICE_LABEL in prompt
                        for prompt in planner_prompts
                    ),
                    "free": any(
                        SDK_FREE_TEXT in prompt
                        for prompt in planner_prompts
                    ),
                },
                "interrupt_partial_in_agent_prompt": any(
                    SDK_INTERRUPT_PARTIAL in prompt
                    for prompt in agent_prompts
                ),
                "bridge_unhandled": list(
                    bridge.unhandled if state.bridge is not None else []
                ),
                "bridge_failures": list(
                    bridge.failures if state.bridge is not None else []
                ),
                "bridge_roles": list(
                    bridge.roles if state.bridge is not None else []
                ),
            },
            "secrets": {
                "token_created": (
                    created.get("code") == 0
                    and created_payload.get("ok") is True
                    and bool(secret)
                    and bool(created_payload.get("created_at"))
                ),
                "token_store_private": _file_state(store)[0] == "trusted",
                "token_store_secret_absent": bool(secret)
                and secret not in _file_text(store),
                "token_list_ok": (
                    listed.get("code") == 0
                    and listed_payload.get("ok") is True
                ),
                "token_list_count": len(entries),
                "token_list_name_matches": len(entries) == 1
                and str(entries[0].get("name") or "") == TOKEN_NAME,
                "token_list_secret_absent": bool(secret)
                and secret not in token_list_text
                and all("secret" not in item for item in entries),
                "token_list_last_used_recorded": len(entries) == 1
                and bool(str(entries[0].get("last_used_at") or "")),
                "secret_absent_from_outputs": not secret_sources,
                "wrong_token_absent_from_outputs": not wrong_sources,
                "credential_absent_from_outputs": not credential_sources,
                "secret_absent_from_observations": True,
                "secret_absent_from_tree": not state_tree_secret,
                "credential_absent_from_tree": not state_tree_credential,
                "secret_leak_sources": secret_sources,
                "wrong_token_leak_sources": wrong_sources,
                "credential_leak_sources": credential_sources,
            },
        }
        observed["probes"]["history_unchanged"] = (
            history_before_refusals.ok
            and history_after_refusals.ok
            and history_before_refusals.payload.get("history")
            == history_after_refusals.payload.get("history")
        )
        observed["probes"]["tasks_unchanged"] = (
            tasks_before_refusals.ok
            and tasks_after_refusals.ok
            and tasks_before_refusals.payload.get("tasks")
            == tasks_after_refusals.payload.get("tasks")
        )
        secrets_list = [secret, credential, SDK_WRONG_TOKEN]
        observed = _scrub(observed, secrets_list)
        observed["secrets"]["secret_absent_from_observations"] = (
            (not secret or secret not in json.dumps(observed, ensure_ascii=False, default=str))
            and (not credential or credential not in json.dumps(observed, ensure_ascii=False, default=str))
            and (
                not SDK_WRONG_TOKEN
                or SDK_WRONG_TOKEN
                not in json.dumps(observed, ensure_ascii=False, default=str)
            )
            and not secret_sources
            and not credential_sources
            and not wrong_sources
        )
        facts = sdk_daemon_facts(observed)
        evidence = _sdk_evidence(observed)
        checks: list[tuple[str, bool, str]] = []
        for name, held in facts.items():
            detail = "observed: " + json.dumps(
                evidence.get(name, {}), ensure_ascii=False, default=str
            )
            checks.append((f"sdk scenario: {name}", bool(held), detail))
        signature = {
            "facts": {key: bool(value) for key, value in facts.items()}
        }
        return _result(checks, signature, state.reset_seconds)
    finally:
        if watcher is not None:
            watcher.stop()
        if proxy is not None:
            proxy.stop()
        shutil.rmtree(material, ignore_errors=True)
        shutil.rmtree(remote_home, ignore_errors=True)
        state.close()


# --------------------------------------------------- parallel project gate

ALPHA_HELD_SAY = "ALPHA-PARALLEL-HELD: tell the owner about alpha."
BETA_HELD_SAY = "BETA-PARALLEL-HELD: tell the owner about beta."
BETA_SECOND_SAY = "BETA-PARALLEL-SECOND: follow up on beta."
BETA_ALPHA_HELD_OPERATION = "BETA-ALPHA-HELD-OPERATION: report on beta."
ALPHA_HELD_ANSWER = "The held alpha answer."
BETA_HELD_ANSWER = "The held beta answer."
BETA_SECOND_ANSWER = "The second beta answer."
BETA_OPERATION_ANSWER = "The beta operation answer."
PREEMPT_MESSAGE = "ALPHA-PREEMPT: where does the work stand now?"
PREEMPT_ANSWER = "The background work is still running."


def _task_status(
    client: ContractClient, project_id: str, task_id: str
) -> str:
    exchange = _bounded_call(
        client, "status", {"project": project_id}, timeout=20.0
    )
    return str(
        _project_tasks(exchange).get(task_id, {}).get("status") or ""
    )


def _result_seq(connection: Connection) -> int:
    result = connection.result_frame
    for seq, frame in connection.frames:
        if frame is result:
            return seq
    return 0


def _activity_index(
    events: list[dict[str, Any]],
    project_id: str,
    target: str,
    state: str,
) -> int:
    for index, frame in enumerate(events):
        if (
            frame.get("event") == "activity"
            and frame.get("project") == project_id
            and frame.get("action") == "handle the owner message"
            and frame.get("target") == target
            and frame.get("state") == state
        ):
            return index
    return -1


def parallel_projects_facts(observed: Mapping[str, Any]) -> dict[str, bool]:
    events = observed["events"]
    glob = observed["global"]
    invalid = observed["invalid_request"]
    protocol = observed["protocol"]
    operations = observed["operations"]
    provider = observed["provider"]
    return {
        "two projects run at the same time under the shipped default "
        "settings": (
            observed["both_started"]
            and observed["alpha_command_held"]
            and observed["beta_command_held"]
        ),
        "a long-running command held in one project does not block the other "
        "project": (
            observed["beta_done_while_alpha_held"]
            and observed["alpha_status_running_while_held"]
            and observed["beta_operation"]["ok"]
            and observed["beta_operation"]["text_matches"]
            and observed["beta_operation"]["alpha_still_held"]
        ),
        "project list, status, project selection and sessions are answered "
        "while the held command is still running": (
            glob["projects_ok"]
            and glob["status_ok"]
            and glob["use_ok"]
            and glob["session_ok"]
            and glob["while_held"]
        ),
        "one event stream attributes every event to its project and delivers "
        "events in order": (
            events["ack_subscribed"]
            and events["single_subscription"]
            and events["snapshot_first_for_both"]
            and events["all_attributed"]
            and events["both_projects_reported"]
            and events["running_before_completed"]
        ),
        "operations of one project execute one at a time in the order they "
        "were accepted while operations of two projects overlap in time": (
            operations["alpha_started"]
            and operations["beta_started"]
            and operations["alpha_overlaps_beta"]
            and operations["beta_serial_ordered"]
            and operations["beta_second_not_started_while_first_held"]
            and operations["beta_results_ordered"]
            and operations["alpha_result_ok"]
            and operations["beta_first_ok"]
            and operations["beta_second_ok"]
        ),
        "an invalid request and an unsupported protocol version receive "
        "their clear statements while the daemon keeps serving both "
        "projects": (
            invalid["ok"] is False
            and invalid["code"] == "invalid_params"
            and invalid["message"]
            and protocol["ok"] is False
            and protocol["code"] == "version_mismatch"
            and protocol["client_version"] == 2
            and protocol["supported_versions"] == [1]
            and protocol["message_states_mismatch"]
            and observed["daemon_serves_after_errors"]
        ),
        "the held command ends only when the scenario releases it and both "
        "projects reach their own outcome": (
            observed["alpha_command_held"]
            and observed["alpha_done_after_release"]
            and observed["beta_done"]
            and observed["alpha_done"]
        ),
        "the deterministic provider answered every expected model role": (
            provider["no_unexpected"]
            and provider["no_failures"]
            and provider["expected_coding_calls"]
        ),
    }


def scenario_parallel_projects() -> dict[str, Any]:
    state = ScenarioState("parallel_projects")
    alpha_gate: Path | None = None
    beta_gate: Path | None = None
    subscription: Subscription | None = None
    connections: list[Connection] = []
    alpha_say_release = threading.Event()
    beta_say_release = threading.Event()
    try:
        state.start_daemon(paused=True)
        gates = state.home / "gates"
        gates.mkdir(parents=True, exist_ok=True)
        alpha = state.add_adopted_project("alpha", "The first local tool.")
        beta = state.add_adopted_project("beta", "The second local tool.")
        alpha_tag = "ALPHA-PARALLEL-TASK"
        beta_tag = "BETA-PARALLEL-TASK"
        alpha_task = "T-ALPHA-PARALLEL"
        beta_task = "T-BETA-PARALLEL"
        state.add_pending_task(
            alpha,
            alpha_task,
            f"{alpha_tag} long running work",
            "Deliver the alpha feature.",
        )
        state.add_pending_task(
            beta,
            beta_task,
            f"{beta_tag} parallel work",
            "Deliver the beta feature.",
        )
        alpha_started = gates / "alpha-started"
        alpha_gate = gates / "alpha-release"
        beta_started = gates / "beta-started"
        beta_gate = gates / "beta-release"

        alpha_say_started = threading.Event()
        beta_say_started = threading.Event()
        beta_second_started = threading.Event()

        def extra(
            role: str,
            system: str,
            prompt: str,
            messages: list[Any],
        ) -> Answer | None:
            if role == "classify":
                return Answer(
                    json.dumps({"kind": "question", "reason": "a question"})
                )
            if role == "agent":
                message = _current_owner_message(prompt)
                if ALPHA_HELD_SAY in message:
                    alpha_say_started.set()
                    if not alpha_say_release.wait(180.0):
                        raise RuntimeError(
                            "the scenario never released the held alpha answer"
                        )
                    return Answer(
                        json.dumps(
                            {"kind": "answer", "reply": ALPHA_HELD_ANSWER},
                            ensure_ascii=False,
                        )
                    )
                if BETA_HELD_SAY in message:
                    beta_say_started.set()
                    if not beta_say_release.wait(180.0):
                        raise RuntimeError(
                            "the scenario never released the held beta answer"
                        )
                    return Answer(
                        json.dumps(
                            {"kind": "answer", "reply": BETA_HELD_ANSWER},
                            ensure_ascii=False,
                        )
                    )
                if BETA_SECOND_SAY in message:
                    beta_second_started.set()
                    return Answer(
                        json.dumps(
                            {"kind": "answer", "reply": BETA_SECOND_ANSWER},
                            ensure_ascii=False,
                        )
                    )
                if BETA_ALPHA_HELD_OPERATION in message:
                    return Answer(
                        json.dumps(
                            {
                                "kind": "answer",
                                "reply": BETA_OPERATION_ANSWER,
                            },
                            ensure_ascii=False,
                        )
                    )
                return Answer(
                    json.dumps({"kind": "answer", "reply": "noted"})
                )
            return None

        projects = {
            alpha_tag: {
                "actions": [
                    {
                        "action": "run",
                        "command": _long_command(alpha_started, alpha_gate),
                        "reason": "run the held command",
                    },
                    _write_action("alpha_parallel_feature.py", alpha_tag),
                    _done_action("alpha_parallel_feature.py", alpha_tag),
                ]
            },
            beta_tag: {
                "actions": [
                    {
                        "action": "run",
                        "command": _long_command(beta_started, beta_gate),
                        "reason": "run the held command",
                    },
                    _write_action("beta_parallel_feature.py", beta_tag),
                    _done_action("beta_parallel_feature.py", beta_tag),
                ]
            },
        }
        task_bridge = TaskWorkBridge(projects, extra=extra)
        bridge = state.start_bridge(task_bridge.answer)
        client = state.client
        subscription = client.subscribe()
        ack = subscription.wait_ack(timeout=20.0) or {}
        observed: dict[str, Any] = {}
        _wait_until(
            lambda: len(
                [
                    frame
                    for _seq, frame in subscription.events()
                    if frame.get("event") == "snapshot"
                ]
            )
            >= 2,
            20.0,
        )
        resumed = client.call("resume", {"session": "local"}, timeout=20.0)
        if not (resumed.ok and resumed.payload.get("paused") is False):
            raise AssertionError(
                f"the daemon could not resume: {resumed.result}"
            )

        both_started = _wait_until(
            lambda: alpha_started.exists() and beta_started.exists(),
            90.0,
        )
        observed["both_started"] = both_started
        observed["alpha_command_held"] = (
            alpha_started.exists() and not alpha_gate.exists()
        )
        observed["beta_command_held"] = (
            beta_started.exists() and not beta_gate.exists()
        )
        _wait_until(
            lambda: any(
                frame.get("event") != "snapshot"
                and frame.get("project") == alpha["id"]
                for _seq, frame in subscription.events()
            )
            and any(
                frame.get("event") != "snapshot"
                and frame.get("project") == beta["id"]
                for _seq, frame in subscription.events()
            ),
            30.0,
        )
        beta_gate.write_text("release\n", encoding="utf-8")
        beta_done = _wait_until(
            lambda: _task_status(client, beta["id"], beta_task) == "done",
            120.0,
        )
        observed["beta_done_while_alpha_held"] = (
            beta_done and not alpha_gate.exists()
        )
        observed["beta_done"] = beta_done
        alpha_status = _bounded_call(
            client, "status", {"project": alpha["id"]}, timeout=20.0
        )
        alpha_tasks = _project_tasks(alpha_status)
        observed["alpha_status_running_while_held"] = (
            alpha_tasks.get(alpha_task, {}).get("status") == "running"
        )

        projects_call = _bounded_call(client, "projects", timeout=20.0)
        list_items = (
            projects_call.payload.get("projects")
            if projects_call is not None
            else None
        )
        listed_ids = {
            str(item.get("id") or "")
            for item in (list_items if isinstance(list_items, list) else [])
            if isinstance(item, dict)
        }
        use_call = _bounded_call(
            client,
            "use",
            {"project": beta["id"], "session": "local"},
            timeout=20.0,
        )
        session_call = _bounded_call(
            client, "session", {"session": "local"}, timeout=20.0
        )
        observed["global"] = {
            "projects_ok": (
                projects_call is not None
                and projects_call.ok
                and str(projects_call.payload.get("kind") or "")
                == "projects"
                and {alpha["id"], beta["id"]}.issubset(listed_ids)
            ),
            "status_ok": (
                alpha_status is not None
                and alpha_status.ok
                and str(alpha_status.payload.get("kind") or "") == "status"
            ),
            "use_ok": (
                use_call is not None
                and use_call.ok
                and _project_matches(use_call.payload.get("project"), beta)
            ),
            "session_ok": (
                session_call is not None
                and session_call.ok
                and _project_matches(
                    session_call.payload.get("project"), beta
                )
            ),
            "while_held": not alpha_gate.exists(),
        }

        beta_operation = _bounded_call(
            client,
            "say",
            {
                "text": BETA_ALPHA_HELD_OPERATION,
                "project": beta["id"],
                "actor": "owner",
            },
            timeout=60.0,
        )
        observed["beta_operation"] = {
            "ok": bool(beta_operation and beta_operation.ok),
            "text_matches": bool(
                beta_operation
                and beta_operation.payload.get("kind") == "answer"
                and beta_operation.payload.get("text")
                == BETA_OPERATION_ANSWER
            ),
            "alpha_still_held": not alpha_gate.exists(),
        }

        invalid = _bounded_call(
            client,
            "say",
            {"text": "invalid", "bogus": 1},
            timeout=20.0,
        )
        invalid_exchange = invalid
        observed["invalid_request"] = {
            "ok": bool(invalid_exchange and invalid_exchange.ok),
            "code": invalid_exchange.code if invalid_exchange else "",
            "message": bool(
                invalid_exchange
                and str(invalid_exchange.error.get("message") or "")
            ),
        }
        unsupported = _bounded_call(
            client, "projects", api_version=2, timeout=20.0
        )
        unsupported_error = unsupported.error if unsupported else {}
        unsupported_message = str(unsupported_error.get("message") or "")
        observed["protocol"] = {
            "ok": bool(unsupported and unsupported.ok),
            "code": unsupported.code if unsupported else "",
            "client_version": unsupported_error.get("client_version"),
            "supported_versions": unsupported_error.get(
                "supported_versions"
            ),
            "message_states_mismatch": (
                "version" in unsupported_message.lower()
                and "mismatch" in unsupported_message.lower()
                and "2" in unsupported_message
                and "1" in unsupported_message
            ),
        }
        after_errors = _bounded_call(client, "projects", timeout=20.0)
        status_after = state.lifecycle.status()
        observed["daemon_serves_after_errors"] = (
            after_errors is not None
            and after_errors.ok
            and str(after_errors.payload.get("kind") or "") == "projects"
            and bool(status_after["running"])
            and status_after["pid"] == state.pid
        )
        observed["alpha_command_held"] = (
            observed["alpha_command_held"] and not alpha_gate.exists()
        )
        alpha_gate.write_text("release\n", encoding="utf-8")
        alpha_done = _wait_until(
            lambda: _task_status(client, alpha["id"], alpha_task) == "done",
            120.0,
        )
        observed["alpha_done_after_release"] = alpha_done
        observed["alpha_done"] = alpha_done

        alpha_connection = Connection(client, "say-alpha")
        beta_connection = Connection(client, "say-beta")
        beta_second_connection = Connection(client, "say-beta-second")
        connections.extend(
            [alpha_connection, beta_connection, beta_second_connection]
        )
        alpha_connection.send(
            client._frame(
                "say",
                {
                    "text": ALPHA_HELD_SAY,
                    "project": alpha["id"],
                    "actor": "owner",
                },
                "say-alpha-held",
                API_VERSION,
                None,
            )
        )
        alpha_connection.start()
        alpha_started_ok = alpha_say_started.wait(30.0)
        beta_connection.send(
            client._frame(
                "say",
                {
                    "text": BETA_HELD_SAY,
                    "project": beta["id"],
                    "actor": "owner",
                },
                "say-beta-held",
                API_VERSION,
                None,
            )
        )
        beta_connection.start()
        beta_started_ok = beta_say_started.wait(30.0)
        beta_second_connection.send(
            client._frame(
                "say",
                {
                    "text": BETA_SECOND_SAY,
                    "project": beta["id"],
                    "actor": "owner",
                },
                "say-beta-second",
                API_VERSION,
                None,
            )
        )
        beta_second_connection.start()
        beta_second_not_started = not beta_second_started.is_set()
        beta_say_release.set()
        beta_first_result = beta_connection.wait_result(timeout=60.0)
        beta_second_result = beta_second_connection.wait_result(timeout=60.0)
        alpha_overlaps_beta = (
            alpha_connection.result_frame is None
            and not alpha_say_release.is_set()
        )
        beta_first_seq = _result_seq(beta_connection)
        beta_second_seq = _result_seq(beta_second_connection)
        alpha_say_release.set()
        alpha_result = alpha_connection.wait_result(timeout=60.0)

        def payload_of(result: Mapping[str, Any]) -> dict[str, Any]:
            value = result.get("result")
            return value if isinstance(value, dict) else {}

        def answered(
            result: Mapping[str, Any], expected: str
        ) -> tuple[bool, bool]:
            payload = payload_of(result)
            return (
                bool(result.get("ok")),
                str(payload.get("kind") or "") == "answer"
                and payload.get("text") == expected,
            )

        alpha_ok, alpha_text = answered(alpha_result, ALPHA_HELD_ANSWER)
        beta_first_ok, beta_first_text = answered(
            beta_first_result, BETA_HELD_ANSWER
        )
        beta_second_ok, beta_second_text = answered(
            beta_second_result, BETA_SECOND_ANSWER
        )
        observed["operations"] = {
            "alpha_started": alpha_started_ok,
            "beta_started": beta_started_ok,
            "alpha_overlaps_beta": alpha_overlaps_beta,
            "beta_second_not_started_while_first_held": (
                beta_second_not_started
            ),
            "beta_results_ordered": (
                0 < beta_first_seq < beta_second_seq
            ),
            "alpha_result_ok": alpha_ok and alpha_text,
            "beta_first_ok": beta_first_ok and beta_first_text,
            "beta_second_ok": beta_second_ok and beta_second_text,
        }
        _wait_until(
            lambda: any(
                frame.get("event") == "activity"
                and frame.get("project") == alpha["id"]
                and frame.get("action") == "handle the owner message"
                and frame.get("target") == ALPHA_HELD_SAY
                and frame.get("state") == "completed"
                for _seq, frame in subscription.events()
            )
            and any(
                frame.get("event") == "activity"
                and frame.get("project") == beta["id"]
                and frame.get("action") == "handle the owner message"
                and frame.get("target") == BETA_SECOND_SAY
                and frame.get("state") == "completed"
                for _seq, frame in subscription.events()
            ),
            30.0,
        )
        events = [frame for _seq, frame in subscription.events()]
        snapshots = [
            (index, frame)
            for index, frame in enumerate(events)
            if frame.get("event") == "snapshot"
        ]
        snapshot_projects = {
            str(frame.get("project") or "")
            for _index, frame in snapshots[:2]
        }
        snapshot_first = (
            len(snapshots) >= 2
            and snapshots[0][0] == 0
            and snapshots[1][0] == 1
            and snapshot_projects == {alpha["id"], beta["id"]}
        )
        attributed = all(
            frame.get("api_version") == API_VERSION
            and frame.get("type") == "event"
            and (
                str(frame.get("project") or "")
                in {alpha["id"], beta["id"]}
                or (
                    frame.get("event") == "idle"
                    and str(frame.get("project") or "") == ""
                )
            )
            and isinstance(frame.get("release"), str)
            and isinstance(frame.get("task"), str)
            and isinstance(frame.get("stage"), str)
            and bool(frame.get("event"))
            for frame in events
        )
        both_projects_reported = all(
            any(
                frame.get("event") != "snapshot"
                and frame.get("project") == project_id
                for frame in events
            )
            for project_id in (alpha["id"], beta["id"])
        )
        running_before_completed = False
        for index, frame in enumerate(events):
            if frame.get("event") != "activity":
                continue
            activity_id = str(frame.get("id") or "")
            if frame.get("state") != "running" or not activity_id:
                continue
            for later_index in range(index + 1, len(events)):
                later = events[later_index]
                if (
                    later.get("event") == "activity"
                    and str(later.get("id") or "") == activity_id
                    and later.get("state") == "completed"
                ):
                    running_before_completed = True
                    break
            if running_before_completed:
                break
        beta_first_run = _activity_index(
            events, beta["id"], BETA_HELD_SAY, "running"
        )
        beta_first_done = _activity_index(
            events, beta["id"], BETA_HELD_SAY, "completed"
        )
        beta_second_run = _activity_index(
            events, beta["id"], BETA_SECOND_SAY, "running"
        )
        beta_second_done = _activity_index(
            events, beta["id"], BETA_SECOND_SAY, "completed"
        )
        observed["operations"]["beta_serial_ordered"] = (
            -1
            not in (
                beta_first_run,
                beta_first_done,
                beta_second_run,
                beta_second_done,
            )
            and beta_first_run
            < beta_first_done
            < beta_second_run
            < beta_second_done
        )
        alpha_run = _activity_index(
            events, alpha["id"], ALPHA_HELD_SAY, "running"
        )
        alpha_done_event = _activity_index(
            events, alpha["id"], ALPHA_HELD_SAY, "completed"
        )
        observed["events"] = {
            "ack_subscribed": str(ack.get("type") or "") == "subscribed"
            and str(ack.get("operation") or "") == "subscribe",
            "client_frames": subscription.connection.sent,
            "single_subscription": subscription.connection.sent == 1,
            "snapshot_first_for_both": snapshot_first,
            "all_attributed": attributed,
            "both_projects_reported": both_projects_reported,
            "running_before_completed": running_before_completed
            and 0 <= alpha_run < alpha_done_event,
        }
        observed["provider"] = {
            "no_unexpected": not bridge.unhandled
            and not task_bridge.unexpected,
            "no_failures": not bridge.failures,
            "expected_coding_calls": (
                task_bridge.calls.get(alpha_tag) == 3
                and task_bridge.calls.get(beta_tag) == 3
            ),
        }

        facts = parallel_projects_facts(observed)
        missing = [name for name, held in facts.items() if not held]
        detail = "not holding: " + "; ".join(missing) if missing else ""
        if missing:
            detail += (
                f"; held project alpha was running its command: "
                f"{observed['alpha_command_held']}; other project beta "
                f"completed while alpha was held: "
                f"{observed['beta_done_while_alpha_held']}"
            )
            detail += "; observed: " + json.dumps(
                observed, ensure_ascii=False, default=str
            )
        checks = [
            (
                "two projects work at the same time in one daemon while the "
                "held command and the preserved guarantees hold",
                all(facts.values()),
                detail,
            )
        ]
        signature = {"facts": {key: bool(value) for key, value in facts.items()}}
        return _result(checks, signature, state.reset_seconds)
    finally:
        for gate in (alpha_gate, beta_gate):
            if gate is not None:
                try:
                    gate.parent.mkdir(parents=True, exist_ok=True)
                    gate.write_text("release\n", encoding="utf-8")
                except OSError:
                    pass
        alpha_say_release.set()
        beta_say_release.set()
        if subscription is not None:
            subscription.close()
        for connection in connections:
            connection.close()
        state.close()


def _current_owner_message(prompt: str) -> str:
    marker = "New message:\n"
    index = prompt.rfind(marker)
    if index < 0:
        return prompt
    return prompt[index + len(marker):]


def _listing_holds(
    listing: Mapping[str, Any],
    expected_count: int,
    *,
    forms: bool,
) -> bool:
    return (
        listing["ok"]
        and listing["count"] == expected_count
        and listing["order"]
        and listing["documented"]
        and listing["project"]
        and (listing["forms"] if forms else True)
    )


def parallel_questions_facts(observed: Mapping[str, Any]) -> dict[str, bool]:
    answers = observed["answers"]
    continuation = observed["continuation"]
    return {
        "owner questions of every supported form reach the addressed "
        "project while the other project's work runs": (
            observed["plan_a_names_question"]
            and observed["plan_b_names_question"]
            and observed["plan_c_names_first_question"]
            and _listing_holds(observed["listing_a"], 1, forms=True)
            and _listing_holds(observed["listing_b"], 1, forms=True)
            and _listing_holds(observed["listing_c"], 2, forms=True)
            and observed["beta_running_through_questions"]
        ),
        "the recorded answers are applied and the agent continues with them "
        "while the other project's work continues undisturbed": (
            answers["multi_select_choices"]
            and answers["multi_select_text"]
            and answers["single_select"]
            and answers["ordered_list_answers"]
            and continuation["a_ok"]
            and continuation["b_ok"]
            and continuation["c_ok"]
            and continuation["prompt_a"]
            and continuation["prompt_b"]
            and continuation["prompt_c"]
            and observed["beta_done_after_release"]
        ),
    }


def _parallel_questions_case() -> tuple[dict[str, Any], float]:
    state = ScenarioState("parallel_invariants_questions")
    beta_gate: Path | None = None
    observed: dict[str, Any] = {}
    try:
        state.start_daemon(paused=True)
        alpha = state.add_adopted_project("alpha", "The first local tool.")
        beta = state.add_adopted_project("beta", "The second local tool.")
        beta_tag = "BETA-INVARIANTS-QUESTIONS"
        beta_task = "T-BETA-INVARIANTS-QUESTIONS"
        state.add_pending_task(
            beta,
            beta_task,
            f"{beta_tag} held work",
            "Deliver the beta feature.",
        )
        gates = state.home / "gates"
        gates.mkdir(parents=True, exist_ok=True)
        beta_started = gates / "questions-beta-started"
        beta_gate = gates / "questions-beta-release"
        projects = {
            beta_tag: {
                "actions": [
                    {
                        "action": "run",
                        "command": _long_command(beta_started, beta_gate),
                        "reason": "run the held command",
                    },
                    _write_action("beta_questions_feature.py", beta_tag),
                    _done_action("beta_questions_feature.py", beta_tag),
                ]
            }
        }
        responder = QuestionsResponder()
        responder.plan_repos = alpha["repo_ids"][0]

        def extra(
            role: str,
            system: str,
            prompt: str,
            messages: list[Any],
        ) -> Answer | None:
            if role in {"product", "planner", "spec", "sizing", "gate"}:
                return responder(role, system, prompt, messages)
            return None

        task_bridge = TaskWorkBridge(projects, extra=extra)
        bridge = state.start_bridge(task_bridge.answer)
        resumed = state.client.call(
            "resume", {"session": "local"}, timeout=20.0
        )
        if not (resumed.ok and resumed.payload.get("paused") is False):
            raise AssertionError(
                f"the daemon could not resume: {resumed.result}"
            )
        client = state.client
        if not _wait_until(lambda: beta_started.exists(), 60.0):
            raise AssertionError(
                "the other project's held work never started"
            )

        def plan(goal: str) -> Exchange | None:
            return _bounded_call(
                client,
                "plan",
                {"project": alpha["id"], "goal": goal, "dry_run": True},
                timeout=90.0,
            )

        def listing() -> tuple[Exchange | None, list[dict[str, Any]]]:
            call = _bounded_call(client, "questions", timeout=20.0)
            items = (
                call.payload.get("questions") if call is not None else None
            )
            return call, [
                item
                for item in (items if isinstance(items, list) else [])
                if isinstance(item, dict)
            ]

        def listing_facts(
            call: Exchange | None,
            questions: list[dict[str, Any]],
            expected_order: list[str],
            expected_multi: list[bool],
        ) -> dict[str, Any]:
            order = [str(item.get("prompt") or "") for item in questions]
            return {
                "ok": bool(call and call.ok),
                "count": len(questions),
                "order": order == expected_order,
                "forms": [
                    bool(item.get("multi_select")) for item in questions
                ]
                == expected_multi,
                "documented": len(questions) == len(expected_order)
                and all(_question_documented(item) for item in questions),
                "project": bool(questions)
                and all(
                    isinstance(item.get("project"), dict)
                    and str(item["project"].get("id") or "")
                    == alpha["id"]
                    for item in questions
                ),
            }

        def answer(
            question_id: str, *, options=None, text=None
        ) -> Exchange | None:
            params: dict[str, Any] = {
                "project": alpha["id"],
                "question_id": question_id,
            }
            if options is not None:
                params["options"] = list(options)
            if text is not None:
                params["text"] = text
            return _bounded_call(client, "answer", params, timeout=30.0)

        def choices(decision: Mapping[str, Any]) -> list[str]:
            return [
                str(item.get("label") or "")
                for item in (decision.get("choices") or [])
                if isinstance(item, dict)
            ]

        first = plan(GOAL_A)
        observed["plan_a_names_question"] = bool(
            first
            and not first.ok
            and first.code == "operation_failed"
            and QUESTION_A in str(first.error.get("message") or "")
        )
        call_a, listing_a = listing()
        observed["listing_a"] = listing_facts(
            call_a, listing_a, [QUESTION_A], [True]
        )
        question_a = str(listing_a[0].get("id") or "") if listing_a else ""
        answer_a = answer(
            question_a, options=CHOSEN_A, text=FREE_TEXT_A
        )
        decision_a = (
            answer_a.payload.get("decision") if answer_a else {}
        ) or {}
        recorded_a = (
            answer_a.payload.get("question") if answer_a else {}
        ) or {}

        second = plan(GOAL_B)
        observed["plan_b_names_question"] = bool(
            second
            and not second.ok
            and second.code == "operation_failed"
            and QUESTION_B in str(second.error.get("message") or "")
        )
        call_b, listing_b = listing()
        observed["listing_b"] = listing_facts(
            call_b, listing_b, [QUESTION_B], [False]
        )
        question_b = str(listing_b[0].get("id") or "") if listing_b else ""
        answer_b = answer(question_b, options=CHOSEN_B)
        decision_b = (
            answer_b.payload.get("decision") if answer_b else {}
        ) or {}
        recorded_b = (
            answer_b.payload.get("question") if answer_b else {}
        ) or {}

        third = plan(GOAL_C)
        observed["plan_c_names_first_question"] = bool(
            third
            and not third.ok
            and third.code == "operation_failed"
            and QUESTION_C1 in str(third.error.get("message") or "")
        )
        call_c, listing_c = listing()
        observed["listing_c"] = listing_facts(
            call_c,
            listing_c,
            [QUESTION_C1, QUESTION_C2],
            [False, True],
        )
        by_prompt = {
            str(item.get("prompt") or ""): item for item in listing_c
        }
        answer_c1 = answer(
            str(by_prompt.get(QUESTION_C1, {}).get("id") or ""),
            options=CHOSEN_C1,
        )
        decision_c1 = (
            answer_c1.payload.get("decision") if answer_c1 else {}
        ) or {}
        recorded_c1 = (
            answer_c1.payload.get("question") if answer_c1 else {}
        ) or {}
        answer_c2 = answer(
            str(by_prompt.get(QUESTION_C2, {}).get("id") or ""),
            options=CHOSEN_C2,
        )
        decision_c2 = (
            answer_c2.payload.get("decision") if answer_c2 else {}
        ) or {}
        recorded_c2 = (
            answer_c2.payload.get("question") if answer_c2 else {}
        ) or {}

        observed["answers"] = {
            "multi_select_choices": bool(
                answer_a
                and answer_a.ok
                and str(recorded_a.get("status") or "") == "answered"
                and choices(decision_a) == CHOSEN_A
            ),
            "multi_select_text": (
                decision_a.get("text") == FREE_TEXT_A
                and bool(decision_a.get("own_text"))
            ),
            "single_select": bool(
                answer_b
                and answer_b.ok
                and str(recorded_b.get("status") or "") == "answered"
                and choices(decision_b) == CHOSEN_B
            ),
            "ordered_list_answers": bool(
                answer_c1
                and answer_c1.ok
                and answer_c2
                and answer_c2.ok
                and str(recorded_c1.get("status") or "") == "answered"
                and str(recorded_c2.get("status") or "") == "answered"
                and choices(decision_c1) == CHOSEN_C1
                and choices(decision_c2) == CHOSEN_C2
            ),
        }

        def continuation(goal: str) -> tuple[Exchange | None, str]:
            before = len(bridge.prompts_for("planner"))
            result = plan(goal)
            prompts = bridge.prompts_for("planner")
            prompt = prompts[-1] if len(prompts) > before else ""
            return result, prompt

        continuation_a, prompt_a = continuation(GOAL_A)
        continuation_b, prompt_b = continuation(GOAL_B)
        continuation_c, prompt_c = continuation(GOAL_C)

        def continued(result: Exchange | None) -> bool:
            if result is None or not result.ok:
                return False
            plan_payload = result.payload.get("plan") or {}
            tasks_value = plan_payload.get("tasks")
            return (
                str(result.payload.get("kind") or "") == "plan"
                and bool(str(plan_payload.get("id") or ""))
                and plan_payload.get("paused") is not True
                and isinstance(tasks_value, list)
                and bool(tasks_value)
            )

        observed["continuation"] = {
            "a_ok": continued(continuation_a),
            "b_ok": continued(continuation_b),
            "c_ok": continued(continuation_c),
            "prompt_a": all(label in prompt_a for label in CHOSEN_A)
            and FREE_TEXT_A in prompt_a,
            "prompt_b": CHOSEN_B[0] in prompt_b,
            "prompt_c": all(
                label in prompt_c for label in CHOSEN_C1 + CHOSEN_C2
            ),
        }
        observed["beta_running_through_questions"] = (
            beta_started.exists()
            and not beta_gate.exists()
            and _task_status(client, beta["id"], beta_task) == "running"
        )
        beta_gate.write_text("release\n", encoding="utf-8")
        observed["beta_done_after_release"] = _wait_until(
            lambda: _task_status(client, beta["id"], beta_task) == "done",
            120.0,
        )
        observed["provider_clean"] = (
            not bridge.unhandled
            and not bridge.failures
            and not task_bridge.unexpected
            and task_bridge.calls.get(beta_tag) == 3
        )
    finally:
        if beta_gate is not None:
            try:
                beta_gate.parent.mkdir(parents=True, exist_ok=True)
                beta_gate.write_text("release\n", encoding="utf-8")
            except OSError:
                pass
        state.close()
    return observed, state.reset_seconds


def parallel_interruption_facts(
    observed: Mapping[str, Any],
) -> dict[str, bool]:
    return {
        "an in-flight request in one project is interrupted and the part "
        "already delivered is recorded": (
            observed["partial_arrived"]
            and observed["in_flight"]
            and observed["interrupt_ok"]
            and observed["interrupt_project_matches"]
            and observed["say_interrupted"]
            and observed["partial_text_matches"]
            and observed["no_further_text"]
            and observed["history_recorded"]
            and observed["next_say_ok"]
            and observed["partial_in_next_prompt"]
        ),
        "the interruption leaves the other project's work undisturbed to its "
        "own outcome": (
            observed["beta_running_untouched"]
            and observed["beta_done_after"]
            and observed["daemon_alive"]
        ),
    }


def _parallel_interruption_case() -> tuple[dict[str, Any], float]:
    state = ScenarioState("parallel_invariants_interruption")
    beta_gate: Path | None = None
    hold = threading.Event()
    connection: Connection | None = None
    observed: dict[str, Any] = {}
    try:
        state.start_daemon(paused=True)
        alpha = state.add_adopted_project("alpha", "The first local tool.")
        beta = state.add_adopted_project("beta", "The second local tool.")
        beta_tag = "BETA-INVARIANTS-INTERRUPT"
        beta_task = "T-BETA-INVARIANTS-INTERRUPT"
        state.add_pending_task(
            beta,
            beta_task,
            f"{beta_tag} held work",
            "Deliver the beta feature.",
        )
        gates = state.home / "gates"
        gates.mkdir(parents=True, exist_ok=True)
        beta_started = gates / "interrupt-beta-started"
        beta_gate = gates / "interrupt-beta-release"
        projects = {
            beta_tag: {
                "actions": [
                    {
                        "action": "run",
                        "command": _long_command(beta_started, beta_gate),
                        "reason": "run the held command",
                    },
                    _write_action("beta_interrupt_feature.py", beta_tag),
                    _done_action("beta_interrupt_feature.py", beta_tag),
                ]
            }
        }

        def extra(
            role: str,
            system: str,
            prompt: str,
            messages: list[Any],
        ) -> Answer | None:
            if role == "classify":
                return Answer(
                    json.dumps({"kind": "question", "reason": "a question"})
                )
            if role == "agent":
                message = _current_owner_message(prompt)
                if INTERRUPT_MESSAGE in message:
                    return Answer(
                        json.dumps(
                            {"kind": "answer", "reply": INTERRUPT_TEXT},
                            ensure_ascii=False,
                        ),
                        parts=list(INTERRUPT_PARTS),
                        hold=hold,
                        hold_seconds=120.0,
                    )
                if AFTER_MESSAGE in message:
                    return Answer(
                        json.dumps(
                            {"kind": "answer", "reply": AFTER_ANSWER},
                            ensure_ascii=False,
                        )
                    )
                return Answer(
                    json.dumps({"kind": "answer", "reply": "noted"})
                )
            return None

        task_bridge = TaskWorkBridge(projects, extra=extra)
        bridge = state.start_bridge(task_bridge.answer)
        resumed = state.client.call(
            "resume", {"session": "local"}, timeout=20.0
        )
        if not (resumed.ok and resumed.payload.get("paused") is False):
            raise AssertionError(
                f"the daemon could not resume: {resumed.result}"
            )
        client = state.client
        if not _wait_until(lambda: beta_started.exists(), 60.0):
            raise AssertionError(
                "the other project's held work never started"
            )
        connection = Connection(client, "say-interrupt")
        connection.send(
            client._frame(
                "say",
                {
                    "text": INTERRUPT_MESSAGE,
                    "project": alpha["id"],
                    "actor": "owner",
                },
                "say-parallel-interrupt-1",
                API_VERSION,
                None,
            )
        )
        connection.start()
        found = connection.wait(
            lambda frame: _text_progress(frame) is not None,
            timeout=30.0,
        )
        first = _text_progress(found[2]) if found is not None else None
        partial_arrived = first is not None
        in_flight = connection.result_frame is None
        interrupt = _bounded_call(
            client,
            "interrupt",
            {
                "request_id": "say-parallel-interrupt-1",
                "project": alpha["id"],
            },
            timeout=60.0,
        )
        interrupt_payload = (
            interrupt.payload if interrupt is not None else {}
        )
        say_result = connection.wait_result(timeout=60.0)
        output = connection.output_text()
        hold.set()
        say_payload = (
            say_result.get("result")
            if isinstance(say_result.get("result"), dict)
            else {}
        )
        say_error = (
            say_result.get("error")
            if isinstance(say_result.get("error"), dict)
            else {}
        )
        text_events = [
            item for item in _text_events(output) if item.get("kind") == "text"
        ]
        delivered = "".join(
            str(item.get("text") or "") for item in text_events
        )
        result_frames = [
            seq
            for seq, frame in connection.frames
            if frame.get("type") == "result"
        ]
        output_seqs = [
            seq
            for seq, frame in connection.frames
            if frame.get("type") == "output"
        ]
        result_seq = result_frames[0] if result_frames else 0
        observed["partial_arrived"] = partial_arrived
        observed["in_flight"] = in_flight
        observed["interrupt_ok"] = bool(
            interrupt
            and interrupt.ok
            and str(interrupt_payload.get("kind") or "") == "interrupt"
            and interrupt_payload.get("request_id")
            == "say-parallel-interrupt-1"
            and interrupt_payload.get("interrupted") is True
        )
        observed["interrupt_project_matches"] = _project_matches(
            interrupt_payload.get("project"), alpha
        )
        observed["say_interrupted"] = bool(
            not say_result.get("ok")
            and str(say_error.get("code") or "") == "interrupted"
            and say_payload.get("kind") == "interrupted"
            and say_payload.get("interrupted") is True
        )
        observed["partial_text_matches"] = (
            INTERRUPT_PARTIAL in delivered
            and say_payload.get("text") == INTERRUPT_PARTIAL
        )
        observed["no_further_text"] = (
            "never delivered" not in output
            and (not output_seqs or max(output_seqs) < result_seq)
        )
        used = _bounded_call(
            client,
            "use",
            {"project": alpha["id"], "session": "local"},
            timeout=20.0,
        )
        history = _bounded_call(
            client, "history", {"session": "local"}, timeout=20.0
        )
        turns = (
            history.payload.get("history") if history is not None else None
        )
        history_items = turns if isinstance(turns, list) else []
        interrupted_turn = next(
            (
                turn
                for turn in history_items
                if turn.get("role") == "assistant"
                and turn.get("interrupted")
            ),
            {},
        )
        observed["history_recorded"] = bool(
            used and used.ok and bool(interrupted_turn)
        ) and str(interrupted_turn.get("text") or "") == INTERRUPT_PARTIAL
        next_say = _bounded_call(
            client,
            "say",
            {
                "text": AFTER_MESSAGE,
                "project": alpha["id"],
                "actor": "owner",
            },
            timeout=60.0,
        )
        observed["next_say_ok"] = bool(
            next_say
            and next_say.ok
            and str(next_say.payload.get("kind") or "") == "answer"
            and next_say.payload.get("text") == AFTER_ANSWER
        )
        agent_prompts = bridge.prompts_for("agent")
        observed["partial_in_next_prompt"] = any(
            INTERRUPT_PARTIAL in prompt for prompt in agent_prompts
        )
        observed["beta_running_untouched"] = (
            beta_started.exists()
            and not beta_gate.exists()
            and _task_status(client, beta["id"], beta_task) == "running"
        )
        beta_gate.write_text("release\n", encoding="utf-8")
        observed["beta_done_after"] = _wait_until(
            lambda: _task_status(client, beta["id"], beta_task) == "done",
            120.0,
        )
        status = state.lifecycle.status()
        observed["daemon_alive"] = (
            bool(status["running"])
            and status["pid"] == state.pid
            and not bridge.unhandled
            and not bridge.failures
            and not task_bridge.unexpected
            and task_bridge.calls.get(beta_tag) == 3
        )
    finally:
        hold.set()
        if beta_gate is not None:
            try:
                beta_gate.parent.mkdir(parents=True, exist_ok=True)
                beta_gate.write_text("release\n", encoding="utf-8")
            except OSError:
                pass
        if connection is not None:
            connection.close()
        state.close()
    return observed, state.reset_seconds


def parallel_preemption_facts(
    observed: Mapping[str, Any],
) -> dict[str, bool]:
    return {
        "an owner message preempts background work in its own project after "
        "one completed step and the task resumes from the step it reached": (
            observed["alpha_command_started"]
            and observed["alpha_message_held_while_step_ran"]
            and observed["message_handled_between_steps"]
            and observed["message_result_ok"]
            and observed["completed_step_recorded"]
            and observed["alpha_resumed_to_done"]
            and observed["alpha_expected_steps"]
        ),
        "the owner message leaves the other project's work undisturbed to its "
        "own outcome": (
            observed["beta_held_through_alpha_preemption"]
            and observed["beta_done_after"]
            and observed["daemon_alive"]
        ),
    }


def _parallel_preemption_case() -> tuple[dict[str, Any], float]:
    state = ScenarioState("parallel_invariants_preemption")
    alpha_gate: Path | None = None
    beta_gate: Path | None = None
    observed: dict[str, Any] = {}
    connection: Connection | None = None
    try:
        state.start_daemon(paused=True)
        alpha = state.add_adopted_project("alpha", "The first local tool.")
        beta = state.add_adopted_project("beta", "The second local tool.")
        alpha_tag = "ALPHA-INVARIANTS-PREEMPT"
        beta_tag = "BETA-INVARIANTS-PREEMPT"
        alpha_task = "T-ALPHA-INVARIANTS-PREEMPT"
        beta_task = "T-BETA-INVARIANTS-PREEMPT"
        state.add_pending_task(
            alpha,
            alpha_task,
            f"{alpha_tag} held work",
            "Deliver the alpha feature.",
        )
        state.add_pending_task(
            beta,
            beta_task,
            f"{beta_tag} held work",
            "Deliver the beta feature.",
        )
        gates = state.home / "gates"
        gates.mkdir(parents=True, exist_ok=True)
        alpha_started = gates / "preempt-alpha-started"
        alpha_gate = gates / "preempt-alpha-release"
        beta_started = gates / "preempt-beta-started"
        beta_gate = gates / "preempt-beta-release"
        projects = {
            alpha_tag: {
                "actions": [
                    {
                        "action": "run",
                        "command": _long_command(alpha_started, alpha_gate),
                        "reason": "run the held command",
                    },
                    _write_action("alpha_preempt_feature.py", alpha_tag),
                    _done_action("alpha_preempt_feature.py", alpha_tag),
                ]
            },
            beta_tag: {
                "actions": [
                    {
                        "action": "run",
                        "command": _long_command(beta_started, beta_gate),
                        "reason": "run the held command",
                    },
                    _write_action("beta_preempt_feature.py", beta_tag),
                    _done_action("beta_preempt_feature.py", beta_tag),
                ]
            },
        }
        task_bridge = TaskWorkBridge(projects)

        def record(role: str, tag: str) -> None:
            with task_bridge.lock:
                task_bridge.order.append((role, tag))

        def extra(
            role: str,
            system: str,
            prompt: str,
            messages: list[Any],
        ) -> Answer | None:
            if role == "classify":
                return Answer(
                    json.dumps({"kind": "question", "reason": "a question"})
                )
            if role == "agent":
                message = _current_owner_message(prompt)
                if PREEMPT_MESSAGE in message:
                    record("agent", "preempt")
                    return Answer(
                        json.dumps(
                            {"kind": "answer", "reply": PREEMPT_ANSWER},
                            ensure_ascii=False,
                        )
                    )
                record("agent", "other")
                return Answer(
                    json.dumps({"kind": "answer", "reply": "noted"})
                )
            return None

        task_bridge.extra = extra
        bridge = state.start_bridge(task_bridge.answer)
        resumed = state.client.call(
            "resume", {"session": "local"}, timeout=20.0
        )
        if not (resumed.ok and resumed.payload.get("paused") is False):
            raise AssertionError(
                f"the daemon could not resume: {resumed.result}"
            )
        client = state.client
        both_started = _wait_until(
            lambda: alpha_started.exists() and beta_started.exists(),
            90.0,
        )
        observed["alpha_command_started"] = (
            both_started and alpha_started.exists()
        )
        connection = Connection(client, "say-preempt")
        connection.send(
            client._frame(
                "say",
                {
                    "text": PREEMPT_MESSAGE,
                    "project": alpha["id"],
                    "actor": "owner",
                },
                "say-preempt-alpha-1",
                API_VERSION,
                None,
            )
        )
        connection.start()
        _bounded_call(client, "projects", timeout=20.0)
        _bounded_call(
            client,
            "status",
            {"project": alpha["id"]},
            timeout=20.0,
        )
        _bounded_call(client, "projects", timeout=20.0)
        observed["alpha_message_held_while_step_ran"] = (
            connection.result_frame is None
            and alpha_started.exists()
            and not alpha_gate.exists()
        )
        alpha_gate.write_text("release\n", encoding="utf-8")
        say_result = connection.wait_result(timeout=120.0)
        say_payload = (
            say_result.get("result")
            if isinstance(say_result.get("result"), dict)
            else {}
        )
        observed["message_result_ok"] = bool(
            say_result.get("ok")
            and str(say_payload.get("kind") or "") == "answer"
            and say_payload.get("text") == PREEMPT_ANSWER
        )
        alpha_done = _wait_until(
            lambda: _task_status(client, alpha["id"], alpha_task) == "done",
            120.0,
        )
        observed["alpha_resumed_to_done"] = alpha_done
        with task_bridge.lock:
            order = list(task_bridge.order)
        alpha_sequence = [
            (role, tag)
            for role, tag in order
            if (role == "coding" and tag == alpha_tag)
            or (role == "agent" and tag == "preempt")
        ]
        observed["message_handled_between_steps"] = alpha_sequence == [
            ("coding", alpha_tag),
            ("agent", "preempt"),
            ("coding", alpha_tag),
            ("coding", alpha_tag),
        ]
        observed["alpha_expected_steps"] = (
            task_bridge.calls.get(alpha_tag) == 3
        )
        transcript_path = transcripts.transcript_path(
            alpha["layout"], alpha_task
        )
        entries: list[dict[str, Any]] = []
        if transcript_path.is_file():
            for line in transcript_path.read_text(
                encoding="utf-8"
            ).splitlines():
                if not line.strip():
                    continue
                try:
                    item = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if isinstance(item, dict):
                    entries.append(item)
        run_entry = entries[0] if entries else {}
        write_entry = next(
            (
                item
                for item in entries
                if str(item.get("action") or "") == "write_file"
            ),
            {},
        )
        observed["completed_step_recorded"] = (
            str(run_entry.get("action") or "") == "run"
            and "the held command finished"
            in str(run_entry.get("observation") or "")
            and bool(run_entry.get("command"))
            and bool(write_entry)
        )
        observed["beta_held_through_alpha_preemption"] = (
            beta_started.exists()
            and not beta_gate.exists()
            and _task_status(client, beta["id"], beta_task) == "running"
        )
        beta_gate.write_text("release\n", encoding="utf-8")
        beta_done = _wait_until(
            lambda: _task_status(client, beta["id"], beta_task) == "done",
            120.0,
        )
        observed["beta_done_after"] = beta_done
        status = state.lifecycle.status()
        observed["daemon_alive"] = (
            bool(status["running"])
            and status["pid"] == state.pid
            and not bridge.unhandled
            and not bridge.failures
            and not task_bridge.unexpected
            and task_bridge.calls.get(beta_tag) == 3
        )
    finally:
        for gate in (alpha_gate, beta_gate):
            if gate is not None:
                try:
                    gate.parent.mkdir(parents=True, exist_ok=True)
                    gate.write_text("release\n", encoding="utf-8")
                except OSError:
                    pass
        if connection is not None:
            connection.close()
        state.close()
    return observed, state.reset_seconds


def parallel_invariants_facts(observed: Mapping[str, Any]) -> dict[str, bool]:
    merged: dict[str, bool] = {}
    merged.update(parallel_questions_facts(observed["questions"]))
    merged.update(parallel_interruption_facts(observed["interruption"]))
    merged.update(parallel_preemption_facts(observed["preemption"]))
    return merged


def scenario_parallel_invariants() -> dict[str, Any]:
    questions, questions_reset = _parallel_questions_case()
    interruption, interruption_reset = _parallel_interruption_case()
    preemption, preemption_reset = _parallel_preemption_case()
    observed = {
        "questions": questions,
        "interruption": interruption,
        "preemption": preemption,
    }
    groups = (
        (
            "owner questions of every supported form, their recorded answers "
            "and the continuation hold under concurrent project work",
            parallel_questions_facts(questions),
        ),
        (
            "an in-flight request is interrupted with the part already "
            "delivered recorded while the other project continues",
            parallel_interruption_facts(interruption),
        ),
        (
            "an owner message preempts background work after one completed "
            "step in its own project while the other project continues",
            parallel_preemption_facts(preemption),
        ),
    )
    checks: list[tuple[str, bool, str]] = []
    for name, facts in groups:
        missing = [key for key, held in facts.items() if not held]
        detail = "not holding: " + "; ".join(missing) if missing else ""
        if missing:
            detail += "; observed: " + json.dumps(
                facts, ensure_ascii=False, default=str
            )
        checks.append((name, all(facts.values()), detail))
    provider_clean = bool(
        questions.get("provider_clean")
        and interruption.get("daemon_alive")
        and preemption.get("daemon_alive")
    )
    checks.append(
        (
            "the deterministic provider answered every expected model role",
            provider_clean,
            "" if provider_clean else "not holding: the provider answered an unexpected role or step",
        )
    )
    facts = parallel_invariants_facts(observed)
    signature = {"facts": {key: bool(value) for key, value in facts.items()}}
    return _result(
        checks,
        signature,
        questions_reset + interruption_reset + preemption_reset,
    )


# ------------------------------------------------- SQLite version refusal gate

def _sqlite_checker() -> Any:
    path = ROOT / "environment" / "sqlite_version.py"
    name = "forgel_e2e_sqlite_version"
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def _sqlite_library_files(directory: Path) -> list[Path]:
    """The SQLite shared libraries present in one stack directory."""

    if not directory.is_dir():
        return []
    found: list[Path] = []
    for pattern in ("libsqlite3.so*", "libsqlite3*.dylib"):
        found.extend(sorted(directory.glob(pattern)))
    return sorted(set(found))


def _sqlite_old_library_dir() -> Path:
    """The declared stack directory that carries the genuinely older library."""

    for candidate in (SQLITE_OLD_LIB_DIR, SQLITE_OLD_LOCAL_LIB_DIR):
        if _sqlite_library_files(candidate):
            return candidate
    return SQLITE_OLD_LIB_DIR


def _sqlite_stack_ready(checker: Any, directory: Path) -> bool:
    """Whether one stack directory really loads the pinned older release."""

    if not _sqlite_library_files(directory):
        return False
    loaded = _sqlite_probe(
        _library_environment(dict(os.environ), directory), ROOT
    )
    return (
        bool(loaded)
        and loaded == str(checker.OLD_VERSION)
        and _below_minimum(checker, loaded)
    )


def _prepare_sqlite_stack() -> Path:
    """Make the declared end-to-end stack carry the older SQLite library.

    The environment image already carries it. On a local host the gate's stack
    build compiles the same pinned older release from its real source with the
    stack build script before any scenario runs, and reuses the built library
    on later runs without downloading or building again. A stack build that
    cannot complete leaves the library absent, so the scenario reports the
    missing capability as red instead of passing or skipping.
    """

    checker = _sqlite_checker()
    for candidate in (SQLITE_OLD_LIB_DIR, SQLITE_OLD_LOCAL_LIB_DIR):
        if _sqlite_stack_ready(checker, candidate):
            return candidate
    try:
        environment = dict(os.environ)
        environment["PYTHON"] = sys.executable
        completed = subprocess.run(
            [
                "sh",
                str(ROOT / "environment" / "build_sqlite.sh"),
                "old",
                str(SQLITE_OLD_LOCAL_ROOT),
            ],
            cwd=str(ROOT),
            env=environment,
            capture_output=True,
            text=True,
            timeout=900,
            check=False,
        )
        SQLITE_OLD_LOCAL_ROOT.mkdir(parents=True, exist_ok=True)
        (SQLITE_OLD_LOCAL_ROOT / "build.log").write_text(
            (completed.stdout or "") + (completed.stderr or ""),
            encoding="utf-8",
        )
    except Exception as exc:  # noqa: BLE001 - reported as the scenario's red
        print(
            "the declared end-to-end SQLite stack build did not complete: "
            f"{type(exc).__name__}: {exc}"
        )
    return _sqlite_old_library_dir()


def _library_environment(
    base: Mapping[str, str], directory: Path
) -> dict[str, str]:
    environment = dict(base)
    prefix = str(directory)
    for name in ("LD_LIBRARY_PATH", "DYLD_LIBRARY_PATH"):
        current = environment.get(name, "")
        environment[name] = prefix + (
            os.pathsep + current if current else ""
        )
    return environment


def _sqlite_probe(environment: Mapping[str, str], cwd: Path) -> str:
    completed = subprocess.run(
        [
            sys.executable,
            "-c",
            "import sqlite3; print(sqlite3.sqlite_version)",
        ],
        cwd=str(cwd),
        env=dict(environment),
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    if completed.returncode != 0:
        return ""
    return (completed.stdout or "").strip()


def _version_supplied(
    environment: Mapping[str, str], old_version: str, minimum: str
) -> bool:
    for key, value in environment.items():
        upper = key.upper()
        if "SQLITE" in upper or (
            upper.startswith("FORGEL_")
            and ("VERSION" in upper or "FOUND" in upper or "REPORTED" in upper)
        ):
            return True
        text = str(value)
        if old_version and old_version in text:
            return True
        if minimum and minimum in text:
            return True
    return False


def _engine_from_repository(environment: Mapping[str, str]) -> bool:
    entries = str(environment.get("PYTHONPATH", "")).split(os.pathsep)
    return bool(
        entries
        and entries[0] == str(ROOT / "src")
        and (ROOT / "src" / "forgel" / "__init__.py").is_file()
    )


def _tree_state(root: Path) -> dict[str, str]:
    state: dict[str, str] = {}
    for path in sorted(root.rglob("*")):
        try:
            relative = path.relative_to(root).as_posix()
            if path.is_symlink():
                state[relative] = "symlink:" + os.readlink(path)
            elif path.is_file():
                state[relative] = hashlib.sha256(
                    path.read_bytes()
                ).hexdigest()
        except OSError:
            state[relative] = "unreadable"
    return state


def _doctor_sqlite_line(output: str) -> str:
    """The diagnostic line of the SQLite check, identified by its check name."""

    for line in output.splitlines():
        stripped = line.strip()
        if not stripped.startswith(("OK", "WARN")):
            continue
        remainder = stripped[4:].strip()
        label = remainder.split(None, 1)[0] if remainder else ""
        if label == "sqlite":
            return stripped
    return ""


def _instruction_present(output: str) -> bool:
    lowered = output.lower()
    return "install" in lowered and "upgrade" in lowered


def _below_minimum(checker: Any, version: str) -> bool:
    try:
        found = checker.parse_version(version)
        minimum = checker.parse_version(checker.MINIMUM_VERSION)
    except ValueError:
        return False
    return found < minimum


def _supported(checker: Any, version: str) -> bool:
    try:
        found = checker.parse_version(version)
        minimum = checker.parse_version(checker.MINIMUM_VERSION)
    except ValueError:
        return False
    return found >= minimum


def sqlite_refusal_facts(observed: Mapping[str, Any]) -> dict[str, bool]:
    stack = observed["stack"]
    start = observed["old_start"]
    diagnostic = observed["old_doctor"]
    compliant = observed["compliant"]
    return {
        "the declared end-to-end stack carries a real SQLite library below "
        "the required minimum at the pinned older version": (
            stack["old_library_present"]
            and stack["libsqlite3_present"]
            and stack["library_real"]
            and bool(stack["probe_loaded"])
            and stack["probe_below_minimum"]
            and stack["probe_matches_pinned_old"]
        ),
        "the unmodified engine start refuses the genuinely older library "
        "with the version it loaded, the required minimum and how to obtain "
        "a compliant library": (
            start["code"] != 0
            and start["names_found_version"]
            and start["names_loaded_version"]
            and start["names_minimum"]
            and start["names_instruction"]
        ),
        "the unmodified installation diagnostic refuses the same library "
        "with the same version, minimum and instruction": (
            diagnostic["code"] != 0
            and diagnostic["sqlite_warn"]
            and diagnostic["names_found_version"]
            and diagnostic["names_loaded_version"]
            and diagnostic["names_minimum"]
            and diagnostic["names_instruction"]
        ),
        "the version check reads the version its running process actually "
        "loaded and takes no supplied version value": (
            not start["supplied_version"]
            and not diagnostic["supplied_version"]
            and start["engine_from_repository"]
            and diagnostic["engine_from_repository"]
            and start["names_loaded_version"]
            and diagnostic["names_loaded_version"]
        ),
        "the refusal is clean: no daemon is left running and no project "
        "data is created or changed": (
            start["no_endpoint"]
            and start["no_daemon"]
            and start["project_data_unchanged"]
            and diagnostic["project_data_unchanged"]
        ),
        "with the compliant database library the engine starts, serves "
        "projects and the installation diagnostic reports the loaded "
        "version as passed": (
            compliant["loaded_supported"]
            and compliant["doctor_sqlite_ok"]
            and compliant["doctor_names_loaded"]
            and compliant["start_running"]
            and compliant["projects_ok"]
            and compliant["project_listed"]
            and compliant["stopped"]
            and compliant["no_daemon_after"]
            and compliant["no_endpoint_after"]
        ),
        "a subsequent start with the compliant library succeeds after the "
        "refusal": bool(compliant["after_refusal_start_succeeds"]),
    }


def scenario_sqlite_version_refusal() -> dict[str, Any]:
    state = ScenarioState("sqlite_version_refusal")
    try:
        checker = _sqlite_checker()
        observed: dict[str, Any] = {}
        stack_dir = _sqlite_old_library_dir()
        old_present = stack_dir.is_dir()
        library_files = _sqlite_library_files(stack_dir)
        libsqlite3_present = bool(library_files)
        library_real = False
        if libsqlite3_present:
            preferred = [
                item
                for item in library_files
                if item.name in {"libsqlite3.so.0", "libsqlite3.0.dylib"}
            ]
            candidate = preferred[0] if preferred else library_files[-1]
            try:
                resolved = candidate.resolve()
                head = resolved.read_bytes()[:4]
                library_real = resolved.is_file() and resolved.stat().st_size > 100_000 and (
                    head.startswith(b"\x7fELF")
                    or head[:2] in {b"\xcf\xfa", b"\xfe\xed", b"\xce\xfa"}
                )
            except OSError:
                library_real = False
        if not old_present or not libsqlite3_present:
            observed["stack"] = {
                "old_library_present": False,
                "libsqlite3_present": False,
                "library_real": False,
                "probe_loaded": "",
                "probe_below_minimum": False,
                "probe_matches_pinned_old": False,
                "pinned_old": str(checker.OLD_VERSION),
                "minimum": str(checker.MINIMUM_VERSION),
            }
            detail = (
                "missing capability: no genuinely older SQLite library is "
                f"present in the declared end-to-end stack at {stack_dir} "
                f"(image stack {SQLITE_OLD_LIB_DIR}, local stack build "
                f"{SQLITE_OLD_LOCAL_LIB_DIR}); the stack build must carry "
                f"the pinned older release below {checker.MINIMUM_VERSION}"
            )
            checks = [
                (
                    "the declared end-to-end stack carries a real SQLite "
                    "library below the required minimum at the pinned older "
                    "version",
                    False,
                    detail,
                )
            ]
            signature = {
                "facts": {
                    "the declared end-to-end stack carries a real SQLite "
                    "library below the required minimum at the pinned older "
                    "version": False
                }
            }
            return _result(checks, signature, state.reset_seconds)

        project = state.add_adopted_project(
            "alpha", "A small local tool for the version refusal."
        )
        project_task = state.add_pending_task(
            project,
            "T-ALPHA-SQLITE",
            "ALPHA-SQLITE-TASK delivery",
            "Deliver the alpha feature.",
        )
        state.ledger.close()
        base_environment = _engine_environment(state.home)
        old_environment = _library_environment(
            base_environment, stack_dir
        )
        old_loaded = _sqlite_probe(old_environment, state.home)
        old_probe_below = _below_minimum(checker, old_loaded)
        old_pinned = str(checker.OLD_VERSION)
        old_probe_matches = old_loaded == old_pinned
        observed["stack"] = {
            "old_library_present": True,
            "libsqlite3_present": libsqlite3_present,
            "library_real": library_real,
            "probe_loaded": old_loaded,
            "probe_below_minimum": old_probe_below,
            "probe_matches_pinned_old": old_probe_matches,
            "pinned_old": old_pinned,
            "minimum": str(checker.MINIMUM_VERSION),
        }
        before = _tree_state(state.home)
        start_command = [
            sys.executable,
            "-m",
            "forgel",
            "daemon",
            "--ensure",
            "--home",
            str(state.home),
        ]
        start = subprocess.run(
            start_command,
            cwd=str(state.home),
            env=old_environment,
            capture_output=True,
            text=True,
            timeout=90,
            check=False,
        )
        start_output = (start.stdout or "") + (start.stderr or "")
        record_path, token_path = _local_access_paths(state.home)
        after_start = _tree_state(state.home)
        start_no_endpoint = not record_path.exists() and not token_path.exists()
        status = state.lifecycle.status()
        if status["running"]:
            state.lifecycle.stop()
        observed["old_start"] = {
            "code": int(start.returncode),
            "output": start_output,
            "names_found_version": bool(old_loaded)
            and old_loaded in start_output,
            "names_loaded_version": bool(old_loaded)
            and old_loaded in start_output,
            "names_minimum": str(checker.MINIMUM_VERSION) in start_output,
            "names_instruction": _instruction_present(start_output),
            "no_endpoint": start_no_endpoint,
            "no_daemon": not bool(status["running"]),
            "project_data_unchanged": before == after_start,
            "supplied_version": _version_supplied(
                old_environment,
                old_pinned,
                str(checker.MINIMUM_VERSION),
            )
            or any(
                old_pinned in item
                or str(checker.MINIMUM_VERSION) in item
                for item in start_command
            ),
            "engine_from_repository": _engine_from_repository(
                old_environment
            ),
        }
        before_doctor = _tree_state(state.home)
        doctor_command = [
            sys.executable,
            "-m",
            "forgel",
            "doctor",
            "--home",
            str(state.home),
        ]
        doctor = subprocess.run(
            doctor_command,
            cwd=str(state.home),
            env=old_environment,
            capture_output=True,
            text=True,
            timeout=90,
            check=False,
        )
        doctor_output = (doctor.stdout or "") + (doctor.stderr or "")
        after_doctor = _tree_state(state.home)
        doctor_line = _doctor_sqlite_line(doctor_output)
        observed["old_doctor"] = {
            "code": int(doctor.returncode),
            "output": doctor_output,
            "sqlite_warn": doctor_line.startswith("WARN")
            and "sqlite" in doctor_line.lower(),
            "names_found_version": bool(old_loaded)
            and old_loaded in doctor_output,
            "names_loaded_version": bool(old_loaded)
            and old_loaded in doctor_line,
            "names_minimum": str(checker.MINIMUM_VERSION) in doctor_line,
            "names_instruction": _instruction_present(doctor_line),
            "project_data_unchanged": before_doctor == after_doctor,
            "supplied_version": _version_supplied(
                old_environment,
                old_pinned,
                str(checker.MINIMUM_VERSION),
            )
            or any(
                old_pinned in item
                or str(checker.MINIMUM_VERSION) in item
                for item in doctor_command
            ),
            "engine_from_repository": _engine_from_repository(
                old_environment
            ),
        }

        compliant_environment = dict(base_environment)
        compliant_loaded = _sqlite_probe(
            compliant_environment, state.home
        )
        compliant_doctor_home = state.home / "compliant-doctor-home"
        compliant_doctor_home.mkdir(parents=True, exist_ok=True)
        compliant_doctor_environment = dict(compliant_environment)
        compliant_doctor_environment["FORGEL_HOME"] = str(
            compliant_doctor_home
        )
        compliant_doctor = subprocess.run(
            [
                sys.executable,
                "-m",
                "forgel",
                "doctor",
                "--home",
                str(compliant_doctor_home),
            ],
            cwd=str(compliant_doctor_home),
            env=compliant_doctor_environment,
            capture_output=True,
            text=True,
            timeout=90,
            check=False,
        )
        compliant_doctor_output = (compliant_doctor.stdout or "") + (
            compliant_doctor.stderr or ""
        )
        compliant_doctor_line = _doctor_sqlite_line(compliant_doctor_output)
        start_info = state.lifecycle.ensure()
        start_running = bool(start_info.get("running"))
        state.pid = int(start_info.get("pid") or 0)
        projects_call = _bounded_call(
            state.client, "projects", timeout=30.0
        )
        list_items = (
            projects_call.payload.get("projects")
            if projects_call is not None
            else None
        )
        listed_ids = {
            str(item.get("id") or "")
            for item in (list_items if isinstance(list_items, list) else [])
            if isinstance(item, dict)
        }
        stop_info = state.lifecycle.stop()
        after_stop = state.lifecycle.status()
        observed["compliant"] = {
            "loaded": compliant_loaded,
            "loaded_supported": _supported(checker, compliant_loaded),
            "doctor_sqlite_ok": compliant_doctor_line.startswith("OK")
            and "sqlite" in compliant_doctor_line.lower(),
            "doctor_names_loaded": bool(compliant_loaded)
            and compliant_loaded in compliant_doctor_line,
            "start_running": start_running,
            "projects_ok": bool(
                projects_call
                and projects_call.ok
                and str(projects_call.payload.get("kind") or "")
                == "projects"
            ),
            "project_listed": project["id"] in listed_ids,
            "stopped": bool(stop_info.get("stopped")),
            "no_daemon_after": not bool(after_stop["running"]),
            "no_endpoint_after": not record_path.exists()
            and not token_path.exists(),
            "after_refusal_start_succeeds": (
                start_running
                and bool(projects_call and projects_call.ok)
                and project["id"] in listed_ids
            ),
        }
        observed["project_task"] = project_task.get("id")
        facts = sqlite_refusal_facts(observed)
        missing = [name for name, held in facts.items() if not held]
        detail = "not holding: " + "; ".join(missing) if missing else ""
        if missing:
            detail += "; observed: " + json.dumps(
                observed, ensure_ascii=False, default=str
            )
        checks = [
            (
                "the unmodified engine start and installation diagnostic "
                "refuse a genuinely older loaded SQLite library with a clear "
                "message, refuse cleanly, and accept the compliant library",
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
    "sdk_real_daemon": scenario_sdk_real_daemon,
    "parallel_projects": scenario_parallel_projects,
    "parallel_invariants": scenario_parallel_invariants,
    "sqlite_version_refusal": scenario_sqlite_version_refusal,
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
        if "sqlite_version_refusal" in selected:
            _prepare_sqlite_stack()
        checks, failure = _run_scenarios(selected)
    except Exception as exc:  # noqa: BLE001 - report the failure, never crash
        failure = f"{type(exc).__name__}: {exc}"
    return report(checks, failure=failure)


if __name__ == "__main__":
    raise SystemExit(main())
