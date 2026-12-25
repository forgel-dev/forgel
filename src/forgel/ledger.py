"""Append-only project ledger backed by SQLite.

The ledger is the source of resumability: projects, events and checkpoints
survive a process crash. Events are scoped by a generation; a reconcile starts a
new generation without deleting the old history.
"""

from __future__ import annotations

import json
import os
import socket
import sqlite3
import threading
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


# Task decisions are recorded twice: as an event (the timeline) and as an
# approval row (the decision log). The mapping names the approval decision for
# each acceptance stage.
TASK_DECISIONS: dict[str, str] = {
    "task_accept": "accepted",
    "task_reject": "rejected",
}
TASK_SCOPE_PREFIX = "task:"


def utcnow() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def slugify(name: str) -> str:
    slug = "".join(char.lower() if char.isalnum() else "-" for char in name)
    while "--" in slug:
        slug = slug.replace("--", "-")
    slug = slug.strip("-")
    return slug or "project"


def new_project_id(name: str) -> str:
    return f"{slugify(name)}-{uuid.uuid4().hex[:8]}"


class Ledger:
    """SQLite-backed project, event and checkpoint storage."""

    def __init__(self, path: Path, read_only: bool = False) -> None:
        from . import sqlite_requirement

        sqlite_requirement.require_supported()
        self.path = Path(path)
        self.read_only = read_only
        if read_only:
            # A clean ledger has no pending write-ahead log, so opening it
            # immutably keeps a report from creating SQLite's shared-memory
            # and log files beside it. A ledger with a log still reads it.
            uri = f"file:{self.path}?mode=ro"
            if not Path(str(self.path) + "-wal").exists():
                uri += "&immutable=1"
            self._conn = sqlite3.connect(uri, uri=True, timeout=30)
            self._conn.row_factory = sqlite3.Row
            self._conn.execute("PRAGMA query_only=ON")
            return
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._conn = sqlite3.connect(str(self.path), timeout=30)
        self._conn.row_factory = sqlite3.Row
        self._conn.execute("PRAGMA journal_mode=WAL")
        self._conn.execute("PRAGMA foreign_keys=ON")
        self._migrate()

    def _migrate(self) -> None:
        self._conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS projects (
                id          TEXT PRIMARY KEY,
                name        TEXT NOT NULL,
                brief       TEXT NOT NULL,
                recipe_id   TEXT,
                workspace   TEXT NOT NULL,
                generation  INTEGER NOT NULL DEFAULT 1,
                created_at  TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS events (
                seq               INTEGER PRIMARY KEY AUTOINCREMENT,
                project_id        TEXT NOT NULL REFERENCES projects(id),
                generation        INTEGER NOT NULL DEFAULT 1,
                stage             TEXT NOT NULL,
                status            TEXT NOT NULL,
                attempt           INTEGER NOT NULL DEFAULT 1,
                idempotency_key   TEXT NOT NULL UNIQUE,
                artifact_refs     TEXT NOT NULL DEFAULT '[]',
                cost              REAL NOT NULL DEFAULT 0,
                payload           TEXT NOT NULL DEFAULT '{}',
                created_at        TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS checkpoints (
                project_id  TEXT PRIMARY KEY REFERENCES projects(id),
                stage       TEXT NOT NULL,
                generation  INTEGER NOT NULL DEFAULT 1,
                updated_at  TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS approvals (
                seq            INTEGER PRIMARY KEY AUTOINCREMENT,
                project_id     TEXT NOT NULL REFERENCES projects(id),
                generation     INTEGER NOT NULL,
                scope          TEXT NOT NULL,
                decision       TEXT NOT NULL,
                actor          TEXT NOT NULL,
                compliance_ack INTEGER NOT NULL DEFAULT 0,
                notes          TEXT NOT NULL DEFAULT '',
                release_sha    TEXT NOT NULL DEFAULT '',
                created_at     TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS sessions (
                chat_id     INTEGER PRIMARY KEY,
                project_id  TEXT NOT NULL REFERENCES projects(id),
                updated_at  TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS daemon_lock (
                id            INTEGER PRIMARY KEY CHECK (id = 1),
                pid           INTEGER NOT NULL,
                host          TEXT NOT NULL DEFAULT '',
                started_at    TEXT NOT NULL,
                heartbeat_at  TEXT NOT NULL,
                version       TEXT NOT NULL DEFAULT '',
                network_access INTEGER NOT NULL DEFAULT 0
            );
            """
        )
        self._ensure_column("projects", "generation", "INTEGER NOT NULL DEFAULT 1")
        self._ensure_column("events", "generation", "INTEGER NOT NULL DEFAULT 1")
        self._ensure_column("checkpoints", "generation", "INTEGER NOT NULL DEFAULT 1")
        self._ensure_column("approvals", "generation", "INTEGER NOT NULL DEFAULT 1")
        self._ensure_column(
            "daemon_lock", "version", "TEXT NOT NULL DEFAULT ''"
        )
        self._ensure_column(
            "daemon_lock", "network_access", "INTEGER NOT NULL DEFAULT 0"
        )
        self._conn.execute(
            "CREATE INDEX IF NOT EXISTS events_project_generation "
            "ON events (project_id, generation, stage)"
        )
        self._conn.execute(
            "CREATE INDEX IF NOT EXISTS approvals_project_scope "
            "ON approvals (project_id, scope, generation)"
        )
        self._conn.commit()

    def _ensure_column(self, table: str, column: str, ddl: str) -> None:
        columns = {
            row["name"]
            for row in self._conn.execute(f"PRAGMA table_info({table})").fetchall()
        }
        if column not in columns:
            self._conn.execute(f"ALTER TABLE {table} ADD COLUMN {column} {ddl}")

    def create_project(
        self, project_id: str, name: str, brief: str, workspace: str
    ) -> None:
        self._conn.execute(
            """
            INSERT INTO projects (id, name, brief, workspace, generation, created_at)
            VALUES (?, ?, ?, ?, 1, ?)
            """,
            (project_id, name, brief, workspace, utcnow()),
        )
        self._conn.commit()

    def set_recipe(self, project_id: str, recipe_id: str) -> None:
        self._conn.execute(
            "UPDATE projects SET recipe_id = ? WHERE id = ?", (recipe_id, project_id)
        )
        self._conn.commit()

    def get_project(self, project_id: str) -> dict[str, Any] | None:
        row = self._conn.execute(
            "SELECT * FROM projects WHERE id = ?", (project_id,)
        ).fetchone()
        return dict(row) if row is not None else None

    def list_projects(self) -> list[dict[str, Any]]:
        rows = self._conn.execute(
            "SELECT * FROM projects ORDER BY created_at DESC"
        ).fetchall()
        return [dict(row) for row in rows]

    def current_generation(self, project_id: str) -> int:
        row = self._conn.execute(
            "SELECT generation FROM projects WHERE id = ?", (project_id,)
        ).fetchone()
        return int(row["generation"]) if row is not None else 1

    def start_generation(self, project_id: str, stage: str) -> int:
        """Increment the project generation and set its checkpoint to ``stage``."""

        generation = self.current_generation(project_id) + 1
        self._conn.execute(
            "UPDATE projects SET generation = ? WHERE id = ?",
            (generation, project_id),
        )
        self._conn.commit()
        self.set_checkpoint(project_id, stage, generation)
        return generation

    def append_event(
        self,
        project_id: str,
        stage: str,
        status: str = "completed",
        idempotency_key: str | None = None,
        artifact_refs: list[str] | None = None,
        cost: float = 0.0,
        payload: dict[str, Any] | None = None,
        generation: int | None = None,
    ) -> dict[str, Any]:
        """Append an event. Re-appending the same key returns the original row."""

        if generation is None:
            generation = self.current_generation(project_id)
        key = idempotency_key or f"{project_id}:g{generation}:{stage}:{status}"
        existing = self._conn.execute(
            "SELECT * FROM events WHERE idempotency_key = ?", (key,)
        ).fetchone()
        if existing is not None:
            return dict(existing)

        attempt = (
            self._conn.execute(
                """
                SELECT COUNT(*) FROM events
                WHERE project_id = ? AND generation = ? AND stage = ?
                """,
                (project_id, generation, stage),
            ).fetchone()[0]
            + 1
        )
        self._conn.execute(
            """
            INSERT INTO events (
                project_id, generation, stage, status, attempt, idempotency_key,
                artifact_refs, cost, payload, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                project_id,
                generation,
                stage,
                status,
                attempt,
                key,
                json.dumps(artifact_refs or []),
                cost,
                json.dumps(payload or {}),
                utcnow(),
            ),
        )
        self._mirror_task_decision(project_id, generation, stage, payload or {})
        self._conn.commit()
        row = self._conn.execute(
            "SELECT * FROM events WHERE idempotency_key = ?", (key,)
        ).fetchone()
        assert row is not None
        return dict(row)

    def _mirror_task_decision(
        self,
        project_id: str,
        generation: int,
        stage: str,
        payload: dict[str, Any],
    ) -> None:
        """Keep the decision log in step with an acceptance event.

        Acceptance is a human decision, so it is stored where decisions live:
        the approvals table. The event stays the timeline entry; the approval
        row is what ``acceptances`` reports.
        """

        decision = TASK_DECISIONS.get(stage)
        task_id = str(payload.get("task_id") or payload.get("task") or "")
        if decision is None or not task_id:
            return
        reason = str(payload.get("reason") or payload.get("notes") or "")
        self._conn.execute(
            """
            INSERT INTO approvals (
                project_id, generation, scope, decision, actor,
                compliance_ack, notes, release_sha, created_at
            ) VALUES (?, ?, ?, ?, ?, 0, ?, '', ?)
            """,
            (
                project_id,
                generation,
                f"{TASK_SCOPE_PREFIX}{task_id}",
                decision,
                str(payload.get("actor") or ""),
                reason,
                utcnow(),
            ),
        )

    def has_completed(
        self, project_id: str, stage: str, generation: int | None = None
    ) -> bool:
        if generation is None:
            generation = self.current_generation(project_id)
        row = self._conn.execute(
            """
            SELECT 1 FROM events
            WHERE project_id = ? AND generation = ? AND stage = ? AND status = 'completed'
            LIMIT 1
            """,
            (project_id, generation, stage),
        ).fetchone()
        return row is not None

    def events(
        self, project_id: str, generation: int | None = None
    ) -> list[dict[str, Any]]:
        if generation is None:
            rows = self._conn.execute(
                "SELECT * FROM events WHERE project_id = ? ORDER BY seq", (project_id,)
            ).fetchall()
        else:
            rows = self._conn.execute(
                """
                SELECT * FROM events
                WHERE project_id = ? AND generation = ?
                ORDER BY seq
                """,
                (project_id, generation),
            ).fetchall()
        return [dict(row) for row in rows]

    def _has_column(self, table: str, column: str) -> bool:
        return any(
            row["name"] == column
            for row in self._conn.execute(
                f"PRAGMA table_info({table})"
            ).fetchall()
        )

    # ------------------------------------------------------------- reporting

    def total_cost(self, project_id: str) -> float:
        row = self._conn.execute(
            "SELECT COALESCE(SUM(cost), 0) AS total FROM events WHERE project_id = ?",
            (project_id,),
        ).fetchone()
        return float(row["total"]) if row is not None else 0.0

    def cost_by_stage(self, project_id: str) -> dict[str, float]:
        rows = self._conn.execute(
            """
            SELECT stage, COALESCE(SUM(cost), 0) AS total
            FROM events WHERE project_id = ?
            GROUP BY stage ORDER BY stage
            """,
            (project_id,),
        ).fetchall()
        return {str(row["stage"]): float(row["total"]) for row in rows}

    def cost_by_generation(self, project_id: str) -> dict[int, float]:
        if not self._has_column("events", "generation"):
            row = self._conn.execute(
                "SELECT COUNT(*) AS total FROM events WHERE project_id = ?",
                (project_id,),
            ).fetchone()
            if row is None or not int(row["total"]):
                return {}
            return {1: self.total_cost(project_id)}
        rows = self._conn.execute(
            """
            SELECT generation, COALESCE(SUM(cost), 0) AS total
            FROM events WHERE project_id = ?
            GROUP BY generation ORDER BY generation
            """,
            (project_id,),
        ).fetchall()
        return {int(row["generation"]): float(row["total"]) for row in rows}

    def cost_summary(self, project_id: str) -> dict[str, Any]:
        """Aggregate event cost for one project.

        The totals are sums over the ``events`` table only, so a report that
        prints them can be checked against the ledger without extra state.
        """

        rows = self._conn.execute(
            "SELECT COUNT(*) AS total FROM events WHERE project_id = ?",
            (project_id,),
        ).fetchone()
        return {
            "project": project_id,
            "total": self.total_cost(project_id),
            "by_stage": self.cost_by_stage(project_id),
            "by_generation": self.cost_by_generation(project_id),
            "events": int(rows["total"]) if rows is not None else 0,
        }

    def acceptances(
        self, project_id: str, generation: int | None = None
    ) -> list[dict[str, Any]]:
        """Task acceptance and rejection decisions, newest last.

        Decisions live in the approvals table under the ``task:<id>`` scope,
        one row per accepted or rejected task.
        """

        has_generation = self._has_column("approvals", "generation")
        generation_expr = "generation" if has_generation else "1 AS generation"
        query = (
            "SELECT seq, scope, decision, actor, notes, created_at, "
            f"{generation_expr} FROM approvals "
            "WHERE project_id = ? AND scope LIKE ?"
        )
        params: list[Any] = [project_id, f"{TASK_SCOPE_PREFIX}%"]
        if generation is not None:
            if not has_generation:
                return []
            query += " AND generation = ?"
            params.append(generation)
        query += " ORDER BY seq"
        rows = self._conn.execute(query, params).fetchall()
        return [
            {
                "seq": int(row["seq"]),
                "task_id": str(row["scope"])[len(TASK_SCOPE_PREFIX) :],
                "decision": str(row["decision"]),
                "actor": str(row["actor"]),
                "reason": str(row["notes"]),
                "generation": int(row["generation"]),
                "created_at": str(row["created_at"]),
            }
            for row in rows
        ]

    def set_checkpoint(
        self, project_id: str, stage: str, generation: int | None = None
    ) -> None:
        if generation is None:
            generation = self.current_generation(project_id)
        self._conn.execute(
            """
            INSERT INTO checkpoints (project_id, stage, generation, updated_at)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(project_id)
            DO UPDATE SET
                stage = excluded.stage,
                generation = excluded.generation,
                updated_at = excluded.updated_at
            """,
            (project_id, stage, generation, utcnow()),
        )
        self._conn.commit()

    def checkpoint_state(self, project_id: str) -> tuple[str, int] | None:
        row = self._conn.execute(
            "SELECT stage, generation FROM checkpoints WHERE project_id = ?",
            (project_id,),
        ).fetchone()
        if row is None:
            return None
        return str(row["stage"]), int(row["generation"])

    def checkpoint(self, project_id: str) -> str | None:
        state = self.checkpoint_state(project_id)
        return state[0] if state is not None else None

    def add_approval(
        self,
        project_id: str,
        generation: int,
        scope: str,
        decision: str,
        actor: str,
        compliance_ack: bool = False,
        notes: str = "",
        release_sha: str = "",
    ) -> dict[str, Any]:
        self._conn.execute(
            """
            INSERT INTO approvals (
                project_id, generation, scope, decision, actor,
                compliance_ack, notes, release_sha, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                project_id,
                generation,
                scope,
                decision,
                actor,
                int(compliance_ack),
                notes,
                release_sha,
                utcnow(),
            ),
        )
        self._conn.commit()
        row = self._conn.execute(
            "SELECT * FROM approvals WHERE seq = last_insert_rowid()"
        ).fetchone()
        assert row is not None
        return dict(row)

    def approvals(
        self,
        project_id: str,
        scope: str | None = None,
        generation: int | None = None,
    ) -> list[dict[str, Any]]:
        query = "SELECT * FROM approvals WHERE project_id = ?"
        params: list[Any] = [project_id]
        if scope is not None:
            query += " AND scope = ?"
            params.append(scope)
        if generation is not None:
            query += " AND generation = ?"
            params.append(generation)
        query += " ORDER BY seq"
        rows = self._conn.execute(query, params).fetchall()
        return [dict(row) for row in rows]

    def latest_approval(
        self,
        project_id: str,
        scope: str,
        generation: int | None = None,
    ) -> dict[str, Any] | None:
        rows = self.approvals(project_id, scope, generation)
        return rows[-1] if rows else None

    def set_session(self, chat_id: int, project_id: str) -> None:
        self._conn.execute(
            """
            INSERT INTO sessions (chat_id, project_id, updated_at)
            VALUES (?, ?, ?)
            ON CONFLICT(chat_id)
            DO UPDATE SET
                project_id = excluded.project_id,
                updated_at = excluded.updated_at
            """,
            (chat_id, project_id, utcnow()),
        )
        self._conn.commit()

    def get_session(self, chat_id: int) -> str | None:
        row = self._conn.execute(
            "SELECT project_id FROM sessions WHERE chat_id = ?", (chat_id,)
        ).fetchone()
        return str(row["project_id"]) if row is not None else None

    def clear_session(self, chat_id: int) -> None:
        self._conn.execute("DELETE FROM sessions WHERE chat_id = ?", (chat_id,))
        self._conn.commit()

    # ---------------------------------------------------------- daemon lock

    def _lock(self) -> sqlite3.Connection:
        """A connection for the daemon lock, kept outside the ledger's txn."""

        if self.read_only:
            raise RuntimeError(
                "a read-only ledger cannot hold the daemon lock"
            )
        if getattr(self, "_lock_conn", None) is None:
            self._lock_conn = sqlite3.connect(
                str(self.path),
                timeout=30,
                isolation_level=None,
                check_same_thread=False,
            )
            self._lock_conn.row_factory = sqlite3.Row
            self._lock_mutex = threading.Lock()
        return self._lock_conn

    @staticmethod
    def _lock_stale(row: sqlite3.Row, stale_seconds: float) -> bool:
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

    def acquire_daemon_lock(
        self,
        pid: int,
        host: str,
        stale_seconds: float = 600.0,
        version: str = "",
    ) -> bool:
        """Take the single daemon slot, or report that a live one holds it."""

        conn = self._lock()
        with self._lock_mutex:
            conn.execute("BEGIN IMMEDIATE")
            try:
                row = conn.execute(
                    "SELECT pid, host, heartbeat_at FROM daemon_lock WHERE id = 1"
                ).fetchone()
                if row is not None and not self._lock_stale(
                    row, stale_seconds
                ):
                    conn.execute("ROLLBACK")
                    return False
                now = utcnow()
                conn.execute(
                    "INSERT OR REPLACE INTO daemon_lock "
                    "(id, pid, host, started_at, heartbeat_at, version) "
                    "VALUES (1, ?, ?, ?, ?, ?)",
                    (int(pid), str(host), now, now, str(version or "")),
                )
                conn.execute("COMMIT")
                return True
            except BaseException:
                try:
                    conn.execute("ROLLBACK")
                except sqlite3.Error:
                    pass
                raise

    def heartbeat_daemon_lock(self, pid: int, host: str) -> bool:
        """Renew the lock; False means another runtime took it over."""

        conn = self._lock()
        with self._lock_mutex:
            cursor = conn.execute(
                "UPDATE daemon_lock SET heartbeat_at = ? "
                "WHERE id = 1 AND pid = ? AND host = ?",
                (utcnow(), int(pid), str(host)),
            )
            return cursor.rowcount > 0

    def set_daemon_network_access(
        self, pid: int, host: str, enabled: bool
    ) -> bool:
        """Record whether the running daemon serves remote network access."""

        conn = self._lock()
        with self._lock_mutex:
            cursor = conn.execute(
                "UPDATE daemon_lock SET network_access = ? "
                "WHERE id = 1 AND pid = ? AND host = ?",
                (1 if enabled else 0, int(pid), str(host)),
            )
            return cursor.rowcount > 0

    def release_daemon_lock(self, pid: int, host: str) -> None:
        conn = self._lock()
        with self._lock_mutex:
            conn.execute(
                "DELETE FROM daemon_lock "
                "WHERE id = 1 AND pid = ? AND host = ?",
                (int(pid), str(host)),
            )

    def daemon_lock_owner(
        self, stale_seconds: float = 600.0
    ) -> dict[str, Any] | None:
        """The live daemon lock, or None when it is absent or stale."""

        query = (
            "SELECT pid, host, started_at, heartbeat_at, version, "
            "network_access FROM daemon_lock WHERE id = 1"
        )
        if self.read_only:
            row = self._conn.execute(query).fetchone()
        else:
            conn = self._lock()
            with self._lock_mutex:
                row = conn.execute(query).fetchone()
        if row is None or self._lock_stale(row, stale_seconds):
            return None
        return dict(row)

    def close(self) -> None:
        lock_conn = getattr(self, "_lock_conn", None)
        if lock_conn is not None:
            with self._lock_mutex:
                lock_conn.close()
            self._lock_conn = None
        self._conn.close()
