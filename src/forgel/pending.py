"""Messages queued while the model is deferred by the peak policy.

A free-text owner message is never dropped because the paid model is held:
the client writes it into the project's pending queue, and the daemon takes
it when the policy allows work again.
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .artifacts import write_json
from .layout import ProjectLayout

PENDING_DIR = "docs/program/requests/pending"


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def queue_message(
    layout: ProjectLayout,
    project_id: str,
    session: str,
    actor: str,
    text: str,
) -> Path:
    """Write one owner message to the pending queue."""

    directory = layout.artifact(PENDING_DIR)
    directory.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S%f")
    path = directory / f"{stamp}.json"
    write_json(
        path,
        {
            "project": project_id,
            "session": session,
            "actor": actor,
            "text": text,
            "queued_at": _now(),
        },
    )
    return path


def list_messages(layout: ProjectLayout) -> list[Path]:
    directory = layout.artifact(PENDING_DIR)
    if not directory.is_dir():
        return []
    return sorted(directory.glob("*.json"))


def read_message(path: Path) -> dict[str, Any] | None:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    return data if isinstance(data, dict) else None


def take_message(path: Path) -> None:
    try:
        path.unlink()
    except OSError:
        pass


def count(layout: ProjectLayout) -> int:
    return len(list_messages(layout))
