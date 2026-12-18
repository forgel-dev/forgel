"""Forward command-line operations into the daemon's single main loop.

The invoking process only hands an operation to the running daemon and relays
the outcome or the failure unchanged. The daemon takes the request up between
loop iterations on its main thread, executes the operation there and streams
the reply back. Daemon lifecycle operations (start, state and stop) never pass
through this module; they control the loop rather than being served by it.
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
import sys
import tempfile
import threading
import time
import traceback
from pathlib import Path
from typing import Any, Callable, Iterator, Sequence

from .i18n import t as _t
from .language import detect as detect_language

# Operations that stay direct in the invoking process. The daemon's own
# lifecycle operations control the loop; version and cost are pure reports that
# must work before anything is set up and never start a worker; chat, telegram,
# serve and live are long-lived interactive surface sessions rather than
# one-shot operations the loop can serve between iterations.
DIRECT_COMMANDS = frozenset(
    {"daemon", "version", "cost", "chat", "telegram", "serve", "live"}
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


def socket_path(home: Path | str) -> Path:
    """The private endpoint the daemon for ``home`` listens on."""

    root = Path(home).expanduser().resolve()
    direct = root / "daemon.sock"
    if len(str(direct)) <= 92:
        return direct
    digest = hashlib.sha256(str(root).encode("utf-8")).hexdigest()[:24]
    return Path(tempfile.gettempdir()) / f"forgel-{digest}.sock"


def _read_frame(reader: "FrameReader") -> dict[str, Any] | None:
    item = reader.read()
    if item is None:
        return None
    if not isinstance(item, dict):
        return None
    return item


class FrameReader:
    """Newline-delimited JSON frames over one blocking socket."""

    def __init__(self, connection: socket.socket) -> None:
        self.connection = connection
        self.buffer = bytearray()

    def read(self) -> Any | None:
        while True:
            index = self.buffer.find(b"\n")
            if index >= 0:
                line = bytes(self.buffer[:index])
                del self.buffer[: index + 1]
                if not line.strip():
                    continue
                try:
                    return json.loads(line.decode("utf-8"))
                except (UnicodeDecodeError, json.JSONDecodeError):
                    return None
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
                {"type": "output", "stream": self._name, "data": text}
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
    ) -> None:
        super().__init__()
        self._reader = reader
        self._sender = sender
        self._isatty = bool(isatty)
        self._present = bool(present)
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
            self._sender.send({"type": "need_stdin"})
        while True:
            frame = _read_frame(self._reader)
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
        self.path = socket_path(home)
        self.log = log
        self.path.parent.mkdir(parents=True, exist_ok=True)
        try:
            self.path.unlink()
        except FileNotFoundError:
            pass
        except OSError:
            pass
        self.socket = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        self.socket.bind(str(self.path))
        try:
            os.chmod(self.path, 0o600)
        except OSError:
            pass
        self.socket.listen(128)
        self.socket.setblocking(False)
        self._stashed: list[
            tuple[
                socket.socket,
                FrameReader,
                dict[str, Any] | None,
                str,
            ]
        ] = []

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
    ) -> tuple[FrameReader, dict[str, Any] | None, str]:
        reader = FrameReader(connection)
        request = _read_frame(reader)
        if request is None or request.get("type") != "request":
            return reader, None, "the daemon received no request"
        arguments = request.get("argv")
        if not isinstance(arguments, list) or not all(
            isinstance(item, str) for item in arguments
        ):
            return reader, None, "the daemon received an invalid request"
        return reader, request, ""

    def _send_request_error(
        self, connection: socket.socket, message: str
    ) -> None:
        _Sender(connection).send(
            {
                "type": "done",
                "code": 1,
                "system_exit": False,
                "error": message,
            }
        )

    def _finish_stashed(
        self,
        connection: socket.socket,
        reader: FrameReader,
        request: dict[str, Any] | None,
        error: str,
    ) -> None:
        try:
            if request is None:
                self._send_request_error(connection, error)
            else:
                self._execute_request(connection, reader, request)
        except OSError:
            pass
        finally:
            try:
                connection.close()
            except OSError:
                pass

    def serve_pending(self) -> None:
        """Carry out every operation waiting at this loop boundary."""

        while self._stashed:
            connection, reader, request, error = self._stashed.pop(0)
            self._finish_stashed(connection, reader, request, error)
        while True:
            try:
                connection, _address = self.socket.accept()
            except BlockingIOError:
                return
            except OSError:
                return
            try:
                connection.setblocking(True)
                connection.settimeout(REQUEST_SECONDS)
                reader, request, error = self._read_request(connection)
                if request is None:
                    self._send_request_error(connection, error)
                else:
                    self._execute_request(connection, reader, request)
            except OSError:
                pass
            finally:
                try:
                    connection.close()
                except OSError:
                    pass

    def take_owner_request(
        self,
    ) -> tuple[socket.socket, FrameReader, dict[str, Any]] | None:
        """Accept connections until one carries an owner message.

        Other operations already accepted are kept whole for the next loop
        boundary, so an owner message never reorders or drops them.
        """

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
                self._stashed.append((connection, reader, None, error))
                continue
            arguments = request.get("argv")
            if (
                isinstance(arguments, list)
                and arguments
                and arguments[0] == "say"
            ):
                return connection, reader, request
            self._stashed.append((connection, reader, request, ""))

    def execute_request(
        self,
        connection: socket.socket,
        reader: FrameReader,
        request: dict[str, Any],
    ) -> None:
        self._execute_request(connection, reader, request)

    def _handle(self, connection: socket.socket) -> None:
        connection.setblocking(True)
        connection.settimeout(REQUEST_SECONDS)
        reader, request, error = self._read_request(connection)
        if request is None:
            self._send_request_error(connection, error)
            return
        self._execute_request(connection, reader, request)

    def _execute_request(
        self,
        connection: socket.socket,
        reader: FrameReader,
        request: dict[str, Any],
    ) -> None:
        sender = _Sender(connection)
        arguments = list(request.get("argv") or [])
        connection.settimeout(None)
        cwd = str(request.get("cwd") or os.getcwd())
        environment = request.get("env")
        if not isinstance(environment, dict):
            environment = None
        isatty = bool(request.get("stdin_isatty", False))
        present = bool(request.get("stdin_present", True))

        old_cwd = os.getcwd()
        old_env = dict(os.environ)
        old_stdin, old_stdout, old_stderr = sys.stdin, sys.stdout, sys.stderr
        code = 0
        system_exit = False
        failure = ""
        from . import preemption

        guard = (
            preemption.owner_message_guard()
            if arguments and arguments[0] == "say"
            else contextlib.nullcontext()
        )
        try:
            with guard:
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
                        _SocketInput(reader, sender, isatty, present)
                        if present
                        else None
                    )
                    sys.stdout = _SocketOutput(sender, "stdout")
                    sys.stderr = _SocketOutput(sender, "stderr")
                    from . import entry

                    try:
                        code = int(entry.execute(arguments))
                    except SystemExit as exc:
                        system_exit = True
                        value = exc.code
                        if value is None:
                            code = 0
                        elif isinstance(value, int):
                            code = int(value)
                        else:
                            sys.stderr.write(str(value) + "\n")
                            code = 1
                    except Exception as exc:  # noqa: BLE001 - keep daemon up
                        failure = f"{type(exc).__name__}: {exc}"
                        sys.stderr.write(traceback.format_exc())
                        code = 1
                except Exception as exc:  # noqa: BLE001 - report, keep daemon
                    failure = f"{type(exc).__name__}: {exc}"
                    code = 1
                    try:
                        sys.stderr.write(failure + "\n")
                    except OSError:
                        pass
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
        sender.send(
            {
                "type": "done",
                "code": code,
                "system_exit": system_exit,
                "error": failure,
            }
        )

    def close(self) -> None:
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


def _wait_connect(path: Path, seconds: float) -> socket.socket | None:
    deadline = time.monotonic() + seconds
    while True:
        connection = _connect(path, timeout=0.5)
        if connection is not None:
            return connection
        if time.monotonic() >= deadline:
            return None
        time.sleep(0.05)


def _start_daemon(
    settings: Any, ledger: Any, log: Callable[[str], None]
) -> dict[str, Any]:
    from . import daemon as daemon_module

    return daemon_module.ensure_daemon(settings, ledger, log)


def _connect_or_start(
    arguments: Sequence[str],
) -> tuple[socket.socket, Path]:
    from .config import Settings
    from .ledger import Ledger

    settings = Settings.from_env(_explicit_home(arguments))
    path = socket_path(settings.home)
    connection = _connect(path)
    if connection is not None:
        return connection, path
    from .daemon import _live_daemon_owner

    ledger = Ledger(settings.db_path)
    try:
        owner = _live_daemon_owner(ledger)
        if owner is not None:
            connection = _wait_connect(path, 2.0)
            if connection is not None:
                return connection, path
            raise DaemonUnavailable(
                "the recorded background worker is not answering "
                f"on {path}"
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
    connection = _wait_connect(path, max(0.1, budget))
    if connection is None:
        log_path = str(info.get("log") or "")
        detail = f"; see {log_path}" if log_path else ""
        raise DaemonUnavailable(
            f"the daemon did not accept requests on {path}" + detail
        )
    return connection, path


def forward(arguments: Sequence[str]) -> int:
    """Hand one operation to the daemon and relay its outcome unchanged."""

    _prepare_environment(arguments)
    try:
        connection, _path = _connect_or_start(arguments)
    except DaemonUnavailable as exc:
        _failure_envelope(arguments, str(exc))
        return 1
    except Exception as exc:  # noqa: BLE001 - never crash without an answer
        _failure_envelope(
            arguments, f"the daemon could not be reached: {exc}"
        )
        return 1

    sender = _Sender(connection)
    reader = FrameReader(connection)
    stdin_thread: threading.Thread | None = None
    out_stream = sys.stdout
    err_stream = sys.stderr
    try:
        stdin_present = sys.stdin is not None
        try:
            stdin_isatty = bool(sys.stdin.isatty()) if stdin_present else False
        except (AttributeError, OSError, ValueError):
            stdin_isatty = False
        sender.send(
            {
                "type": "request",
                "argv": list(arguments),
                "cwd": os.getcwd(),
                "env": dict(os.environ),
                "stdin_isatty": stdin_isatty,
                "stdin_present": stdin_present,
            }
        )
        while True:
            frame = _read_frame(reader)
            if frame is None:
                _failure_envelope(
                    arguments,
                    "the daemon closed the connection before returning "
                    "an outcome",
                )
                return 1
            kind = frame.get("type")
            if kind == "need_stdin":
                if stdin_present and stdin_thread is None:
                    stdin_thread = threading.Thread(
                        target=_forward_stdin,
                        args=(sender,),
                        name="forgel-stdin",
                        daemon=True,
                    )
                    stdin_thread.start()
                elif not stdin_present:
                    sender.send({"type": "stdin_eof"})
                continue
            if kind == "output":
                data = str(frame.get("data") or "")
                if frame.get("stream") == "stderr":
                    err_stream.write(data)
                else:
                    out_stream.write(data)
                continue
            if kind == "done":
                code = int(frame.get("code") or 0)
                if frame.get("system_exit"):
                    raise SystemExit(code)
                return code
    except OSError as exc:
        _failure_envelope(
            arguments, f"the daemon connection failed: {exc}"
        )
        return 1
    finally:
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
