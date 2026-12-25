"""Test-side HTTP client for the daemon's local REST interface."""

from __future__ import annotations

import json
import socket
from pathlib import Path
from typing import Any, Mapping, Sequence

from forgel import daemon_api, daemon_http

CONNECT_SECONDS = 10.0
READ_SECONDS = 60.0


def _home(location: Path | str) -> Path:
    path = Path(location)
    if path.name == daemon_http.ENDPOINT_FILE:
        return path.parent
    return path


def local_access(location: Path | str) -> tuple[str, int, str]:
    home = _home(location)
    found = daemon_http.read_local_access(home)
    if found is None:
        raise AssertionError(f"no local daemon access is recorded for {home}")
    return found


def request_socket(
    home: Path | str,
    method: str,
    target: str,
    *,
    body: bytes | None = None,
    version: Any = daemon_api.API_VERSION,
    token: str | None = None,
    headers: Mapping[str, str] | None = None,
    timeout: float = CONNECT_SECONDS,
) -> socket.socket:
    address, port, credential = local_access(home)
    connection = daemon_http.connect_tcp(address, port, timeout=timeout)
    if connection is None:
        raise AssertionError(f"no daemon accepts a connection for {home}")
    request_headers: dict[str, str] = {}
    if headers is not None:
        request_headers.update({str(k): str(v) for k, v in headers.items()})
    else:
        request_headers[daemon_http.AUTH_HEADER] = "Bearer " + (
            credential if token is None else token
        )
        if version is not None:
            request_headers[daemon_http.VERSION_HEADER] = str(version)
        if body is not None:
            request_headers["Content-Type"] = "application/json"
    daemon_http.send_http_request(
        connection,
        address,
        port,
        method,
        target,
        request_headers,
        body,
    )
    return connection


def operation_body(
    frame: Mapping[str, Any],
) -> tuple[str, Any, bytes]:
    operation = str(frame.get("operation") or "")
    version = frame.get("api_version", daemon_api.API_VERSION)
    body: dict[str, Any] = {}
    if frame.get("params") is not None:
        body["params"] = frame.get("params")
    if frame.get("context") is not None:
        body["context"] = frame.get("context")
    if frame.get("request_id"):
        body["request_id"] = frame.get("request_id")
    return (
        operation,
        version,
        json.dumps(body, ensure_ascii=False).encode("utf-8"),
    )


def post_input(
    home: Path | str,
    request_id: str,
    kind: str,
    data: str = "",
    *,
    timeout: float = CONNECT_SECONDS,
) -> dict[str, Any]:
    payload: dict[str, Any] = {"type": kind}
    if kind == "stdin":
        payload["data"] = data
    connection = request_socket(
        home,
        "POST",
        daemon_http.input_target(request_id),
        body=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        timeout=timeout,
    )
    try:
        reader = daemon_http.HttpResponseReader(connection)
        body = reader.read_body()
        return json.loads(body.decode("utf-8")) if body.strip() else {}
    finally:
        connection.close()


def open_operation(
    home: Path | str,
    frame: Mapping[str, Any],
    *,
    timeout: float = READ_SECONDS,
    version: Any = None,
    token: str | None = None,
    raw_body: bytes | None = None,
    operation: str | None = None,
    headers: Mapping[str, str] | None = None,
) -> socket.socket:
    """Open one operation response; the caller reads the frames."""

    if raw_body is not None:
        if operation is None:
            operation = str(frame.get("operation") or "")
        request_version = (
            frame.get("api_version", daemon_api.API_VERSION)
            if version is None
            else version
        )
        target = daemon_http.operation_target(operation)
        return request_socket(
            home,
            "POST",
            target,
            body=raw_body,
            version=request_version,
            token=token,
            headers=headers,
            timeout=timeout,
        )
    if operation is None:
        operation_name, frame_version, body = operation_body(frame)
    else:
        operation_name = operation
        frame_version = frame.get("api_version", daemon_api.API_VERSION)
        body = b"{}"
    request_version = frame_version if version is None else version
    return request_socket(
        home,
        "POST",
        daemon_http.operation_target(operation_name),
        body=body,
        version=request_version,
        token=token,
        headers=headers,
        timeout=timeout,
    )


def open_stream(
    home: Path | str,
    project: str = "",
    *,
    api_version: Any = daemon_api.API_VERSION,
    timeout: float = READ_SECONDS,
) -> socket.socket:
    target = daemon_http.EVENTS_PATH
    if project:
        from urllib.parse import quote

        target += "?project=" + quote(project, safe="")
    return request_socket(
        home,
        "GET",
        target,
        version=api_version,
        timeout=timeout,
    )


def read_result(
    connection: socket.socket, timeout: float = READ_SECONDS
) -> dict[str, Any] | None:
    """Read the terminal result frame of an already open operation."""

    connection.settimeout(timeout)
    try:
        reader = daemon_http.HttpResponseReader(connection)
        while True:
            line = reader.read_line()
            if line is None:
                return None
            if not line.strip():
                continue
            try:
                frame = json.loads(line.decode("utf-8"))
            except (UnicodeDecodeError, ValueError):
                return None
            if isinstance(frame, dict) and frame.get("type") == "result":
                return frame
    finally:
        connection.close()


def response_json(connection: socket.socket) -> tuple[int, Any]:
    try:
        reader = daemon_http.HttpResponseReader(connection)
        body = reader.read_body()
        try:
            payload = json.loads(body.decode("utf-8"))
        except (UnicodeDecodeError, ValueError):
            payload = body
        return reader.status, payload
    finally:
        connection.close()


def exchange(
    home: Path | str,
    frame: Mapping[str, Any] | str,
    stdin_lines: Sequence[str] | None = None,
    *,
    timeout: float = READ_SECONDS,
) -> tuple[dict[str, Any] | None, list[tuple[str, str]], list[dict[str, Any]]]:
    """Send one operation and collect its frames, output and terminal result."""

    if isinstance(frame, str):
        connection = open_operation(
            home,
            {},
            raw_body=frame.encode("utf-8"),
            operation="projects",
            version=daemon_api.API_VERSION,
            timeout=timeout,
        )
    else:
        connection = open_operation(home, frame, timeout=timeout)
    output: list[tuple[str, str]] = []
    frames: list[dict[str, Any]] = []
    result: dict[str, Any] | None = None
    request_id = (
        str(frame.get("request_id") or "") if isinstance(frame, Mapping) else ""
    )
    connection.settimeout(timeout)
    try:
        reader = daemon_http.HttpResponseReader(connection)
        if reader.status != 200:
            body = reader.read_body()
            try:
                payload = json.loads(body.decode("utf-8"))
            except (UnicodeDecodeError, ValueError):
                payload = None
            return payload if isinstance(payload, dict) else None, output, frames
        while True:
            line = reader.read_line()
            if line is None:
                break
            if not line.strip():
                continue
            try:
                reply = json.loads(line.decode("utf-8"))
            except (UnicodeDecodeError, ValueError):
                break
            if not isinstance(reply, dict):
                break
            frames.append(reply)
            kind = reply.get("type")
            if kind == "output":
                output.append(
                    (
                        str(reply.get("stream") or ""),
                        str(reply.get("data") or ""),
                    )
                )
            elif kind == "need_stdin":
                if request_id:
                    for item in stdin_lines or []:
                        post_input(home, request_id, "stdin", str(item))
                    post_input(home, request_id, "stdin_eof")
            elif kind == "result":
                result = reply
                break
        return result, output, frames
    finally:
        connection.close()


def exchange_result(
    home: Path | str,
    frame: Mapping[str, Any] | str,
    stdin_lines: Sequence[str] | None = None,
    *,
    timeout: float = READ_SECONDS,
) -> tuple[dict[str, Any] | None, list[dict[str, Any]]]:
    result, _output, frames = exchange(
        home, frame, stdin_lines, timeout=timeout
    )
    return result, frames


def exchange_output(
    home: Path | str,
    frame: Mapping[str, Any] | str,
    stdin_lines: Sequence[str] | None = None,
    *,
    timeout: float = READ_SECONDS,
) -> tuple[dict[str, Any] | None, str]:
    result, output, _frames = exchange(
        home, frame, stdin_lines, timeout=timeout
    )
    return result, "".join(data for _stream, data in output)
