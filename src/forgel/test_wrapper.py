"""The single test wrapper and its structured, real-time progress stream.

Every stage starts tests through this wrapper. It runs one wrapped test
environment, translates that environment's reporting into structured progress
events, emits each event as it happens and finishes with a summary. A consumer
needs no knowledge of the wrapped environment: the event shape is the same for
an environment that reports every test and for one that reports only an overall
result.

Adapter-first setup: a test environment is brought onto the wrapper by first
creating an adapter that translates that environment's own reporting into the
progress events. The adapters below are the single place where output is
translated. There are no ready-made per-environment presets: the module ships
the adapters for Forgel's own test environments — its unit suite and its
end-to-end scenario scripts — and a minimal adapter for an environment that
reports only an overall result.

This module is self-contained and uses only the standard library, so it runs in
a host process, from an installed package and inside a project sandbox.
"""

from __future__ import annotations

import hashlib
import json
import os
import shlex
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path
from typing import Any, MutableMapping, Sequence

EVENT_PREFIX = "FORGEL_TEST_EVENT "
UNITTEST_EVENT_PREFIX = "FORGEL_RUNNER_EVENT "
MODULE = "forgel.test_wrapper"
ADAPTER_UNITTEST = "unittest"
ADAPTER_OVERALL = "overall"
ADAPTER_FORGEL_E2E = "forgel-e2e"
ADAPTERS = (ADAPTER_UNITTEST, ADAPTER_OVERALL, ADAPTER_FORGEL_E2E)

STATUS_RUNNING = "running"
STATUS_PASSED = "passed"
STATUS_FAILED = "failed"
STATUS_SKIPPED = "skipped"
STATUS_TERMINATED = "terminated"
STATUS_NO_TESTS = "no_tests"

EVENT_START = "test_start"
EVENT_FINISH = "test_finish"
EVENT_SUMMARY = "summary"

EXIT_TIMEOUT = 124
EXIT_CANCELLED = 130
EXIT_NO_TESTS = 2

# Refuse any network call that leaves this machine: a test environment has no
# business reaching GitHub or any other external host. The guard is loaded by
# every Python process the wrapped command starts through sitecustomize, so a
# test that tries an external call fails with this message instead of waiting
# on the network. Loopback and Unix sockets stay available.
EXTERNAL_GUARD_SOURCE = r'''
"""Refuse external network calls made by wrapped tests."""

import ipaddress
import socket
import sys


class ExternalCallForbidden(BaseException):
    """A test tried to reach a host outside this machine."""


def _is_local(host):
    if host is None:
        return True
    if isinstance(host, bytes):
        host = host.decode("ascii", "replace")
    if not isinstance(host, str):
        return True
    name = host.strip().lower()
    if name in {"", "localhost", "127.0.0.1", "::1", "0.0.0.0", "::"}:
        return True
    if name == socket.gethostname().strip().lower():
        return True
    try:
        address = ipaddress.ip_address(name.split("%", 1)[0])
    except ValueError:
        return False
    if address.is_loopback or address.is_unspecified:
        return True
    mapped = getattr(address, "ipv4_mapped", None)
    return bool(mapped is not None and mapped.is_loopback)


def _refuse(what, target):
    raise ExternalCallForbidden(
        "external network call is forbidden in tests: "
        f"{what} to {target!r} leaves this machine"
    )


def _check(address):
    if isinstance(address, tuple) and len(address) >= 2:
        host = address[0]
        if isinstance(host, str) and not _is_local(host):
            _refuse("connect", address)


_original_connect = socket.socket.connect


def _connect(self, address):
    _check(address)
    return _original_connect(self, address)


socket.socket.connect = _connect

_original_connect_ex = socket.socket.connect_ex


def _connect_ex(self, address):
    _check(address)
    return _original_connect_ex(self, address)


socket.socket.connect_ex = _connect_ex

_original_create_connection = socket.create_connection


def _create_connection(address, *args, **kwargs):
    _check(address)
    return _original_create_connection(address, *args, **kwargs)


socket.create_connection = _create_connection

_original_getaddrinfo = socket.getaddrinfo


def _is_literal_ip(host):
    try:
        ipaddress.ip_address(host.split("%", 1)[0])
    except ValueError:
        return False
    return True


def _getaddrinfo(host, port, *args, **kwargs):
    if isinstance(host, bytes):
        host = host.decode("ascii", "replace")
    if (
        isinstance(host, str)
        and not _is_local(host)
        and not _is_literal_ip(host)
    ):
        _refuse("resolve", (host, port))
    return _original_getaddrinfo(host, port, *args, **kwargs)


socket.getaddrinfo = _getaddrinfo
'''


def _guard_argv(argv: Sequence[str], guard_root: str) -> list[str]:
    """Put the guard directory ahead of any PYTHONPATH set by ``env``."""

    items = [str(item) for item in argv]
    if items and Path(items[0]).name == "env":
        index = 1
        while index < len(items) and "=" in items[index] and not items[
            index
        ].startswith("-"):
            name, _, value = items[index].partition("=")
            if name == "PYTHONPATH":
                parts = [
                    item for item in value.split(os.pathsep) if item
                ]
                if guard_root not in parts:
                    parts.append(guard_root)
                items[index] = "PYTHONPATH=" + os.pathsep.join(parts)
            index += 1
    return items


# --------------------------------------------------------------------------
# The progress event stream
# --------------------------------------------------------------------------


def start_event(test: str) -> dict[str, Any]:
    """A test has started: identity, current status and elapsed duration."""

    return {
        "type": EVENT_START,
        "test": str(test),
        "status": STATUS_RUNNING,
        "duration": 0.0,
    }


def finish_event(
    test: str, status: str, duration: float
) -> dict[str, Any]:
    """A test has finished: identity, outcome status and duration."""

    return {
        "type": EVENT_FINISH,
        "test": str(test),
        "status": str(status),
        "duration": round(max(0.0, float(duration)), 6),
    }


def summary_event(
    status: str,
    passed: int,
    failed: int,
    skipped: int,
    terminated: int = 0,
) -> dict[str, Any]:
    """The closing summary with its counts and overall outcome."""

    return {
        "type": EVENT_SUMMARY,
        "status": str(status),
        "passed": int(passed),
        "failed": int(failed),
        "skipped": int(skipped),
        "terminated": int(terminated),
    }


def event_line(event: dict[str, Any]) -> str:
    return EVENT_PREFIX + json.dumps(
        event, sort_keys=True, ensure_ascii=False
    )


def _parse_event_with_prefix(
    line: str, prefix: str
) -> dict[str, Any] | None:
    if not line.startswith(prefix):
        return None
    try:
        data = json.loads(line[len(prefix):])
    except (TypeError, ValueError):
        return None
    if not isinstance(data, dict) or data.get("type") not in {
        EVENT_START,
        EVENT_FINISH,
        EVENT_SUMMARY,
    }:
        return None
    return data


def parse_event(line: str) -> dict[str, Any] | None:
    return _parse_event_with_prefix(line, EVENT_PREFIX)


class EventStream:
    """Write progress events one line at a time, flushed as they happen."""

    def __init__(self, stream: Any = None) -> None:
        self.stream = stream or sys.stdout
        self._lock = threading.Lock()

    def emit(self, event: dict[str, Any]) -> None:
        line = event_line(event)
        with self._lock:
            self.stream.write(line + "\n")
            self.stream.flush()


def live_progress(
    text: str, limit: int = 40
) -> dict[str, Any] | None:
    """The live test progress found in captured command output.

    Used by the runtime's liveness judgement: the wrapper flushes every event
    while the run proceeds, so the captured output carries the progress as it
    happens instead of only a closing summary.
    """

    events = []
    for line in str(text).splitlines():
        event = parse_event(line)
        if event is not None:
            events.append(event)
    if not events:
        return None
    summary = next(
        (
            event
            for event in reversed(events)
            if event.get("type") == EVENT_SUMMARY
        ),
        None,
    )
    finished = [
        event for event in events if event.get("type") == EVENT_FINISH
    ]
    return {
        "status": "finished" if summary is not None else "running",
        "event_count": len(events),
        "finished": len(finished),
        "recent": events[-limit:],
        "summary": summary,
    }


# --------------------------------------------------------------------------
# Adapters: the single place where environment reporting becomes events
# --------------------------------------------------------------------------

# Forgel's own unit suite uses the Python standard test runner. The runner is
# translated by the adapter below: its lifecycle callbacks are turned into one
# start event and one finish event per test, and each test reports itself in
# readable prose as it starts and as it ends.
UNITTEST_RUNNER_SOURCE = r'''
import json
import sys
import time
import unittest

PREFIX = "FORGEL_RUNNER_EVENT "


def emit(event):
    sys.stdout.write(PREFIX + json.dumps(event, sort_keys=True) + "\n")
    sys.stdout.flush()


def progress(line):
    sys.stderr.write(line + "\n")
    sys.stderr.flush()


class EmittingResult(unittest.TextTestResult):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._started = {}
        self._outcome = {}

    def _key(self, test):
        try:
            return test.id()
        except Exception:
            return str(test)

    def _begin(self, test):
        key = self._key(test)
        if key not in self._started:
            self._started[key] = time.monotonic()
            self._outcome.setdefault(key, "passed")
            progress("running " + key)
            emit({
                "type": "test_start",
                "test": key,
                "status": "running",
                "duration": 0.0,
            })

    def _result(self, test, status):
        key = self._key(test)
        self._begin(test)
        if self._outcome.get(key) != "failed":
            self._outcome[key] = status

    def startTest(self, test):
        unittest.TestResult.startTest(self, test)
        self._begin(test)

    def addSuccess(self, test):
        unittest.TestResult.addSuccess(self, test)
        self._result(test, "passed")

    def addFailure(self, test, err):
        unittest.TestResult.addFailure(self, test, err)
        self._result(test, "failed")

    def addError(self, test, err):
        unittest.TestResult.addError(self, test, err)
        self._result(test, "failed")

    def addSkip(self, test, reason):
        unittest.TestResult.addSkip(self, test, reason)
        self._result(test, "skipped")

    def addExpectedFailure(self, test, err):
        unittest.TestResult.addExpectedFailure(self, test, err)
        self._result(test, "skipped")

    def addUnexpectedSuccess(self, test):
        unittest.TestResult.addUnexpectedSuccess(self, test)
        self._result(test, "failed")

    def addSubTest(self, test, subtest, err):
        unittest.TestResult.addSubTest(self, test, subtest, err)
        if err is not None:
            self._result(test, "failed")

    def _finish(self, key, started):
        status = self._outcome.pop(key, "passed")
        duration = round(max(0.0, time.monotonic() - started), 6)
        progress("%s %s (%.3fs)" % (status, key, duration))
        emit({
            "type": "test_finish",
            "test": key,
            "status": status,
            "duration": duration,
        })

    def stopTest(self, test):
        unittest.TestResult.stopTest(self, test)
        key = self._key(test)
        if key in self._started:
            self._finish(key, self._started.pop(key))

    def stopTestRun(self):
        unittest.TestResult.stopTestRun(self)
        for key, started in list(self._started.items()):
            self._finish(key, self._started.pop(key))


class EmittingRunner(unittest.TextTestRunner):
    def _makeResult(self):
        return EmittingResult(self.stream, self.descriptions, self.verbosity)


def main(argv):
    result = unittest.main(
        module=None,
        argv=[sys.argv[0], *argv],
        testRunner=EmittingRunner,
        exit=False,
    ).result
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
'''


def _env_prefix(argv: Sequence[str]) -> list[str]:
    """The ``VAR=value`` assignments of a leading ``env`` prefix."""

    items = [str(item) for item in argv]
    if not items or Path(items[0]).name != "env":
        return []
    prefix: list[str] = []
    for item in items[1:]:
        if "=" not in item or item.startswith("-"):
            break
        name, _value = item.split("=", 1)
        if not name or not name.replace("_", "a").isalnum():
            break
        prefix.append(item)
    return prefix


def _strip_env_prefix(argv: Sequence[str]) -> list[str]:
    """Drop a leading ``env VAR=value ...`` prefix to see the real command."""

    items = [str(item) for item in argv]
    if items and Path(items[0]).name == "env":
        prefix = _env_prefix(items)
        items = items[1 + len(prefix):]
    return items


def unittest_arguments(argv: Sequence[str]) -> list[str] | None:
    """The arguments after ``python -m unittest``, or ``None``."""

    items = _strip_env_prefix(argv)
    if len(items) < 3:
        return None
    executable = Path(items[0]).name
    if not executable.startswith("python"):
        return None
    if items[1] != "-m" or items[2] != "unittest":
        return None
    return items[3:]


# Forgel's own end-to-end scripts report each scenario they run: a native
# start report and a native finish report carrying its status and duration.
E2E_START_PREFIX = "FORGEL_SCENARIO_START "
E2E_FINISH_PREFIX = "FORGEL_SCENARIO_FINISH "
PROJECT_E2E_SCRIPTS = (
    "run_self_hosting_e2e.py",
    "run_client_e2e.py",
    "run_session_e2e.py",
    "run_control_e2e.py",
    "run_release_session_e2e.py",
    "run_client_terminal_e2e.py",
    "run_daemon_api_e2e.py",
    "run_planner_gates_native_e2e.py",
)


class UnittestAdapter:
    """Forgel's own unit-suite adapter.

    It runs the same Python standard test runner the project's suite runs and
    translates its per-test lifecycle into the structured progress events.
    """

    name = ADAPTER_UNITTEST

    def child_command(
        self, argv: Sequence[str]
    ) -> tuple[list[str], bool]:
        args = unittest_arguments(argv)
        if args is None:
            return list(argv), True
        runner = [sys.executable, "-c", UNITTEST_RUNNER_SOURCE, *args]
        prefix = _env_prefix(argv)
        if prefix:
            runner = ["env", *prefix, *runner]
        return runner, True

    def collect_line(self, line: str) -> dict[str, Any] | None:
        return _parse_event_with_prefix(
            line.rstrip("\n"), UNITTEST_EVENT_PREFIX
        )


class ForgelE2EAdapter:
    """Forgel's own end-to-end scenario adapter.

    It runs the script unchanged and translates the scenario reports the
    script prints while it runs into the structured progress events. The
    adapter itself starts no test.
    """

    name = ADAPTER_FORGEL_E2E

    def child_command(
        self, argv: Sequence[str]
    ) -> tuple[list[str], bool]:
        return list(argv), True

    def collect_line(self, line: str) -> dict[str, Any] | None:
        line = line.rstrip("\n")
        if line.startswith(E2E_START_PREFIX):
            test = line[len(E2E_START_PREFIX):].strip()
            return start_event(test) if test else None
        if line.startswith(E2E_FINISH_PREFIX):
            parts = line[len(E2E_FINISH_PREFIX):].strip().rsplit(" ", 2)
            if len(parts) != 3:
                return None
            test, status, duration = parts
            if not test:
                return None
            try:
                seconds = float(duration)
            except ValueError:
                seconds = 0.0
            if status in {"ok", "pass"}:
                status = STATUS_PASSED
            elif status not in {
                STATUS_PASSED,
                STATUS_FAILED,
                STATUS_SKIPPED,
                STATUS_TERMINATED,
            }:
                status = STATUS_FAILED
            return finish_event(test, status, seconds)
        return None


class OverallAdapter:
    """Minimal adapter for an environment reporting only an overall result.

    It announces the wrapped command as one test and reports its real status
    and duration from the command's own exit status.
    """

    name = ADAPTER_OVERALL

    def child_command(
        self, argv: Sequence[str]
    ) -> tuple[list[str], bool]:
        return list(argv), False

    def collect_line(self, line: str) -> dict[str, Any] | None:
        return None


ADAPTER_OBJECTS: dict[str, Any] = {
    ADAPTER_UNITTEST: UnittestAdapter(),
    ADAPTER_OVERALL: OverallAdapter(),
    ADAPTER_FORGEL_E2E: ForgelE2EAdapter(),
}


def adapter_for(name: str) -> Any:
    return ADAPTER_OBJECTS.get(name) or ADAPTER_OBJECTS[ADAPTER_OVERALL]


def _is_project_e2e_command(argv: Sequence[str]) -> bool:
    for item in _strip_env_prefix([str(entry) for entry in argv]):
        path = Path(item)
        if path.name in PROJECT_E2E_SCRIPTS and "e2e" in path.parts:
            return True
    return False


def detect_adapter(argv: Sequence[str]) -> str:
    if unittest_arguments(argv) is not None:
        return ADAPTER_UNITTEST
    if _is_project_e2e_command(argv):
        return ADAPTER_FORGEL_E2E
    return ADAPTER_OVERALL


# --------------------------------------------------------------------------
# Detection and command construction used by every stage
# --------------------------------------------------------------------------


def is_wrapped(argv: Sequence[str]) -> bool:
    """Whether the command already starts this wrapper."""

    items = [str(item) for item in argv]
    for index, item in enumerate(items):
        if (
            item == MODULE
            and index > 0
            and items[index - 1] == "-m"
        ):
            return True
    return False


def is_test_command(argv: Sequence[str]) -> bool:
    """Whether a command starts the project's tests."""

    items = _strip_env_prefix([str(item) for item in argv])
    if not items:
        return False
    if is_wrapped(items):
        return True
    executable = Path(items[0]).name
    rest = items[1:]
    if executable in {"pytest", "tox", "nox"}:
        return True
    if executable.startswith("python"):
        if "-m" in rest:
            index = rest.index("-m")
            module = rest[index + 1] if index + 1 < len(rest) else ""
            if module in {"unittest", "pytest", "tox", "nox"}:
                return True
    if executable in {"npm", "yarn", "pnpm"} and "test" in rest:
        return True
    if executable in {"make", "gmake"} and any(
        item == "test" or item.startswith("test-") for item in rest
    ):
        return True
    if executable in {"sh", "bash", "dash", "zsh"}:
        joined = " ".join(items)
        if any(
            marker in joined
            for marker in (
                "unittest",
                "pytest",
                "/tests/",
                " tests/",
                "tests/e2e",
            )
        ):
            return True
    if any(
        item.endswith(".py") and ("test" in Path(item).name or "tests" in Path(item).parts)
        for item in items
    ):
        return True
    return False


def wrap_command(argv: Sequence[str], adapter: str | None = None) -> list[str]:
    """The argv of the single wrapper for one test command."""

    command = [str(item) for item in argv]
    if is_wrapped(command):
        return command
    chosen = adapter or detect_adapter(command)
    return [
        sys.executable,
        "-m",
        MODULE,
        "--adapter",
        chosen,
        "--",
        *command,
    ]


def _engine_root() -> str:
    return str(Path(__file__).resolve().parent.parent)


def _with_engine_path(env: dict[str, str]) -> dict[str, str]:
    root = _engine_root()
    current = env.get("PYTHONPATH", "")
    parts = [item for item in current.split(os.pathsep) if item]
    if root not in parts:
        parts.append(root)
    env["PYTHONPATH"] = os.pathsep.join(parts)
    return env


def wrap_local(
    argv: Sequence[str],
    env: dict[str, str] | None = None,
    adapter: str | None = None,
) -> tuple[list[str], dict[str, str]]:
    """Wrap one test command for a host process and make the engine visible."""

    command = [str(item) for item in argv]
    if env is None:
        target_env = dict(os.environ)
    else:
        target_env = dict(env)
    if is_wrapped(command):
        return command, _with_engine_path(target_env)
    chosen = adapter or detect_adapter(command)
    wrapped = [
        sys.executable,
        "-m",
        MODULE,
        "--adapter",
        chosen,
        "--",
        *command,
    ]
    return wrapped, _with_engine_path(target_env)


def sandbox_argv(
    argv: Sequence[str], adapter: str | None = None
) -> list[str]:
    """Wrap one test command so it runs inside a project sandbox.

    The wrapper is self-contained, so its source travels into the sandbox and
    runs with the sandbox's own interpreter, without mounting the engine.
    """

    command = [str(item) for item in argv]
    if is_wrapped(command):
        return command
    chosen = adapter or detect_adapter(command)
    source = Path(__file__).read_text(encoding="utf-8")
    return [
        "python3",
        "-c",
        source,
        "--adapter",
        chosen,
        "--",
        *command,
    ]


# --------------------------------------------------------------------------
# Run containment: process markers, run registry and reaping
# --------------------------------------------------------------------------

RUN_MARKER_ENV = "FORGEL_RUN_MARKER"
RUN_TEMP_PREFIX = "fr-"
RUN_REGISTRY_NAME = "forgel-runs"


def new_marker() -> str:
    """A fresh token that identifies the processes of one run."""

    return "fr%d-%s" % (os.getpid(), os.urandom(8).hex())


def split_markers(value: object) -> list[str]:
    if value is None:
        return []
    return [item.strip() for item in str(value).split(",") if item.strip()]


def markers_with(token: str, inherited: object = None) -> str:
    """A marker list with this run's token first and inherited ones kept."""

    items = [str(token)] if token else []
    for item in split_markers(inherited):
        if item not in items:
            items.append(item)
    return ",".join(items)


def add_marker(environment: MutableMapping[str, str], token: str) -> str:
    """Put a run marker into a child environment, keeping inherited ones.

    A descendant carries the marker in its own environment even when it leaves
    the run's process group or session, so cleanup finds it without depending
    on the process tree.
    """

    items = [str(token)] if token else []
    for source in (
        environment.get(RUN_MARKER_ENV),
        os.environ.get(RUN_MARKER_ENV),
    ):
        for item in split_markers(source):
            if item not in items:
                items.append(item)
    value = ",".join(items)
    environment[RUN_MARKER_ENV] = value
    return value


def _proc_fields(pid: int) -> tuple[int, str]:
    try:
        raw = Path(f"/proc/{pid}/stat").read_text(
            encoding="utf-8", errors="replace"
        )
    except OSError:
        return -1, ""
    close = raw.rfind(")")
    if close < 0:
        return -1, ""
    rest = raw[close + 2:].split()
    if len(rest) < 2:
        return -1, ""
    parent = int(rest[1]) if rest[1].isdigit() else 0
    return parent, rest[0]


def _plain_env() -> dict[str, str]:
    """This process's environment without a run marker for helper programs."""

    environment = dict(os.environ)
    environment.pop(RUN_MARKER_ENV, None)
    return environment


def _process_table() -> list[tuple[int, int, str, str]]:
    """Every process this user can read as (pid, parent, state, command)."""

    if Path("/proc").is_dir():
        rows: list[tuple[int, int, str, str]] = []
        try:
            names = os.listdir("/proc")
        except OSError:
            return rows
        for name in names:
            if not name.isdigit():
                continue
            pid = int(name)
            parent, state = _proc_fields(pid)
            if parent < 0:
                continue
            try:
                command = (
                    Path(f"/proc/{pid}/cmdline")
                    .read_bytes()
                    .replace(b"\0", b" ")
                    .decode("utf-8", "replace")
                )
            except OSError:
                command = ""
            rows.append((pid, parent, state, command))
        return rows
    try:
        completed = subprocess.run(
            ["ps", "eww", "-axo", "pid=,ppid=,stat=,command="],
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
            env=_plain_env(),
        )
    except (OSError, subprocess.SubprocessError):
        return []
    rows = []
    for line in completed.stdout.splitlines():
        parts = line.strip().split(None, 3)
        if len(parts) < 4:
            continue
        try:
            pid = int(parts[0])
            parent = int(parts[1])
        except ValueError:
            continue
        rows.append((pid, parent, parts[2], parts[3]))
    return rows


def _ps_command_matches(command: str, wanted: set[str]) -> bool:
    needle = RUN_MARKER_ENV + "="
    index = command.find(needle)
    while index != -1:
        rest = command[index + len(needle):]
        value = rest.split(None, 1)[0] if rest else ""
        if wanted.intersection(split_markers(value)):
            return True
        index = command.find(needle, index + 1)
    return False


def marked_pids(markers: Sequence[str]) -> list[int]:
    """Live processes whose environment carries any of these run markers."""

    wanted = {str(item) for item in markers if str(item)}
    if not wanted:
        return []
    current = os.getpid()
    found: list[int] = []
    if Path("/proc").is_dir():
        try:
            names = os.listdir("/proc")
        except OSError:
            return found
        prefix = (RUN_MARKER_ENV + "=").encode("utf-8")
        for name in names:
            if not name.isdigit():
                continue
            pid = int(name)
            if pid == current:
                continue
            _parent, state = _proc_fields(pid)
            if not state or state.startswith("Z"):
                continue
            try:
                raw = Path(f"/proc/{pid}/environ").read_bytes()
            except OSError:
                continue
            values: set[str] = set()
            for item in raw.split(b"\0"):
                if item.startswith(prefix):
                    text = item[len(prefix):].decode("utf-8", "replace")
                    values.update(split_markers(text))
            if wanted.intersection(values):
                found.append(pid)
        return found
    for pid, _parent, state, command in _process_table():
        if pid == current or state.startswith("Z"):
            continue
        if RUN_MARKER_ENV not in command:
            continue
        if _ps_command_matches(command, wanted):
            found.append(pid)
    return found


def _self_and_ancestors() -> set[int]:
    parents = {
        pid: parent for pid, parent, _state, _command in _process_table()
    }
    current = os.getpid()
    excluded = {current}
    while current > 1:
        parent = parents.get(current, 0)
        if parent <= 1 or parent in excluded:
            break
        excluded.add(parent)
        current = parent
    return excluded


def terminate_marked(
    markers: Sequence[str],
    grace: float = 0.5,
    attempts: int = 40,
) -> list[int]:
    """End every process that carries a run marker, detached or not.

    SIGTERM is asked first and SIGKILL follows for anything still there, so a
    descendant that ignores the request still ends. The escalation is part of
    cleanup: it never fails a run and never raises.
    """

    wanted = [str(item) for item in markers if str(item)]
    if not wanted:
        return []
    try:
        excluded = _self_and_ancestors()
    except Exception:  # noqa: BLE001 - cleanup never fails a run
        excluded = {os.getpid()}

    def alive() -> list[int]:
        try:
            return [
                pid for pid in marked_pids(wanted) if pid not in excluded
            ]
        except Exception:  # noqa: BLE001 - cleanup never fails a run
            return []

    remaining = alive()
    if not remaining:
        return []
    for pid in remaining:
        try:
            os.kill(pid, signal.SIGTERM)
        except OSError:
            pass
    wait_until = time.monotonic() + max(0.0, float(grace))
    while time.monotonic() < wait_until:
        remaining = alive()
        if not remaining:
            return []
        time.sleep(0.05)
    for _ in range(max(1, int(attempts))):
        remaining = alive()
        if not remaining:
            return []
        for pid in remaining:
            try:
                os.kill(pid, signal.SIGKILL)
            except OSError:
                pass
        time.sleep(0.05)
    return alive()


def workspace_root(cwd: str | Path | None = None) -> str:
    """The repository root a run works in, or the working directory itself."""

    try:
        current = Path(cwd or os.getcwd()).expanduser().resolve()
    except OSError:
        return str(cwd or ".")
    for candidate in (current, *current.parents):
        try:
            if (candidate / ".git").exists() or (
                candidate / ".forgelpaths"
            ).is_file():
                return str(candidate)
        except OSError:
            continue
    return str(current)


def _registry_base() -> Path:
    try:
        temp = Path(tempfile.gettempdir()).resolve()
    except OSError:
        temp = Path(tempfile.gettempdir())
    return temp / RUN_REGISTRY_NAME


def registry_dir(workspace: str | None = None) -> Path:
    base = str(workspace or workspace_root())
    try:
        base = str(Path(base).expanduser().resolve())
    except OSError:
        pass
    digest = hashlib.sha256(base.encode("utf-8")).hexdigest()[:16]
    return _registry_base() / digest


def process_start_signature(pid: int) -> str:
    """A value that changes when a process id is reused by another process."""

    if Path("/proc").is_dir():
        try:
            raw = Path(f"/proc/{pid}/stat").read_text(
                encoding="utf-8", errors="replace"
            )
        except OSError:
            return ""
        close = raw.rfind(")")
        if close < 0:
            return ""
        fields = raw[close + 2:].split()
        return fields[19] if len(fields) > 19 else ""
    try:
        completed = subprocess.run(
            ["ps", "-o", "lstart=", "-p", str(pid)],
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
            env=_plain_env(),
        )
    except (OSError, subprocess.SubprocessError):
        return ""
    return completed.stdout.strip()


def _owner_alive(pid: int, start: str) -> bool:
    if pid <= 1:
        return False
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        pass
    except OSError:
        return False
    if not start:
        return True
    current = process_start_signature(pid)
    return bool(current) and current == start


def register_run(
    token: str,
    temp_root: str | Path | None = None,
    workspace: str | None = None,
) -> Path | None:
    """Record a running run and what it owns so a later run can reap it."""

    try:
        directory = registry_dir(workspace)
        directory.mkdir(parents=True, exist_ok=True)
        record = {
            "marker": str(token),
            "owner_pid": os.getpid(),
            "owner_start": process_start_signature(os.getpid()),
            "temp_root": str(temp_root) if temp_root is not None else "",
            "workspace": str(workspace or workspace_root()),
        }
        path = directory / f"{token}.json"
        temporary = directory / f"{token}.json.tmp"
        temporary.write_text(json.dumps(record), encoding="utf-8")
        os.replace(temporary, path)
        return path
    except Exception:  # noqa: BLE001 - registration never fails a run
        return None


def _prune_registry(workspace: str | None = None) -> None:
    try:
        directory = registry_dir(workspace)
        for candidate in (directory, directory.parent):
            try:
                candidate.rmdir()
            except OSError:
                break
    except Exception:  # noqa: BLE001 - pruning never fails a run
        pass


def unregister_run(token: str, workspace: str | None = None) -> None:
    try:
        path = registry_dir(workspace) / f"{token}.json"
        path.unlink()
    except OSError:
        pass
    _prune_registry(workspace)


def _remove_tree(path: Path) -> bool:
    if not path.exists():
        return True

    def retry(function: Any, target: str, _error: Any) -> None:
        try:
            os.chmod(target, 0o700)
            function(target)
        except OSError:
            pass

    try:
        if sys.version_info >= (3, 12):
            shutil.rmtree(path, onexc=retry)
        else:
            shutil.rmtree(path, onerror=retry)
        if path.exists():
            shutil.rmtree(path, ignore_errors=True)
    except Exception:  # noqa: BLE001 - cleanup never fails a run
        return False
    return not path.exists()


def _share_existing_tokenizer_cache(run_root: Path) -> None:
    """Keep a shared tokenizer cache that already exists visible to the run.

    The tokenizer resolves its encoding under the system temporary directory.
    A run that works in a private temporary root would lose a cache that was
    already present there, and an offline run cannot download it again. The
    existing shared cache is linked in; the link is removed with the run root.
    """

    try:
        shared = Path(tempfile.gettempdir()).resolve() / "data-gym-cache"
        if not shared.is_dir():
            return
        link = run_root / shared.name
        if not link.exists():
            link.symlink_to(shared, target_is_directory=True)
    except OSError:
        pass


def _remove_run_root(raw: str) -> bool:
    if not raw:
        return True
    try:
        resolved = Path(raw).resolve()
        temp = Path(tempfile.gettempdir()).resolve()
    except OSError:
        return False
    if resolved == temp or temp not in resolved.parents:
        return False
    if not resolved.name.startswith(RUN_TEMP_PREFIX):
        return False
    return _remove_tree(resolved)


def _reap_record(
    record_path: Path, *, workspace_gone: bool = False
) -> str | None:
    """Reap one run record; a record of a live run is left untouched."""

    try:
        data = json.loads(record_path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        try:
            record_path.unlink()
        except OSError:
            pass
        return None
    if not isinstance(data, dict):
        try:
            record_path.unlink()
        except OSError:
            pass
        return None
    try:
        owner_pid = int(data.get("owner_pid") or 0)
    except (TypeError, ValueError):
        owner_pid = 0
    owner_start = str(data.get("owner_start") or "")
    try:
        if _owner_alive(owner_pid, owner_start):
            return None
    except Exception:  # noqa: BLE001 - a live run is never touched
        return None
    if workspace_gone:
        recorded = str(data.get("workspace") or "")
        if not recorded:
            return None
        try:
            if Path(recorded).exists():
                return None
        except OSError:
            return None
    marker = str(data.get("marker") or "")
    if marker:
        try:
            terminate_marked([marker])
        except Exception:  # noqa: BLE001 - reaping never fails a run
            pass
    removed = _remove_run_root(str(data.get("temp_root") or ""))
    if not removed:
        return None
    try:
        record_path.unlink()
    except OSError:
        return None
    return marker or None


def _reap_deleted_workspaces(own: Path) -> None:
    """Reap leftovers of aborted runs whose workspace directory is gone."""

    base = _registry_base()
    try:
        directories = [
            path
            for path in base.iterdir()
            if path.is_dir() and path != own
        ]
    except OSError:
        return
    for directory in directories:
        try:
            records = sorted(directory.glob("*.json"))
        except OSError:
            continue
        for record_path in records:
            try:
                _reap_record(record_path, workspace_gone=True)
            except Exception:  # noqa: BLE001 - reaping never fails a run
                pass
        try:
            directory.rmdir()
        except OSError:
            pass


def reap_stale_runs(workspace: str | None = None) -> list[str]:
    """Reap what earlier runs that no longer run left behind.

    A record whose owner process still runs is left alone, together with its
    processes and its temporary root. Every other record's marked processes are
    ended, its temporary root is removed and its record is dropped, so a second
    pass right after finds nothing left to reap. Reaping never raises and never
    changes the outcome of a running run.
    """

    reaped: list[str] = []
    try:
        directory = registry_dir(workspace)
    except Exception:  # noqa: BLE001 - reaping never fails a run
        return reaped
    if directory.is_dir():
        try:
            records = sorted(directory.glob("*.json"))
        except Exception:  # noqa: BLE001 - reaping never fails a run
            records = []
        for record_path in records:
            try:
                marker = _reap_record(record_path)
            except Exception:  # noqa: BLE001 - reaping never fails a run
                marker = None
            if marker:
                reaped.append(marker)
    try:
        _reap_deleted_workspaces(directory)
    except Exception:  # noqa: BLE001 - reaping never fails a run
        pass
    _prune_registry(workspace)
    return reaped


# --------------------------------------------------------------------------
# Running one wrapped test command
# --------------------------------------------------------------------------


def _terminate(
    proc: subprocess.Popen[Any],
    grace: float = 5.0,
    marker: str | None = None,
) -> None:
    """Stop the child and everything it started; nothing stays alive."""

    if proc.poll() is None:
        try:
            if hasattr(os, "killpg"):
                os.killpg(os.getpgid(proc.pid), signal.SIGTERM)
            else:
                proc.terminate()
        except (OSError, ProcessLookupError):
            pass
        if marker:
            terminate_marked([marker])
        try:
            proc.wait(timeout=grace)
            if marker:
                terminate_marked([marker])
            return
        except subprocess.TimeoutExpired:
            pass
        try:
            if hasattr(os, "killpg"):
                os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
            else:
                proc.kill()
        except (OSError, ProcessLookupError):
            pass
        if marker:
            terminate_marked([marker])
        try:
            proc.wait(timeout=grace)
        except subprocess.TimeoutExpired:
            pass
        return
    if marker:
        terminate_marked([marker])


def _pump(stream: Any, target: Any) -> None:
    try:
        for line in iter(stream.readline, ""):
            target.write(line)
            target.flush()
    except (OSError, ValueError):
        pass
    finally:
        try:
            stream.close()
        except (OSError, ValueError):
            pass


def run_wrapped(
    command: Sequence[str],
    *,
    adapter: str | None = None,
    timeout: float | None = None,
    stream: EventStream | None = None,
    stderr: Any = None,
) -> int:
    """Run one wrapped test command and return the wrapper's own exit code."""

    events = stream or EventStream()
    error_stream = stderr or sys.stderr
    try:
        chosen = adapter_for(adapter or detect_adapter(command))
        child_argv, per_test = chosen.child_command(command)
    except Exception as exc:  # noqa: BLE001 - a failed adaptation is a failure
        label = shlex.join([str(item) for item in command])
        events.emit(start_event(label))
        events.emit(finish_event(label, STATUS_FAILED, 0.0))
        events.emit(summary_event(STATUS_FAILED, 0, 1, 0, 0))
        error_stream.write(
            f"adapter failure: {type(exc).__name__}: {exc}\n"
        )
        error_stream.flush()
        return 1

    counts = {"passed": 0, "failed": 0, "skipped": 0, "terminated": 0}
    running: dict[str, float] = {}
    finished: list[dict[str, Any]] = []
    adaptation_errors: list[str] = []
    lock = threading.Lock()
    pending_cancel: dict[str, int] = {}
    stop = threading.Event()

    def record(event: dict[str, Any]) -> None:
        kind = event.get("type")
        if kind == EVENT_START:
            name = str(event.get("test", ""))
            if name and name not in running:
                running[name] = time.monotonic()
        elif kind == EVENT_FINISH:
            name = str(event.get("test", ""))
            status = str(event.get("status") or STATUS_FAILED)
            if status not in {
                STATUS_PASSED,
                STATUS_SKIPPED,
                STATUS_FAILED,
                STATUS_TERMINATED,
            }:
                status = (
                    STATUS_PASSED
                    if status in {"ok", "pass"}
                    else STATUS_FAILED
                )
            event = dict(event)
            event["status"] = status
            event.setdefault("duration", 0.0)
            running.pop(name, None)
            if status == STATUS_PASSED:
                counts["passed"] += 1
            elif status == STATUS_SKIPPED:
                counts["skipped"] += 1
            elif status == STATUS_TERMINATED:
                counts["terminated"] += 1
            else:
                counts["failed"] += 1
            finished.append(event)
        events.emit(event)

    def on_signal(signum: int, _frame: Any) -> None:
        pending_cancel["signal"] = signum
        stop.set()

    previous_handlers: dict[int, Any] = {}
    for signum in (signal.SIGINT, signal.SIGTERM):
        try:
            previous_handlers[signum] = signal.getsignal(signum)
            signal.signal(signum, on_signal)
        except (ValueError, OSError):
            pass

    synthetic = ""
    if not per_test:
        synthetic = shlex.join([str(item) for item in command])
        record(start_event(synthetic))

    proc: subprocess.Popen[Any] | None = None
    readers: list[threading.Thread] = []
    outcome = STATUS_PASSED
    timed_out = False
    cancelled_signal = 0
    run_token = new_marker()
    workspace = workspace_root()
    try:
        reap_stale_runs(workspace)
    except Exception:  # noqa: BLE001 - reaping never fails a run
        pass
    run_root = Path(tempfile.mkdtemp(prefix=RUN_TEMP_PREFIX))
    guard_root = run_root / "guard"
    _share_existing_tokenizer_cache(run_root)
    try:
        guard_root.mkdir(parents=True, exist_ok=True)
        (guard_root / "sitecustomize.py").write_text(
            EXTERNAL_GUARD_SOURCE, encoding="utf-8"
        )
    except OSError:
        _remove_tree(run_root)
        raise
    child_env = dict(os.environ)
    child_env["TMPDIR"] = str(run_root)
    child_env["TMP"] = str(run_root)
    child_env["TEMP"] = str(run_root)
    add_marker(child_env, run_token)
    register_run(run_token, temp_root=run_root, workspace=workspace)
    current_pythonpath = child_env.get("PYTHONPATH", "")
    parts = [
        item for item in current_pythonpath.split(os.pathsep) if item
    ]
    if str(guard_root) not in parts:
        parts.append(str(guard_root))
    child_env["PYTHONPATH"] = os.pathsep.join(parts)
    child_argv = _guard_argv(child_argv, str(guard_root))
    try:
        try:
            proc = subprocess.Popen(
                child_argv,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE if per_test else subprocess.STDOUT,
                text=True,
                bufsize=1,
                start_new_session=True,
                env=child_env,
            )
        except OSError as exc:
            events.emit(
                finish_event(
                    synthetic or shlex.join([str(item) for item in command]),
                    STATUS_FAILED,
                    0.0,
                )
            )
            counts["failed"] += 1
            events.emit(summary_event(STATUS_FAILED, 0, 1, 0, 0))
            error_stream.write(f"cannot start command: {exc}\n")
            error_stream.flush()
            return 127

        assert proc.stdout is not None

        def read_stdout() -> None:
            try:
                for raw in iter(proc.stdout.readline, ""):
                    line = raw.rstrip("\n")
                    try:
                        event = chosen.collect_line(line)
                        if event is not None:
                            with lock:
                                record(event)
                        elif line:
                            error_stream.write(raw)
                            error_stream.flush()
                    except Exception as exc:  # noqa: BLE001
                        message = f"{type(exc).__name__}: {exc}"
                        with lock:
                            adaptation_errors.append(message)
                        error_stream.write(
                            f"adapter failure on output: {message}\n"
                        )
                        error_stream.flush()
            except (OSError, ValueError):
                pass
            finally:
                try:
                    proc.stdout.close()
                except (OSError, ValueError):
                    pass

        reader = threading.Thread(target=read_stdout, daemon=True)
        reader.start()
        readers.append(reader)
        if per_test and proc.stderr is not None:
            err_reader = threading.Thread(
                target=_pump, args=(proc.stderr, error_stream), daemon=True
            )
            err_reader.start()
            readers.append(err_reader)

        started = time.monotonic()
        deadline = started + timeout if timeout else None
        while True:
            if stop.wait(0.05):
                cancelled_signal = pending_cancel.get("signal", signal.SIGINT)
                break
            if deadline is not None and time.monotonic() >= deadline:
                timed_out = True
                break
            if proc.poll() is not None:
                break
        if not timed_out and not cancelled_signal and stop.is_set():
            cancelled_signal = pending_cancel.get("signal", signal.SIGINT)
        if timed_out or cancelled_signal:
            _terminate(proc, marker=run_token)
        try:
            returncode = proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            _terminate(proc, marker=run_token)
            returncode = proc.wait()
        for thread in readers:
            thread.join(timeout=2)
    finally:
        for signum, handler in previous_handlers.items():
            try:
                signal.signal(signum, handler)
            except (ValueError, OSError):
                pass
        try:
            if proc is not None and proc.poll() is None:
                _terminate(proc, marker=run_token)
            else:
                terminate_marked([run_token])
        except Exception:  # noqa: BLE001 - cleanup never fails a run
            pass
        removed = _remove_tree(run_root)
        leftover = True
        try:
            leftover = bool(marked_pids([run_token]))
        except Exception:  # noqa: BLE001 - cleanup never fails a run
            pass
        if removed and not leftover:
            unregister_run(run_token, workspace=workspace)

    now = time.monotonic()
    terminated = bool(
        timed_out or cancelled_signal or returncode < 0
    )
    adaptation_failed = bool(adaptation_errors)
    if synthetic:
        started_at = running.pop(synthetic, now)
        if terminated:
            status = STATUS_TERMINATED
            outcome = STATUS_TERMINATED
        elif adaptation_failed:
            status = STATUS_FAILED
            outcome = STATUS_FAILED
        elif returncode == 0:
            status = STATUS_PASSED
            outcome = STATUS_PASSED
        else:
            status = STATUS_FAILED
            outcome = STATUS_FAILED
        with lock:
            record(finish_event(synthetic, status, now - started_at))
    else:
        for name in list(running):
            started_at = running.pop(name)
            status = STATUS_TERMINATED if terminated else STATUS_FAILED
            with lock:
                record(finish_event(name, status, now - started_at))
        if terminated:
            outcome = STATUS_TERMINATED
        elif adaptation_failed:
            outcome = STATUS_FAILED
        elif not finished:
            outcome = STATUS_NO_TESTS
        elif counts["failed"] or returncode != 0:
            outcome = STATUS_FAILED
        else:
            outcome = STATUS_PASSED

    events.emit(
        summary_event(
            outcome,
            counts["passed"],
            counts["failed"],
            counts["skipped"],
            counts["terminated"],
        )
    )

    if timed_out:
        return EXIT_TIMEOUT
    if cancelled_signal:
        return EXIT_CANCELLED
    if returncode < 0 and terminated:
        return 128 + abs(returncode)
    if outcome == STATUS_NO_TESTS:
        return returncode if returncode > 0 else EXIT_NO_TESTS
    if outcome == STATUS_PASSED:
        return 0
    return returncode if returncode > 0 else 1


# --------------------------------------------------------------------------
# Command line
# --------------------------------------------------------------------------


def parse_args(argv: Sequence[str]) -> tuple[str | None, float | None, list[str]]:
    args = [str(item) for item in argv]
    adapter: str | None = None
    timeout: float | None = None
    index = 0
    while index < len(args):
        item = args[index]
        if item == "--":
            index += 1
            break
        if item == "--adapter":
            if index + 1 >= len(args):
                raise SystemExit("--adapter needs a value")
            adapter = args[index + 1]
            index += 2
            continue
        if item.startswith("--adapter="):
            adapter = item.split("=", 1)[1]
            index += 1
            continue
        if item == "--timeout":
            if index + 1 >= len(args):
                raise SystemExit("--timeout needs a value")
            timeout = float(args[index + 1])
            index += 2
            continue
        if item.startswith("--timeout="):
            timeout = float(item.split("=", 1)[1])
            index += 1
            continue
        break
    command = args[index:]
    if adapter is not None and adapter not in ADAPTERS:
        raise SystemExit(f"unknown adapter: {adapter}")
    if not command:
        raise SystemExit("the wrapped test command is required")
    return adapter, timeout, command


def main(argv: Sequence[str] | None = None) -> int:
    adapter, timeout, command = parse_args(
        sys.argv[1:] if argv is None else argv
    )
    return run_wrapped(
        command,
        adapter=adapter,
        timeout=timeout,
    )


if __name__ == "__main__":
    sys.exit(main())
