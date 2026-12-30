"""The live state of the running work, read for an answer.

The chat agent answers where the work stands from this state and not from the
conversation it remembers: the roadmap of later releases, the current release
and its concrete stage — including a release that has just been chosen and
whose planning is under way — the current task and its concrete stage, the
agent working at the moment and what it is doing, and the order in which
control passes between agents. Every value is read from the project's own
records at the moment the answer is built, so a change in the release, the
task, the working agent or the roadmap appears in the next answer. Reading the
state never changes it.
"""

from __future__ import annotations

from datetime import datetime
from typing import Any, Mapping

from . import activity, preemption, product, progress, tasks
from .documents import created_after
from .i18n import has as _has
from .i18n import t as _t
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
# The process stage each concrete release stage belongs to in the code-owned
# process map.
_PROCESS_FOR_CONCRETE = {
    "planning": "planning",
    "execution": "execution",
    "verification": "verification",
    "review": "verification",
    "audit": "release",
    "finalization": "release",
    "released": "release",
}
# The roles whose actions write a release's plan and its task requirements.
_PLANNING_ACTORS = frozenset(
    {
        "planner",
        "requirements writer",
        "release requirements gate",
        "dependency scout",
    }
)
# How a working role is named in ordinary product language.
_ACTOR_WORDS = {
    "coding agent": "the coder",
    "reviewer": "the reviewer",
    "release auditor": "the release auditor",
    "release finalizer": "the release finalizer",
    "planner": "the planner",
    "requirements writer": "the requirements writer",
    "release requirements gate": "the plan reviewer",
    "product agent": "the product planner",
    "project agent": "the assistant",
    "controlling agent": "the controller",
    "dependency scout": "the dependency researcher",
    activity.ACTOR_RUNTIME: "the engine",
}
_LANG = "en"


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
    """The working role one task is at: developer, qa or review."""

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
    """The process stage a release that is not at a concrete work stage is at."""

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
    return "release"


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


def _live_records(
    layout: ProjectLayout, journal: list[dict[str, Any]]
) -> list[dict[str, Any]]:
    """The journal with an action whose process is gone treated as ended."""

    records: list[dict[str, Any]] = []
    for record in journal:
        if (
            str(record.get("kind") or "") == activity.KIND_ACTION
            and str(record.get("state") or "") == activity.STATE_RUNNING
            and not activity.owner_alive(layout, record)
        ):
            ended = dict(record)
            ended["state"] = activity.STATE_FAILED
            ended["detail"] = "the process stopped while the action ran"
            records.append(ended)
            continue
        records.append(record)
    return records


def _open_actions(
    journal: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """The actions the journal recorded as begun and not yet ended."""

    open_by_id: dict[str, dict[str, Any]] = {}
    for record in journal:
        if str(record.get("kind") or "") != activity.KIND_ACTION:
            continue
        action_id = str(record.get("id") or "")
        if not action_id:
            continue
        if (
            str(record.get("state") or activity.STATE_RUNNING)
            == activity.STATE_RUNNING
        ):
            open_by_id[action_id] = record
        else:
            open_by_id.pop(action_id, None)
    return list(open_by_id.values())


def _is_background(record: Mapping[str, Any]) -> bool:
    """Whether a journal record describes the work, not handling a message."""

    if str(record.get("actor") or "") == "project agent":
        return False
    if str(record.get("stage") or "") == "intake and control":
        return False
    action = str(record.get("action") or "")
    if action in {preemption.ANNOUNCE_TAKEN_UP, preemption.ANNOUNCE_RESUMED}:
        return False
    return True


def _is_planning_action(record: Mapping[str, Any]) -> bool:
    if str(record.get("kind") or "") != activity.KIND_ACTION:
        return False
    if str(record.get("stage") or "") != "planning":
        return False
    return (
        str(record.get("work") or "") == progress.RELEASE
        or str(record.get("actor") or "") in _PLANNING_ACTORS
    )


def _latest_actions(
    journal: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """The latest record of each action, in the order each action last ran."""

    latest: dict[str, dict[str, Any]] = {}
    for record in journal:
        if str(record.get("kind") or "") != activity.KIND_ACTION:
            continue
        action_id = str(record.get("id") or "")
        if not action_id:
            continue
        latest.pop(action_id, None)
        latest[action_id] = record
    return list(latest.values())


def _belongs_to_release_task(
    record: Mapping[str, Any],
    release_id: str,
    task_list: list[dict[str, Any]],
) -> bool:
    """Whether a journal record is about a task of the release being planned."""

    if str(record.get("work") or "") != progress.TASK:
        return False
    if str(record.get("kind") or "") not in {
        activity.KIND_ACTION,
        activity.KIND_TASK_STATUS,
    }:
        return False
    task_id = str(record.get("work_id") or "")
    if not task_id:
        return False
    for task in task_list:
        if str(task.get("id") or "") != task_id:
            continue
        return str(task.get("release_id") or "") == release_id
    return False


def _belongs_to_planning(
    record: Mapping[str, Any],
    chosen: Mapping[str, Any],
    release_id: str,
    task_list: list[dict[str, Any]],
) -> bool:
    """Whether a journal record continues the planning of this release."""

    if str(record.get("work") or "") == progress.TASK:
        return _belongs_to_release_task(record, release_id, task_list)
    if not _is_planning_action(record):
        return False
    work_id = str(record.get("work_id") or "")
    if work_id:
        return work_id == release_id
    if str(record.get("actor") or "") not in _PLANNING_ACTORS:
        return False
    # A planning role working without a release id belongs to this plan only
    # when it runs in the planning process and is not rewriting the
    # requirements of an existing task of another release.
    if str(record.get("process") or "") != str(chosen.get("process") or ""):
        return False
    target = str(record.get("target") or "").strip()
    if target:
        for task in task_list:
            if str(task.get("title") or "").strip() != target:
                continue
            if str(task.get("release_id") or "") != release_id:
                return False
    return True


def _planned_release(
    layout: ProjectLayout, record: Mapping[str, Any]
) -> dict[str, Any]:
    """The release a planning record names, with the roadmap's own title."""

    release_id = str(record.get("work_id") or "").strip()
    title = str(record.get("title") or record.get("target") or "").strip()
    if title:
        data = product.load(layout)
        for item in (data.get("roadmap") or {}).get("milestones") or []:
            item_title = str(item.get("title") or "").strip()
            functionality = str(item.get("functionality") or "").strip()
            if not item_title:
                continue
            if title == item_title or (
                functionality and title == functionality
            ):
                title = item_title
                break
    return {"id": release_id, "title": title}


def _planning_release(
    layout: ProjectLayout,
    releases: list[dict[str, Any]],
    journal: list[dict[str, Any]],
    open_actions: list[dict[str, Any]],
    task_list: list[dict[str, Any]],
) -> dict[str, Any] | None:
    """The release chosen for planning that has no record yet, if planning runs.

    A release is recorded only once its plan is written, so while it is being
    planned the project's activity journal is the live record that names it.
    Only the latest release-planning action can name it: a planning attempt
    that ended without a recorded release (a question to the owner, a failed
    call, a stopped process) or a replan of a recorded release leaves no
    current planning release behind.
    """

    known = {str(item.get("id") or "") for item in releases}
    chosen: dict[str, Any] | None = None
    for record in reversed(_latest_actions(journal)):
        if str(record.get("stage") or "") != "planning":
            continue
        if str(record.get("work") or "") != progress.RELEASE:
            continue
        if not str(record.get("work_id") or "").strip():
            continue
        chosen = record
        break
    if chosen is None:
        return None
    if str(chosen.get("state") or "") == activity.STATE_FAILED:
        return None
    if not activity.owner_alive(layout, chosen):
        return None
    release_id = str(chosen.get("work_id") or "")
    if release_id in known:
        # The latest release planning belongs to a release that is already
        # recorded; its own record carries its state, not the journal.
        return None
    if any(
        _belongs_to_planning(record, chosen, release_id, task_list)
        for record in open_actions
    ):
        return _planned_release(layout, chosen)
    background = [record for record in journal if _is_background(record)]
    if not background:
        return None
    last = background[-1]
    if str(last.get("state") or "") == activity.STATE_FAILED:
        return None
    if not activity.owner_alive(layout, last):
        return None
    if str(last.get("id") or "") == str(chosen.get("id") or ""):
        return _planned_release(layout, chosen)
    if _belongs_to_planning(last, chosen, release_id, task_list):
        return _planned_release(layout, chosen)
    return None


def _working(
    open_actions: list[dict[str, Any]],
) -> dict[str, Any] | None:
    """The agent working at this moment and the action it is performing."""

    for record in reversed(open_actions):
        if not _is_background(record):
            continue
        actor = str(record.get("actor") or "").strip()
        action = str(record.get("action") or "").strip()
        if not actor and not action:
            continue
        return {
            "actor": actor,
            "actor_words": _ACTOR_WORDS.get(actor, actor),
            "action": action,
            "target": str(record.get("target") or "").strip(),
            "stage": str(record.get("stage") or "").strip(),
        }
    return None


def _stage_words(work: str, concrete: str, status: str = "") -> str:
    """What the work is doing at a concrete stage, in the project's words."""

    keys: list[str] = []
    if concrete:
        keys.append(f"live_activity_{work}_{concrete}")
    if status and status != concrete:
        keys.append(f"live_activity_{work}_{status}")
    for key in keys:
        if _has(_LANG, key):
            return _t(_LANG, key)
    return ""


def stage_words(work: str, concrete: str, status: str = "") -> str:
    """What the work is doing at a concrete stage, in the project's words."""

    return _stage_words(work, concrete, status)


def _task_concrete_stage(
    task: Mapping[str, Any], live: progress.LiveState
) -> str:
    task_id = str(task.get("id") or "")
    stage = str(live.task_stages.get(task_id) or "")
    if stage:
        return stage
    return progress.concrete_task_stage(task, live.hints)


def state(
    layout: ProjectLayout, initialized: datetime | None = None
) -> dict[str, Any]:
    """The live work state an answer is built from."""

    releases = list_releases(layout)
    all_tasks = tasks.listed_tasks(layout)
    journal = _live_records(layout, progress.read_journal(layout))
    hints = progress.JournalHints()
    for record in journal:
        hints.observe(record)
    live = progress.LiveState(all_tasks, releases, hints)
    open_actions = _open_actions(journal)
    planning = _planning_release(
        layout, releases, journal, open_actions, all_tasks
    )
    release = (
        None if planning is not None else current_release(layout, initialized)
    )
    if planning is not None:
        candidates: list[dict[str, Any]] = []
    elif release is not None:
        candidates = _release_tasks(layout, release, initialized)
    else:
        candidates = [
            task
            for task in all_tasks
            if created_after(task.get("created_at"), initialized)
        ]
    task = _current_task(candidates)
    concrete_release = ""
    finished: int | None = None
    total: int | None = None
    if planning is not None:
        concrete_release = "planning"
        process_stage = "planning"
    elif release is not None:
        info = live.release_info.get(str(release.get("id") or "")) or {}
        concrete_release = str(
            info.get("stage") or str(release.get("status") or "")
        )
        finished = info.get("finished")
        total = info.get("total")
        if concrete_release in _PROCESS_FOR_CONCRETE:
            process_stage = _PROCESS_FOR_CONCRETE[concrete_release]
        else:
            process_stage = release_stage(release, task, candidates)
    elif task is not None:
        process_stage = _PROCESS_FOR_CONCRETE.get(
            _task_concrete_stage(task, live), "execution"
        )
    else:
        waiting = _queued_task(candidates) or _stopped_task(candidates)
        if waiting is not None:
            process_stage = _PROCESS_FOR_CONCRETE.get(
                _task_concrete_stage(waiting, live), "execution"
            )
        else:
            process_stage = "intake and control"
    stages = pipeline()
    index = _position(stages, process_stage)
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
    task_concrete = (
        _task_concrete_stage(task, live) if task is not None else ""
    )
    return {
        "release": release,
        "release_planning": planning,
        "release_stage": concrete_release,
        "release_stage_words": _stage_words(
            progress.RELEASE,
            concrete_release,
            str((release or {}).get("status") or "") if release else "",
        ),
        "release_finished": finished,
        "release_total": total,
        "stopped_task": stopped_task,
        "task": task,
        "task_stage": task_concrete,
        "task_stage_words": _stage_words(
            progress.TASK,
            task_concrete,
            str((task or {}).get("status") or ""),
        )
        if task is not None
        else "",
        "task_process_stage": process_stage if task is not None else "",
        "working": _working(open_actions),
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


def _planned_line(planning: Mapping[str, Any]) -> str:
    release_id = str(planning.get("id") or "").strip()
    title = str(planning.get("title") or "").strip()
    if release_id and title:
        return f"Current release: {release_id} — {title}"
    if release_id:
        return f"Current release: {release_id}"
    if title:
        return f"Current release: {title}"
    return "Current release: a release is being planned"


def _task_line(task: Mapping[str, Any]) -> str:
    task_id = str(task.get("id") or "").strip()
    title = str(task.get("title") or "").strip()
    if task_id and title:
        return f"Current task: {task_id} — {title}"
    if task_id:
        return f"Current task: {task_id}"
    return "Current task: an unnamed task is in progress"


def _stage_line(
    label: str, concrete: str, words: str, suffix: str = ""
) -> str:
    line = f"{label}: {concrete}"
    if words:
        line += f" — {words}"
    if suffix:
        line += f" {suffix}"
    return line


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
    planning = data["release_planning"]
    if planning is not None:
        lines.append(_planned_line(planning))
        lines.append(
            _stage_line(
                "Release stage",
                data["release_stage"],
                data["release_stage_words"],
                "(the plan and its tasks are not recorded yet)",
            )
        )
    elif release is None:
        lines.append("Current release: no release is in progress.")
    else:
        lines.append(_release_line(release))
        total = data.get("release_total")
        finished = data.get("release_finished")
        suffix = (
            f"({finished} of {total} tasks done)"
            if isinstance(total, int) and total > 0
            else ""
        )
        lines.append(
            _stage_line(
                "Release stage",
                data["release_stage"],
                data["release_stage_words"],
                suffix,
            )
        )
        status = str(release.get("status") or "").strip()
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
        status = str(task.get("status") or "").strip()
        if status:
            lines.append("Task status: " + status)
        lines.append(
            _stage_line(
                "Task stage",
                data["task_stage"],
                data["task_stage_words"],
            )
        )
    working = data.get("working")
    if working is None:
        lines.append("Working now: nobody is working at this moment.")
    else:
        line = "Working now: " + (
            str(working.get("actor_words") or "") or "an agent"
        )
        if working.get("action"):
            line += " — " + str(working["action"])
        lines.append(line)
    if release is None and planning is None and task is None:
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
