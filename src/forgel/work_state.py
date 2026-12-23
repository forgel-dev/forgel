"""The live state of the running work, read for an answer.

The chat agent answers where the work stands from this state and not from the
conversation it remembers: the roadmap of later releases, the current release
and its stage, the current task and its stage, and the order in which control
passes between agents. Every value is read from the project's own record at
the moment the answer is built, so a change in the release, the task or the
roadmap appears in the next answer. Reading the state never changes it.
"""

from __future__ import annotations

from datetime import datetime
from typing import Any, Mapping

from . import product, tasks
from .documents import created_after
from .layout import ProjectLayout
from .release_train import (
    TERMINAL_RELEASE_STATUSES,
    list_releases,
    release_task_ids,
)

# A task the runtime is working on now: it is being implemented or judged.
# A pending task is queued and a stopped task waits for the controlling agent;
# naming either as a task in progress would be untrue.
_TASK_PRIORITY = ("running", "review")
_TASK_PIPELINE = {
    "developer": "execution",
    "qa": "verification",
    "review": "verification",
}
_TERMINAL_RELEASE_STAGES = {
    "released": "release",
    "tagged": "release",
    "cancelled": "release",
    "ready": "release",
    "finalizing": "release",
}


def pipeline() -> tuple[tuple[str, str], ...]:
    """The process stages and their owners, in the order control passes."""

    # runtime_model imports the release train, so the import stays local and
    # the process stays code-owned in one place.
    from .runtime_model import PROCESS

    return tuple((stage, owner) for stage, owner, _detail in PROCESS)


def current_release(
    layout: ProjectLayout,
    initialized: datetime | None = None,
) -> dict[str, Any] | None:
    """The release that is still open, or None when no release is in progress."""

    for release in reversed(list_releases(layout)):
        if not created_after(release.get("created_at"), initialized):
            continue
        if str(release.get("status") or "") not in TERMINAL_RELEASE_STATUSES:
            return release
    return None


def _release_tasks(
    layout: ProjectLayout,
    release: Mapping[str, Any],
    initialized: datetime | None = None,
) -> list[dict[str, Any]]:
    ids = set(release_task_ids(layout, release))
    return [
        task
        for task in tasks.listed_tasks(layout)
        if str(task.get("id") or "") in ids
        and created_after(task.get("created_at"), initialized)
    ]


def _touch(task: Mapping[str, Any]) -> tuple[str, str, str, str]:
    result = task.get("result") or {}
    return (
        str(task.get("started_at") or ""),
        str(result.get("restarted_at") or ""),
        str(task.get("created_at") or ""),
        str(task.get("id") or ""),
    )


def _current_task(
    candidates: list[dict[str, Any]],
) -> dict[str, Any] | None:
    for status in _TASK_PRIORITY:
        matches = [
            task
            for task in candidates
            if str(task.get("status") or "") == status
        ]
        if matches:
            return max(matches, key=_touch)
    return None


def task_stage(task: Mapping[str, Any]) -> str:
    """The stage one task is actually at: developer, qa or review."""

    status = str(task.get("status") or "")
    result = task.get("result") or {}
    if status == "review":
        return "review"
    recorded = str(result.get("resume_stage") or "")
    if recorded in {"qa", "review"}:
        return recorded
    return "developer"


def _stopped_task(
    candidates: list[dict[str, Any]],
) -> dict[str, Any] | None:
    stopped = [
        task
        for task in candidates
        if str(task.get("status") or "") in {"failed", "paused", "blocked"}
    ]
    return max(stopped, key=_touch) if stopped else None


def _queued_task(
    candidates: list[dict[str, Any]],
) -> dict[str, Any] | None:
    queued = [
        task
        for task in candidates
        if str(task.get("status") or "") == "pending"
    ]
    return max(queued, key=_touch) if queued else None


def release_stage(
    release: Mapping[str, Any],
    task: Mapping[str, Any] | None,
    candidates: list[dict[str, Any]],
) -> str:
    """The process stage the release is actually at."""

    status = str(release.get("status") or "")
    if status == "planned":
        return "planning"
    if status == "running":
        if task is not None:
            return _TASK_PIPELINE.get(task_stage(task), "execution")
        queued = _queued_task(candidates)
        if queued is not None:
            return _TASK_PIPELINE.get(task_stage(queued), "execution")
        stopped = _stopped_task(candidates)
        if stopped is not None:
            return _TASK_PIPELINE.get(task_stage(stopped), "release")
        return "release"
    if status in {"blocked", "failed"}:
        waiting = task or _queued_task(candidates) or _stopped_task(candidates)
        if waiting is not None:
            return _TASK_PIPELINE.get(task_stage(waiting), "release")
        return "release"
    return _TERMINAL_RELEASE_STAGES.get(status, "release")


def roadmap(
    layout: ProjectLayout,
) -> tuple[list[dict[str, Any]], bool]:
    """The roadmap as it stands now, and whether a roadmap was recorded."""

    recorded = product.has_product(layout)
    data = product.load(layout)
    items = [
        item
        for item in (data.get("roadmap") or {}).get("milestones") or []
        if str(item.get("title") or "").strip()
    ]
    return items, recorded


def _position(stages: tuple[tuple[str, str], ...], name: str) -> int:
    for index, (stage, _owner) in enumerate(stages):
        if stage == name:
            return index
    return 0


def _next_stage(
    stages: tuple[tuple[str, str], ...], index: int
) -> tuple[str, str] | None:
    for position in range(index + 1, len(stages)):
        stage = stages[position][0]
        # A project that already exists has passed project setup; the next
        # stage of its work is product.
        if stage == "project setup":
            continue
        return stages[position]
    return None


def state(
    layout: ProjectLayout, initialized: datetime | None = None
) -> dict[str, Any]:
    """The live work state an answer is built from."""

    release = current_release(layout, initialized)
    candidates = (
        _release_tasks(layout, release, initialized)
        if release is not None
        else [
            task
            for task in tasks.listed_tasks(layout)
            if created_after(task.get("created_at"), initialized)
        ]
    )
    task = _current_task(candidates)
    if release is not None:
        stage = release_stage(release, task, candidates)
    elif task is not None:
        stage = _TASK_PIPELINE.get(task_stage(task), "execution")
    else:
        waiting = _queued_task(candidates) or _stopped_task(candidates)
        stage = (
            _TASK_PIPELINE.get(task_stage(waiting), "execution")
            if waiting is not None
            else "intake and control"
        )
    stages = pipeline()
    index = _position(stages, stage)
    current = stages[index] if stages else ("", "")
    upcoming = _next_stage(stages, index)
    queued = sorted(
        [
            item
            for item in candidates
            if str(item.get("status") or "") == "pending"
        ],
        key=tasks.schedule_key,
    )
    items, recorded = roadmap(layout)
    stopped_task = None
    if release is not None and str(
        release.get("status") or ""
    ) == "stopped":
        stopped_id = str(release.get("stopped_at_task") or "").strip()
        if stopped_id:
            stopped_task = next(
                (
                    task
                    for task in candidates
                    if str(task.get("id") or "") == stopped_id
                ),
                None,
            ) or tasks.get_task(layout, stopped_id)
    return {
        "release": release,
        "release_stage": stage if release is not None else "",
        "stopped_task": stopped_task,
        "task": task,
        "task_stage": task_stage(task) if task is not None else "",
        "task_process_stage": (
            _TASK_PIPELINE.get(task_stage(task), "execution")
            if task is not None
            else ""
        ),
        "queued": queued,
        "roadmap": items,
        "roadmap_recorded": recorded,
        "pipeline": stages,
        "current_stage": current,
        "next_stage": upcoming,
    }


def _release_line(release: Mapping[str, Any]) -> str:
    release_id = str(release.get("id") or "").strip()
    title = str(release.get("title") or "").strip()
    if release_id and title:
        return f"Current release: {release_id} — {title}"
    if release_id:
        return f"Current release: {release_id}"
    return "Current release: an unnamed release is in progress"


def _task_line(task: Mapping[str, Any]) -> str:
    task_id = str(task.get("id") or "").strip()
    title = str(task.get("title") or "").strip()
    if task_id and title:
        return f"Current task: {task_id} — {title}"
    if task_id:
        return f"Current task: {task_id}"
    return "Current task: an unnamed task is in progress"


def render(
    layout: ProjectLayout, initialized: datetime | None = None
) -> str:
    """Render the live work state for the chat agent's answer."""

    data = state(layout, initialized)
    lines = [
        "Live work state (read from the project's records at the moment of "
        "this answer; reading it changes nothing):"
    ]
    release = data["release"]
    if release is None:
        lines.append("Current release: no release is in progress.")
    else:
        lines.append(_release_line(release))
        status = str(release.get("status") or "").strip()
        stage = data["release_stage"]
        lines.append(
            "Release stage: " + stage + (f" (status: {status})" if status else "")
        )
        if status == "stopped":
            stopped_task = data.get("stopped_task")
            if stopped_task is None:
                lines.append(
                    "Release stopped by the owner; no task of it was in "
                    "progress."
                )
            else:
                lines.append(
                    "Release stopped by the owner at task: "
                    + _task_line(stopped_task).removeprefix("Current task: ")
                )
    task = data["task"]
    if task is None:
        lines.append("Current task: no task is in progress.")
    else:
        lines.append(_task_line(task))
        lines.append(
            "Task status: " + (str(task.get("status") or "").strip() or "unknown")
        )
        lines.append(
            "Task stage: "
            + data["task_process_stage"]
            + (f" ({data['task_stage']})" if data["task_stage"] else "")
        )
    if release is None and task is None:
        lines.append("Work in progress: none.")
    queued = data.get("queued") or []
    if queued:
        lines.append("Queued tasks, in order:")
        for item in queued:
            task_id = str(item.get("id") or "").strip()
            title = str(item.get("title") or "").strip()
            lines.append(
                f"- {task_id} — {title}" if title else f"- {task_id}"
            )
    if not data["roadmap_recorded"]:
        lines.append(
            "Later releases: the roadmap is not recorded, so this "
            "information is not available."
        )
    elif data["roadmap"]:
        lines.append("Later releases, in recorded order:")
        for item in data["roadmap"]:
            title = str(item.get("title") or "").strip()
            functionality = str(item.get("functionality") or "").strip()
            lines.append(
                f"- {title} — "
                + (functionality or "functionality not recorded")
            )
    else:
        lines.append(
            "Later releases: none recorded — this line of work is a single "
            "release."
        )
    lines.append("Control flow, in order:")
    for stage, owner in data["pipeline"]:
        lines.append(f"- {stage}: {owner}")
    current_stage, current_owner = data["current_stage"]
    lines.append(f"Current stage: {current_stage} — owner: {current_owner}")
    upcoming = data["next_stage"]
    if upcoming is None:
        lines.append("Next stage: none — this is the last stage of the process.")
    else:
        next_stage, next_owner = upcoming
        lines.append(f"Next stage: {next_stage} — owner: {next_owner}")
    return "\n".join(lines)
