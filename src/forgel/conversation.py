"""The project's continuous conversation stream, stored in SQLite.

There is one stream per project, not one per client session: the product
agent, the planner, the controller and the chat agent all work from the same
owner conversation. The stream keeps user and assistant turns (the dialogue);
tool results and agent reports are kept for the transcript display but never
enter the model context.

The model context is the compacted summary plus the recent window of the
dialogue. Older messages stay in the database and are read page by page, so
nothing is truncated: the window is a default view, not a cut.
"""

from __future__ import annotations

import json
import sqlite3
import threading
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Mapping

from . import storage
from .layout import ProjectLayout
from .model_output import json_objects

DB_NAME = "conversation.sqlite3"
DIR_NAME = ".forgel"
LEGACY_DIR = "conversations"
SCHEMA_VERSION = 1

DIALOGUE_ROLES = ("user", "assistant")
ALL_ROLES = ("user", "assistant", "tool", "report")

WINDOW_CHARS = 12_000
PAGE_CHARS = 8_000
SUMMARY_CHARS = 6_000

_COLUMNS = (
    "at",
    "role",
    "text",
    "actor",
    "tool",
    "path",
    "repo",
    "agent",
    "interrupted",
    "state",
)


def db_path(layout: ProjectLayout) -> Path:
    """The one conversation database of a project."""

    return layout.root / DIR_NAME / DB_NAME


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _legacy_files(layout: ProjectLayout) -> list[Path]:
    directory = layout.root / DIR_NAME / LEGACY_DIR
    files = sorted(directory.glob("*.jsonl"))
    root_file = layout.root / DIR_NAME / "conversation.jsonl"
    if root_file.is_file():
        files.append(root_file)
    return files


def _legacy_state(layout: ProjectLayout) -> Mapping[str, Any]:
    directory = layout.root / DIR_NAME / LEGACY_DIR
    path = directory / "0.session.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    return data if isinstance(data, dict) else {}


def _migrate(layout: ProjectLayout, conn: sqlite3.Connection) -> None:
    """Import the old jsonl conversations once, in one stream."""

    if conn.execute("SELECT COUNT(*) FROM messages").fetchone()[0]:
        return
    files = _legacy_files(layout)
    if not files:
        return
    rows: list[tuple[str, str, str, str, str, str, str, str, int, str]] = []
    legacy_at: dict[str, list[str]] = {}
    for path in files:
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except OSError:
            continue
        ats: list[str] = []
        for line in lines:
            line = line.strip()
            if not line:
                continue
            try:
                item = json.loads(line)
            except json.JSONDecodeError:
                continue
            if not isinstance(item, dict):
                continue
            role = str(item.get("role") or "")
            if role not in ALL_ROLES:
                continue
            at = str(item.get("at") or "")
            ats.append(at)
            rows.append(
                (
                    at,
                    role,
                    str(item.get("text") or ""),
                    str(item.get("actor") or ""),
                    str(item.get("tool") or ""),
                    str(item.get("path") or ""),
                    str(item.get("repo") or ""),
                    str(item.get("agent") or ""),
                    1 if item.get("interrupted") else 0,
                    str(item.get("state") or ""),
                )
            )
        legacy_at[path.name] = ats
    if not rows:
        return
    rows.sort(key=lambda row: row[0])
    conn.executemany(
        "INSERT INTO messages "
        "(at, role, text, actor, tool, path, repo, agent, interrupted, state) "
        "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        rows,
    )
    state = _legacy_state(layout)
    summary = str(state.get("summary") or "")
    try:
        legacy_compacted = max(0, int(state.get("compacted") or 0))
    except (TypeError, ValueError):
        legacy_compacted = 0
    compacted = 0
    if summary and legacy_compacted:
        ats = legacy_at.get("0.jsonl") or []
        cut = ats[legacy_compacted - 1] if len(ats) >= legacy_compacted else ""
        if cut:
            compacted = conn.execute(
                "SELECT COUNT(*) FROM messages "
                "WHERE role IN ('user', 'assistant') AND at <= ?",
                (cut,),
            ).fetchone()[0]
    if summary:
        conn.execute(
            "UPDATE state SET summary = ?, compacted = ? WHERE id = 1",
            (summary, compacted),
        )


def _message(row: sqlite3.Row) -> dict[str, Any]:
    item = dict(row)
    item["interrupted"] = bool(item.get("interrupted"))
    return item


class ConversationStore:
    """One project's conversation store with thread-private sessions."""

    def __init__(
        self,
        layout: ProjectLayout,
        timeout: float | None = None,
        checkpoint_interval: float | None = None,
        checkpoint_threshold: int | None = None,
    ) -> None:
        from . import sqlite_requirement

        sqlite_requirement.require_supported()
        self.layout = layout
        self.path = db_path(layout)
        self.timeout = (
            storage.WRITE_TIMEOUT_SECONDS if timeout is None else float(timeout)
        )
        self._checkpoint_interval = (
            storage.CHECKPOINT_INTERVAL_SECONDS
            if checkpoint_interval is None
            else float(checkpoint_interval)
        )
        self._checkpoint_threshold = (
            storage.CHECKPOINT_THRESHOLD_BYTES
            if checkpoint_threshold is None
            else int(checkpoint_threshold)
        )
        self._prepared = False
        self._prepare_lock = threading.RLock()
        self._write_log: storage._WriteLogState | None = None
        self._sessions = storage.StoreSessions(
            self.path,
            read_only=False,
            timeout=self.timeout,
            opener=self._open_connection,
            on_write=self._notify_write_log,
        )

    def _open_connection(self) -> sqlite3.Connection:
        return storage.open_writable(self.path, self.timeout)

    def _notify_write_log(self) -> None:
        state = self._write_log
        if state is not None:
            storage.request_write_log(state)

    def prepare(self) -> "ConversationStore":
        """Upgrade and prepare the store before any worker thread starts."""

        if self._prepared:
            return self
        with self._prepare_lock:
            if self._prepared:
                return self
            self.path.parent.mkdir(parents=True, exist_ok=True)
            conn = self._sessions.connection()
            version = int(
                conn.execute("PRAGMA user_version").fetchone()[0]
            )
            if version < SCHEMA_VERSION:
                try:
                    conn.execute("PRAGMA journal_mode=WAL")
                except sqlite3.DatabaseError:
                    pass
                try:
                    conn.execute("BEGIN IMMEDIATE")
                except sqlite3.OperationalError as exc:
                    if storage.is_busy(exc):
                        raise storage.storage_busy(
                            self.path, self.timeout, exc
                        ) from exc
                    raise
                try:
                    version = int(
                        conn.execute("PRAGMA user_version").fetchone()[0]
                    )
                    if version < SCHEMA_VERSION:
                        conn.execute(
                            """
                            CREATE TABLE IF NOT EXISTS messages (
                                seq INTEGER PRIMARY KEY AUTOINCREMENT,
                                at TEXT NOT NULL DEFAULT '',
                                role TEXT NOT NULL,
                                text TEXT NOT NULL DEFAULT '',
                                actor TEXT NOT NULL DEFAULT '',
                                tool TEXT NOT NULL DEFAULT '',
                                path TEXT NOT NULL DEFAULT '',
                                repo TEXT NOT NULL DEFAULT '',
                                agent TEXT NOT NULL DEFAULT '',
                                interrupted INTEGER NOT NULL DEFAULT 0,
                                state TEXT NOT NULL DEFAULT ''
                            )
                            """
                        )
                        conn.execute(
                            """
                            CREATE TABLE IF NOT EXISTS state (
                                id INTEGER PRIMARY KEY CHECK (id = 1),
                                summary TEXT NOT NULL DEFAULT '',
                                compacted INTEGER NOT NULL DEFAULT 0
                            )
                            """
                        )
                        conn.execute(
                            "INSERT OR IGNORE INTO state "
                            "(id, summary, compacted) VALUES (1, '', 0)"
                        )
                        _migrate(self.layout, conn)
                        conn.execute(
                            f"PRAGMA user_version = {SCHEMA_VERSION}"
                        )
                    conn.execute("COMMIT")
                except BaseException as exc:
                    try:
                        conn.execute("ROLLBACK")
                    except sqlite3.Error:
                        pass
                    if isinstance(
                        exc, sqlite3.OperationalError
                    ) and storage.is_busy(exc):
                        raise storage.storage_busy(
                            self.path, self.timeout, exc
                        ) from exc
                    raise
            self._prepared = True
            self._write_log = storage.acquire_write_log(
                self.path,
                timeout=self.timeout,
                interval=self._checkpoint_interval,
                threshold=self._checkpoint_threshold,
            )
        return self

    def _ensure_prepared(self) -> None:
        if not self._prepared:
            self.prepare()

    def append(
        self,
        role: str,
        text: str,
        actor: str = "",
        session: str = "",
        tool: str = "",
        path: str = "",
        repo: str = "",
        agent: str = "",
        interrupted: bool = False,
        state: str = "",
    ) -> int:
        self._ensure_prepared()
        with self._sessions.write() as conn:
            cursor = conn.execute(
                "INSERT INTO messages "
                "(at, role, text, actor, tool, path, repo, agent, interrupted, state) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    _now(),
                    role,
                    text,
                    actor,
                    tool,
                    path,
                    repo,
                    agent,
                    1 if interrupted else 0,
                    state,
                ),
            )
            return int(cursor.lastrowid or 0)

    def history(
        self, limit: int | None = None, session: str = ""
    ) -> list[dict[str, Any]]:
        self._ensure_prepared()
        conn = self._sessions.connection()
        if limit:
            rows = conn.execute(
                "SELECT * FROM messages ORDER BY seq DESC LIMIT ?",
                (int(limit),),
            ).fetchall()
            rows = list(reversed(rows))
        else:
            rows = conn.execute("SELECT * FROM messages ORDER BY seq").fetchall()
        return [_message(row) for row in rows]

    def dialogue(
        self, chars: int = WINDOW_CHARS, session: str = ""
    ) -> list[dict[str, Any]]:
        """The most recent dialogue turns that fit the window, oldest first."""

        self._ensure_prepared()
        conn = self._sessions.connection()
        rows = conn.execute(
            "SELECT * FROM messages WHERE role IN ('user', 'assistant') "
            "ORDER BY seq DESC"
        ).fetchall()
        kept: list[dict[str, Any]] = []
        used = 0
        for row in rows:
            item = _message(row)
            size = len(str(item.get("text") or ""))
            if kept and used + size > chars:
                break
            kept.append(item)
            used += size
        kept.reverse()
        return kept

    def page(
        self, before_seq: int, chars: int = PAGE_CHARS
    ) -> tuple[list[dict[str, Any]], int]:
        """One earlier page of the dialogue, oldest first, with its first seq."""

        self._ensure_prepared()
        conn = self._sessions.connection()
        rows = conn.execute(
            "SELECT * FROM messages WHERE role IN ('user', 'assistant') "
            "AND seq < ? ORDER BY seq DESC",
            (int(before_seq),),
        ).fetchall()
        kept: list[dict[str, Any]] = []
        used = 0
        for row in rows:
            item = _message(row)
            size = len(str(item.get("text") or ""))
            if kept and used + size > chars:
                break
            kept.append(item)
            used += size
        kept.reverse()
        first = int(kept[0]["seq"]) if kept else 0
        return kept, first

    def load_state(self, session: str = "") -> dict[str, Any]:
        self._ensure_prepared()
        row = self._sessions.connection().execute(
            "SELECT summary, compacted FROM state WHERE id = 1"
        ).fetchone()
        if row is None:
            return {"summary": "", "compacted": 0}
        try:
            compacted = max(0, int(row["compacted"] or 0))
        except (TypeError, ValueError):
            compacted = 0
        return {"summary": str(row["summary"] or ""), "compacted": compacted}

    def save_state(
        self, state: Mapping[str, Any], session: str = ""
    ) -> None:
        self._ensure_prepared()
        with self._sessions.write() as conn:
            conn.execute(
                "UPDATE state SET summary = ?, compacted = ? WHERE id = 1",
                (
                    str(state.get("summary") or ""),
                    max(0, int(state.get("compacted") or 0)),
                ),
            )

    def context(self, chars: int = WINDOW_CHARS) -> str:
        """The compacted summary plus the recent dialogue window."""

        state = self.load_state()
        parts: list[str] = []
        summary = str(state.get("summary") or "").strip()
        if summary:
            parts.append("Session summary:\n" + summary)
        recent = self.dialogue(chars=chars)
        if recent:
            first_seq = int(recent[0].get("seq") or 0)
            parts.append(
                "Recent conversation:\n"
                + "\n".join(
                    f"{str(turn.get('role') or '')}: "
                    f"{str(turn.get('text') or '')}"
                    for turn in recent
                )
            )
            if first_seq:
                parts.append(
                    "Earlier messages are available page by page. To read the "
                    "page before this window, return "
                    '{"action": "conversation_page", '
                    f'"before_seq": {first_seq}}}.'
                )
        return "\n\n".join(parts)

    def close(self) -> None:
        self._sessions.close_all()
        state = self._write_log
        self._write_log = None
        if state is not None:
            storage.release_write_log(state)


def _with_store(
    layout: ProjectLayout, action: Callable[[ConversationStore], Any]
) -> Any:
    """Run one action on the project store and close it when the action ends.

    The store belongs to the work that asked for it: once the action returns
    or fails, its connections and its share of the write-log maintenance are
    released, so a store no work is using holds no resource.
    """

    store = ConversationStore(layout)
    try:
        return action(store)
    finally:
        store.close()


def prepare(layout: ProjectLayout) -> ConversationStore:
    """Upgrade and prepare the project store before worker threads start.

    The returned store belongs to the caller, which closes it when its work
    with it ends.
    """

    return ConversationStore(layout).prepare()


def append(
    layout: ProjectLayout,
    role: str,
    text: str,
    actor: str = "",
    session: str = "",
    tool: str = "",
    path: str = "",
    repo: str = "",
    agent: str = "",
    interrupted: bool = False,
    state: str = "",
) -> int:
    """Add one turn to the single project stream.

    The session argument is kept for callers that still pass a client
    session; the stream itself is continuous across sessions.
    """

    return _with_store(
        layout,
        lambda store: store.append(
            role,
            text,
            actor=actor,
            session=session,
            tool=tool,
            path=path,
            repo=repo,
            agent=agent,
            interrupted=interrupted,
            state=state,
        ),
    )


def history(
    layout: ProjectLayout, limit: int | None = None, session: str = ""
) -> list[dict[str, Any]]:
    return _with_store(layout, lambda store: store.history(limit, session))


def dialogue(
    layout: ProjectLayout, chars: int = WINDOW_CHARS, session: str = ""
) -> list[dict[str, Any]]:
    """The most recent dialogue turns that fit the window, oldest first."""

    return _with_store(layout, lambda store: store.dialogue(chars, session))


def page(
    layout: ProjectLayout, before_seq: int, chars: int = PAGE_CHARS
) -> tuple[list[dict[str, Any]], int]:
    """One earlier page of the dialogue, oldest first, with its first seq."""

    return _with_store(layout, lambda store: store.page(before_seq, chars))


def load_state(layout: ProjectLayout, session: str = "") -> dict[str, Any]:
    return _with_store(layout, lambda store: store.load_state(session))


def save_state(
    layout: ProjectLayout, state: Mapping[str, Any], session: str = ""
) -> None:
    _with_store(layout, lambda store: store.save_state(state, session))


def page_request(raw: str) -> int | None:
    """The before_seq of a conversation page the model asked for."""

    for item in reversed(json_objects(raw)):
        if not isinstance(item, dict):
            continue
        if str(item.get("action") or "") != "conversation_page":
            continue
        try:
            return int(item.get("before_seq") or 0)
        except (TypeError, ValueError):
            return 0
    return None


def page_reply(
    layout: ProjectLayout, before_seq: int, chars: int = PAGE_CHARS
) -> str:
    """One earlier page of the dialogue and how to ask for the next one."""

    rows, first = page(layout, before_seq, chars)
    if not rows:
        return "No earlier messages."
    text = "\n".join(
        f"{str(row.get('role') or '')}: {str(row.get('text') or '')}"
        for row in rows
    )
    if first:
        text += (
            "\n\nTo read the page before these messages, return "
            '{"action": "conversation_page", '
            f'"before_seq": {first}}}.'
        )
    return text


def request_history(layout: ProjectLayout) -> str:
    """Every recorded owner request, oldest first, in full.

    The gates compare the plan and the change set with the owner's whole
    request history, not only with the latest milestone request: a requirement
    recorded in an earlier request stays binding.
    """

    directory = layout.artifact("docs/program/requests")
    try:
        files = sorted(
            directory.glob("*.md"),
            key=lambda path: (path.stat().st_mtime, path.name),
        )
    except OSError:
        return ""
    parts: list[str] = []
    for path in files:
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            continue
        parts.append(f"=== {path.name} ===\n{text.strip()}")
    return "\n\n".join(parts)


def history_text(layout: ProjectLayout, session: str = "") -> str:
    """The owner's complete dialogue, every user and assistant turn."""

    lines: list[str] = []
    for row in history(layout, session=session):
        role = str(row.get("role") or "")
        if role not in DIALOGUE_ROLES:
            continue
        text = str(row.get("text") or "").strip()
        if text:
            lines.append(f"{role}: {text}")
    return "\n".join(lines)


def context(
    layout: ProjectLayout,
    chars: int = WINDOW_CHARS,
    session: str = "",
) -> str:
    """The compacted summary plus the recent dialogue window."""

    return _with_store(layout, lambda store: store.context(chars))
