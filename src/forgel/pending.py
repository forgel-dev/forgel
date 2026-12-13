"""Owner messages kept for the next working-cycle boundary.

An owner message that arrives while the engine is working is never dropped and
never acted on in the middle of that work: it is written to the project's
waiting queue the moment it arrives, with its text, its sender, its project and
its arrival moment, and it is taken up when the next working cycle begins.

A message is taken up exactly once. Taking it up means claiming it first and
acting on it afterwards, so a later cycle, a second reader or a restart of the
engine between the two never acts on it a second time.
"""

from __future__ import annotations

import json
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .artifacts import write_json
from .layout import ProjectLayout

PENDING_DIR = "docs/program/requests/pending"
TAKEN_DIR = "docs/program/requests/taken"

WAITING = "waiting"
TAKEN = "taken"


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _pending_dir(layout: ProjectLayout) -> Path:
    return layout.artifact(PENDING_DIR)


def _taken_dir(layout: ProjectLayout) -> Path:
    return layout.artifact(TAKEN_DIR)


def queue_message(
    layout: ProjectLayout,
    project_id: str,
    session: str,
    actor: str,
    text: str,
) -> Path:
    """Keep one owner message for the next working-cycle boundary.

    The name carries the arrival moment and a unique tail, so the waiting
    messages are read back in the order the owner sent them.
    """

    directory = _pending_dir(layout)
    directory.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S%f")
    path = directory / f"{stamp}-{uuid.uuid4().hex[:8]}.json"
    write_json(
        path,
        {
            "project": project_id,
            "session": session,
            "actor": actor,
            "text": text,
            "queued_at": _now(),
            "status": WAITING,
        },
    )
    return path


def list_messages(layout: ProjectLayout) -> list[Path]:
    directory = _pending_dir(layout)
    if not directory.is_dir():
        return []
    return sorted(directory.glob("*.json"), key=lambda path: path.name)


def read_message(path: Path) -> dict[str, Any] | None:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    return data if isinstance(data, dict) else None


def waiting(layout: ProjectLayout) -> list[tuple[Path, dict[str, Any]]]:
    """The messages still waiting, in the order the owner sent them.

    A record that cannot be read is not a message the engine may act on; it is
    passed over so the messages behind it keep their turn.
    """

    entries: list[tuple[Path, dict[str, Any]]] = []
    for path in list_messages(layout):
        record = read_message(path)
        if record is not None:
            entries.append((path, record))
    return entries


def take_up(layout: ProjectLayout, path: Path) -> Path | None:
    """Claim one waiting message so no later cycle takes it up again.

    The claim is the move itself: from this moment the message is no longer
    part of the waiting queue, whether the action that follows succeeds, fails
    or is interrupted by a restart.
    """

    target = _taken_dir(layout) / path.name
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        path.replace(target)
    except OSError:
        return None
    settle(target, TAKEN, taken_at=_now())
    return target


def settle(
    path: Path,
    status: str,
    detail: str = "",
    taken_at: str = "",
) -> None:
    """Record how the take-up of one message ended, on the message itself."""

    record = read_message(path) or {}
    record["status"] = status
    if taken_at:
        record["taken_at"] = taken_at
    if detail:
        record["detail"] = detail
    try:
        write_json(path, record)
    except OSError:
        pass


def count(layout: ProjectLayout) -> int:
    return len(list_messages(layout))
