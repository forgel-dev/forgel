"""Local, non-committed transcripts of coding-agent task steps.

A transcript is the working memory of one task's coding agent: every step's
action and complete observation, used for ``recall``, paging of long
observations and handoff between sessions. It lives under the project's local
runtime directory instead of the committed control state, and it is deleted
when the release that owns the task is finalized.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Iterable, Mapping

from .layout import ProjectLayout

TRANSCRIPTS_DIR = ".forgel/agent"


def transcript_path(layout: ProjectLayout, task_id: str) -> Path:
    """The local transcript file of one task."""

    return layout.root / ".forgel" / "agent" / f"{task_id}.transcript.jsonl"


def transcript_ref(layout: ProjectLayout, path: Path) -> str:
    """A display reference to the transcript for task prompts and records."""

    try:
        return layout.control_ref(path)
    except ValueError:
        try:
            return str(path.relative_to(layout.root))
        except ValueError:
            return str(path)


def discard(layout: ProjectLayout, items: Iterable[Mapping[str, Any]]) -> list[Path]:
    """Remove the transcripts of finalized tasks; missing files are fine."""

    removed: list[Path] = []
    for item in items:
        task_id = str(item.get("id") or "").strip()
        if not task_id:
            continue
        path = transcript_path(layout, task_id)
        try:
            path.unlink()
        except FileNotFoundError:
            continue
        except OSError:
            continue
        removed.append(path)
    return removed
