"""Client-side addressing of a daemon on another machine over a protected channel.

A client invocation addresses a remote daemon with an explicit network address
and an access token supplied for that invocation only. The address names the
daemon behind a TLS-terminating reverse proxy, so the client speaks HTTPS to
the supplied host and relies on the protected channel's own certificate and
host-name verification for the peer identity. The token travels only in the
authorization header of a request sent over that verified channel, and the
client never starts, stops or reconfigures a local daemon for a remote
address.
"""

from __future__ import annotations

import os
import socket
import ssl
import threading
import time
from typing import Any, Mapping
from urllib.parse import urlsplit

ADDRESS_VARIABLE = "FORGEL_DAEMON_ADDRESS"
TOKEN_VARIABLE = "FORGEL_DAEMON_TOKEN"
DEFAULT_PORT = 443
DEFAULT_CONNECT_SECONDS = 10.0


class RemoteConfigError(RuntimeError):
    """Supplied remote connection settings are incomplete or unusable."""


class RemoteConnectionError(RuntimeError):
    """The remote daemon could not be reached or its channel is unusable."""


class RemoteIdentityError(RemoteConnectionError):
    """The protected channel could not verify the peer's identity."""


class RemoteEndpoint:
    """The explicit remote daemon address and the token for one invocation."""

    def __init__(
        self, address: str, host: str, port: int, token: str
    ) -> None:
        self.address = str(address)
        self.label = str(address)
        self.host = host
        self.port = int(port)
        self.token = token
        self.credential = token
        if ":" in host:
            host_header = f"[{host}]"
        else:
            host_header = host
        if int(port) != DEFAULT_PORT:
            host_header = f"{host_header}:{int(port)}"
        self.host_header = host_header

    def __repr__(self) -> str:
        return f"RemoteEndpoint({self.label!r})"


def connect_timeout(
    default: float = DEFAULT_CONNECT_SECONDS,
    environ: Mapping[str, str] | None = None,
) -> float:
    """The bounded wait for establishing a remote connection."""

    env = os.environ if environ is None else environ
    raw = str(env.get("FORGEL_DAEMON_CONNECT") or "").strip()
    if not raw:
        return default
    try:
        value = float(raw)
    except ValueError:
        return default
    if value <= 0:
        return default
    return max(0.05, value)


def _redact(text: str, token: str) -> str:
    if token:
        return text.replace(token, "[redacted]")
    return text


def _check_token(token: str) -> None:
    if any(
        character.isspace()
        or ord(character) < 32
        or ord(character) >= 127
        for character in token
    ):
        raise RemoteConfigError(
            "the remote daemon access token is unusable: it contains "
            "whitespace, control or non-ASCII characters; set "
            f"{TOKEN_VARIABLE} to the access token value created by the owner "
            "on the daemon machine"
        )


def _parse_address(address: str, token: str) -> RemoteEndpoint:
    text = address.strip()
    if not text:
        raise RemoteConfigError(
            "the remote daemon address is empty; set "
            f"{ADDRESS_VARIABLE} to the https:// address of the daemon behind "
            "its TLS-terminating reverse proxy"
        )
    safe = _redact(text, token)
    try:
        parts = urlsplit(text)
    except ValueError as exc:
        raise RemoteConfigError(
            f"the remote daemon address {safe!r} is not a valid network "
            f"address: {exc}; set {ADDRESS_VARIABLE} to an https:// address "
            "of the daemon behind its TLS-terminating reverse proxy"
        ) from exc
    scheme = parts.scheme.lower()
    if not scheme or not parts.netloc:
        raise RemoteConfigError(
            f"the remote daemon address {safe!r} is not a valid network "
            "address: it must name a host and port as an https:// address of "
            "the form https://host[:port]; set "
            f"{ADDRESS_VARIABLE} to that address"
        )
    if scheme != "https":
        raise RemoteConfigError(
            f"the remote daemon address {safe!r} does not provide a protected "
            f"channel: scheme {parts.scheme!r} is not encrypted; a remote "
            "daemon address must be an https:// address because the daemon "
            "never terminates encryption and the access token may only travel "
            "over an encrypted channel protected by a TLS-terminating reverse "
            "proxy in front of the daemon"
        )
    if parts.username is not None or parts.password is not None:
        raise RemoteConfigError(
            f"the remote daemon address {safe!r} is not a valid network "
            "address: it must not carry a user name or password; set the "
            f"access token in {TOKEN_VARIABLE} instead"
        )
    host = parts.hostname
    if not host:
        raise RemoteConfigError(
            f"the remote daemon address {safe!r} is not a valid network "
            f"address: it names no host; set {ADDRESS_VARIABLE} to an "
            "https:// address of the form https://host[:port]"
        )
    if any(
        character.isspace() or ord(character) < 32 or character in "/\\"
        for character in host
    ):
        raise RemoteConfigError(
            f"the remote daemon address {safe!r} is not a valid network "
            f"address: its host is not usable; set {ADDRESS_VARIABLE} to an "
            "https:// address of the form https://host[:port]"
        )
    try:
        port = parts.port
    except ValueError as exc:
        raise RemoteConfigError(
            f"the remote daemon address {safe!r} is not a valid network "
            f"address: its port is not usable ({exc}); set {ADDRESS_VARIABLE} "
            "to an https:// address of the form https://host[:port]"
        ) from exc
    if port is None:
        port = DEFAULT_PORT
    if not 0 < port < 65536:
        raise RemoteConfigError(
            f"the remote daemon address {safe!r} is not a valid network "
            f"address: its port is not usable; set {ADDRESS_VARIABLE} to an "
            "https:// address of the form https://host[:port]"
        )
    if parts.path not in ("", "/"):
        raise RemoteConfigError(
            f"the remote daemon address {safe!r} is not a valid network "
            "address: it must not contain a path; set "
            f"{ADDRESS_VARIABLE} to the https:// host[:port] of the daemon"
        )
    if parts.query or parts.fragment:
        raise RemoteConfigError(
            f"the remote daemon address {safe!r} is not a valid network "
            "address: it must not contain a query or fragment; set "
            f"{ADDRESS_VARIABLE} to the https:// host[:port] of the daemon"
        )
    return RemoteEndpoint(text, host, port, token)


def settings_from_env(
    environ: Mapping[str, str] | None = None,
) -> RemoteEndpoint | None:
    """The remote settings of this invocation, or None for same-machine use."""

    env = os.environ if environ is None else environ
    raw_address = str(env.get(ADDRESS_VARIABLE) or "")
    raw_token = str(env.get(TOKEN_VARIABLE) or "")
    address = raw_address.strip()
    token = raw_token.strip()
    if not address and not token:
        return None
    if token and not address:
        detail = (
            "is empty or whitespace"
            if ADDRESS_VARIABLE in env
            else "is missing"
        )
        raise RemoteConfigError(
            f"the remote daemon address {detail}: {TOKEN_VARIABLE} is set "
            f"but {ADDRESS_VARIABLE} is missing or empty; set "
            f"{ADDRESS_VARIABLE} to the https:// address of the daemon behind "
            "its TLS-terminating reverse proxy"
        )
    endpoint = _parse_address(address, token)
    if not token:
        raise RemoteConfigError(
            "the remote daemon access token is missing: "
            f"{ADDRESS_VARIABLE} is set but {TOKEN_VARIABLE} is missing or "
            f"empty; set {TOKEN_VARIABLE} to an access token created by the "
            "owner on the daemon machine"
        )
    _check_token(token)
    return endpoint


def _resolve(
    host: str, port: int, timeout: float
) -> list[tuple[Any, ...]]:
    """Resolve a host inside the bounded connection wait."""

    result: dict[str, Any] = {}
    finished = threading.Event()

    def lookup() -> None:
        try:
            result["infos"] = socket.getaddrinfo(
                host, port, type=socket.SOCK_STREAM
            )
        except BaseException as exc:  # noqa: BLE001 - reported to caller
            result["error"] = exc
        finally:
            finished.set()

    thread = threading.Thread(
        target=lookup, name="forgel-remote-resolve", daemon=True
    )
    thread.start()
    if not finished.wait(max(0.001, timeout)):
        raise socket.timeout("the host could not be resolved in time")
    error = result.get("error")
    if error is not None:
        raise error
    return list(result.get("infos") or [])


def _tls_context() -> ssl.SSLContext:
    try:
        context = ssl.create_default_context()
    except (OSError, ValueError, ssl.SSLError) as exc:
        raise RemoteConnectionError(
            "the protected channel's trust store could not be loaded: "
            f"{exc}"
        ) from exc
    context.check_hostname = True
    context.verify_mode = ssl.CERT_REQUIRED
    return context


def connect(endpoint: RemoteEndpoint, timeout: float) -> ssl.SSLSocket:
    """Open one verified TLS connection to ``endpoint`` within ``timeout``."""

    budget = max(0.05, float(timeout))
    deadline = time.monotonic() + budget
    try:
        infos = _resolve(
            endpoint.host,
            endpoint.port,
            max(0.001, deadline - time.monotonic()),
        )
    except socket.gaierror as exc:
        raise RemoteConnectionError(
            f"the remote daemon at {endpoint.label} could not be resolved: "
            f"the host is unknown ({exc})"
        ) from exc
    except (socket.timeout, TimeoutError) as exc:
        raise RemoteConnectionError(
            f"the remote daemon at {endpoint.label} could not be resolved "
            f"within {budget:g} seconds; refusing to wait indefinitely"
        ) from exc
    except OSError as exc:
        raise RemoteConnectionError(
            f"the remote daemon at {endpoint.label} could not be reached: "
            f"{exc}"
        ) from exc
    except Exception as exc:  # noqa: BLE001 - resolver failures are reported
        raise RemoteConnectionError(
            f"the remote daemon at {endpoint.label} could not be resolved: "
            f"{exc}"
        ) from exc
    raw: socket.socket | None = None
    last_error: OSError | None = None
    for family, socktype, proto, _canonical, sockaddr in infos:
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            break
        candidate = socket.socket(family, socktype, proto)
        try:
            candidate.settimeout(max(0.001, remaining))
            candidate.connect(sockaddr)
            raw = candidate
            break
        except OSError as exc:
            last_error = exc
            candidate.close()
    if raw is None:
        if isinstance(last_error, ConnectionRefusedError):
            raise RemoteConnectionError(
                f"the remote daemon at {endpoint.label} refused the connection"
            )
        if isinstance(last_error, (socket.timeout, TimeoutError)):
            raise RemoteConnectionError(
                f"the remote daemon at {endpoint.label} did not accept a "
                f"connection within {budget:g} seconds; refusing to wait "
                "indefinitely"
            )
        detail = (
            str(last_error)
            if last_error is not None
            else f"no answer within {budget:g} seconds"
        )
        raise RemoteConnectionError(
            f"the remote daemon at {endpoint.label} could not be reached: "
            f"{detail}"
        )
    try:
        context = _tls_context()
    except Exception:
        raw.close()
        raise
    try:
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise TimeoutError("timed out establishing the protected channel")
        raw.settimeout(max(0.001, remaining))
        connection = context.wrap_socket(raw, server_hostname=endpoint.host)
    except ssl.SSLCertVerificationError as exc:
        raw.close()
        raise RemoteIdentityError(
            f"the remote daemon at {endpoint.label} could not be verified: "
            "the protected channel's peer identity check failed "
            f"({exc}); refusing to send the access token"
        ) from exc
    except (socket.timeout, TimeoutError) as exc:
        raw.close()
        raise RemoteConnectionError(
            f"the protected channel to the remote daemon at "
            f"{endpoint.label} did not answer within {budget:g} seconds; "
            "refusing to wait indefinitely"
        ) from exc
    except ssl.SSLError as exc:
        raw.close()
        if "timed out" in str(exc).lower():
            raise RemoteConnectionError(
                f"the protected channel to the remote daemon at "
                f"{endpoint.label} did not answer within {budget:g} seconds; "
                "refusing to wait indefinitely"
            ) from exc
        raise RemoteConnectionError(
            f"the protected channel to the remote daemon at "
            f"{endpoint.label} could not be established: {exc}"
        ) from exc
    except OSError as exc:
        raw.close()
        raise RemoteConnectionError(
            f"the remote daemon at {endpoint.label} could not be reached: "
            f"{exc}"
        ) from exc
    connection.settimeout(None)
    return connection


def send_request(
    connection: socket.socket,
    endpoint: RemoteEndpoint,
    method: str,
    target: str,
    headers: Mapping[str, str] | None = None,
    body: bytes | None = None,
) -> None:
    """Write one HTTP request on a verified remote connection."""

    lines = [
        f"{method} {target} HTTP/1.1",
        f"Host: {endpoint.host_header}",
        "Connection: close",
    ]
    for name, value in (headers or {}).items():
        lines.append(f"{name}: {value}")
    if body is not None:
        lines.append(f"Content-Length: {len(body)}")
    head = ("\r\n".join(lines) + "\r\n\r\n").encode("iso-8859-1")
    connection.sendall(head + (body or b""))
