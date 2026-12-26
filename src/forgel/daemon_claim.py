"""The single-daemon claim, owned by the supervising layer.

The claim has its own storage sessions: each thread that touches the claim
opens its own connection, and project worker threads never reach it. The
renewal thread therefore renews the claim on a connection of its own, while
project store sessions stay completely separate from the daemon slot.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Any

from . import storage


class DaemonClaim:
    """Take, renew, release and inspect the one live daemon slot."""

    def __init__(self, path: Path, timeout: float | None = None) -> None:
        self.path = Path(path)
        self.timeout = (
            storage.WRITE_TIMEOUT_SECONDS if timeout is None else float(timeout)
        )
        self._sessions = storage.StoreSessions(
            self.path,
            read_only=False,
            timeout=self.timeout,
            opener=self._open_connection,
        )

    def _open_connection(self) -> sqlite3.Connection:
        conn = sqlite3.connect(
            str(self.path),
            timeout=self.timeout,
            isolation_level=None,
            check_same_thread=False,
            factory=storage.OwnedConnection,
        )
        conn.row_factory = sqlite3.Row
        conn.execute(f"PRAGMA busy_timeout = {storage.timeout_ms(self.timeout)}")
        conn.execute("PRAGMA wal_autocheckpoint = 0")
        return conn

    @staticmethod
    def lock_stale(row: sqlite3.Row, stale_seconds: float) -> bool:
        return storage.lock_stale(row, stale_seconds)

    def acquire(
        self,
        pid: int,
        host: str,
        stale_seconds: float = 600.0,
        version: str = "",
    ) -> bool:
        """Take the single daemon slot, or report that a live one holds it."""

        from .ledger import utcnow

        with self._sessions.write() as conn:
            row = conn.execute(
                "SELECT pid, host, heartbeat_at FROM daemon_lock WHERE id = 1"
            ).fetchone()
            if row is not None and not self.lock_stale(row, stale_seconds):
                return False
            now = utcnow()
            conn.execute(
                "INSERT OR REPLACE INTO daemon_lock "
                "(id, pid, host, started_at, heartbeat_at, version) "
                "VALUES (1, ?, ?, ?, ?, ?)",
                (int(pid), str(host), now, now, str(version or "")),
            )
            return True

    def heartbeat(self, pid: int, host: str) -> bool:
        """Renew the claim; False means another runtime took it over."""

        from .ledger import utcnow

        with self._sessions.write() as conn:
            cursor = conn.execute(
                "UPDATE daemon_lock SET heartbeat_at = ? "
                "WHERE id = 1 AND pid = ? AND host = ?",
                (utcnow(), int(pid), str(host)),
            )
            return cursor.rowcount > 0

    def set_network_access(self, pid: int, host: str, enabled: bool) -> bool:
        with self._sessions.write() as conn:
            cursor = conn.execute(
                "UPDATE daemon_lock SET network_access = ? "
                "WHERE id = 1 AND pid = ? AND host = ?",
                (1 if enabled else 0, int(pid), str(host)),
            )
            return cursor.rowcount > 0

    def release(self, pid: int, host: str) -> None:
        with self._sessions.write() as conn:
            conn.execute(
                "DELETE FROM daemon_lock "
                "WHERE id = 1 AND pid = ? AND host = ?",
                (int(pid), str(host)),
            )

    def owner(self, stale_seconds: float = 600.0) -> dict[str, Any] | None:
        """The live daemon claim, or None when it is absent or stale."""

        conn = self._sessions.connection()
        row = conn.execute(
            "SELECT pid, host, started_at, heartbeat_at, version, "
            "network_access FROM daemon_lock WHERE id = 1"
        ).fetchone()
        if row is None or self.lock_stale(row, stale_seconds):
            return None
        return dict(row)

    def close(self) -> None:
        self._sessions.close_all()
