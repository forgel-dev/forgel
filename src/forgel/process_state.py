"""Per-thread process state for daemon requests served beside project workers.

A daemon carries out a client request in-process with the caller's working
directory, environment and output streams while project workers run in other
threads. Changing that state for the whole process would reach every worker
at once, so a request thread gets its own view: these routes hand a thread its
own view while it has one and the process state otherwise.
"""

from __future__ import annotations

import contextlib
import io
import os
import subprocess
import sys
import threading
from collections.abc import Iterator, Mapping, MutableMapping
from typing import Any

_state = threading.local()
_lock = threading.Lock()
_installed = False
_real_getcwd: Any = os.getcwd
_real_chdir: Any = os.chdir
_real_popen: Any = subprocess.Popen
_real_environ: MutableMapping[str, str] = os.environ
_unset = object()


class _RoutingStream:
    """A standard output stream that gives a request thread its own target."""

    def __init__(self, name: str, fallback: Any) -> None:
        self._name = name
        self._fallback = fallback

    def _target(self) -> Any:
        targets = getattr(_state, "streams", None)
        if isinstance(targets, dict) and self._name in targets:
            return targets[self._name]
        return self._fallback

    def write(self, text: str) -> int:
        target = self._target()
        if target is not self._fallback:
            try:
                caller = sys._getframe(1)
            except ValueError:
                caller = None
            if (
                caller is not None
                and caller.f_globals.get("__name__")
                in {"warnings", "_py_warnings"}
            ):
                # Runtime warnings are process diagnostics, not output of the
                # operation a request thread is carrying out.
                target = self._fallback
        return target.write(text)

    def writelines(self, lines: Any) -> None:
        return self._target().writelines(lines)

    def flush(self) -> None:
        return self._target().flush()

    def __getattr__(self, name: str) -> Any:
        return getattr(self._target(), name)


class _RoutingInput:
    """A standard input stream that gives a request thread its own input.

    A request without an input stream reads as an empty input that is not a
    terminal, so readers treat it as an input that carries no answer.
    """

    def __init__(self, fallback: Any) -> None:
        self._fallback = fallback

    def _target(self) -> Any:
        targets = getattr(_state, "streams", None)
        if isinstance(targets, dict) and "stdin" in targets:
            return targets["stdin"]
        return self._fallback

    def isatty(self) -> bool:
        target = self._target()
        if target is None:
            return True
        return bool(target.isatty())

    def read(self, *args: Any) -> Any:
        target = self._target()
        if target is None:
            return ""
        return target.read(*args)

    def readline(self, *args: Any) -> Any:
        target = self._target()
        if target is None:
            return ""
        return target.readline(*args)

    def readlines(self, *args: Any) -> Any:
        target = self._target()
        if target is None:
            return []
        return target.readlines(*args)

    def __iter__(self) -> Iterator[str]:
        target = self._target()
        if target is None:
            return iter(())
        return iter(target)

    def fileno(self) -> int:
        target = self._target()
        if target is None:
            raise io.UnsupportedOperation("fileno")
        return int(target.fileno())

    def readable(self) -> bool:
        target = self._target()
        if target is None:
            return False
        return bool(target.readable())

    def flush(self) -> None:
        return None

    def close(self) -> None:
        target = self._target()
        if target is not None:
            target.close()

    def __getattr__(self, name: str) -> Any:
        target = self._target()
        if target is None:
            raise AttributeError(name)
        return getattr(target, name)


class _RoutingEnviron(MutableMapping):
    """The process environment with a request thread's own view."""

    def __init__(self, base: MutableMapping[str, str]) -> None:
        self._base = base

    def _view(self) -> MutableMapping[str, str]:
        view = getattr(_state, "environ", None)
        return view if view is not None else self._base

    def __getitem__(self, key: str) -> str:
        return self._view()[key]

    def __setitem__(self, key: str, value: str) -> None:
        self._view()[key] = value

    def __delitem__(self, key: str) -> None:
        del self._view()[key]

    def __iter__(self) -> Iterator[str]:
        return iter(self._view())

    def __len__(self) -> int:
        return len(self._view())

    def __contains__(self, key: object) -> bool:
        return key in self._view()

    def get(self, key: str, default: Any = None) -> Any:
        return self._view().get(key, default)

    def setdefault(self, key: str, default: Any = None) -> Any:
        return self._view().setdefault(key, default)

    def pop(self, key: str, *args: Any) -> Any:
        return self._view().pop(key, *args)

    def popitem(self) -> Any:
        return self._view().popitem()

    def update(self, *args: Any, **kwargs: Any) -> None:
        self._view().update(*args, **kwargs)

    def clear(self) -> None:
        self._view().clear()

    def copy(self) -> dict[str, str]:
        return dict(self._view())

    def __repr__(self) -> str:
        return repr(self._view())

    def __eq__(self, other: object) -> bool:
        if isinstance(other, Mapping):
            return dict(self._view()) == dict(other)
        return NotImplemented

    def __or__(self, other: Any) -> dict[str, str]:
        return {**self._view(), **dict(other)}

    def __ror__(self, other: Any) -> dict[str, str]:
        return {**dict(other), **self._view()}


def view_active() -> bool:
    """Whether the calling thread carries its own working directory now."""

    return getattr(_state, "view", None) is not None


def _getcwd() -> str:
    view = getattr(_state, "view", None)
    if view is not None:
        return str(view["cwd"])
    return str(_real_getcwd())


def _chdir(path: Any) -> None:
    view = getattr(_state, "view", None)
    if view is None:
        _real_chdir(path)
        return
    target = os.fspath(path)
    if not os.path.isabs(target):
        target = os.path.join(str(view["cwd"]), target)
    view["cwd"] = os.path.normpath(target)


def _routing_popen(base: Any) -> Any:
    """A subprocess class that runs with the request thread's own state."""

    class RoutingPopen(base):  # type: ignore[misc, valid-type]
        def __init__(
            self, args: Any, *positional: Any, **keywords: Any
        ) -> None:
            view = getattr(_state, "view", None)
            if view is not None:
                # ``cwd`` and ``env`` are the ninth and tenth positional
                # parameters of the subprocess call.
                if len(positional) < 9:
                    cwd = keywords.get("cwd")
                    if cwd is None:
                        keywords["cwd"] = view["cwd"]
                    elif not os.path.isabs(os.fspath(cwd)):
                        keywords["cwd"] = os.path.join(
                            str(view["cwd"]), os.fspath(cwd)
                        )
                if len(positional) < 10 and keywords.get("env") is None:
                    keywords["env"] = dict(view["environ"])
            super().__init__(args, *positional, **keywords)

    return RoutingPopen


def _install() -> None:
    global _installed
    with _lock:
        if _installed:
            return
        _installed = True
        os.environ = _RoutingEnviron(_real_environ)  # type: ignore[assignment]
        os.getcwd = _getcwd
        os.chdir = _chdir
        subprocess.Popen = _routing_popen(_real_popen)
        _ensure_routers()


def _ensure_routers() -> None:
    for name in ("stdout", "stderr"):
        current = getattr(sys, name)
        if isinstance(current, _RoutingStream):
            continue
        setattr(sys, name, _RoutingStream(name, current))
    current_stdin = sys.stdin
    if not isinstance(current_stdin, _RoutingInput):
        sys.stdin = _RoutingInput(current_stdin)


def stdin_stream() -> Any:
    """The calling thread's current input stream, or None when it has none."""

    current = sys.stdin
    if isinstance(current, _RoutingInput):
        return current._target()
    return current


def capture_view() -> tuple[str, dict[str, str], dict[str, Any]] | None:
    """The calling thread's own request view, for a thread it starts to use."""

    view = getattr(_state, "view", None)
    if view is None:
        return None
    environ = getattr(_state, "environ", None)
    if not isinstance(environ, dict):
        environ = view.get("environ")
    streams = getattr(_state, "streams", None)
    return (
        str(view.get("cwd") or _getcwd()),
        dict(environ) if isinstance(environ, Mapping) else {},
        dict(streams) if isinstance(streams, Mapping) else {},
    )


@contextlib.contextmanager
def use_view(
    captured: tuple[str, dict[str, str], dict[str, Any]] | None,
) -> Iterator[None]:
    """Give this thread a request view captured from the thread that started it."""

    if captured is None:
        yield
        return
    _install()
    _ensure_routers()
    previous_view = getattr(_state, "view", None)
    previous_environ = getattr(_state, "environ", None)
    previous_streams = getattr(_state, "streams", None)
    cwd, environ, streams = captured
    thread_environ = dict(environ)
    _state.view = {"cwd": str(cwd), "environ": thread_environ}
    _state.environ = thread_environ
    _state.streams = dict(streams)
    try:
        yield
    finally:
        if previous_view is None:
            if hasattr(_state, "view"):
                del _state.view
        else:
            _state.view = previous_view
        if previous_environ is None:
            if hasattr(_state, "environ"):
                del _state.environ
        else:
            _state.environ = previous_environ
        if previous_streams is None:
            if hasattr(_state, "streams"):
                del _state.streams
        else:
            _state.streams = previous_streams


@contextlib.contextmanager
def request_view(
    *,
    cwd: str | None = None,
    environ: Mapping[str, str] | None = None,
    stdout: Any = None,
    stderr: Any = None,
    stdin: Any = _unset,
) -> Iterator[None]:
    """Give the calling thread its own working directory, environment, streams.

    Every change stays with the thread and its nested requests; the process and
    every other thread keep their own state.
    """

    _install()
    _ensure_routers()
    previous_view = getattr(_state, "view", None)
    previous_environ = getattr(_state, "environ", None)
    previous_streams = getattr(_state, "streams", None)
    view_cwd = str(cwd) if cwd else _getcwd()
    if environ is not None:
        thread_environ: dict[str, str] = {
            str(key): str(value) for key, value in environ.items()
        }
    elif previous_environ is not None:
        thread_environ = dict(previous_environ)
    else:
        thread_environ = dict(_real_environ)
    _state.view = {"cwd": view_cwd, "environ": thread_environ}
    _state.environ = thread_environ
    streams = dict(previous_streams or {})
    streams["stdout"] = stdout
    streams["stderr"] = stderr
    if stdin is not _unset:
        streams["stdin"] = stdin
    _state.streams = streams
    try:
        yield
    finally:
        if previous_view is None:
            if hasattr(_state, "view"):
                del _state.view
        else:
            _state.view = previous_view
        if previous_environ is None:
            if hasattr(_state, "environ"):
                del _state.environ
        else:
            _state.environ = previous_environ
        if previous_streams is None:
            if hasattr(_state, "streams"):
                del _state.streams
        else:
            _state.streams = previous_streams
