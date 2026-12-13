"""The engine's own project facts for a program that asks.

Two questions are answered here, independently of each other:

- which project currently holds the engine's active work;
- which project owns a given folder.

The engine applies no precedence between the two answers: a program that
resolves its own active project decides which answer wins. Reading either
answer changes nothing, and a folder inside no attached repository is a
successful no-match rather than a failure; only a folder that is missing or
cannot be read is a failure.

A project owns a folder when one of the repositories its own records attach to
it contains that folder. Where several attached repositories contain the same
folder, the innermost one decides.
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

from . import release_train, tasks
from .layout import ProjectLayout
from .ledger import Ledger
from .program_manifest import entries as manifest_entries

# A task in one of these states is the project's work in progress: it is being
# worked on, or the review that decides it is running.
ACTIVE_TASK_STATES = ("running", "review")

# A release in one of these states is also the engine's work in progress: the
# release train is advancing it, preparing it, or finalizing it. A release that
# waits for a decision or has stopped is not being worked on.
ACTIVE_RELEASE_STATES = ("running", "ready", "finalizing")


class FolderError(RuntimeError):
    """The folder asked about does not exist or cannot be read."""


def active_project(ledger: Ledger) -> dict[str, Any] | None:
    """The project holding the engine's active work, or ``None``.

    Work in progress for a project makes that project the active one: a task it
    is running or reviewing, or a release the engine is advancing. With no work
    in progress anywhere, the project whose queued work the engine would advance
    next is the active one. With neither, no project is active.
    """

    projects = ledger.list_projects()
    for project in projects:
        layout = ProjectLayout.detect(project["workspace"])
        if work_in_progress(layout):
            return project
    for project in projects:
        layout = ProjectLayout.detect(project["workspace"])
        if release_train.eligible_pending_task(layout) is not None:
            return project
    return None


def work_in_progress(layout: ProjectLayout) -> bool:
    """Whether the engine is working on the project right now.

    A task the engine is implementing or judging, and a release the train is
    advancing, preparing or finalizing, are that project's work in progress.
    """

    if any(
        str(task.get("status") or "") in ACTIVE_TASK_STATES
        for task in tasks.list_tasks(layout)
    ):
        return True
    return any(
        str(release.get("status") or "") in ACTIVE_RELEASE_STATES
        for release in release_train.list_releases(layout)
    )


def project_for_folder(
    ledger: Ledger, folder: str | Path
) -> dict[str, Any] | None:
    """The project whose attached repository contains ``folder``, or ``None``.

    A folder at a repository's root and a folder nested anywhere inside it both
    answer with that repository's project. The innermost containing repository
    decides, and the answer is the same every time it is asked.
    """

    resolved = _readable_folder(folder)
    candidates: list[tuple[int, str, dict[str, Any]]] = []
    for project in ledger.list_projects():
        layout = ProjectLayout.detect(project["workspace"])
        for root in _repository_roots(layout):
            try:
                root_path = root.resolve()
            except OSError:
                continue
            if resolved == root_path or root_path in resolved.parents:
                candidates.append(
                    (-len(root_path.parts), str(project["id"]), project)
                )
    if not candidates:
        return None
    candidates.sort(key=lambda item: (item[0], item[1]))
    return candidates[0][2]


def _repository_roots(layout: ProjectLayout) -> list[Path]:
    """Every repository the project's own records attach to it."""

    roots = [layout.control]
    for entry in manifest_entries(layout):
        roots.append(layout.repo_path(str(entry["id"])))
    return roots


def _readable_folder(folder: str | Path) -> Path:
    """Resolve the asked folder, reporting a missing or unreadable one."""

    text = str(folder or "").strip()
    path = Path(text).expanduser() if text else Path(".")
    try:
        resolved = path.resolve(strict=True)
    except (OSError, RuntimeError) as exc:
        raise FolderError(
            f"the folder {text or '.'} does not exist or cannot be read: {exc}"
        ) from exc
    if not resolved.is_dir():
        raise FolderError(f"{text or '.'} is not a folder")
    try:
        with os.scandir(resolved):
            pass
    except OSError as exc:
        raise FolderError(
            f"the folder {text or '.'} cannot be read: {exc}"
        ) from exc
    return resolved
