"""Thread-safe SQLite storage sessions and write-log maintenance.

Every thread that works with a store gets its own connection; a connection is
never shared across threads. Writes are short explicit transactions with a
bounded wait for a busy writer, and one designated maintainer thread
consolidates each store's write-ahead log.
"""

from __future__ import annotations

import sqlite3
import threading
import time
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Iterator


WRITE_TIMEOUT_SECONDS = 5.0
CHECKPOINT_INTERVAL_SECONDS = 0.5
CHECKPOINT_THRESHOLD_BYTES = 0


class StorageError(RuntimeError):
    """A storage operation could not complete within its bounds."""


class StorageBusyError(StorageError):
    """A writer waited the bounded limit for another writer's lock."""


def is_busy(exc: BaseException) -> bool:
    message = str(exc).lower()
    return "locked" in message or "busy" in message


def timeout_ms(timeout: float) -> int:
    return max(0, int(max(0.0, float(timeout)) * 1000))


def storage_busy(
    path: Path, timeout: float, exc: BaseException
) -> StorageBusyError:
    return StorageBusyError(
        f"storage write to {path} could not acquire the database write lock "
        f"within {timeout:g}s: {exc}"
    )


class OwnedConnection(sqlite3.Connection):
    """A connection used only by the thread that opened it.

    The connection may be closed by its store from the thread that closes the
    store, so a handle is never kept alive after the work that opened it has
    ended. Use from another thread is still refused, as sqlite refuses a
    connection shared between threads.
    """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self._owner = threading.get_ident()

    def _require_owner(self) -> None:
        if threading.get_ident() != self._owner:
            raise sqlite3.ProgrammingError(
                "SQLite objects created in a thread can only be used in "
                "that same thread."
            )

    def execute(self, *args: Any, **kwargs: Any) -> sqlite3.Cursor:
        self._require_owner()
        return super().execute(*args, **kwargs)

    def executemany(self, *args: Any, **kwargs: Any) -> sqlite3.Cursor:
        self._require_owner()
        return super().executemany(*args, **kwargs)

    def executescript(self, *args: Any, **kwargs: Any) -> sqlite3.Cursor:
        self._require_owner()
        return super().executescript(*args, **kwargs)

    def cursor(self, *args: Any, **kwargs: Any) -> sqlite3.Cursor:
        self._require_owner()
        return super().cursor(*args, **kwargs)

    def commit(self) -> None:
        self._require_owner()
        return super().commit()

    def rollback(self) -> None:
        self._require_owner()
        return super().rollback()


def open_writable(path: Path, timeout: float) -> sqlite3.Connection:
    """Open a writable connection with a bounded wait and no auto-checkpoint."""

    conn = sqlite3.connect(
        str(path),
        timeout=float(timeout),
        isolation_level=None,
        check_same_thread=False,
        factory=OwnedConnection,
    )
    conn.row_factory = sqlite3.Row
    conn.execute(f"PRAGMA busy_timeout = {timeout_ms(timeout)}")
    conn.execute("PRAGMA foreign_keys = ON")
    # Consolidation belongs to the single maintainer; a worker connection
    # never checkpoints the write-ahead log on its own.
    conn.execute("PRAGMA wal_autocheckpoint = 0")
    return conn


def open_read_only(path: Path, timeout: float) -> sqlite3.Connection:
    """Open a read-only connection that leaves a clean store untouched."""

    uri = f"file:{path}?mode=ro"
    if not Path(str(path) + "-wal").exists():
        uri += "&immutable=1"
    conn = sqlite3.connect(
        uri,
        uri=True,
        timeout=float(timeout),
        isolation_level=None,
        check_same_thread=False,
        factory=OwnedConnection,
    )
    conn.row_factory = sqlite3.Row
    conn.execute(f"PRAGMA busy_timeout = {timeout_ms(timeout)}")
    conn.execute("PRAGMA query_only = ON")
    return conn


def _close_quietly(conn: sqlite3.Connection) -> None:
    try:
        conn.close()
    except sqlite3.Error:
        pass


class StoreSessions:
    """One SQLite connection per thread and short explicit transactions.

    Every connection the store opened is held here, so closing the store
    releases all of them and no descriptor outlives the work that opened it.
    A connection of a thread that has ended is closed instead of kept.
    """

    def __init__(
        self,
        path: Path,
        *,
        read_only: bool,
        timeout: float,
        opener: Callable[[], sqlite3.Connection],
        on_write: Callable[[], None] | None = None,
    ) -> None:
        self.path = Path(path)
        self.read_only = read_only
        self.timeout = float(timeout)
        self._opener = opener
        self._on_write = on_write
        self._local = threading.local()
        self._lock = threading.Lock()
        self._held: dict[int, tuple[threading.Thread, sqlite3.Connection]] = {}

    def connection(self) -> sqlite3.Connection:
        conn = getattr(self._local, "connection", None)
        if conn is not None:
            return conn
        self.close_ended()
        conn = self._opener()
        self._local.connection = conn
        with self._lock:
            self._held[threading.get_ident()] = (
                threading.current_thread(),
                conn,
            )
        return conn

    def has_connection(self) -> bool:
        return getattr(self._local, "connection", None) is not None

    def close_ended(self) -> None:
        """Close the connections of threads that have already ended."""

        current = threading.current_thread()
        ended: list[sqlite3.Connection] = []
        with self._lock:
            for ident, (thread, conn) in list(self._held.items()):
                if thread is current or thread.is_alive():
                    continue
                ended.append(conn)
                del self._held[ident]
        for conn in ended:
            _close_quietly(conn)

    def close_current(self) -> None:
        conn = getattr(self._local, "connection", None)
        if conn is None:
            return
        self._local.connection = None
        ident = threading.get_ident()
        with self._lock:
            entry = self._held.get(ident)
            if entry is not None and entry[1] is conn:
                del self._held[ident]
        _close_quietly(conn)

    def close_all(self) -> None:
        """Close every connection this store opened, from any thread."""

        self._local.connection = None
        with self._lock:
            held = [conn for _thread, conn in self._held.values()]
            self._held.clear()
        for conn in held:
            _close_quietly(conn)

    @contextmanager
    def write(self) -> Iterator[sqlite3.Connection]:
        """Run one short write transaction with a bounded wait."""

        if self.read_only:
            raise StorageError(
                f"storage at {self.path} is read-only and cannot be written"
            )
        conn = self.connection()
        try:
            conn.execute("BEGIN IMMEDIATE")
        except sqlite3.OperationalError as exc:
            if is_busy(exc):
                raise storage_busy(self.path, self.timeout, exc) from exc
            raise
        try:
            yield conn
            conn.execute("COMMIT")
        except BaseException as exc:
            try:
                conn.execute("ROLLBACK")
            except sqlite3.Error:
                pass
            if isinstance(exc, sqlite3.OperationalError) and is_busy(exc):
                raise storage_busy(self.path, self.timeout, exc) from exc
            raise
        if self._on_write is not None:
            try:
                self._on_write()
            except Exception:  # noqa: BLE001 - consolidation never fails a write
                pass


def lock_stale(row: sqlite3.Row, stale_seconds: float) -> bool:
    import os
    import socket

    try:
        beat = datetime.fromisoformat(str(row["heartbeat_at"]))
    except (TypeError, ValueError):
        return True
    if beat.tzinfo is None:
        beat = beat.replace(tzinfo=timezone.utc)
    age = (datetime.now(timezone.utc) - beat).total_seconds()
    if age > stale_seconds:
        return True
    if str(row["host"]) == socket.gethostname():
        try:
            os.kill(int(row["pid"]), 0)
        except ProcessLookupError:
            return True
        except (PermissionError, OSError, ValueError):
            pass
    return False


class _WriteLogState:
    """Maintainer-owned state for one database's write-ahead log."""

    def __init__(
        self, path: Path, timeout: float, interval: float, threshold: int
    ) -> None:
        self.path = path
        self.timeout = float(timeout)
        self.interval = float(interval)
        self.threshold = int(threshold)
        self.refs = 1
        self.requested = False
        self.retired = False
        self.last_run = 0.0
        self.checkpoints = 0
        self.successes = 0
        self.errors: list[str] = []
        self.last_result: tuple[Any, ...] = ()
        self.closed = threading.Event()
        # Opened, used and closed only by the maintainer thread.
        self.connection: sqlite3.Connection | None = None

    @property
    def wal_path(self) -> Path:
        return Path(str(self.path) + "-wal")


class WriteLogMaintainer:
    """The single designated thread that consolidates every store's log."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._states: dict[Path, _WriteLogState] = {}
        self._draining: list[_WriteLogState] = []
        self._wake = threading.Event()
        self._thread: threading.Thread | None = None

    def acquire(
        self,
        path: Path,
        *,
        timeout: float,
        interval: float,
        threshold: int,
    ) -> _WriteLogState:
        key = Path(path).expanduser().resolve()
        with self._lock:
            state = self._states.get(key)
            if state is not None and state.retired:
                self._draining.append(state)
            if state is None or state.retired:
                state = _WriteLogState(key, timeout, interval, threshold)
                self._states[key] = state
            else:
                state.refs += 1
            self._ensure_thread_locked()
            self._wake.set()
            return state

    def release(self, state: _WriteLogState) -> None:
        retire = False
        with self._lock:
            state.refs -= 1
            if state.refs <= 0:
                state.retired = True
                retire = True
            self._wake.set()
        if retire:
            state.closed.wait(max(5.0, state.timeout + 5.0))

    def request(self, state: _WriteLogState) -> None:
        with self._lock:
            if not state.retired:
                state.requested = True
        self._wake.set()

    def _ensure_thread_locked(self) -> None:
        if self._thread is not None and self._thread.is_alive():
            return
        self._thread = threading.Thread(
            target=self._run,
            name="forgel-write-log",
            daemon=True,
        )
        self._thread.start()

    @staticmethod
    def _has_log(state: _WriteLogState) -> bool:
        try:
            size = state.wal_path.stat().st_size
        except OSError:
            return False
        if size <= 0:
            return False
        if state.threshold <= 0:
            return True
        return size >= state.threshold

    def _run(self) -> None:
        while True:
            with self._lock:
                if not self._states and not self._draining:
                    # Nothing to maintain: the thread ends with the last store.
                    self._thread = None
                    return
                now = time.monotonic()
                ready: list[_WriteLogState] = []
                wait = 0.5
                for state in list(self._states.values()):
                    if state.retired:
                        ready.append(state)
                        continue
                    due = state.requested or (
                        now - state.last_run >= state.interval
                        and self._has_log(state)
                    )
                    if due:
                        ready.append(state)
                    else:
                        wait = min(wait, state.interval)
                ready.extend(self._draining)
                self._wake.clear()
            for state in ready:
                self._service(state)
            self._wake.wait(max(0.01, wait))

    def _service(self, state: _WriteLogState) -> None:
        with self._lock:
            if state.retired:
                conn = state.connection
                state.connection = None
                if self._states.get(state.path) is state:
                    del self._states[state.path]
                if state in self._draining:
                    self._draining.remove(state)
                retire_conn = conn
                requested = False
            else:
                retire_conn = None
                requested = state.requested
                state.requested = False
        if state.retired:
            if retire_conn is not None:
                try:
                    retire_conn.close()
                except sqlite3.Error:
                    pass
            state.closed.set()
            return
        if not requested and not self._has_log(state):
            state.last_run = time.monotonic()
            return
        if not self._has_log(state):
            state.last_run = time.monotonic()
            return
        try:
            conn = state.connection
            if conn is None:
                conn = sqlite3.connect(
                    str(state.path),
                    timeout=state.timeout,
                    isolation_level=None,
                    check_same_thread=False,
                    factory=OwnedConnection,
                )
                conn.row_factory = sqlite3.Row
                conn.execute(
                    f"PRAGMA busy_timeout = {timeout_ms(state.timeout)}"
                )
                conn.execute("PRAGMA wal_autocheckpoint = 0")
                state.connection = conn
            row = conn.execute(
                "PRAGMA wal_checkpoint(TRUNCATE)"
            ).fetchone()
            state.checkpoints += 1
            state.last_result = tuple(row) if row is not None else ()
            busy = int(row[0]) if row is not None else 0
            if busy:
                state.errors.append("write-ahead log checkpoint busy")
            else:
                state.successes += 1
        except sqlite3.Error as exc:
            state.checkpoints += 1
            state.errors.append(str(exc))
        finally:
            state.last_run = time.monotonic()


_MAINTAINER = WriteLogMaintainer()


def acquire_write_log(
    path: Path,
    *,
    timeout: float = WRITE_TIMEOUT_SECONDS,
    interval: float = CHECKPOINT_INTERVAL_SECONDS,
    threshold: int = CHECKPOINT_THRESHOLD_BYTES,
) -> _WriteLogState:
    return _MAINTAINER.acquire(
        path, timeout=timeout, interval=interval, threshold=threshold
    )


def release_write_log(state: _WriteLogState) -> None:
    _MAINTAINER.release(state)


def request_write_log(state: _WriteLogState) -> None:
    _MAINTAINER.request(state)


def write_log_maintainer() -> WriteLogMaintainer:
    return _MAINTAINER


__all__ = [
    "CHECKPOINT_INTERVAL_SECONDS",
    "CHECKPOINT_THRESHOLD_BYTES",
    "WriteLogMaintainer",
    "StorageBusyError",
    "StorageError",
    "StoreSessions",
    "WRITE_TIMEOUT_SECONDS",
    "acquire_write_log",
    "is_busy",
    "lock_stale",
    "open_read_only",
    "open_writable",
    "release_write_log",
    "request_write_log",
    "storage_busy",
    "timeout_ms",
    "write_log_maintainer",
]
