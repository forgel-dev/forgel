"""Serve client operations through the versioned daemon API contract.

The invoking process only hands a structured request to the running daemon over
its loopback HTTP interface and relays the outcome or the failure unchanged.
The daemon's supervising part answers global operations itself and hands an
operation addressed to a project to that project's own work, which answers
with the contract's structured result. Daemon lifecycle operations (start,
state and stop) never pass through this module; they control the loop rather
than being served by it.

Trusted access from the same machine needs no owner configuration: the daemon
for an engine home records its loopback interface and issues a local access
credential, both kept private to the current operating-system user, and a client
running as that user picks them up automatically.
"""

from __future__ import annotations

import argparse
import contextlib
import io
import json
import os
import secrets
import selectors
import socket
import stat
import sys
import threading
import time
import traceback
import uuid
from collections import deque
from pathlib import Path
from typing import Any, Callable, Iterator, Mapping, Sequence

from . import (
    access_tokens,
    api_questions,
    api_requests,
    api_settings,
    daemon_api,
    daemon_http,
    event_stream,
    project_resolution,
    remote_client,
)
from .i18n import t as _t
from .language import detect as detect_language

# Operations that stay direct in the invoking process. The daemon's own
# lifecycle operations control the loop; version and cost are pure reports that
# must work before anything is set up and never start a worker; chat, serve and
# live are long-lived interactive surface sessions rather than one-shot
# operations the loop can serve between iterations.
DIRECT_COMMANDS = frozenset(
    {"daemon", "version", "cost", "chat", "serve", "live"}
)

# Operations the daemon's supervising part answers itself. They are never
# placed on a project's order of work and never wait behind project work.
SUPERVISOR_OPERATIONS = (
    frozenset(
        {"projects", "session", "use", "status", daemon_api.STREAM_OPERATION}
    )
    | daemon_api.SETTINGS_OPERATIONS
)

# Read-only state queries that report the state as it stands at the moment of
# the read.
STATE_READ_OPERATIONS = frozenset({"status", "tasks"})

# The JSON envelope kind each forwarded client command reports on failure.
_KINDS = {
    "say": "say",
    "projects": "projects",
    "session": "session",
    "use": "use",
    "history": "history",
    "tasks": "tasks",
    "live": "live",
    "active": "active",
    "project-for": "project_for",
    "questions": "questions",
    "answer": "answer",
    "status": "status",
    "task": "task",
    "plan": "plan",
    "pause": "control",
    "resume": "control",
}

CONNECT_SECONDS = 10.0
REQUEST_SECONDS = 30.0
# How long a closing interface waits for the project operations already
# accepted to be answered, and how recent an accepted connection must be to
# count as still routing its request into a project's queue.
PROJECT_DRAIN_SECONDS = 30.0
ROUTING_GRACE_SECONDS = 0.5
# How long a client waits for an answer from an endpoint that no recorded
# live daemon backs. Such a listener is unexpected, so the client fails with a
# clear refusal instead of waiting on it; a real daemon's operation may take
# as long as the work takes.
REPLY_SECONDS = 5.0


def endpoint_record_path(home: Path | str) -> Path:
    """The loopback endpoint record of the daemon for ``home``."""

    return daemon_http.endpoint_path(home)


def credential_path(home: Path | str) -> Path:
    """The local access credential for ``home``."""

    return daemon_http.credential_path(home)


class LocalEndpoint:
    """The loopback HTTP interface of one daemon and its local credential."""

    def __init__(self, address: str, port: int, credential: str) -> None:
        self.address = address
        self.port = int(port)
        self.credential = credential

    def __repr__(self) -> str:
        return f"LocalEndpoint({self.address!r}, {self.port})"


class _Sender:
    def __init__(self, connection: Any) -> None:
        self.connection = connection
        self.lock = threading.Lock()

    def send(self, item: dict[str, Any]) -> None:
        with self.lock:
            try:
                self.connection.send_frame(item)
            except (
                OSError,
                ValueError,
                TimeoutError,
                remote_client.RemoteConnectionError,
            ):
                pass


class _ReplyOutput(io.TextIOBase):
    """A text stream whose writes are relayed to the invoking process."""

    def __init__(self, sender: _Sender, name: str) -> None:
        super().__init__()
        self._sender = sender
        self._name = name
        self._pending = ""
        self._lock = threading.Lock()

    @property
    def encoding(self) -> str:  # type: ignore[override]
        return "utf-8"

    def writable(self) -> bool:
        return True

    def isatty(self) -> bool:
        return False

    def _send(self, text: str) -> None:
        if not text:
            return
        self._sender.send(
            {
                "api_version": daemon_api.API_VERSION,
                "type": "output",
                "stream": self._name,
                "data": text,
            }
        )

    def write(self, text: str) -> int:  # type: ignore[override]
        if not isinstance(text, str):
            text = str(text)
        if not text:
            return 0
        with self._lock:
            self._pending += text
            # One output frame carries one complete line, so a progress
            # record and the newline that ends it reach the client together
            # and the newline is never read as a piece of output text.
            while "\n" in self._pending:
                index = self._pending.index("\n") + 1
                line = self._pending[:index]
                self._pending = self._pending[index:]
                self._send(line)
        return len(text)

    def flush(self) -> None:
        with self._lock:
            if self._pending:
                line = self._pending
                self._pending = ""
                self._send(line)

    def fileno(self) -> int:
        raise io.UnsupportedOperation("fileno")


class _ReplyInput(io.TextIOBase):
    """A text stream fed by the invoking process for one running request."""

    def __init__(
        self,
        reader: Any,
        sender: _Sender,
        isatty: bool,
        present: bool = True,
        answerable: bool = True,
    ) -> None:
        super().__init__()
        self._reader = reader
        self._sender = sender
        self._isatty = bool(isatty)
        self._present = bool(present)
        self.answerable = bool(answerable)
        self._buffer = ""
        self._eof = False
        self._asked = False

    @property
    def encoding(self) -> str:  # type: ignore[override]
        return "utf-8"

    def readable(self) -> bool:
        return True

    def isatty(self) -> bool:
        return self._isatty

    def fileno(self) -> int:
        raise io.UnsupportedOperation("fileno")

    def _pump(self) -> None:
        """Take up waiting client requests while this operation waits for input."""

        from . import preemption

        preemption.checkpoint()
        preemption.check_interrupted()

    def _next_frame(self) -> Any:
        try:
            return self._reader.read(deadline=time.monotonic() + 0.05)
        except TypeError:
            return self._reader.read()

    def _pull(self) -> None:
        if self._eof:
            return
        if not self._asked:
            self._asked = True
            self._sender.send(
                {
                    "api_version": daemon_api.API_VERSION,
                    "type": "need_stdin",
                }
            )
        while True:
            self._pump()
            try:
                frame = self._next_frame()
            except TimeoutError:
                continue
            except (OSError, ValueError):
                self._eof = True
                return
            if frame is None:
                self._eof = True
                return
            kind = frame.get("type")
            if kind == "stdin":
                self._buffer += str(frame.get("data") or "")
                return
            if kind == "stdin_eof":
                self._eof = True
                return

    def readline(self, size: int = -1) -> str:  # type: ignore[override]
        while "\n" not in self._buffer and not self._eof:
            self._pull()
            if not self._buffer and self._eof:
                return ""
        if "\n" in self._buffer:
            index = self._buffer.index("\n") + 1
            line = self._buffer[:index]
            self._buffer = self._buffer[index:]
        else:
            line = self._buffer
            self._buffer = ""
        if size is not None and size >= 0:
            return line[:size]
        return line

    def read(self, size: int = -1) -> str:  # type: ignore[override]
        if size == 0:
            return ""
        while not self._eof:
            self._pull()
            if size is not None and size > 0 and len(self._buffer) >= size:
                break
            if self._eof:
                break
        if size is not None and size > 0:
            result = self._buffer[:size]
            self._buffer = self._buffer[size:]
        else:
            result = self._buffer
            self._buffer = ""
        return result

    def __iter__(self) -> Iterator[str]:
        while True:
            line = self.readline()
            if line == "":
                return
            yield line


class DaemonRequestServer:
    """Accept HTTP operations and run them on the daemon's main thread."""

    def __init__(
        self,
        home: Path | str,
        log: Callable[[str], None],
        network_access: bool = False,
    ) -> None:
        self.home = Path(home)
        self.log = log
        self.network_access = bool(network_access)
        self.home.mkdir(parents=True, exist_ok=True)
        self.endpoint_path = daemon_http.endpoint_path(home)
        self.credential_path = daemon_http.credential_path(home)
        self._credential = secrets.token_urlsafe(32)
        listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            listener.bind(("127.0.0.1", 0))
            self.address, self.port = listener.getsockname()[:2]
            self._write_access_files()
            listener.listen(128)
            listener.settimeout(0.5)
        except OSError:
            try:
                listener.close()
            except OSError:
                pass
            self._remove_access_files(force=True)
            raise
        self._listener = listener
        self.stream = event_stream.DaemonEventStream(home, log)
        self._requests = api_requests.Registry()
        # The daemon controller the supervising part belongs to, registered by
        # the daemon scope that owns this server.
        self._controller: Any = None
        self._controller_lock = threading.Lock()
        # Requests accepted while a message is handled wait here, so a message
        # already accepted after the running one starts in its order.
        self._deferred: deque[
            tuple[Any, Any, dict[str, Any]]
        ] = deque()
        self._deferred_lock = threading.Lock()
        # Requests the supervising part answers itself, and requests that name
        # no resolvable project.
        self._incoming: deque[tuple[Any, Any, dict[str, Any]]] = deque()
        self._incoming_condition = threading.Condition()
        # Requests addressed to one project, served only by that project's
        # own work, in the order they arrived.
        self._project_incoming: dict[
            str, deque[tuple[Any, Any, dict[str, Any]]]
        ] = {}
        self._project_lanes: dict[str, threading.Thread] = {}
        self._project_condition = threading.Condition()
        # The project of every accepted request that names an id, so an
        # interruption reaches the project owning the request from the moment
        # it is accepted, before its own work starts it.
        self._request_projects: dict[str, str] = {}
        self._request_project_lock = threading.Lock()
        self._input_lock = threading.Lock()
        self._inputs: dict[str, daemon_http.RequestInput] = {}
        self._inflight_lock = threading.Lock()
        self._inflight: dict[socket.socket, float] = {}
        self._closed = threading.Event()
        # Closing wakes the accept loop at once, so the loop and its selector
        # end with the server instead of waiting out the select timeout.
        self._wake_in, self._wake_out = socket.socketpair()
        self._accept_thread = threading.Thread(
            target=self._accept_loop,
            name="forgel-daemon-http",
            daemon=True,
        )
        self._accept_thread.start()

    def _write_access_files(self) -> None:
        self._credential_text = self._credential + "\n"
        self._endpoint_text = (
            json.dumps(
                {"address": self.address, "port": self.port},
                ensure_ascii=False,
            )
            + "\n"
        )
        try:
            daemon_http.write_private_file(
                self.credential_path, self._credential_text
            )
            daemon_http.write_private_file(
                self.endpoint_path, self._endpoint_text
            )
            for path, label in (
                (self.credential_path, "local access credential"),
                (self.endpoint_path, "local daemon endpoint record"),
            ):
                state, reason = daemon_http.private_state(path, label)
                if state != "trusted":
                    raise OSError(
                        reason
                        or f"the {label} at {path} could not be kept private "
                        "to the current user"
                    )
        except OSError:
            self._remove_access_files(force=True)
            raise

    def _remove_access_files(self, force: bool = False) -> None:
        for path, expected in (
            (self.credential_path, getattr(self, "_credential_text", "")),
            (self.endpoint_path, getattr(self, "_endpoint_text", "")),
        ):
            try:
                current = path.read_text(encoding="utf-8")
            except OSError:
                continue
            if force or current == expected:
                try:
                    path.unlink()
                except OSError:
                    pass

    # ------------------------------------------------------- supervision

    def attach_controller(self, controller: Any) -> None:
        """Register the daemon controller this server's supervisor belongs to."""

        with self._controller_lock:
            self._controller = controller

    def detach_controller(self, controller: Any) -> None:
        with self._controller_lock:
            if self._controller is controller:
                self._controller = None

    def _supervisor_controller(self) -> Any:
        with self._controller_lock:
            return self._controller

    def _route_project(self, request: Mapping[str, Any]) -> str:
        """The project a request is addressed to, or '' for the supervisor.

        A global operation belongs to the supervisor. A request that names a
        project or whose session selects one belongs to that project; a request
        that names none, or names a project that cannot be resolved, stays with
        the supervisor so it is refused before any project work runs.
        """

        operation = str(request.get("operation") or "")
        if operation in SUPERVISOR_OPERATIONS:
            return ""
        params = request.get("params") or {}
        db_path = self.home / "ledger.sqlite3"
        if not db_path.exists():
            return ""
        from .ledger import Ledger

        project_id, targeted = "", False
        ledger = None
        try:
            ledger = Ledger(db_path)
            project_id, targeted = project_resolution.resolve_request_project(
                ledger, operation, params
            )
        except Exception:  # noqa: BLE001 - an unresolved request stays supervised
            project_id, targeted = "", False
        finally:
            if ledger is not None:
                ledger.close()
        if targeted:
            return project_id
        if operation == "interrupt":
            # An interruption naming a running request reaches the project
            # that owns that request.
            target = str(params.get("request_id") or "").strip()
            if target:
                try:
                    owner = self._requests.project_of(target)
                except Exception:  # noqa: BLE001 - an unknown id stays supervised
                    owner = ""
                if owner:
                    return owner
                with self._request_project_lock:
                    return self._request_projects.get(target, "")
        return ""

    def _state_read_project(self, request: Mapping[str, Any]) -> str:
        """The project a request reads the state of while its work runs now."""

        operation = str(request.get("operation") or "")
        if operation not in STATE_READ_OPERATIONS:
            return ""
        params = request.get("params") or {}
        if not isinstance(params, Mapping):
            return ""
        db_path = self.home / "ledger.sqlite3"
        if not db_path.exists():
            return ""
        from . import daemon
        from .ledger import Ledger

        ledger = None
        try:
            ledger = Ledger(db_path)
            project_id, _targeted = project_resolution.resolve_request_project(
                ledger, operation, params
            )
        except Exception:  # noqa: BLE001 - a read that cannot resolve waits
            return ""
        finally:
            if ledger is not None:
                ledger.close()
        if not project_id:
            return ""
        if not daemon.project_work_running(project_id):
            return ""
        return project_id

    def _remember_request_project(
        self, request_id: str, project_id: str
    ) -> None:
        if not request_id or not project_id:
            return
        with self._request_project_lock:
            self._request_projects.setdefault(request_id, project_id)

    def _forget_request_project(self, request_id: str) -> None:
        if not request_id:
            return
        with self._request_project_lock:
            self._request_projects.pop(request_id, None)

    def _enqueue_project(
        self, project_id: str, item: tuple[Any, Any, dict[str, Any]]
    ) -> None:
        """Queue one request for the project's own work and wake its lane."""

        key = str(project_id)
        with self._project_condition:
            self._project_incoming.setdefault(key, deque()).append(item)
            self._project_condition.notify_all()
        self._wake_project_lane(key)

    def _wake_project_lane(self, project_id: str) -> None:
        with self._project_condition:
            if self._project_lanes.get(project_id) is not None:
                return
            thread = threading.Thread(
                target=self._project_lane,
                args=(project_id,),
                name=f"forgel-project-queue-{project_id}",
                daemon=True,
            )
            self._project_lanes[project_id] = thread
        try:
            thread.start()
        except BaseException:
            with self._project_condition:
                if self._project_lanes.get(project_id) is thread:
                    self._project_lanes.pop(project_id, None)
            raise

    def take_project_request(
        self, project_id: str, allow_say: bool = True
    ) -> tuple[Any, Any, dict[str, Any]] | None:
        """Take the next operation of one project in its arrival order.

        With ``allow_say`` false, a new owner message stays in its place while
        the next operation that can reach a running one is taken.
        """

        key = str(project_id)
        with self._project_condition:
            queue = self._project_incoming.get(key)
            if not queue:
                return None
            if allow_say:
                item = queue.popleft()
            else:
                item = None
                for index, candidate in enumerate(queue):
                    request = candidate[2]
                    if str(request.get("operation") or "") != "say":
                        del queue[index]
                        item = candidate
                        break
                if item is None:
                    return None
            if not queue:
                self._project_incoming.pop(key, None)
            return item

    def _project_lane(self, project_id: str) -> None:
        """Serve queued operations of one project on its own work lane.

        The lane holds the project's gate, so its operations never overlap the
        project's worker; while a worker is active the worker takes them up at
        its own step boundaries and the lane waits.
        """

        from . import preemption

        controller = self._supervisor_controller()
        scope = (
            preemption.worker_scope(controller, project_id=project_id)
            if controller is not None
            else contextlib.nullcontext()
        )
        try:
            with scope:
                while not self._closed.is_set():
                    with self._project_condition:
                        queue = self._project_incoming.get(project_id)
                        has_items = bool(queue)
                    if not has_items:
                        with self._project_condition:
                            if not self._project_incoming.get(project_id):
                                if (
                                    self._project_lanes.get(project_id)
                                    is threading.current_thread()
                                ):
                                    self._project_lanes.pop(project_id, None)
                                return
                        continue
                    if not preemption.acquire_project(project_id, timeout=0.05):
                        continue
                    try:
                        item = self.take_project_request(project_id)
                        if item is None:
                            continue
                        connection, reader, request = item
                        keep_open = False
                        try:
                            keep_open = self.execute_request(
                                connection, reader, request
                            )
                        except OSError as exc:
                            self.answer_failure(connection, request, exc)
                        except Exception as exc:  # noqa: BLE001
                            try:
                                self.log(
                                    "[daemon] request failed: "
                                    f"{type(exc).__name__}: {exc}"
                                )
                            except Exception:  # noqa: BLE001
                                pass
                            self.answer_failure(connection, request, exc)
                        finally:
                            if not keep_open:
                                try:
                                    connection.close()
                                except OSError:
                                    pass
                    finally:
                        preemption.release_project(project_id)
        except BaseException as exc:  # noqa: BLE001 - the lane never takes the daemon down
            try:
                self.log(
                    f"[daemon] {project_id}: operation lane stopped: {exc}"
                )
            except Exception:  # noqa: BLE001
                pass
        finally:
            remaining = False
            with self._project_condition:
                if (
                    self._project_lanes.get(project_id)
                    is threading.current_thread()
                ):
                    self._project_lanes.pop(project_id, None)
                remaining = bool(self._project_incoming.get(project_id))
            if remaining and not self._closed.is_set():
                self._wake_project_lane(project_id)

    # ------------------------------------------------------------- listener

    def _accept_loop(self) -> None:
        selector = selectors.DefaultSelector()
        try:
            selector.register(self._listener, selectors.EVENT_READ)
            selector.register(self._wake_in, selectors.EVENT_READ)
            while not self._closed.is_set():
                try:
                    ready = selector.select(0.5)
                except (OSError, ValueError):
                    break
                if not ready:
                    continue
                if self._closed.is_set():
                    break
                try:
                    # Accept and record the connection under the same lock, so
                    # a step boundary either sees the pending connection on
                    # the listener or the accepted one it is routing.
                    with self._inflight_lock:
                        connection, _address = self._listener.accept()
                        self._inflight[connection] = time.monotonic()
                except socket.timeout:
                    continue
                except OSError:
                    if self._closed.is_set():
                        break
                    continue
                threading.Thread(
                    target=self._serve_and_track,
                    args=(connection,),
                    name="forgel-daemon-http-request",
                    daemon=True,
                ).start()
        finally:
            try:
                selector.close()
            except OSError:
                pass

    def _serve_and_track(self, connection: socket.socket) -> None:
        try:
            self._serve_http(connection)
        finally:
            with self._inflight_lock:
                self._inflight.pop(connection, None)

    def _serve_http(self, connection: socket.socket) -> None:
        owned = False
        try:
            try:
                request = daemon_http.read_http_request(
                    connection, REQUEST_SECONDS
                )
            except daemon_http.HttpProtocolError as exc:
                try:
                    daemon_http.send_frames(connection, [exc.frame()])
                except OSError:
                    pass
                return
            except OSError:
                return
            owned = self._route_http(connection, request)
        finally:
            if not owned:
                try:
                    connection.close()
                except OSError:
                    pass

    def _refuse(
        self,
        connection: socket.socket,
        status: int,
        body: Mapping[str, Any],
    ) -> None:
        try:
            daemon_http.send_json(connection, status, body)
        except OSError:
            pass

    def _send_handshake(self, connection: socket.socket) -> None:
        self._refuse(
            connection,
            200,
            {
                "api_version": daemon_api.API_VERSION,
                "type": "daemon",
                "ok": True,
                "instance": daemon_http.home_instance(self.home),
            },
        )

    def _route_http(
        self, connection: socket.socket, request: daemon_http.HttpRequest
    ) -> bool:
        peer_local = daemon_http.peer_is_loopback(connection)
        remote = (not peer_local) or daemon_http.request_from_another_machine(
            request.headers
        )
        if remote:
            if not peer_local:
                self._refuse(
                    connection,
                    403,
                    daemon_http.error_body(
                        "untrusted_peer",
                        "the connection was not made on the machine that "
                        "runs the daemon; refusing the request",
                    ),
                )
                return False
            if not self.network_access:
                self._refuse(
                    connection,
                    403,
                    daemon_http.error_body(
                        "remote_access_disabled",
                        "the request comes from another machine but network "
                        "access is disabled on this daemon",
                    ),
                )
                return False
            if not daemon_http.confirmed_protected_channel(request.headers):
                self._refuse(
                    connection,
                    403,
                    daemon_http.error_body(
                        "unprotected_channel",
                        "the request from another machine arrived without a "
                        "confirmed protected channel; a TLS-terminating "
                        "reverse proxy in front of the daemon must confirm "
                        "HTTPS before the request is served",
                    ),
                )
                return False
            offered = daemon_http.bearer_token(request.headers)
            if not offered or not access_tokens.authenticate_token(
                self.home, offered
            ):
                self._refuse(
                    connection, 401, daemon_http.remote_unauthorized_body()
                )
                return False
        else:
            if (
                request.method == "GET"
                and request.path == daemon_http.HANDSHAKE_PATH
            ):
                self._send_handshake(connection)
                return False
            if not daemon_http.authorized(
                request.headers, self._credential
            ):
                self._refuse(
                    connection, 401, daemon_http.unauthorized_body()
                )
                return False
        if request.method == "GET" and request.path == daemon_http.HANDSHAKE_PATH:
            self._send_handshake(connection)
            return False
        if request.method == "POST":
            operation = daemon_http.parse_operation_target(request.path)
            if operation is not None:
                return self._accept_operation(
                    connection, request, operation, remote=remote
                )
        if request.method == "GET" and request.path == daemon_http.EVENTS_PATH:
            return self._accept_stream(connection, request)
        if request.method == "POST":
            request_id = daemon_http.parse_input_target(request.path)
            if request_id is not None:
                self._route_input(connection, request, request_id)
                return False
        known = (
            daemon_http.parse_operation_target(request.path) is not None
            or request.path
            in {daemon_http.EVENTS_PATH, daemon_http.HANDSHAKE_PATH}
            or daemon_http.parse_input_target(request.path) is not None
        )
        status = 405 if known else 404
        message = (
            "the HTTP method is not allowed for this resource"
            if known
            else "the request target is not part of the daemon API"
        )
        try:
            daemon_http.send_json(
                connection,
                status,
                daemon_api.error_frame(
                    daemon_api.ApiError(
                        daemon_api.MALFORMED_REQUEST, message
                    )
                ),
            )
        except OSError:
            pass
        return False

    def _operation_frame(
        self,
        request: daemon_http.HttpRequest,
        operation: str,
    ) -> dict[str, Any] | daemon_api.ApiError:
        body = request.body
        if not body.strip():
            data: Any = {}
        else:
            try:
                data = json.loads(body.decode("utf-8"))
            except (UnicodeDecodeError, ValueError):
                return daemon_api.ApiError(
                    daemon_api.MALFORMED_REQUEST,
                    "the request body is not valid JSON",
                )
        if not isinstance(data, dict):
            return daemon_api.ApiError(
                daemon_api.MALFORMED_REQUEST,
                "a request body must be one JSON object",
            )
        return {
            "api_version": request.version(),
            "type": "request",
            "operation": operation,
            "params": data.get("params"),
            "context": data.get("context"),
            "request_id": data.get("request_id"),
        }

    def _token_administration(self, request: Mapping[str, Any]) -> bool:
        if request.get("operation") != daemon_api.COMMAND_OPERATION:
            return False
        params = request.get("params")
        if not isinstance(params, Mapping):
            return False
        argv = params.get("argv")
        if not isinstance(argv, list) or not argv:
            return False
        return str(argv[0]) == "token"

    def _accept_operation(
        self,
        connection: socket.socket,
        request: daemon_http.HttpRequest,
        operation: str,
        remote: bool = False,
    ) -> bool:
        raw = self._operation_frame(request, operation)
        if isinstance(raw, daemon_api.ApiError):
            try:
                daemon_http.send_frames(
                    connection, [daemon_api.error_frame(raw)]
                )
            except OSError:
                pass
            return False
        try:
            validated = daemon_api.validate_request(raw)
        except daemon_api.ApiError as exc:
            try:
                daemon_http.send_frames(
                    connection, [daemon_api.error_frame(exc)]
                )
            except OSError:
                pass
            return False
        if remote and self._token_administration(validated):
            try:
                daemon_http.send_frames(
                    connection,
                    [
                        daemon_api.error_frame(
                            daemon_api.ApiError(
                                daemon_api.FORBIDDEN,
                                "access token administration is available "
                                "only on the machine that runs the daemon",
                            ),
                            operation,
                            str(validated.get("request_id") or ""),
                        )
                    ],
                )
            except OSError:
                pass
            return False
        input_channel = daemon_http.RequestInput()
        # A client that disconnects while the operation waits for answer
        # input closes the channel, so the waiting operation sees end of
        # input instead of holding the daemon's loop forever.
        reply = daemon_http.HttpReply(
            connection, on_finish=input_channel.close
        )
        self._dispatch_operation((reply, input_channel, validated))
        return True

    def _accept_stream(
        self,
        connection: socket.socket,
        request: daemon_http.HttpRequest,
    ) -> bool:
        params: dict[str, Any] = {}
        project = str(request.query.get("project") or "").strip()
        if project:
            params["project"] = project
        raw = {
            "api_version": request.version(),
            "type": "request",
            "operation": daemon_api.STREAM_OPERATION,
            "params": params,
            "context": {},
        }
        try:
            validated = daemon_api.validate_request(raw)
        except daemon_api.ApiError as exc:
            try:
                daemon_http.send_frames(
                    connection, [daemon_api.error_frame(exc)]
                )
            except OSError:
                pass
            return False
        reply = daemon_http.HttpReply(connection)
        self._enqueue((reply, daemon_http.RequestInput(), validated))
        return True

    def _route_input(
        self,
        connection: socket.socket,
        request: daemon_http.HttpRequest,
        request_id: str,
    ) -> None:
        try:
            daemon_api.validate_version(request.version())
        except daemon_api.ApiError as exc:
            try:
                daemon_http.send_frames(
                    connection, [daemon_api.error_frame(exc)]
                )
            except OSError:
                pass
            return
        body = request.body
        try:
            data = json.loads(body.decode("utf-8")) if body.strip() else {}
        except (UnicodeDecodeError, ValueError):
            data = None
        if not isinstance(data, dict) or data.get("type") not in {
            "stdin",
            "stdin_eof",
        }:
            try:
                daemon_http.send_frames(
                    connection,
                    [
                        daemon_api.error_frame(
                            daemon_api.ApiError(
                                daemon_api.MALFORMED_REQUEST,
                                "an input frame is one stdin or stdin_eof "
                                "JSON object",
                            )
                        )
                    ],
                )
            except OSError:
                pass
            return
        if data.get("type") == "stdin":
            frame: dict[str, Any] = {
                "type": "stdin",
                "data": str(data.get("data") or ""),
            }
        else:
            frame = {"type": "stdin_eof"}
        with self._input_lock:
            channel = self._inputs.get(request_id)
        if channel is not None:
            channel.push(frame)
        try:
            daemon_http.send_json(
                connection,
                200,
                {
                    "api_version": daemon_api.API_VERSION,
                    "type": "input",
                    "ok": True,
                },
            )
        except OSError:
            pass

    # ------------------------------------------------------------- dispatch

    def _enqueue(self, item: tuple[Any, Any, dict[str, Any]]) -> None:
        with self._incoming_condition:
            self._incoming.append(item)
            self._incoming_condition.notify_all()

    def wait(self, timeout: float) -> bool:
        if timeout <= 0:
            return False
        deadline = time.monotonic() + timeout
        with self._incoming_condition:
            while True:
                if self._incoming:
                    return True
                with self._deferred_lock:
                    if self._deferred:
                        return True
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    return False
                self._incoming_condition.wait(remaining)

    def take_deferred(
        self,
    ) -> tuple[Any, Any, dict[str, Any]] | None:
        """The next request kept while another message was handled."""

        with self._deferred_lock:
            if not self._deferred:
                return None
            return self._deferred.popleft()

    def defer_request(
        self,
        connection: Any,
        reader: Any,
        request: dict[str, Any],
    ) -> None:
        """Keep an accepted request for after the running message ends."""

        with self._deferred_lock:
            self._deferred.append((connection, reader, request))
        with self._incoming_condition:
            self._incoming_condition.notify_all()

    def recent_connection(self) -> bool:
        """Whether a client connection arrived or waits just now."""

        return self._recent_connection()

    def _recent_connection(self) -> bool:
        now = time.monotonic()
        with self._inflight_lock:
            if any(now - started <= 0.5 for started in self._inflight.values()):
                return True
        selector = selectors.DefaultSelector()
        try:
            selector.register(self._listener, selectors.EVENT_READ)
            return bool(selector.select(0))
        except (OSError, ValueError):
            return False
        finally:
            try:
                selector.close()
            except OSError:
                pass

    def take_pending_request(
        self,
    ) -> tuple[Any, Any, dict[str, Any]] | None:
        """Accept the next waiting operation.

        A connection that has just arrived is awaited briefly, so a request
        already on the wire when a step boundary is reached is taken up there.
        """

        with self._incoming_condition:
            if self._incoming:
                return self._incoming.popleft()
        deadline = time.monotonic() + 0.2
        while True:
            with self._incoming_condition:
                if self._incoming:
                    return self._incoming.popleft()
            if (
                not self._recent_connection()
                or time.monotonic() >= deadline
            ):
                return None
            time.sleep(0.002)

    def _serve_connection(
        self,
        connection: Any,
        reader: Any,
        request: dict[str, Any],
    ) -> None:
        keep_open = False
        try:
            keep_open = self._execute_request(connection, reader, request)
        except OSError:
            pass
        finally:
            if not keep_open:
                try:
                    connection.close()
                except OSError:
                    pass

    def serve_pending(self) -> None:
        """Carry out every operation waiting at this loop boundary."""

        while True:
            # A request deferred while another message was handled was
            # accepted before anything still waiting, so it is served first to
            # keep acceptance order.
            held = self.take_deferred()
            if held is not None:
                self._serve_connection(*held)
                continue
            item = self.take_pending_request()
            if item is None:
                return
            connection, reader, request = item
            keep_open = False
            try:
                keep_open = self._execute_request(connection, reader, request)
            except OSError as exc:
                # A failure while the operation ran still owes the caller an
                # outcome; a connection already gone ignores the reply.
                self.answer_failure(connection, request, exc)
            except Exception as exc:  # noqa: BLE001 - one request never kills the daemon
                try:
                    self.log(
                        "[daemon] request failed: "
                        f"{type(exc).__name__}: {exc}"
                    )
                except Exception:  # noqa: BLE001 - reporting never stops the loop
                    pass
                self.answer_failure(connection, request, exc)
            finally:
                if not keep_open:
                    try:
                        connection.close()
                    except OSError:
                        pass

    def execute_request(
        self,
        connection: Any,
        reader: Any,
        request: dict[str, Any],
    ) -> bool:
        return self._execute_request(connection, reader, request)

    def _send_request_error(
        self,
        connection: Any,
        error: daemon_api.ApiError,
        operation: str = "",
        request_id: str = "",
    ) -> None:
        _Sender(connection).send(
            daemon_api.error_frame(error, operation, request_id)
        )

    def answer_failure(
        self,
        connection: Any,
        request: Mapping[str, Any] | None,
        exc: BaseException,
    ) -> None:
        """Answer a request that failed with the contract's error outcome.

        A request is never left without an outcome: an operation that could
        not complete reports the internal failure instead of the connection
        being closed silently.
        """

        fields = request if isinstance(request, Mapping) else {}
        message = f"{type(exc).__name__}: {exc}"
        try:
            self._send_request_error(
                connection,
                daemon_api.ApiError(daemon_api.INTERNAL_ERROR, message),
                str(fields.get("operation") or ""),
                str(fields.get("request_id") or ""),
            )
        except OSError:
            pass

    # ------------------------------------------------------------ execution

    def _request_project(
        self, operation: str, params: Mapping[str, Any]
    ) -> str:
        """The project the named request belongs to, or '' when it has none."""

        from .ledger import Ledger

        db_path = self.home / "ledger.sqlite3"
        if not db_path.exists():
            return ""
        ledger = Ledger(db_path)
        try:
            project_id, _targeted = project_resolution.resolve_request_project(
                ledger, operation, params
            )
            return project_id
        finally:
            ledger.close()

    def _dispatch_operation(
        self, item: tuple[Any, Any, dict[str, Any]]
    ) -> None:
        """Hand one accepted operation to the work that carries it out."""

        request = item[2]
        read_project = self._state_read_project(request)
        if read_project:
            # A state read of a project whose work runs now reports the state
            # as it stands at the moment of the read and is never queued
            # behind that work. With no work running there is nothing to wait
            # behind, so the read keeps its ordinary place in the loop. The
            # read is its addressed project's own work, so its thread carries
            # that project and no other.
            self._remember_request_project(
                str(request.get("request_id") or ""), read_project
            )
            threading.Thread(
                target=self._serve_connection,
                args=item,
                name=f"forgel-project-queue-{read_project}-state-read",
                daemon=True,
            ).start()
            return
        project_id = self._route_project(request)
        if project_id:
            self._remember_request_project(
                str(request.get("request_id") or ""), project_id
            )
            self._enqueue_project(project_id, item)
        else:
            self._enqueue(item)

    def _begin_tracking(
        self,
        request_id: str,
        operation: str,
        params: Mapping[str, Any],
        context: Mapping[str, Any],
    ) -> api_requests.RequestHandle | None:
        if not request_id:
            return None
        try:
            project_id = self._request_project(operation, params)
        except Exception:  # noqa: BLE001 - tracking never blocks a request
            project_id = ""
        argv = [str(item) for item in (params.get("argv") or [])]
        interruptible = operation == "say" or (
            operation == daemon_api.COMMAND_OPERATION
            and bool(argv)
            and argv[0] == "say"
        )
        stdin_context = context.get("stdin") or {}
        answerable = (
            bool(stdin_context.get("answerable", True))
            if isinstance(stdin_context, dict)
            else False
        )
        try:
            return self._requests.begin(
                request_id,
                operation,
                project_id,
                interruptible=interruptible,
                answerable=answerable,
            )
        except api_requests.RequestConflict as exc:
            raise daemon_api.ApiError(
                daemon_api.INVALID_PARAMS, str(exc)
            ) from exc

    def _execute_request(
        self,
        connection: Any,
        reader: Any,
        request: dict[str, Any],
    ) -> bool:
        from . import (
            client_cli,
            entry,
            preemption,
            process_state,
            sqlite_requirement,
        )

        sender = _Sender(connection)
        operation = str(request.get("operation") or "")
        params = request.get("params") or {}
        context = request.get("context") or {}
        if not sqlite_requirement.is_supported():
            message = sqlite_requirement.refusal_message()
            request_id = str(request.get("request_id") or "")
            if operation == daemon_api.STREAM_OPERATION:
                sender.send(
                    daemon_api.error_frame(
                        daemon_api.ApiError(
                            daemon_api.OPERATION_FAILED, message
                        ),
                        operation,
                        request_id,
                    )
                )
            else:
                sender.send(
                    daemon_api.terminal_frame(
                        operation,
                        result=None,
                        code=1,
                        failure=message,
                        client_operation=(
                            operation != daemon_api.COMMAND_OPERATION
                        ),
                        request_id=request_id,
                    )
                )
            return False
        if operation == daemon_api.STREAM_OPERATION:
            try:
                return self.stream.subscribe(connection, request)
            except Exception as exc:  # noqa: BLE001 - keep the daemon up
                self.log(f"[daemon] event stream subscription failed: {exc}")
                try:
                    self._send_request_error(
                        connection,
                        daemon_api.ApiError(
                            daemon_api.INTERNAL_ERROR, str(exc)
                        ),
                        operation,
                    )
                except OSError:
                    pass
                return False
        request_id = str(request.get("request_id") or "")
        handled = (
            operation in api_questions.HANDLED_OPERATIONS
            or operation in api_settings.HANDLED_OPERATIONS
        )
        arguments = (
            []
            if handled
            else daemon_api.argv_for_operation(
                operation, params, context, self.home
            )
        )
        client_operation = operation != daemon_api.COMMAND_OPERATION
        cwd = str(context.get("cwd") or self.home)
        environment = context.get("env")
        if not isinstance(environment, dict):
            environment = None
        stdin_context = context.get("stdin") or {}
        isatty = bool(stdin_context.get("isatty", False))
        present = bool(stdin_context.get("present", False))
        answerable = bool(stdin_context.get("answerable", True))
        request_input = (
            _ReplyInput(reader, sender, isatty, present, answerable)
            if present
            else None
        )

        handle: api_requests.RequestHandle | None = None
        if request_id:
            try:
                handle = self._begin_tracking(
                    request_id, operation, params, context
                )
            except daemon_api.ApiError as exc:
                self._send_request_error(
                    connection, exc, operation, request_id
                )
                return False
            with self._input_lock:
                self._inputs[request_id] = reader

        code = 0
        system_exit = False
        failure = ""
        api_error: daemon_api.ApiError | None = None
        result: dict[str, Any] | None = None

        guard = (
            preemption.owner_message_guard()
            if operation == "say"
            else contextlib.nullcontext()
        )
        if client_operation:
            capture: Any = client_cli.capture_result()
        elif operation == daemon_api.COMMAND_OPERATION:
            # A forwarded command's answer is written to its output; record
            # the envelope it reports without keeping it off that output.
            capture = client_cli.reported_result()
        else:
            capture = None
        stdout_relay = _ReplyOutput(sender, "stdout")
        stderr_relay = _ReplyOutput(sender, "stderr")
        operation_handle = event_stream.begin_operation(
            self.home, operation, params, context
        )
        try:
            with (
                guard,
                api_requests.active(handle),
                preemption.request_execution(),
                process_state.request_view(
                    cwd=cwd,
                    environ=environment,
                    stdout=stdout_relay,
                    stderr=stderr_relay,
                    stdin=request_input,
                ),
            ):
                capture_context = (
                    capture if capture is not None else contextlib.nullcontext()
                )
                with capture_context as captured:
                    try:
                        if handled:
                            if operation in api_settings.HANDLED_OPERATIONS:
                                result = api_settings.execute(
                                    operation, self.home, params
                                )
                            else:
                                result = api_questions.execute(
                                    operation,
                                    self.home,
                                    params,
                                    self._requests,
                                )
                            code = 0 if result.get("ok") else 1
                            if (
                                str(context.get("surface") or "json")
                                != "json"
                            ):
                                message = str(
                                    result.get("text")
                                    if result.get("ok")
                                    else result.get("error")
                                )
                                if message:
                                    stream = (
                                        sys.stdout
                                        if result.get("ok")
                                        else sys.stderr
                                    )
                                    stream.write(message + "\n")
                        else:
                            code = int(entry.execute(arguments))
                    except daemon_api.ApiError as exc:
                        api_error = exc
                        failure = exc.message
                        code = 1
                    except SystemExit as exc:
                        system_exit = True
                        value = exc.code
                        if value is None:
                            code = 0
                        elif isinstance(value, int):
                            code = int(value)
                        else:
                            failure = str(value)
                            try:
                                sys.stderr.write(failure + "\n")
                            except OSError:
                                pass
                            code = 1
                    except Exception as exc:  # noqa: BLE001 - keep daemon up
                        failure = f"{type(exc).__name__}: {exc}"
                        try:
                            sys.stderr.write(traceback.format_exc())
                        except OSError:
                            pass
                        code = 1
                    recorded = getattr(captured, "result", None)
                    if isinstance(recorded, dict) and result is None:
                        result = recorded
        finally:
            for relay in (stdout_relay, stderr_relay):
                try:
                    relay.flush()
                except Exception:  # noqa: BLE001 - closing output never fails
                    pass
            if handle is not None:
                self._requests.finish(handle)
                self._forget_request_project(request_id)
            if request_id:
                with self._input_lock:
                    if self._inputs.get(request_id) is reader:
                        del self._inputs[request_id]
        event_stream.finish_operation(operation_handle, code, failure)
        if api_error is not None:
            sender.send(
                daemon_api.error_frame(api_error, operation, request_id)
            )
            return False
        command_reason = ""
        if (
            operation == daemon_api.COMMAND_OPERATION
            and code != 0
            and isinstance(result, dict)
        ):
            command_reason = str(result.get("error") or "").strip()
        sender.send(
            daemon_api.terminal_frame(
                operation,
                result=result,
                code=code,
                failure=failure,
                reason=command_reason,
                system_exit=system_exit,
                client_operation=client_operation,
                request_id=request_id,
            )
        )
        return False

    def _drain_pending_requests(self) -> None:
        """Answer the project operations already accepted before closing.

        A request sent while the interface closes still belongs to its project
        and is answered by that project's own work; a closing interface waits
        for it rather than dropping it. Only when nothing waits any more, or
        the drain limit is reached, does the interface abort what remains.
        """

        deadline = time.monotonic() + PROJECT_DRAIN_SECONDS
        while time.monotonic() < deadline:
            with self._project_condition:
                pending = [
                    key
                    for key, queue in self._project_incoming.items()
                    if queue
                ]
                active = bool(self._project_lanes)
            for key in pending:
                self._wake_project_lane(key)
            with self._inflight_lock:
                now = time.monotonic()
                routing = any(
                    now - started <= ROUTING_GRACE_SECONDS
                    for started in self._inflight.values()
                )
            selector = selectors.DefaultSelector()
            try:
                selector.register(self._listener, selectors.EVENT_READ)
                ready = bool(selector.select(0))
            except (OSError, ValueError):
                ready = False
            finally:
                try:
                    selector.close()
                except OSError:
                    pass
            if not pending and not active and not routing and not ready:
                return
            time.sleep(0.005)

    def close(self) -> None:
        self._drain_pending_requests()
        self._closed.set()
        self._stop_accepting()
        self._remove_access_files()
        try:
            self._listener.close()
        except OSError:
            pass
        self.stream.close()
        with self._deferred_lock:
            queued = list(self._deferred)
            self._deferred.clear()
        with self._incoming_condition:
            queued.extend(self._incoming)
            self._incoming.clear()
            self._incoming_condition.notify_all()
        with self._project_condition:
            for waiting in self._project_incoming.values():
                queued.extend(waiting)
            self._project_incoming.clear()
            self._project_condition.notify_all()
        for connection, _reader, _request in queued:
            abort = getattr(connection, "abort", None)
            try:
                if callable(abort):
                    abort()
                else:
                    connection.close()
            except OSError:
                pass
        with self._inflight_lock:
            inflight = list(self._inflight)
        for connection in inflight:
            try:
                connection.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
            try:
                connection.close()
            except OSError:
                pass

    def _stop_accepting(self) -> None:
        """Wake the accept loop and wait for the thread and its sockets to end."""

        try:
            self._wake_out.send(b"x")
        except OSError:
            pass
        if self._accept_thread is not threading.current_thread():
            self._accept_thread.join(5.0)
        for channel in (self._wake_in, self._wake_out):
            try:
                channel.close()
            except OSError:
                pass


class DaemonUnavailable(RuntimeError):
    """The daemon could not be reached or could not be started."""


def _home_path(explicit: str | None) -> Path:
    if explicit:
        return Path(explicit).expanduser()
    raw = os.environ.get("FORGEL_HOME") or str(Path.home() / ".forgel")
    return Path(raw).expanduser()


def _explicit_home(argv: Sequence[str]) -> str | None:
    value: str | None = None
    index = 0
    while index < len(argv):
        token = argv[index]
        if token == "--home" and index + 1 < len(argv):
            value = argv[index + 1]
            index += 1
        elif token.startswith("--home="):
            value = token.split("=", 1)[1]
        index += 1
    return value


def _prepare_environment(arguments: Sequence[str]) -> None:
    """Load the local .env files so the daemon home matches the invocation.

    The operation itself loads the same files inside the daemon, so a
    malformed file is reported by the operation on the daemon side with its
    documented failure; the invoking side only needs whatever the files say
    about which daemon serves this invocation.
    """

    from .local_env import LocalEnvError, load_local_env

    try:
        load_local_env(Path.cwd(), None)
        load_local_env(None, _home_path(_explicit_home(arguments)))
    except LocalEnvError:
        return


def _parse_ok(arguments: Sequence[str]) -> bool:
    """Whether the command line parses, without letting argparse write."""

    from . import cli, client

    name = arguments[0]
    use_client = name in client.CLIENT_COMMANDS or (
        name in client.JSON_COMMANDS and "--json" in arguments
    )
    parser: argparse.ArgumentParser = (
        client.build_parser() if use_client else cli.build_parser()
    )
    sink = io.StringIO()
    try:
        with contextlib.redirect_stdout(sink), contextlib.redirect_stderr(sink):
            parser.parse_args(list(arguments))
    except SystemExit:
        return False
    return True


def should_forward(arguments: Sequence[str]) -> bool:
    """Whether this command line is an operation forwarded to the daemon."""

    if not arguments:
        return False
    name = str(arguments[0])
    if name in DIRECT_COMMANDS:
        return False
    if name.startswith("-"):
        return False
    from . import cli

    if name not in set(cli._operation_names(cli.build_parser())):
        return False
    if any(item in {"-h", "--help"} for item in arguments[1:]):
        return False
    return _parse_ok(arguments)


def _new_request_id() -> str:
    """A client-chosen identifier for one forwarded request."""

    return "cli-" + uuid.uuid4().hex


def _failure_envelope(arguments: Sequence[str], message: str) -> None:
    """Report a daemon failure in the surface's documented failure shape."""

    lang = detect_language(" ".join(arguments), "en")
    print(_t(lang, "cli_error", error=message), file=sys.stderr)
    if "--json" not in arguments:
        return
    kind = _KINDS.get(str(arguments[0]), str(arguments[0]).replace("-", "_"))
    data = {
        "ok": False,
        "kind": kind,
        "text": "",
        "error": message,
    }
    print(json.dumps(data, ensure_ascii=False))


def _start_daemon(
    settings: Any, ledger: Any, log: Callable[[str], None]
) -> dict[str, Any]:
    from . import daemon as daemon_module

    return daemon_module.ensure_daemon(settings, ledger, log)


def _recorded_daemon(settings: Any) -> bool:
    """Whether this engine home records a live daemon that owns its lock."""

    from .daemon import _live_daemon_owner
    from .ledger import Ledger

    db_path = Path(settings.db_path)
    if not db_path.exists():
        return False
    try:
        ledger = Ledger(db_path, read_only=True)
    except Exception:  # noqa: BLE001 - an unreadable record is no daemon
        return False
    try:
        return _live_daemon_owner(ledger) is not None
    except Exception:  # noqa: BLE001 - an unreadable record is no daemon
        return False
    finally:
        try:
            ledger.close()
        except Exception:  # noqa: BLE001 - closing a probe never fails
            pass


def _wait_local_endpoint(home: Path, seconds: float) -> LocalEndpoint | None:
    deadline = time.monotonic() + seconds
    while True:
        try:
            found = daemon_http.read_local_access(home)
        except daemon_http.AccessRefused:
            found = None
        if found is not None:
            address, port, credential = found
            probe = daemon_http.connect_tcp(address, port, timeout=0.5)
            if probe is not None:
                probe.close()
                return LocalEndpoint(address, port, credential)
        if time.monotonic() >= deadline:
            return None
        time.sleep(0.05)


def _connect_or_start(
    arguments: Sequence[str],
) -> tuple[LocalEndpoint, Path, bool]:
    """Return the local endpoint, the home and whether a daemon runs.

    The last value says whether a live daemon is recorded for this home. An
    endpoint already open while none is recorded is an unexpected listener, so
    its answer is awaited only for a bounded time.
    """

    from .config import Settings
    from .ledger import Ledger

    settings = Settings.from_env(_explicit_home(arguments))
    try:
        found = daemon_http.read_local_access(settings.home)
    except daemon_http.AccessRefused as exc:
        raise DaemonUnavailable(str(exc)) from exc
    if found is not None:
        address, port, credential = found
        probe = daemon_http.connect_tcp(address, port, timeout=0.5)
        if probe is not None:
            probe.close()
            return (
                LocalEndpoint(address, port, credential),
                settings.home,
                _recorded_daemon(settings),
            )
    from .daemon import _live_daemon_owner

    ledger = Ledger(settings.db_path)
    try:
        owner = _live_daemon_owner(ledger)
        if owner is not None:
            waited = _wait_local_endpoint(settings.home, 2.0)
            if waited is not None:
                return waited, settings.home, True
            raise DaemonUnavailable(
                "the recorded background worker is not answering on its "
                "local daemon HTTP endpoint"
            )
        try:
            info = _start_daemon(settings, ledger, lambda _message: None)
        except Exception as exc:  # noqa: BLE001 - report the failure reason
            raise DaemonUnavailable(
                f"the daemon could not be started: {exc}"
            ) from exc
        if not info.get("running"):
            log_path = str(info.get("log") or "")
            detail = f"; see {log_path}" if log_path else ""
            raise DaemonUnavailable(
                "the daemon could not be started" + detail
            )
    finally:
        ledger.close()
    budget = float(
        os.environ.get("FORGEL_DAEMON_CONNECT", CONNECT_SECONDS)
        or CONNECT_SECONDS
    )
    waited = _wait_local_endpoint(settings.home, max(0.1, budget))
    if waited is None:
        log_path = str(info.get("log") or "")
        detail = f"; see {log_path}" if log_path else ""
        raise DaemonUnavailable(
            "the daemon did not open its local HTTP endpoint" + detail
        )
    return waited, settings.home, True


def _verify_daemon(
    endpoint: LocalEndpoint, timeout: float, instance: str
) -> None:
    """Establish that the listener at ``endpoint`` is this home's daemon."""

    label = f"{endpoint.address}:{endpoint.port}"
    deadline = time.monotonic() + max(0.05, timeout)
    connection = daemon_http.connect_tcp(
        endpoint.address,
        endpoint.port,
        timeout=max(0.001, deadline - time.monotonic()),
    )
    if connection is None:
        raise DaemonUnavailable(
            f"the daemon endpoint at {label} did not accept a connection"
        )
    try:
        daemon_http.send_http_request(
            connection,
            endpoint.address,
            endpoint.port,
            "GET",
            daemon_http.HANDSHAKE_PATH,
            {daemon_http.VERSION_HEADER: str(daemon_api.API_VERSION)},
        )
        try:
            response = daemon_http.HttpResponseReader(connection, deadline)
            body = response.read_body()
        except TimeoutError as exc:
            raise DaemonUnavailable(
                f"the daemon endpoint at {label} did not answer as the daemon "
                f"within {timeout:g} seconds; refusing to wait indefinitely"
            ) from exc
        except (OSError, ValueError, ConnectionError) as exc:
            raise DaemonUnavailable(
                f"the listener at {label} does not answer as the daemon; "
                "refusing to send the request"
            ) from exc
        if response.status != 200:
            raise DaemonUnavailable(
                f"the listener at {label} does not answer as the daemon; "
                "refusing to send the request"
            )
        try:
            payload = json.loads(body.decode("utf-8"))
        except (UnicodeDecodeError, ValueError):
            payload = None
        if (
            not isinstance(payload, dict)
            or payload.get("type") != "daemon"
            or payload.get("ok") is not True
            or str(payload.get("instance") or "") != instance
        ):
            raise DaemonUnavailable(
                f"the listener at {label} does not answer as the daemon; "
                "refusing to send the request"
            )
    finally:
        try:
            connection.close()
        except OSError:
            pass


def _redact_token(message: str, token: str) -> str:
    if token:
        return message.replace(token, "[redacted]")
    return message


def _daemon_error_envelope(payload: Any) -> tuple[str, str] | None:
    """The code and message of one daemon error envelope, or None."""

    if not isinstance(payload, dict):
        return None
    if payload.get("type") != "error" or payload.get("ok") is not False:
        return None
    version = payload.get("api_version")
    if not isinstance(version, (int, float)) or isinstance(version, bool):
        return None
    error = payload.get("error")
    if not isinstance(error, dict):
        return None
    return str(error.get("code") or ""), str(error.get("message") or "")


def _remote_refusal_message(
    endpoint: remote_client.RemoteEndpoint,
    status: int,
    code: str,
    message: str,
) -> str:
    label = endpoint.label
    detail = message or f"the request was refused with HTTP status {status}"
    if status == 401:
        return (
            f"access refused by the remote daemon at {label}: {detail}; the "
            "remote access token is missing, unknown, revoked or not "
            f"accepted; check {remote_client.TOKEN_VARIABLE} or create a new "
            "token on the daemon machine"
        )
    if code == "unprotected_channel":
        return (
            f"the remote daemon at {label} refused the request: a protected "
            "channel is required, but the encrypted channel was not confirmed "
            f"to the daemon ({detail})"
        )
    if code == "remote_access_disabled":
        return (
            f"access refused by the remote daemon at {label}: remote access "
            f"is disabled on the daemon ({detail})"
        )
    return f"access refused by the remote daemon at {label}: {detail}"


def _verify_remote_daemon(
    endpoint: remote_client.RemoteEndpoint, timeout: float
) -> None:
    """Establish that the remote endpoint answers as a daemon, without token."""

    started = time.monotonic()
    connection = remote_client.connect(endpoint, timeout)
    deadline = started + max(0.05, timeout)
    try:
        try:
            remote_client.send_request(
                connection,
                endpoint,
                "GET",
                daemon_http.HANDSHAKE_PATH,
                {daemon_http.VERSION_HEADER: str(daemon_api.API_VERSION)},
            )
            response = daemon_http.HttpResponseReader(connection, deadline)
            body = response.read_body()
        except TimeoutError as exc:
            raise remote_client.RemoteConnectionError(
                f"the remote daemon at {endpoint.label} did not answer as the "
                f"daemon within {timeout:g} seconds; refusing to wait "
                "indefinitely"
            ) from exc
        except (OSError, ValueError, ConnectionError) as exc:
            raise remote_client.RemoteConnectionError(
                f"the listener at {endpoint.label} does not answer as the "
                "daemon; refusing to send the request"
            ) from exc
    finally:
        try:
            connection.close()
        except OSError:
            pass
    try:
        payload = json.loads(body.decode("utf-8"))
    except (UnicodeDecodeError, ValueError):
        payload = None
    if response.status == 200:
        if (
            not isinstance(payload, dict)
            or payload.get("type") != "daemon"
            or payload.get("ok") is not True
            or not isinstance(payload.get("instance"), str)
            or not payload.get("instance")
        ):
            raise remote_client.RemoteConnectionError(
                f"the listener at {endpoint.label} does not answer as the "
                "daemon; refusing to send the request"
            )
        return
    details = _daemon_error_envelope(payload)
    if details is not None:
        code, message = details
        if response.status == 401 and code == "unauthorized":
            # The daemon requires the access token for a remote request; the
            # authenticated operation carries it over the verified channel.
            return
        if response.status == 403:
            raise remote_client.RemoteConnectionError(
                _remote_refusal_message(endpoint, 403, code, message)
            )
        raise remote_client.RemoteConnectionError(
            f"the remote daemon at {endpoint.label} refused the request: "
            f"{message or code or f'HTTP status {response.status}'}"
        )
    raise remote_client.RemoteConnectionError(
        f"the listener at {endpoint.label} does not answer as the daemon; "
        "refusing to send the request"
    )


class _OperationChannel:
    """Client side HTTP channel for one operation and its answer input."""

    def __init__(
        self, endpoint: Any, deadline: float | None
    ) -> None:
        self.endpoint = endpoint
        self.deadline = deadline
        self.connection: socket.socket | None = None
        self.request_id = ""
        self.request_sent = False

    def _remote(self) -> bool:
        return isinstance(self.endpoint, remote_client.RemoteEndpoint)

    def _timeout(self, default: float) -> float:
        if self.deadline is None:
            return default
        remaining = self.deadline - time.monotonic()
        if remaining <= 0:
            raise TimeoutError("timed out waiting for the daemon")
        return max(0.001, min(default, remaining))

    def _connect_timeout(self) -> float:
        if self._remote():
            return remote_client.connect_timeout(CONNECT_SECONDS)
        return CONNECT_SECONDS

    def _connect(self, timeout: float) -> Any:
        if self._remote():
            return remote_client.connect(self.endpoint, timeout)
        return daemon_http.connect_tcp(
            self.endpoint.address,
            self.endpoint.port,
            timeout=timeout,
        )

    def _send_http(
        self,
        connection: socket.socket,
        method: str,
        target: str,
        headers: Mapping[str, str],
        body: bytes | None = None,
    ) -> None:
        if self._remote():
            remote_client.send_request(
                connection, self.endpoint, method, target, headers, body
            )
            return
        daemon_http.send_http_request(
            connection,
            self.endpoint.address,
            self.endpoint.port,
            method,
            target,
            headers,
            body,
        )

    def send_frame(self, frame: Mapping[str, Any]) -> None:
        if not self.request_sent:
            self._send_request(frame)
        else:
            self._send_input(frame)

    def _send_request(self, frame: Mapping[str, Any]) -> None:
        operation = str(frame.get("operation") or "")
        version = frame.get("api_version", daemon_api.API_VERSION)
        body_object: dict[str, Any] = {}
        if frame.get("params") is not None:
            body_object["params"] = frame.get("params")
        if frame.get("context") is not None:
            body_object["context"] = frame.get("context")
        if frame.get("request_id"):
            body_object["request_id"] = frame.get("request_id")
        body = json.dumps(body_object, ensure_ascii=False).encode("utf-8")
        self.request_id = str(frame.get("request_id") or "")
        connection = self._connect(self._timeout(self._connect_timeout()))
        if connection is None:
            raise ConnectionError(
                "the daemon endpoint at "
                f"{self.endpoint.address}:{self.endpoint.port} did not accept "
                "a connection"
            )
        self.connection = connection
        self._send_http(
            connection,
            "POST",
            daemon_http.operation_target(operation),
            {
                daemon_http.AUTH_HEADER: "Bearer " + self.endpoint.credential,
                daemon_http.VERSION_HEADER: str(version),
                "Content-Type": "application/json",
            },
            body,
        )
        self.request_sent = True

    def _send_input(self, frame: Mapping[str, Any]) -> None:
        if not self.request_id:
            return
        kind = str(frame.get("type") or "")
        if kind not in {"stdin", "stdin_eof"}:
            return
        body_object: dict[str, Any] = {"type": kind}
        if kind == "stdin":
            body_object["data"] = str(frame.get("data") or "")
        body = json.dumps(body_object, ensure_ascii=False).encode("utf-8")
        timeout = self._timeout(self._connect_timeout())
        connection = self._connect(timeout)
        if connection is None:
            return
        try:
            self._send_http(
                connection,
                "POST",
                daemon_http.input_target(self.request_id),
                {
                    daemon_http.AUTH_HEADER: "Bearer "
                    + self.endpoint.credential,
                    daemon_http.VERSION_HEADER: str(daemon_api.API_VERSION),
                    "Content-Type": "application/json",
                },
                body,
            )
            wait = timeout if self._remote() else CONNECT_SECONDS
            response = daemon_http.HttpResponseReader(
                connection, time.monotonic() + wait
            )
            response.read_body()
        except (
            OSError,
            ValueError,
            TimeoutError,
            remote_client.RemoteConnectionError,
        ):
            pass
        finally:
            try:
                connection.close()
            except OSError:
                pass


def _stdin_context() -> dict[str, bool]:
    from . import process_state

    stream = process_state.stdin_stream()
    stdin_present = stream is not None
    try:
        stdin_isatty = bool(stream.isatty()) if stdin_present else False
    except (AttributeError, OSError, ValueError):
        stdin_isatty = False
    stdin_answerable = False
    if stdin_present and not stdin_isatty:
        try:
            mode = os.fstat(stream.fileno()).st_mode
        except (AttributeError, OSError, ValueError):
            stdin_answerable = True
        else:
            stdin_answerable = not stat.S_ISCHR(mode)
    return {
        "present": stdin_present,
        "isatty": stdin_isatty,
        "answerable": stdin_answerable,
    }


# Failure codes that reject the request itself rather than report an
# operation that ran; they are reported in the surface's failure shape.
_PROTOCOL_CODES = frozenset(
    {
        daemon_api.VERSION_MISMATCH,
        daemon_api.MALFORMED_REQUEST,
        daemon_api.UNSUPPORTED_OPERATION,
        daemon_api.INVALID_PARAMS,
        daemon_api.INTERNAL_ERROR,
    }
)


def _result_outcome(
    arguments: Sequence[str],
    request: Mapping[str, Any],
    frame: Mapping[str, Any],
    out_stream: Any,
    token: str = "",
) -> int:
    """Relay the daemon's structured result; return the operation's status."""

    operation = str(request.get("operation") or "")
    result = frame.get("result")
    error = frame.get("error") if isinstance(frame.get("error"), dict) else {}
    raw_code = frame.get("exit_code")
    try:
        exit_code = int(raw_code) if raw_code is not None else 1
    except (TypeError, ValueError):
        exit_code = 1
    if frame.get("ok"):
        if (
            operation != daemon_api.COMMAND_OPERATION
            and isinstance(result, dict)
            and "--json" in arguments
        ):
            out_stream.write(
                _redact_token(
                    json.dumps(result, ensure_ascii=False), token
                )
                + "\n"
            )
            out_stream.flush()
        return exit_code
    if isinstance(result, dict) and operation != daemon_api.COMMAND_OPERATION:
        if "--json" in arguments:
            out_stream.write(
                _redact_token(
                    json.dumps(result, ensure_ascii=False), token
                )
                + "\n"
            )
            out_stream.flush()
        return exit_code or 1
    code = str(error.get("code") or "")
    if code in _PROTOCOL_CODES:
        _failure_envelope(
            arguments,
            _redact_token(
                str(error.get("message") or "the request failed"), token
            ),
        )
    return exit_code or 1


def _is_text_progress_line(line: str) -> bool:
    """Whether one output line is a per-piece answer text progress event."""

    text = line.strip()
    if not text.startswith("{"):
        return False
    try:
        item = json.loads(text)
    except json.JSONDecodeError:
        return False
    return (
        isinstance(item, dict)
        and item.get("kind") == "text"
        and isinstance(item.get("text"), str)
        and isinstance(item.get("live"), bool)
    )


def _http_error_details(
    response: daemon_http.HttpResponseReader,
) -> tuple[str, str]:
    try:
        body = response.read_body()
    except (OSError, TimeoutError, ValueError):
        return "", ""
    try:
        payload = json.loads(body.decode("utf-8"))
    except (UnicodeDecodeError, ValueError):
        return "", ""
    if isinstance(payload, dict):
        error = payload.get("error")
        if isinstance(error, dict):
            return (
                str(error.get("code") or ""),
                str(error.get("message") or ""),
            )
        if isinstance(error, str) and error:
            return "", error
    return "", ""


def _http_error_message(response: daemon_http.HttpResponseReader) -> str:
    return _http_error_details(response)[1]


def forward(arguments: Sequence[str]) -> int:
    """Send one operation to the daemon through the contract and relay it."""

    _prepare_environment(arguments)
    from . import sqlite_requirement

    try:
        remote = remote_client.settings_from_env()
    except remote_client.RemoteConfigError as exc:
        _failure_envelope(arguments, str(exc))
        return 1
    token = remote.token if remote is not None else ""
    try:
        if remote is None:
            endpoint, home, recorded = _connect_or_start(arguments)
        else:
            _verify_remote_daemon(
                remote, remote_client.connect_timeout(CONNECT_SECONDS)
            )
            endpoint = remote
            home = Path()
            recorded = True
    except sqlite_requirement.UnsupportedSqliteError as exc:
        _failure_envelope(arguments, str(exc))
        return 1
    except (DaemonUnavailable, remote_client.RemoteConnectionError) as exc:
        _failure_envelope(arguments, _redact_token(str(exc), token))
        return 1
    except Exception as exc:  # noqa: BLE001 - never crash without an answer
        _failure_envelope(
            arguments,
            _redact_token(f"the daemon could not be reached: {exc}", token),
        )
        return 1
    if remote is None:
        handshake_timeout = REPLY_SECONDS if not recorded else CONNECT_SECONDS
        try:
            _verify_daemon(
                endpoint, handshake_timeout, daemon_http.home_instance(home)
            )
        except DaemonUnavailable as exc:
            _failure_envelope(arguments, str(exc))
            return 1
        except Exception as exc:  # noqa: BLE001 - never crash without an answer
            _failure_envelope(
                arguments, f"the daemon could not be reached: {exc}"
            )
            return 1

    # A recorded live daemon is the one serving the operation: its work may
    # take as long as it takes and reports progress on its own connection.
    # Without one, an endpoint that answers is an unexpected listener, so the
    # wait for its answer is bounded and trickled bytes never extend it. A
    # remote daemon has accepted the operation once the verified channel is
    # established, so its wait is never bounded.
    if remote is None:
        reply_deadline = None if recorded else time.monotonic() + REPLY_SECONDS
    else:
        reply_deadline = None
    channel = _OperationChannel(endpoint, reply_deadline)
    sender = _Sender(channel)
    stdin_thread: threading.Thread | None = None
    out_stream = sys.stdout
    err_stream = sys.stderr
    pending_stdout = ""
    say_json = False
    response: daemon_http.HttpResponseReader | None = None
    if remote is None:
        label = f"{endpoint.address}:{endpoint.port}"
    else:
        label = remote.label
    try:
        environment = dict(os.environ)
        if remote is not None:
            environment.pop(remote_client.TOKEN_VARIABLE, None)
        request = daemon_api.request_from_argv(
            arguments,
            cwd=os.getcwd(),
            env=environment,
            surface="json" if "--json" in arguments else "text",
            stdin=_stdin_context(),
            request_id=_new_request_id(),
        )
        if request.get("operation") == "questions":
            # The parameterized questions command keeps its own project-scoped
            # behaviour inside the daemon; the questions operation of the
            # contract serves the documented API scope itself.
            request["operation"] = daemon_api.COMMAND_OPERATION
            request["params"] = {"argv": list(arguments)}
        say_json = (
            request.get("operation") == "say"
            and "--json" in arguments
        )
        sender.send(request)
        if channel.connection is None:
            raise ConnectionError("the request was not sent")
        if reply_deadline is not None:
            channel.connection.settimeout(
                max(0.001, reply_deadline - time.monotonic())
            )
        response = daemon_http.HttpResponseReader(
            channel.connection, reply_deadline
        )
        if response.status == 401:
            if remote is None:
                message = _http_error_message(response) or (
                    "the daemon refused the request: no valid local access "
                    "credential"
                )
            else:
                code, detail = _http_error_details(response)
                message = _remote_refusal_message(
                    remote, response.status, code, detail
                )
            _failure_envelope(arguments, _redact_token(message, token))
            return 1
        if response.status != 200:
            if remote is None:
                message = _http_error_message(response) or (
                    "the daemon refused the request with HTTP status "
                    f"{response.status}"
                )
            else:
                code, detail = _http_error_details(response)
                message = _remote_refusal_message(
                    remote, response.status, code, detail
                )
            _failure_envelope(arguments, _redact_token(message, token))
            return 1
        while True:
            try:
                line = response.read_line()
            except TimeoutError:
                _failure_envelope(
                    arguments,
                    _redact_token(
                        f"the daemon endpoint at {label} did not answer as the "
                        f"daemon within {REPLY_SECONDS:g} seconds; refusing to "
                        "wait indefinitely",
                        token,
                    ),
                )
                return 1
            if line is None:
                _failure_envelope(
                    arguments,
                    _redact_token(
                        "the daemon closed the connection before returning "
                        "an outcome",
                        token,
                    ),
                )
                return 1
            if not line.strip():
                continue
            try:
                frame = json.loads(line.decode("utf-8"))
            except (UnicodeDecodeError, ValueError):
                _failure_envelope(
                    arguments,
                    _redact_token("the daemon sent an unreadable reply", token),
                )
                return 1
            if not isinstance(frame, dict):
                _failure_envelope(
                    arguments,
                    _redact_token("the daemon sent an unreadable reply", token),
                )
                return 1
            mismatch = daemon_api.daemon_version_mismatch(frame)
            if mismatch:
                _failure_envelope(arguments, mismatch)
                return 1
            kind = frame.get("type")
            if kind == "need_stdin":
                from . import process_state

                stream = process_state.stdin_stream()
                if stream is not None and stdin_thread is None:
                    stdin_thread = threading.Thread(
                        target=_forward_stdin,
                        args=(sender, stream),
                        name="forgel-stdin",
                        daemon=True,
                    )
                    stdin_thread.start()
                elif stream is None:
                    sender.send({"type": "stdin_eof"})
                continue
            if kind == "output":
                data = _redact_token(str(frame.get("data") or ""), token)
                if frame.get("stream") == "stderr":
                    err_stream.write(data)
                    err_stream.flush()
                    continue
                if say_json:
                    # The CLI output surface keeps its established shape: the
                    # existing step and proposal updates and one closing result
                    # object, without the per-piece answer text progress events
                    # the daemon API delivers to direct contract clients.
                    pending_stdout += data
                    while "\n" in pending_stdout:
                        line_text, pending_stdout = pending_stdout.split(
                            "\n", 1
                        )
                        if _is_text_progress_line(line_text):
                            continue
                        out_stream.write(line_text + "\n")
                    out_stream.flush()
                    continue
                out_stream.write(data)
                out_stream.flush()
                continue
            if kind == "result":
                if pending_stdout:
                    if not (
                        say_json
                        and _is_text_progress_line(pending_stdout)
                    ):
                        out_stream.write(pending_stdout)
                    pending_stdout = ""
                    out_stream.flush()
                return _result_outcome(
                    arguments, request, frame, out_stream, token
                )
            _failure_envelope(
                arguments,
                _redact_token(f"the daemon sent an unknown reply '{kind}'", token),
            )
            return 1
    except remote_client.RemoteConnectionError as exc:
        _failure_envelope(arguments, _redact_token(str(exc), token))
        return 1
    except TimeoutError:
        _failure_envelope(
            arguments,
            _redact_token(
                f"the daemon endpoint at {label} did not answer as the daemon "
                f"within {REPLY_SECONDS:g} seconds; refusing to wait "
                "indefinitely",
                token,
            ),
        )
        return 1
    except OSError as exc:
        _failure_envelope(
            arguments,
            _redact_token(f"the daemon connection failed: {exc}", token),
        )
        return 1
    except ValueError as exc:
        _failure_envelope(
            arguments,
            _redact_token(f"the daemon sent an unreadable reply: {exc}", token),
        )
        return 1
    finally:
        if pending_stdout:
            out_stream.write(pending_stdout)
            out_stream.flush()
        if response is not None:
            response.close()
        if channel.connection is not None:
            try:
                channel.connection.close()
            except OSError:
                pass


def _forward_stdin(sender: _Sender, stream: Any) -> None:
    if stream is None:
        sender.send({"type": "stdin_eof"})
        return
    try:
        while True:
            line = stream.readline()
            if not line:
                break
            if not isinstance(line, str):
                line = str(line)
            sender.send({"type": "stdin", "data": line})
    except (
        OSError,
        ValueError,
        AttributeError,
        TimeoutError,
        remote_client.RemoteConnectionError,
    ):
        pass
    finally:
        sender.send({"type": "stdin_eof"})
