"""Journal of the real actions and state changes of the engine's work.

While a request is handled and its release runs, every model call, every
runtime step and every task status or release stage change is written to the
project's own journal as it happens. A follower reads that journal in order,
so the report says what actually happened, in the order it happened, and only
after the work's own record already holds the state the report names.

Writing is fire-and-forget: a report never waits for a reader and a failure
while writing never reaches the work, so following the report can never stop,
delay or change the work. The work's own task and release records stay the
source of truth; the journal only records the actions taken on the way.
"""

from __future__ import annotations

import atexit
import errno
import itertools
import json
import os
import socket
import threading
import time
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterator, Mapping

try:
    import fcntl
except ImportError:  # pragma: no cover - the lease falls back to the pid
    fcntl = None  # type: ignore[assignment]

from .layout import ProjectLayout

JOURNAL_DIR = ".forgel"
JOURNAL_NAME = "activity.jsonl"

ACTOR_RUNTIME = "runtime"

STATE_RUNNING = "running"
STATE_COMPLETED = "completed"
STATE_FAILED = "failed"

KIND_ACTION = "action"
KIND_TASK_STATUS = "task_status"
KIND_RELEASE_STAGE = "release_stage"

# A single journal line stays small enough to be appended in one write, so
# readers never observe interleaved records from different processes.
_TEXT_LIMIT = 400

_counter = itertools.count(1)
_counter_lock = threading.Lock()
_write_lock = threading.Lock()
_open_handles: dict[int, "ActivityHandle"] = {}
_open_lock = threading.Lock()

# The process that wrote an action is recorded with it, and each process holds
# an exclusive lease file for as long as it lives. A lease the operating system
# released from a process that is no longer running means its process is gone,
# even when it stopped without closing its actions: a journal record left
# running then cannot still be running. A lease file that is only an unlocked
# copy of another process's lease (the project tree was replaced under it) is
# not such proof: the process it names still holds its lease elsewhere.
_HOST = socket.gethostname()
_owner_lock = threading.Lock()
_owner_pid = os.getpid()
_process_token = uuid.uuid4().hex
_lease_fds: dict[str, int] = {}


def journal_path(layout: ProjectLayout) -> Path:
    """The activity journal of one project, kept beside its runtime state."""

    return layout.root / JOURNAL_DIR / JOURNAL_NAME


def _processes_dir(layout: ProjectLayout) -> Path:
    return journal_path(layout).parent / "processes"


def _lease_path(layout: ProjectLayout, token: str) -> Path:
    return _processes_dir(layout) / f"{token}.lock"


def _current_token() -> str:
    """This process's identity, renewed when a fork changed the process."""

    global _owner_pid, _process_token
    pid = os.getpid()
    if pid == _owner_pid:
        return _process_token
    with _owner_lock:
        if pid != _owner_pid:
            for fd in _lease_fds.values():
                try:
                    os.close(fd)
                except OSError:
                    pass
            _lease_fds.clear()
            _owner_pid = pid
            _process_token = uuid.uuid4().hex
    return _process_token


def _owner_fields() -> dict[str, Any]:
    return {
        "pid": os.getpid(),
        "host": _HOST,
        "process": _current_token(),
    }


def _drop_gone_leases() -> None:
    """Release leases of projects whose directory no longer exists."""

    for key in list(_lease_fds):
        if Path(key).exists():
            continue
        fd = _lease_fds.pop(key)
        try:
            os.close(fd)
        except OSError:
            pass


def _lease_matches(fd: int, path: Path) -> bool:
    """Whether a held lease descriptor is still the file at its path.

    A project tree replaced under a running process carries a copy of the
    lease file instead of the locked file the process holds, so the descriptor
    no longer guards the path and must be taken again there.
    """

    try:
        current = os.stat(str(path))
        held = os.fstat(fd)
    except OSError:
        return False
    return current.st_dev == held.st_dev and current.st_ino == held.st_ino


def _hold_lease(layout: ProjectLayout) -> None:
    """Hold this process's lease file for one project while it runs."""

    token = _current_token()
    key = str(journal_path(layout).parent)
    lease = _lease_path(layout, token)
    with _owner_lock:
        _drop_gone_leases()
        held = _lease_fds.get(key)
        if held is not None:
            if _lease_matches(held, lease):
                return
            _lease_fds.pop(key, None)
            try:
                os.close(held)
            except OSError:
                pass
        fd = -1
        try:
            directory = _processes_dir(layout)
            directory.mkdir(parents=True, exist_ok=True)
            fd = os.open(str(lease), os.O_RDWR | os.O_CREAT, 0o644)
            if fcntl is not None:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            _lease_fds[key] = fd
        except Exception:  # noqa: BLE001 - the record is still written
            if fd >= 0:
                try:
                    os.close(fd)
                except OSError:
                    pass
            return
    _prune_leases(layout, token)


def _prune_leases(layout: ProjectLayout, token: str) -> None:
    """Remove lease files of processes that are no longer running."""

    if fcntl is None:
        return
    directory = _processes_dir(layout)
    try:
        paths = list(directory.glob("*.lock"))
    except OSError:
        return
    for path in paths:
        if path.name == f"{token}.lock":
            continue
        try:
            fd = os.open(str(path), os.O_RDWR)
        except OSError:
            continue
        try:
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except OSError:
                continue
            fcntl.flock(fd, fcntl.LOCK_UN)
            path.unlink()
        except OSError:
            continue
        finally:
            os.close(fd)


def _pid_alive(value: Any) -> bool:
    try:
        pid = int(value or 0)
    except (TypeError, ValueError):
        return False
    if pid <= 0:
        return False
    if pid == os.getpid():
        return True
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    except OSError:
        return False
    return True


def owner_alive(
    layout: ProjectLayout, record: Mapping[str, Any]
) -> bool:
    """Whether the process that wrote a journal record is still running."""

    host = str(record.get("host") or "")
    if host and host != _HOST:
        return False
    token = str(record.get("process") or "")
    if token:
        if token == _current_token():
            return True
        if fcntl is not None:
            path = _lease_path(layout, token)
            if path.is_file():
                try:
                    fd = os.open(str(path), os.O_RDWR)
                except OSError:
                    return _pid_alive(record.get("pid"))
                try:
                    fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                except OSError as exc:
                    if exc.errno in (
                        errno.EACCES,
                        errno.EAGAIN,
                        errno.EWOULDBLOCK,
                    ):
                        return True
                    return _pid_alive(record.get("pid"))
                else:
                    fcntl.flock(fd, fcntl.LOCK_UN)
                    # An unlocked lease file is proof of a stopped process only
                    # when the process it names is gone too; a running process
                    # may hold its lease on a file the path no longer names.
                    return _pid_alive(record.get("pid"))
                finally:
                    os.close(fd)
    return _pid_alive(record.get("pid"))


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _trim(value: Any, limit: int = _TEXT_LIMIT) -> str:
    text = str(value or "")
    if len(text) <= limit:
        return text
    return text[:limit] + " ... [truncated]"


def _new_id() -> str:
    with _counter_lock:
        number = next(_counter)
    return f"a{os.getpid()}-{number}"


def _append(layout: ProjectLayout, record: dict[str, Any]) -> None:
    """Append one record to the project's journal without ever raising."""

    try:
        _hold_lease(layout)
    except Exception:  # noqa: BLE001 - a lease never stops a report
        pass
    try:
        path = journal_path(layout)
        path.parent.mkdir(parents=True, exist_ok=True)
        line = (
            json.dumps(record, ensure_ascii=False, separators=(",", ":"))
            + "\n"
        )
        data = line.encode("utf-8")
        with _write_lock:
            handle = os.open(
                str(path), os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o644
            )
            try:
                os.write(handle, data)
            finally:
                os.close(handle)
    except Exception:  # noqa: BLE001 - reporting never stops the work
        return


def _base_record(
    actor: str,
    stage: str,
    action: str,
    *,
    target: str = "",
    detail: str = "",
    work: str = "",
    work_id: str = "",
    title: str = "",
    retry_of: str = "",
    attempt: int = 1,
) -> dict[str, Any]:
    record: dict[str, Any] = {
        "time": time.time(),
        "at": _now_iso(),
        "id": _new_id(),
        "kind": KIND_ACTION,
        "actor": _trim(actor, 80),
        "stage": _trim(stage, 80),
        "action": _trim(action),
        "target": _trim(target),
        "state": STATE_RUNNING,
        "detail": _trim(detail, 1200),
    }
    record.update(_owner_fields())
    if work:
        record["work"] = str(work)
    if work_id:
        record["work_id"] = str(work_id)
    if title:
        record["title"] = _trim(title, 200)
    if retry_of:
        record["retry_of"] = str(retry_of)
        record["retry"] = True
    if attempt and int(attempt) > 1:
        record["attempt"] = int(attempt)
    return record


class ActivityHandle:
    """One action already reported as begun, closed once when it ends."""

    def __init__(self, layout: ProjectLayout, record: dict[str, Any]) -> None:
        self.layout = layout
        self.id = str(record["id"])
        self._record = dict(record)
        self._done = False
        self._lock = threading.Lock()

    def finish(self, state: str = STATE_COMPLETED, detail: str = "") -> None:
        with self._lock:
            if self._done:
                return
            self._done = True
        with _open_lock:
            _open_handles.pop(id(self), None)
        record = dict(self._record)
        record["time"] = time.time()
        record["at"] = _now_iso()
        record["state"] = str(state)
        if detail:
            record["detail"] = _trim(detail, 1200)
        elif str(state) == STATE_COMPLETED:
            record["detail"] = ""
        _append(self.layout, record)

    def fail(self, detail: str = "") -> None:
        self.finish(STATE_FAILED, detail)


def begin(
    layout: ProjectLayout,
    *,
    actor: str,
    stage: str,
    action: str,
    target: str = "",
    detail: str = "",
    work: str = "",
    work_id: str = "",
    title: str = "",
    retry_of: str = "",
    attempt: int = 1,
) -> ActivityHandle:
    """Report an action as begun and return the handle that ends it."""

    record = _base_record(
        actor,
        stage,
        action,
        target=target,
        detail=detail,
        work=work,
        work_id=work_id,
        title=title,
        retry_of=retry_of,
        attempt=attempt,
    )
    _append(layout, record)
    handle = ActivityHandle(layout, record)
    with _open_lock:
        _open_handles[id(handle)] = handle
    return handle


def _read_journal(layout: ProjectLayout) -> list[dict[str, Any]]:
    path = journal_path(layout)
    records: list[dict[str, Any]] = []
    try:
        with path.open("rb") as handle:
            for raw in handle:
                raw = raw.strip()
                if not raw:
                    continue
                try:
                    item = json.loads(raw.decode("utf-8"))
                except (ValueError, UnicodeDecodeError):
                    continue
                if isinstance(item, dict) and item.get("kind"):
                    records.append(item)
    except OSError:
        return records
    return records


def close_stale(
    layout: ProjectLayout, detail: str = ""
) -> int:
    """Close actions whose owning process is gone and left them running.

    An abrupt stop writes no closing record; the running entry it left in the
    journal belongs to a process whose lease the operating system released.
    Closing it keeps every reader of the journal from reporting that action as
    still running. Returns how many actions were closed.
    """

    open_by_id: dict[str, dict[str, Any]] = {}
    for record in _read_journal(layout):
        if str(record.get("kind") or "") != KIND_ACTION:
            continue
        action_id = str(record.get("id") or "")
        if not action_id:
            continue
        if (
            str(record.get("state") or STATE_RUNNING)
            == STATE_RUNNING
        ):
            open_by_id[action_id] = record
        else:
            open_by_id.pop(action_id, None)
    closed = 0
    for record in open_by_id.values():
        if owner_alive(layout, record):
            continue
        finished = dict(record)
        finished["time"] = time.time()
        finished["at"] = _now_iso()
        finished["state"] = STATE_FAILED
        finished["detail"] = _trim(
            detail or "the process stopped while the action ran", 1200
        )
        _append(layout, finished)
        closed += 1
    return closed


def close_open(detail: str = "") -> int:
    """Close every action this process began and never ended.

    A process that stops while an action runs leaves its running record in the
    project's journal; closing it keeps the journal from claiming that action
    still runs after the process is gone. Returns how many actions were closed.
    """

    with _open_lock:
        handles = list(_open_handles.values())
    closed = 0
    for handle in handles:
        handle.finish(
            STATE_FAILED,
            detail or "the process stopped while the action ran",
        )
        closed += 1
    return closed


@atexit.register
def _close_open_on_exit() -> None:
    try:
        close_open()
    except Exception:  # noqa: BLE001 - a report never stops the exit
        return


def step(
    layout: ProjectLayout,
    *,
    actor: str,
    stage: str,
    action: str,
    state: str = STATE_COMPLETED,
    target: str = "",
    detail: str = "",
    work: str = "",
    work_id: str = "",
    title: str = "",
    retry_of: str = "",
    attempt: int = 1,
) -> str:
    """Report one action that already happened, or one that already ended."""

    record = _base_record(
        actor,
        stage,
        action,
        target=target,
        detail=detail,
        work=work,
        work_id=work_id,
        title=title,
        retry_of=retry_of,
        attempt=attempt,
    )
    record["state"] = str(state)
    _append(layout, record)
    return str(record["id"])


@contextmanager
def action(
    layout: ProjectLayout,
    *,
    actor: str,
    stage: str,
    action: str,
    target: str = "",
    detail: str = "",
    work: str = "",
    work_id: str = "",
    title: str = "",
    retry_of: str = "",
    attempt: int = 1,
) -> Iterator[ActivityHandle]:
    """Report a block as one action, ending failed when it raises."""

    handle = begin(
        layout,
        actor=actor,
        stage=stage,
        action=action,
        target=target,
        detail=detail,
        work=work,
        work_id=work_id,
        title=title,
        retry_of=retry_of,
        attempt=attempt,
    )
    try:
        yield handle
    except BaseException as exc:  # noqa: BLE001 - the cause is the report
        handle.finish(STATE_FAILED, str(exc) or type(exc).__name__)
        raise
    else:
        handle.finish(STATE_COMPLETED)


def transition(
    layout: ProjectLayout,
    *,
    work: str,
    work_id: str,
    title: str,
    status: str,
    previous: str = "",
    at: str = "",
    index: int = 0,
) -> None:
    """Report one task status or release stage the work's record entered.

    Called only after the work's own record already carries the new state.
    """

    kind = KIND_TASK_STATUS if work == "task" else KIND_RELEASE_STAGE
    record: dict[str, Any] = {
        "time": time.time(),
        "at": str(at or _now_iso()),
        "id": _new_id(),
        "kind": kind,
        "actor": ACTOR_RUNTIME,
        "stage": _trim(status, 80),
        "action": "task status" if work == "task" else "release stage",
        "target": _trim(title or work_id, 200),
        "state": str(status),
        "detail": _trim(previous, 80),
        "work": str(work),
        "work_id": str(work_id),
        "title": _trim(title, 200),
    }
    record.update(_owner_fields())
    if index:
        record["index"] = int(index)
    _append(layout, record)
