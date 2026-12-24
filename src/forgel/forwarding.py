"""Serve client operations through the versioned daemon API contract.

The invoking process only hands a structured request to the running daemon and
relays the outcome or the failure unchanged. The daemon takes the request up
between loop iterations on its main thread, executes the operation there and
answers with the contract's structured result. Daemon lifecycle operations
(start, state and stop) never pass through this module; they control the loop
rather than being served by it.
"""

from __future__ import annotations

import argparse
import contextlib
import hashlib
import io
import json
import os
import select
import socket
import stat
import sys
import tempfile
import threading
import time
import traceback
import uuid
from collections import deque
from pathlib import Path
from typing import Any, Callable, Iterator, Mapping, Sequence

from . import api_questions, api_requests, daemon_api, event_stream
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
# How long a client waits for an answer from an endpoint that no recorded
# live daemon backs. Such a listener is unexpected, so the client fails with a
# clear refusal instead of waiting on it; a real daemon's operation may take
# as long as the work takes.
REPLY_SECONDS = 5.0


def standard_socket_path(home: Path | str) -> Path:
    """The standard endpoint the daemon for ``home`` listens on."""

    return Path(home).expanduser().resolve() / "daemon.sock"


def alternate_socket_path(home: Path | str) -> Path:
    """The endpoint used when the standard one is not directly usable."""

    root = Path(home).expanduser().resolve()
    digest = hashlib.sha256(str(root).encode("utf-8")).hexdigest()[:24]
    return Path(tempfile.gettempdir()) / f"forgel-{digest}.sock"


def socket_paths(home: Path | str) -> tuple[Path, Path]:
    """The standard and the alternate endpoint for ``home``, in that order."""

    return standard_socket_path(home), alternate_socket_path(home)


def socket_path(home: Path | str) -> Path:
    """The endpoint the daemon for ``home`` is listening on."""

    standard, alternate = socket_paths(home)
    if standard.exists() or not alternate.exists():
        return standard
    return alternate


def _current_uid() -> int:
    """The effective user id of this process."""

    return os.geteuid()


def endpoint_trust(path: Path) -> tuple[str, str]:
    """Whether a client may talk to the endpoint at ``path``.

    Returns ``("trusted", "")`` when a socket owned by the current user and
    private to that user exists there, ``("absent", "")`` when no socket is
    there, and ``("refused", reason)`` when a socket is there that does not
    belong to the current user or is not private to it.
    """

    try:
        info = os.lstat(path)
    except FileNotFoundError:
        return "absent", ""
    except OSError as exc:
        return "refused", (
            f"the daemon endpoint at {path} cannot be inspected: {exc}"
        )
    if not stat.S_ISSOCK(info.st_mode):
        return "absent", ""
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
        f"the daemon endpoint at {path} is not owned by the current user "
        "and private to it; refusing to connect"
    )


def _read_frame(
    reader: "FrameReader", deadline: float | None = None
) -> dict[str, Any] | None:
    item = reader.read(deadline=deadline)
    if item is None:
        return None
    if not isinstance(item, dict):
        raise ValueError("the frame is not a JSON object")
    return item


class FrameReader:
    """Newline-delimited JSON frames over one blocking socket."""

    def __init__(self, connection: socket.socket) -> None:
        self.connection = connection
        self.buffer = bytearray()

    def read(self, deadline: float | None = None) -> Any | None:
        """Read one frame; fail at ``deadline`` regardless of trickled bytes.

        ``deadline`` is an absolute moment on the monotonic clock. When it is
        set, a listener that sends bytes without completing a frame cannot
        extend the wait.
        """

        while True:
            index = self.buffer.find(b"\n")
            if index >= 0:
                line = bytes(self.buffer[:index])
                del self.buffer[: index + 1]
                if not line.strip():
                    continue
                try:
                    return json.loads(line.decode("utf-8"))
                except (UnicodeDecodeError, json.JSONDecodeError) as exc:
                    raise ValueError("the frame is not valid JSON") from exc
            if deadline is not None:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise TimeoutError("timed out waiting for the daemon")
                self.connection.settimeout(remaining)
            chunk = self.connection.recv(65536)
            if not chunk:
                return None
            self.buffer.extend(chunk)


class _Sender:
    def __init__(self, connection: socket.socket) -> None:
        self.connection = connection
        self.lock = threading.Lock()

    def send(self, item: dict[str, Any]) -> None:
        payload = (
            json.dumps(item, ensure_ascii=False) + "\n"
        ).encode("utf-8")
        with self.lock:
            try:
                self.connection.sendall(payload)
            except OSError:
                pass


class _SocketOutput(io.TextIOBase):
    """A text stream whose writes are relayed to the invoking process."""

    def __init__(self, sender: _Sender, name: str) -> None:
        super().__init__()
        self._sender = sender
        self._name = name

    @property
    def encoding(self) -> str:  # type: ignore[override]
        return "utf-8"

    def writable(self) -> bool:
        return True

    def isatty(self) -> bool:
        return False

    def write(self, text: str) -> int:  # type: ignore[override]
        if not isinstance(text, str):
            text = str(text)
        if text:
            self._sender.send(
                {
                    "api_version": daemon_api.API_VERSION,
                    "type": "output",
                    "stream": self._name,
                    "data": text,
                }
            )
        return len(text)

    def flush(self) -> None:
        return None

    def fileno(self) -> int:
        raise io.UnsupportedOperation("fileno")


class _SocketInput(io.TextIOBase):
    """A text stream fed by the invoking process over the same connection."""

    def __init__(
        self,
        reader: FrameReader,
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
            try:
                frame = _read_frame(self._reader)
            except ValueError:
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
    """Accept forwarded operations and run them on the daemon's main thread."""

    def __init__(self, home: Path | str, log: Callable[[str], None]) -> None:
        self.home = Path(home)
        self.log = log
        chosen: tuple[Path, socket.socket] | None = None
        failure: OSError | None = None
        for path in socket_paths(home):
            try:
                chosen = self._bind(path)
                break
            except OSError as exc:
                failure = exc
        if chosen is None:
            raise failure or OSError("no daemon endpoint is usable")
        self.path, self.socket = chosen
        self.stream = event_stream.DaemonEventStream(home, log)
        self._requests = api_requests.Registry()
        # Requests accepted while a message is handled wait here, so a message
        # already accepted after the running one starts in its order.
        self._deferred: deque[
            tuple[socket.socket, FrameReader, dict[str, Any]]
        ] = deque()
        self._deferred_lock = threading.Lock()

    @staticmethod
    def _bind(path: Path) -> tuple[Path, socket.socket]:
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            path.unlink()
        except FileNotFoundError:
            pass
        except OSError:
            pass
        listener = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        try:
            listener.bind(str(path))
        except OSError:
            listener.close()
            raise
        try:
            os.chmod(path, 0o600)
            info = os.lstat(path)
            if info.st_uid != os.geteuid() or (info.st_mode & 0o077) != 0:
                raise OSError(
                    f"the daemon endpoint at {path} could not be made private"
                )
            listener.listen(128)
            listener.setblocking(False)
        except OSError:
            # An endpoint that cannot be made private is never exposed.
            try:
                listener.close()
            except OSError:
                pass
            try:
                path.unlink()
            except OSError:
                pass
            raise
        return path, listener

    def fileno(self) -> int:
        return self.socket.fileno()

    def wait(self, timeout: float) -> bool:
        if timeout <= 0:
            return False
        try:
            ready, _write, _error = select.select(
                [self.socket], [], [], timeout
            )
        except (OSError, ValueError):
            return False
        return bool(ready)

    def _read_request(
        self, connection: socket.socket
    ) -> tuple[FrameReader, dict[str, Any] | None, daemon_api.ApiError | None]:
        reader = FrameReader(connection)
        try:
            raw = reader.read()
        except ValueError as exc:
            return reader, None, daemon_api.ApiError(
                daemon_api.MALFORMED_REQUEST, str(exc)
            )
        if raw is None:
            return reader, None, daemon_api.ApiError(
                daemon_api.MALFORMED_REQUEST,
                "the daemon received no request",
            )
        try:
            return reader, daemon_api.validate_request(raw), None
        except daemon_api.ApiError as exc:
            return reader, None, exc

    def _send_request_error(
        self,
        connection: socket.socket,
        error: daemon_api.ApiError,
        operation: str = "",
        request_id: str = "",
    ) -> None:
        _Sender(connection).send(
            daemon_api.error_frame(error, operation, request_id)
        )

    def answer_failure(
        self,
        connection: socket.socket,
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

    def _reject_invalid(
        self,
        connection: socket.socket,
        error: daemon_api.ApiError,
        operation: str = "",
    ) -> None:
        try:
            self._send_request_error(connection, error, operation)
        except OSError:
            pass
        finally:
            try:
                connection.close()
            except OSError:
                pass

    def defer_request(
        self,
        connection: socket.socket,
        reader: FrameReader,
        request: dict[str, Any],
    ) -> None:
        """Keep an accepted request for after the running message ends."""

        with self._deferred_lock:
            self._deferred.append((connection, reader, request))

    def take_deferred(
        self,
    ) -> tuple[socket.socket, FrameReader, dict[str, Any]] | None:
        """The next request kept while another message was handled."""

        with self._deferred_lock:
            if not self._deferred:
                return None
            return self._deferred.popleft()

    def _serve_connection(
        self,
        connection: socket.socket,
        reader: FrameReader,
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
            # accepted before anything still waiting in the socket queue, so
            # it is served first to keep acceptance order.
            held = self.take_deferred()
            if held is not None:
                self._serve_connection(*held)
                continue
            try:
                connection, _address = self.socket.accept()
            except BlockingIOError:
                return
            except OSError:
                return
            keep_open = False
            request: dict[str, Any] | None = None
            try:
                connection.setblocking(True)
                connection.settimeout(REQUEST_SECONDS)
                reader, request, error = self._read_request(connection)
                if request is None:
                    assert error is not None
                    self._send_request_error(connection, error)
                else:
                    keep_open = self._execute_request(
                        connection, reader, request
                    )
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

    def take_pending_request(
        self,
    ) -> tuple[socket.socket, FrameReader, dict[str, Any]] | None:
        """Accept the next waiting operation, reporting a malformed one."""

        while True:
            try:
                connection, _address = self.socket.accept()
            except BlockingIOError:
                return None
            except OSError:
                return None
            try:
                connection.setblocking(True)
                connection.settimeout(REQUEST_SECONDS)
                reader, request, error = self._read_request(connection)
            except OSError:
                try:
                    connection.close()
                except OSError:
                    pass
                continue
            if request is None:
                assert error is not None
                self._reject_invalid(connection, error)
                continue
            return connection, reader, request

    def execute_request(
        self,
        connection: socket.socket,
        reader: FrameReader,
        request: dict[str, Any],
    ) -> bool:
        return self._execute_request(connection, reader, request)

    def _request_project(
        self, operation: str, params: Mapping[str, Any]
    ) -> str:
        """The project the named request belongs to, or '' when it has none."""

        from .ledger import Ledger
        from .projects import ProjectError, resolve_project
        from .session import get_session_project

        token = str(params.get("project") or "").strip()
        session = str(params.get("session") or "").strip()
        if operation == daemon_api.COMMAND_OPERATION:
            argv = [str(item) for item in (params.get("argv") or [])]
            for index, item in enumerate(argv):
                if item == "--project" and index + 1 < len(argv):
                    token = token or argv[index + 1]
                elif item.startswith("--project="):
                    token = token or item.split("=", 1)[1]
                elif item == "--session" and index + 1 < len(argv):
                    session = session or argv[index + 1]
                elif item.startswith("--session="):
                    session = session or item.split("=", 1)[1]
        db_path = self.home / "ledger.sqlite3"
        if not db_path.exists():
            return ""
        ledger = Ledger(db_path)
        try:
            if not token:
                token = (
                    get_session_project(ledger, session or None) or ""
                ).strip()
            if not token:
                return ""
            try:
                return str(resolve_project(ledger, token)["id"])
            except ProjectError:
                return ""
        finally:
            ledger.close()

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
        connection: socket.socket,
        reader: FrameReader,
        request: dict[str, Any],
    ) -> bool:
        from . import client_cli, entry, preemption

        sender = _Sender(connection)
        operation = str(request.get("operation") or "")
        params = request.get("params") or {}
        context = request.get("context") or {}
        if operation == daemon_api.STREAM_OPERATION:
            connection.settimeout(None)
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
        connection.settimeout(None)
        request_id = str(request.get("request_id") or "")
        handled = operation in api_questions.HANDLED_OPERATIONS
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

        old_cwd = os.getcwd()
        old_env = dict(os.environ)
        old_stdin, old_stdout, old_stderr = sys.stdin, sys.stdout, sys.stderr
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
        capture = client_cli.capture_result() if client_operation else None
        operation_handle = event_stream.begin_operation(
            self.home, operation, params, context
        )
        try:
            with guard, api_requests.active(handle):
                capture_context = (
                    capture if capture is not None else contextlib.nullcontext()
                )
                with capture_context as captured:
                    try:
                        os.chdir(cwd)
                        if environment is not None:
                            os.environ.clear()
                            os.environ.update(
                                {
                                    str(key): str(value)
                                    for key, value in environment.items()
                                }
                            )
                        sys.stdin = (
                            _SocketInput(
                                reader, sender, isatty, present, answerable
                            )
                            if present
                            else None
                        )
                        sys.stdout = _SocketOutput(sender, "stdout")
                        sys.stderr = _SocketOutput(sender, "stderr")
                        try:
                            if handled:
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
                    except Exception as exc:  # noqa: BLE001 - keep daemon
                        failure = f"{type(exc).__name__}: {exc}"
                        code = 1
                        try:
                            sys.stderr.write(failure + "\n")
                        except OSError:
                            pass
                    recorded = getattr(captured, "result", None)
                    if isinstance(recorded, dict) and result is None:
                        result = recorded
        finally:
            try:
                os.chdir(old_cwd)
            except OSError:
                pass
            os.environ.clear()
            os.environ.update(old_env)
            sys.stdin, sys.stdout, sys.stderr = (
                old_stdin,
                old_stdout,
                old_stderr,
            )
            if handle is not None:
                self._requests.finish(handle)
        event_stream.finish_operation(operation_handle, code, failure)
        if api_error is not None:
            sender.send(
                daemon_api.error_frame(api_error, operation, request_id)
            )
            return False
        sender.send(
            daemon_api.terminal_frame(
                operation,
                result=result,
                code=code,
                failure=failure,
                system_exit=system_exit,
                client_operation=client_operation,
                request_id=request_id,
            )
        )
        return False

    def close(self) -> None:
        self.stream.close()
        with self._deferred_lock:
            queued = list(self._deferred)
            self._deferred.clear()
        for connection, _reader, _request in queued:
            try:
                connection.close()
            except OSError:
                pass
        try:
            self.socket.close()
        except OSError:
            pass
        try:
            if self.path.exists():
                self.path.unlink()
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


def _connect(path: Path, timeout: float = 1.0) -> socket.socket | None:
    connection = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    connection.settimeout(timeout)
    try:
        connection.connect(str(path))
    except OSError:
        connection.close()
        return None
    connection.settimeout(None)
    return connection


def _connect_endpoint(
    home: Path,
) -> tuple[socket.socket, Path] | None:
    """Connect to the endpoint the documented rule selects for ``home``.

    The standard endpoint is the endpoint whenever a socket private to the
    current user exists there; the alternate endpoint is only considered when
    no socket exists at the standard endpoint. A socket that does not belong
    to the current user or is not private to it is never connected to.
    """

    standard, alternate = socket_paths(home)
    status, reason = endpoint_trust(standard)
    if status == "refused":
        raise DaemonUnavailable(reason)
    if status == "trusted":
        connection = _connect(standard)
        if connection is not None:
            return connection, standard
        # The standard location is directly usable; the alternate endpoint is
        # never a stand-in for a daemon that is not answering there.
        return None
    status, reason = endpoint_trust(alternate)
    if status == "refused":
        raise DaemonUnavailable(reason)
    if status == "trusted":
        connection = _connect(alternate)
        if connection is not None:
            return connection, alternate
    return None


def _wait_connect_endpoint(
    home: Path, seconds: float
) -> tuple[socket.socket, Path] | None:
    deadline = time.monotonic() + seconds
    while True:
        found = _connect_endpoint(home)
        if found is not None:
            return found
        if time.monotonic() >= deadline:
            return None
        time.sleep(0.05)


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


def _connect_or_start(
    arguments: Sequence[str],
) -> tuple[socket.socket, Path, Path, bool]:
    """Return the connection, its endpoint, the home and whether a daemon runs.

    The last value says whether a live daemon is recorded for this home. An
    endpoint already open while none is recorded is an unexpected listener,
    so its answer is awaited only for a bounded time.
    """

    from .config import Settings
    from .ledger import Ledger

    settings = Settings.from_env(_explicit_home(arguments))
    found = _connect_endpoint(settings.home)
    if found is not None:
        connection, path = found
        return connection, path, settings.home, _recorded_daemon(settings)
    from .daemon import _live_daemon_owner

    ledger = Ledger(settings.db_path)
    try:
        owner = _live_daemon_owner(ledger)
        if owner is not None:
            waited = _wait_connect_endpoint(settings.home, 2.0)
            if waited is not None:
                connection, path = waited
                return connection, path, settings.home, True
            endpoints = ", ".join(
                str(item) for item in socket_paths(settings.home)
            )
            raise DaemonUnavailable(
                "the recorded background worker is not answering on either "
                f"daemon endpoint ({endpoints})"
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
    waited = _wait_connect_endpoint(settings.home, max(0.1, budget))
    if waited is None:
        log_path = str(info.get("log") or "")
        detail = f"; see {log_path}" if log_path else ""
        endpoints = ", ".join(
            str(item) for item in socket_paths(settings.home)
        )
        raise DaemonUnavailable(
            f"the daemon did not accept requests on either daemon endpoint "
            f"({endpoints})" + detail
        )
    connection, path = waited
    return connection, path, settings.home, True


def _stdin_context() -> dict[str, bool]:
    stdin_present = sys.stdin is not None
    try:
        stdin_isatty = bool(sys.stdin.isatty()) if stdin_present else False
    except (AttributeError, OSError, ValueError):
        stdin_isatty = False
    stdin_answerable = False
    if stdin_present and not stdin_isatty:
        try:
            mode = os.fstat(sys.stdin.fileno()).st_mode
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
            out_stream.write(json.dumps(result, ensure_ascii=False) + "\n")
            out_stream.flush()
        return exit_code
    if isinstance(result, dict) and operation != daemon_api.COMMAND_OPERATION:
        if "--json" in arguments:
            out_stream.write(json.dumps(result, ensure_ascii=False) + "\n")
            out_stream.flush()
        return exit_code or 1
    code = str(error.get("code") or "")
    if code in _PROTOCOL_CODES:
        _failure_envelope(
            arguments, str(error.get("message") or "the request failed")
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


def forward(arguments: Sequence[str]) -> int:
    """Send one operation to the daemon through the contract and relay it."""

    _prepare_environment(arguments)
    try:
        connection, path, _home, recorded = _connect_or_start(arguments)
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
    # Without one, a trusted socket is an unexpected listener, so the wait for
    # its answer is bounded and trickled bytes never extend it.
    reply_deadline = (
        None if recorded else time.monotonic() + REPLY_SECONDS
    )
    sender = _Sender(connection)
    reader = FrameReader(connection)
    stdin_thread: threading.Thread | None = None
    out_stream = sys.stdout
    err_stream = sys.stderr
    pending_stdout = ""
    say_json = False
    try:
        request = daemon_api.request_from_argv(
            arguments,
            cwd=os.getcwd(),
            env=dict(os.environ),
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
        if reply_deadline is not None:
            connection.settimeout(
                max(0.001, reply_deadline - time.monotonic())
            )
        sender.send(request)
        while True:
            try:
                frame = _read_frame(reader, deadline=reply_deadline)
            except TimeoutError:
                _failure_envelope(
                    arguments,
                    f"the daemon endpoint at {path} did not answer as the "
                    f"daemon within {REPLY_SECONDS:g} seconds; refusing to "
                    "wait indefinitely",
                )
                return 1
            except ValueError:
                _failure_envelope(
                    arguments, "the daemon sent an unreadable reply"
                )
                return 1
            if frame is None:
                _failure_envelope(
                    arguments,
                    "the daemon closed the connection before returning "
                    "an outcome",
                )
                return 1
            mismatch = daemon_api.daemon_version_mismatch(frame)
            if mismatch:
                _failure_envelope(arguments, mismatch)
                return 1
            kind = frame.get("type")
            if kind == "need_stdin":
                if sys.stdin is not None and stdin_thread is None:
                    stdin_thread = threading.Thread(
                        target=_forward_stdin,
                        args=(sender,),
                        name="forgel-stdin",
                        daemon=True,
                    )
                    stdin_thread.start()
                elif sys.stdin is None:
                    sender.send({"type": "stdin_eof"})
                continue
            if kind == "output":
                data = str(frame.get("data") or "")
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
                        line, pending_stdout = pending_stdout.split("\n", 1)
                        if _is_text_progress_line(line):
                            continue
                        out_stream.write(line + "\n")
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
                    arguments, request, frame, out_stream
                )
            _failure_envelope(
                arguments,
                f"the daemon sent an unknown reply '{kind}'",
            )
            return 1
    except OSError as exc:
        _failure_envelope(
            arguments, f"the daemon connection failed: {exc}"
        )
        return 1
    finally:
        if pending_stdout:
            out_stream.write(pending_stdout)
            out_stream.flush()
        if stdin_thread is not None:
            # The forwarding thread is a daemon thread; closing the socket
            # ends it when the operation is complete.
            pass
        try:
            connection.close()
        except OSError:
            pass


def _forward_stdin(sender: _Sender) -> None:
    stream = sys.stdin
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
    except (OSError, ValueError, AttributeError):
        pass
    finally:
        sender.send({"type": "stdin_eof"})
