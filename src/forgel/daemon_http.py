"""HTTP transport of the daemon client API and its automatic local access.

The daemon listens on one loopback HTTP interface. Every client request is an
HTTP request on that interface: an operation is one ``POST`` to its operation
resource, the live work-event stream is one ``GET`` on the event resource and
answer input for a running request is one ``POST`` on that request's input
resource. Replies are newline-delimited JSON frames over a close-delimited
HTTP response, so streamed output and events arrive as they happen.

Trusted same-machine access needs nothing configured by the owner. The engine
issues a per-user local credential and records the loopback interface of the
daemon for its engine home, both kept private to the current operating-system
user; a client running as that user reads them automatically. A listener that
is not private to the current user is never used.
"""

from __future__ import annotations

import hashlib
import hmac
import ipaddress
import json
import os
import queue
import socket
import stat
import threading
import time
from pathlib import Path
from typing import Any, Mapping
from urllib.parse import parse_qs, unquote, urlsplit

from . import daemon_api

API_PREFIX = "/v1"
HANDSHAKE_PATH = API_PREFIX + "/handshake"
OPERATIONS_PREFIX = API_PREFIX + "/operations/"
EVENTS_PATH = API_PREFIX + "/events"
INPUT_PREFIX = API_PREFIX + "/requests/"

VERSION_HEADER = "X-Forgel-Api-Version"
AUTH_HEADER = "Authorization"

ENDPOINT_FILE = "daemon.endpoint"
CREDENTIAL_FILE = "daemon.token"

# How long one response write may block before a client is considered unable
# to consume the stream and its response is abandoned.
SEND_TIMEOUT = 5.0
# How many reply frames one connection may queue before it is abandoned, so a
# slow or disconnecting client never stalls the daemon's loop.
REPLY_QUEUE = 1024
MAX_HEADER_BYTES = 65536
MAX_BODY_BYTES = 16 * 1024 * 1024
# How long a client waits for the daemon to accept a TCP connection while a
# daemon is already recorded as running for the home.
CONNECT_TIMEOUT = 2.0

REASONS = {
    200: "OK",
    400: "Bad Request",
    401: "Unauthorized",
    403: "Forbidden",
    404: "Not Found",
    405: "Method Not Allowed",
    411: "Length Required",
    413: "Payload Too Large",
}


class AccessRefused(RuntimeError):
    """The local daemon files exist but are not private to the current user."""


def _current_uid() -> int:
    return os.geteuid()


def endpoint_path(home: Path | str) -> Path:
    """The loopback endpoint record of the daemon for ``home``."""

    return Path(home).expanduser().resolve() / ENDPOINT_FILE


def credential_path(home: Path | str) -> Path:
    """The local access credential of the current user for ``home``."""

    return Path(home).expanduser().resolve() / CREDENTIAL_FILE


def local_access_paths(home: Path | str) -> tuple[Path, Path]:
    """The endpoint record and the local access credential, in that order."""

    return endpoint_path(home), credential_path(home)


def home_instance(home: Path | str) -> str:
    """The opaque identifier a daemon for ``home`` names in its handshake."""

    resolved = Path(home).expanduser().resolve()
    return hashlib.sha256(str(resolved).encode("utf-8")).hexdigest()[:24]


def private_state(path: Path, label: str = "local daemon file") -> tuple[str, str]:
    """Whether the file at ``path`` is private to the current operating-system user.

    Returns ``("trusted", "")`` when the file is owned by the current user and
    carries no permission for any other user (or lives in a folder that is so
    owned and private), ``("absent", "")`` when no file is there, and
    ``("refused", reason)`` when a file is there that the current user must not
    use.
    """

    try:
        info = os.lstat(path)
    except FileNotFoundError:
        return "absent", ""
    except OSError as exc:
        return "refused", (
            f"the {label} at {path} cannot be inspected: {exc}; "
            "refusing to connect"
        )
    if not stat.S_ISREG(info.st_mode):
        return "refused", (
            f"the {label} at {path} is not a regular file; refusing to connect"
        )
    uid = _current_uid()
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
        f"the {label} at {path} is not owned by the current user and private "
        "to it; refusing to connect"
    )


def write_private_file(path: Path, data: str) -> None:
    """Write one file readable only by the current operating-system user."""

    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        os.unlink(str(path))
    except OSError:
        pass
    descriptor = os.open(
        str(path), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600
    )
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as handle:
            descriptor = -1
            handle.write(data)
    finally:
        if descriptor >= 0:
            try:
                os.close(descriptor)
            except OSError:
                pass
    try:
        os.chmod(path, 0o600)
        info = os.lstat(path)
    except OSError as exc:
        raise OSError(
            f"the local daemon file at {path} could not be kept private to "
            f"the current user: {exc}"
        ) from exc
    if info.st_uid != _current_uid() or (info.st_mode & 0o077) != 0:
        raise OSError(
            f"the local daemon file at {path} could not be kept private to "
            "the current user"
        )


def _loopback(address: str) -> bool:
    try:
        return ipaddress.ip_address(address).is_loopback
    except ValueError:
        return False


def read_local_access(home: Path | str) -> tuple[str, int, str] | None:
    """The local HTTP endpoint and credential for ``home``, or None when absent.

    Raises :class:`AccessRefused` when a file exists that is not private to the
    current user or when the recorded endpoint cannot be used.
    """

    record_path = endpoint_path(home)
    token_path = credential_path(home)
    record_state, reason = private_state(
        record_path, "local daemon endpoint record"
    )
    if record_state == "refused":
        raise AccessRefused(reason)
    token_state, reason = private_state(token_path, "local access credential")
    if token_state == "refused":
        raise AccessRefused(reason)
    if record_state == "absent":
        return None
    if token_state == "absent":
        raise AccessRefused(
            f"the local access credential at {token_path} is missing or not "
            "usable by the current user; refusing to connect"
        )
    try:
        record = json.loads(record_path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise AccessRefused(
            f"the local daemon endpoint record at {record_path} cannot be "
            f"read: {exc}; refusing to connect"
        ) from exc
    if not isinstance(record, dict):
        raise AccessRefused(
            f"the local daemon endpoint record at {record_path} is not a "
            "JSON object; refusing to connect"
        )
    address = str(record.get("address") or "")
    port = record.get("port")
    if not _loopback(address):
        raise AccessRefused(
            f"the local daemon endpoint record at {record_path} names the "
            f"non-loopback address {address!r}; refusing to connect"
        )
    if not isinstance(port, int) or isinstance(port, bool) or not (
        0 < port < 65536
    ):
        raise AccessRefused(
            f"the local daemon endpoint record at {record_path} names no "
            "usable port; refusing to connect"
        )
    try:
        credential = token_path.read_text(encoding="utf-8").strip()
    except OSError as exc:
        raise AccessRefused(
            f"the local access credential at {token_path} cannot be read: "
            f"{exc}; refusing to connect"
        ) from exc
    if not credential:
        raise AccessRefused(
            f"the local access credential at {token_path} is empty; refusing "
            "to connect"
        )
    return address, int(port), credential


class RequestInput:
    """Answer input delivered to one running request."""

    def __init__(self) -> None:
        self._queue: "queue.Queue[dict[str, Any] | None]" = queue.Queue()
        self._closed = False
        self._lock = threading.Lock()

    def push(self, frame: dict[str, Any]) -> None:
        with self._lock:
            if self._closed:
                return
            self._queue.put(dict(frame))

    def close(self) -> None:
        with self._lock:
            if self._closed:
                return
            self._closed = True
            self._queue.put(None)

    def read(self, deadline: float | None = None) -> dict[str, Any] | None:
        while True:
            try:
                if deadline is None:
                    item = self._queue.get()
                else:
                    remaining = deadline - time.monotonic()
                    if remaining <= 0:
                        raise TimeoutError("timed out waiting for the daemon")
                    item = self._queue.get(timeout=remaining)
            except queue.Empty as exc:
                raise TimeoutError("timed out waiting for the daemon") from exc
            if item is None:
                return None
            return item


class HttpProtocolError(Exception):
    """The HTTP request on the wire is malformed."""

    def __init__(self, status: int, code: str, message: str) -> None:
        super().__init__(message)
        self.status = status
        self.code = code
        self.message = message

    def frame(self) -> dict[str, Any]:
        return daemon_api.error_frame(
            daemon_api.ApiError(self.code, self.message)
        )


class HttpRequest:
    """One parsed HTTP request from a client."""

    def __init__(
        self,
        method: str,
        target: str,
        headers: Mapping[str, str],
        body: bytes,
    ) -> None:
        self.method = method
        self.target = target
        split = urlsplit(target)
        self.path = split.path
        self.query = {
            key: values[-1] if values else ""
            for key, values in parse_qs(split.query).items()
        }
        self.headers = {
            str(key).lower(): str(value) for key, value in headers.items()
        }
        self.body = body

    def header(self, name: str) -> str | None:
        return self.headers.get(name.lower())

    def version(self) -> Any:
        raw = self.header(VERSION_HEADER)
        if raw is None:
            return None
        text = raw.strip()
        if not text:
            return None
        try:
            value = json.loads(text)
        except ValueError:
            return text
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return value
        return text


def _recv(
    connection: socket.socket, buffer: bytearray, deadline: float | None
) -> bool:
    if deadline is not None:
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise TimeoutError("timed out waiting for the daemon")
        connection.settimeout(remaining)
    chunk = connection.recv(65536)
    if not chunk:
        return False
    buffer.extend(chunk)
    return True


def read_http_request(
    connection: socket.socket, timeout: float
) -> HttpRequest:
    """Read one HTTP request from ``connection``."""

    deadline = time.monotonic() + timeout if timeout else None
    if deadline is not None:
        connection.settimeout(max(0.001, timeout))
    buffer = bytearray()
    while b"\r\n\r\n" not in buffer:
        try:
            more = _recv(connection, buffer, deadline)
        except socket.timeout as exc:
            raise HttpProtocolError(
                400, daemon_api.MALFORMED_REQUEST, "the request timed out"
            ) from exc
        except OSError as exc:
            raise HttpProtocolError(
                400,
                daemon_api.MALFORMED_REQUEST,
                f"the request could not be read: {exc}",
            ) from exc
        if not more:
            raise HttpProtocolError(
                400,
                daemon_api.MALFORMED_REQUEST,
                "the client closed the connection before sending a request",
            )
        if len(buffer) > MAX_HEADER_BYTES:
            raise HttpProtocolError(
                413,
                daemon_api.MALFORMED_REQUEST,
                "the request head is too large",
            )
    index = buffer.find(b"\r\n\r\n")
    head = bytes(buffer[:index])
    del buffer[: index + 4]
    try:
        text = head.decode("iso-8859-1")
    except UnicodeDecodeError as exc:
        raise HttpProtocolError(
            400, daemon_api.MALFORMED_REQUEST, "the request head is unreadable"
        ) from exc
    lines = text.split("\r\n")
    parts = lines[0].split(" ")
    if len(parts) != 3 or not parts[2].startswith("HTTP/"):
        raise HttpProtocolError(
            400,
            daemon_api.MALFORMED_REQUEST,
            "the request line is not an HTTP request line",
        )
    method, target = parts[0].upper(), parts[1]
    headers: dict[str, str] = {}
    for line in lines[1:]:
        if ":" not in line:
            continue
        name, value = line.split(":", 1)
        headers[name.strip().lower()] = value.strip()
    if "transfer-encoding" in headers:
        raise HttpProtocolError(
            411,
            daemon_api.MALFORMED_REQUEST,
            "a request body must carry a Content-Length",
        )
    length = 0
    if "content-length" in headers:
        try:
            length = int(headers["content-length"])
        except ValueError as exc:
            raise HttpProtocolError(
                400,
                daemon_api.MALFORMED_REQUEST,
                "the Content-Length header is not an integer",
            ) from exc
        if length < 0:
            raise HttpProtocolError(
                400,
                daemon_api.MALFORMED_REQUEST,
                "the Content-Length header is negative",
            )
        if length > MAX_BODY_BYTES:
            raise HttpProtocolError(
                413,
                daemon_api.MALFORMED_REQUEST,
                "the request body is too large",
            )
    while len(buffer) < length:
        try:
            more = _recv(connection, buffer, deadline)
        except socket.timeout as exc:
            raise HttpProtocolError(
                400, daemon_api.MALFORMED_REQUEST, "the request body timed out"
            ) from exc
        except OSError as exc:
            raise HttpProtocolError(
                400,
                daemon_api.MALFORMED_REQUEST,
                f"the request body could not be read: {exc}",
            ) from exc
        if not more:
            break
    body = bytes(buffer[:length])
    return HttpRequest(method, target, headers, body)


def _reason(status: int) -> str:
    return REASONS.get(status, "Error")


def send_json(
    connection: socket.socket, status: int, payload: Mapping[str, Any]
) -> None:
    """Send one complete JSON response and leave the connection to be closed."""

    body = (
        json.dumps(dict(payload), ensure_ascii=False) + "\n"
    ).encode("utf-8")
    head = (
        f"HTTP/1.1 {status} {_reason(status)}\r\n"
        "Content-Type: application/json\r\n"
        f"Content-Length: {len(body)}\r\n"
        "Connection: close\r\n"
        "\r\n"
    ).encode("ascii")
    connection.sendall(head + body)


def send_frames(
    connection: socket.socket, frames: list[Mapping[str, Any]]
) -> None:
    """Send one short newline-delimited JSON response."""

    head = (
        "HTTP/1.1 200 OK\r\n"
        "Content-Type: application/x-ndjson\r\n"
        "Connection: close\r\n"
        "\r\n"
    ).encode("ascii")
    body = b"".join(
        (json.dumps(dict(frame), ensure_ascii=False) + "\n").encode("utf-8")
        for frame in frames
    )
    connection.sendall(head + body)


class HttpReply:
    """The HTTP response of one accepted operation on the daemon side.

    Frames are queued without blocking the daemon's loop and written by one
    sender thread; the response ends when the writer reaches the end of the
    queue after :meth:`finish` or when a slow or gone client is abandoned. A
    client that closes its connection while the operation waits for answer
    input is noticed by the writer, which ends the response and runs the
    finish hook so the waiting operation sees end of input.
    """

    def __init__(
        self, connection: socket.socket, on_finish: Any = None
    ) -> None:
        self._connection = connection
        self._frames: "queue.Queue[dict[str, Any] | None]" = queue.Queue(
            maxsize=REPLY_QUEUE
        )
        self._closed = threading.Event()
        self._hook_lock = threading.Lock()
        self._hook_done = False
        self.on_finish: Any = on_finish
        self._writer = threading.Thread(
            target=self._write_loop, name="forgel-reply-send", daemon=True
        )
        self._writer.start()

    def send_frame(self, frame: Mapping[str, Any]) -> None:
        if self._closed.is_set():
            return
        try:
            self._frames.put_nowait(dict(frame))
        except queue.Full:
            self.abort()

    def finish(self) -> None:
        if self._closed.is_set():
            return
        try:
            self._frames.put_nowait(None)
        except queue.Full:
            self.abort()

    def close(self) -> None:
        self.finish()

    def abort(self) -> None:
        self._closed.set()
        try:
            self._connection.shutdown(socket.SHUT_RDWR)
        except OSError:
            pass
        try:
            self._connection.close()
        except OSError:
            pass
        self._run_hook()

    def settimeout(self, _timeout: float | None) -> None:
        return None

    def peer_gone(self) -> bool:
        import selectors as _selectors

        selector = _selectors.DefaultSelector()
        try:
            selector.register(self._connection, _selectors.EVENT_READ)
            if not selector.select(0):
                return False
            return self._connection.recv(1, socket.MSG_PEEK) == b""
        except (OSError, ValueError):
            return True
        finally:
            try:
                selector.close()
            except OSError:
                pass

    def _run_hook(self) -> None:
        hook = self.on_finish
        if hook is None:
            return
        with self._hook_lock:
            if self._hook_done:
                return
            self._hook_done = True
        try:
            hook()
        except Exception:  # noqa: BLE001 - closing never raises into a thread
            pass

    def _write_loop(self) -> None:
        try:
            self._connection.settimeout(SEND_TIMEOUT)
            self._connection.sendall(
                (
                    "HTTP/1.1 200 OK\r\n"
                    "Content-Type: application/x-ndjson\r\n"
                    "Cache-Control: no-store\r\n"
                    "Connection: close\r\n"
                    "\r\n"
                ).encode("ascii")
            )
            while not self._closed.is_set():
                try:
                    item = self._frames.get(timeout=0.2)
                except queue.Empty:
                    if self.peer_gone():
                        break
                    continue
                if item is None:
                    break
                payload = (
                    json.dumps(item, ensure_ascii=False) + "\n"
                ).encode("utf-8")
                self._connection.sendall(payload)
        except OSError:
            pass
        finally:
            self._closed.set()
            try:
                self._connection.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
            try:
                self._connection.close()
            except OSError:
                pass
            self._run_hook()


def connect_tcp(
    address: str, port: int, timeout: float = CONNECT_TIMEOUT
) -> socket.socket | None:
    """Connect to the daemon's loopback interface, or None when nothing listens."""

    try:
        connection = socket.create_connection(
            (address, int(port)), timeout=max(0.001, timeout)
        )
    except OSError:
        return None
    connection.settimeout(None)
    return connection


def send_http_request(
    connection: socket.socket,
    address: str,
    port: int,
    method: str,
    target: str,
    headers: Mapping[str, str] | None = None,
    body: bytes | None = None,
) -> None:
    """Write one HTTP request on ``connection``."""

    lines = [
        f"{method} {target} HTTP/1.1",
        f"Host: {address}:{int(port)}",
        "Connection: close",
    ]
    for name, value in (headers or {}).items():
        lines.append(f"{name}: {value}")
    if body is not None:
        lines.append(f"Content-Length: {len(body)}")
    head = ("\r\n".join(lines) + "\r\n\r\n").encode("iso-8859-1")
    connection.sendall(head + (body or b""))


class HttpResponseReader:
    """Read one HTTP response with an optional absolute deadline.

    The deadline is checked before every receive, so a listener that trickles
    bytes cannot extend the wait.
    """

    def __init__(
        self, connection: socket.socket, deadline: float | None = None
    ) -> None:
        self.connection = connection
        self.deadline = deadline
        self.buffer = bytearray()
        self.status = 0
        self.headers: dict[str, str] = {}
        self._body_length: int | None = None
        self._read_head()

    def _read_more(self) -> bool:
        return _recv(self.connection, self.buffer, self.deadline)

    def _read_head(self) -> None:
        while b"\r\n\r\n" not in self.buffer:
            if len(self.buffer) > MAX_HEADER_BYTES:
                raise ValueError("the daemon sent an unreadable reply")
            if not self._read_more():
                raise ConnectionError(
                    "the connection closed before a reply arrived"
                )
        index = self.buffer.find(b"\r\n\r\n")
        head = bytes(self.buffer[:index])
        del self.buffer[: index + 4]
        lines = head.decode("iso-8859-1").split("\r\n")
        status_parts = lines[0].split(" ", 2)
        if len(status_parts) < 2 or not status_parts[0].startswith("HTTP/"):
            raise ValueError("the reply is not an HTTP response")
        try:
            self.status = int(status_parts[1])
        except ValueError as exc:
            raise ValueError("the HTTP status is unreadable") from exc
        for line in lines[1:]:
            if ":" not in line:
                continue
            name, value = line.split(":", 1)
            self.headers[name.strip().lower()] = value.strip()
        if "content-length" in self.headers:
            try:
                self._body_length = int(self.headers["content-length"])
            except ValueError as exc:
                raise ValueError("the Content-Length is unreadable") from exc

    def read_body(self) -> bytes:
        if self._body_length is not None:
            while len(self.buffer) < self._body_length:
                if not self._read_more():
                    break
            data = bytes(self.buffer[: self._body_length])
            del self.buffer[: self._body_length]
            return data
        chunks = [bytes(self.buffer)]
        self.buffer.clear()
        while self._read_more():
            chunks.append(bytes(self.buffer))
            self.buffer.clear()
        return b"".join(chunks)

    def read_line(self) -> bytes | None:
        while True:
            index = self.buffer.find(b"\n")
            if index >= 0:
                line = bytes(self.buffer[:index])
                del self.buffer[: index + 1]
                return line.rstrip(b"\r")
            if not self._read_more():
                if self.buffer:
                    line = bytes(self.buffer)
                    self.buffer.clear()
                    return line.rstrip(b"\r")
                return None

    def close(self) -> None:
        try:
            self.connection.close()
        except OSError:
            pass


def bearer_token(headers: Mapping[str, str]) -> str:
    raw = str(headers.get(AUTH_HEADER.lower()) or "")
    scheme, _, value = raw.partition(" ")
    if scheme.lower() != "bearer":
        return ""
    return value.strip()


def authorized(headers: Mapping[str, str], credential: str) -> bool:
    offered = bearer_token(headers)
    if not offered:
        return False
    try:
        return hmac.compare_digest(offered, credential)
    except Exception:  # noqa: BLE001 - a comparison never fails a request
        return False


def _forwarded_address(value: str) -> str:
    text = value.strip().strip('"').strip()
    if text.startswith("["):
        end = text.find("]")
        if end > 0:
            return text[1:end]
    if text.count(":") == 1:
        host, _, port = text.partition(":")
        if not port or port.isdigit():
            return host
    return text


def forwarded_addresses(headers: Mapping[str, str]) -> list[str]:
    """The originating machine addresses a reverse proxy reported."""

    addresses: list[str] = []
    forwarded = str(headers.get("forwarded") or "")
    for element in forwarded.split(","):
        for parameter in element.split(";"):
            key, separator, value = parameter.partition("=")
            if not separator or key.strip().lower() != "for":
                continue
            address = _forwarded_address(value)
            if address:
                addresses.append(address)
    x_forwarded_for = str(headers.get("x-forwarded-for") or "")
    for item in x_forwarded_for.split(","):
        address = _forwarded_address(item)
        if address:
            addresses.append(address)
    return addresses


def forwarded_protocols(headers: Mapping[str, str]) -> list[str]:
    """The transport protocols a reverse proxy reported for the request."""

    protocols: list[str] = []
    forwarded = str(headers.get("forwarded") or "")
    for element in forwarded.split(","):
        for parameter in element.split(";"):
            key, separator, value = parameter.partition("=")
            if not separator or key.strip().lower() != "proto":
                continue
            protocol = value.strip().strip('"').lower()
            if protocol:
                protocols.append(protocol)
    x_forwarded_proto = str(headers.get("x-forwarded-proto") or "")
    for item in x_forwarded_proto.split(","):
        protocol = item.strip().lower()
        if protocol:
            protocols.append(protocol)
    return protocols


def request_from_another_machine(headers: Mapping[str, str]) -> bool:
    """Whether the request's reported origin is another machine.

    A request that reports no forwarded origin is treated as a same-machine
    request. Any reported origin that is not a loopback address, or that
    cannot be read as a loopback address, comes from another machine.
    """

    addresses = forwarded_addresses(headers)
    if not addresses:
        return False
    return any(not _loopback(address) for address in addresses)


def confirmed_protected_channel(headers: Mapping[str, str]) -> bool:
    """Whether the front terminator confirmed an encrypted channel."""

    protocols = forwarded_protocols(headers)
    return bool(protocols) and all(
        protocol == "https" for protocol in protocols
    )


def peer_is_loopback(connection: socket.socket) -> bool:
    """Whether the connection itself was made on the daemon's machine."""

    try:
        peer = connection.getpeername()
    except (OSError, ValueError):
        return False
    if isinstance(peer, tuple) and peer:
        address = str(peer[0])
    else:
        address = str(peer)
    return _loopback(address)


def operation_target(operation: str) -> str:
    return OPERATIONS_PREFIX + unquote(operation)


def input_target(request_id: str) -> str:
    from urllib.parse import quote

    return f"{INPUT_PREFIX}{quote(request_id, safe='')}/input"


def parse_operation_target(path: str) -> str | None:
    if not path.startswith(OPERATIONS_PREFIX):
        return None
    rest = path[len(OPERATIONS_PREFIX):]
    if not rest or "/" in rest:
        return None
    return unquote(rest)


def parse_input_target(path: str) -> str | None:
    if not path.startswith(INPUT_PREFIX) or not path.endswith("/input"):
        return None
    middle = path[len(INPUT_PREFIX): -len("/input")]
    if not middle or "/" in middle:
        return None
    return unquote(middle)


def error_body(code: str, message: str) -> dict[str, Any]:
    """One structured refusal in the contract's error envelope."""

    return {
        "api_version": daemon_api.API_VERSION,
        "type": "error",
        "ok": False,
        "error": {"code": str(code), "message": str(message)},
    }


def unauthorized_body() -> dict[str, Any]:
    return error_body(
        "unauthorized",
        "the request carries no valid local access credential",
    )


def remote_unauthorized_body() -> dict[str, Any]:
    return error_body(
        "unauthorized",
        "the request carries no valid remote access token",
    )
