"""Task records for the coding agent.

A task is a small JSON file in the control repository. The daemon picks the
first pending task, the coding agent implements it, and the task records the
result. Files, not a second database, keep the work reviewable in git.
"""

from __future__ import annotations

import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping

from . import activity, git_ops
from .artifacts import read_json, write_json
from .layout import ProjectLayout

TASKS_DIR = "docs/program/tasks"
VALID_STATUSES = {
    "pending",
    "running",
    "paused",
    "review",
    "blocked",
    "done",
    "failed",
    "cancelled",
}
# A task keeps the states it passed through, newest last. The cap only
# protects the record from unbounded growth; a task does not reach it.
STATE_HISTORY_LIMIT = 50


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _slug(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug[:40] or "task"


def tasks_dir(layout: ProjectLayout) -> Path:
    return layout.artifact(TASKS_DIR)


def task_path(layout: ProjectLayout, task_id: str) -> Path:
    return tasks_dir(layout) / f"{task_id}.json"


def new_task_id(title: str) -> str:
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S")
    return f"{timestamp}_{_slug(title)}"


def create_task(
    layout: ProjectLayout,
    title: str,
    requirements: list[str],
    acceptance: list[str],
    constraints: list[str] | None = None,
    work_packages: list[dict[str, Any]] | None = None,
    repo_id: str = "",
    test_command: list[str] | None = None,
    assumptions: list[str] | None = None,
    plan_id: str = "",
    plan_goal: str = "",
    order: int = 0,
    language: str = "",
    spec: str = "",
    external_dependencies: list[dict[str, Any]] | None = None,
    e2e: list[dict[str, Any]] | None = None,
    task_id: str = "",
    release_id: str = "",
    release_class: str = "",
    summary: str = "",
    carry_over: dict[str, Any] | None = None,
) -> dict[str, Any]:
    title = title.strip()
    requirements = [item.strip() for item in requirements if item.strip()]
    acceptance = [item.strip() for item in acceptance if item.strip()]
    if not title:
        raise ValueError("a task needs a title")
    if not spec and not requirements:
        raise ValueError("a task needs at least one requirement")
    if not spec and not acceptance:
        raise ValueError("a task needs at least one acceptance criterion")
    task_id = task_id.strip() or new_task_id(title)
    created_at = _now()
    data = {
        "id": task_id,
        "title": title,
        "spec": spec.strip(),
        "summary": summary.strip(),
        "requirements": requirements,
        "acceptance": acceptance,
        "work_packages": [
            dict(item) for item in (work_packages or [])
            if isinstance(item, dict)
        ],
        "constraints": [
            item.strip() for item in (constraints or []) if item.strip()
        ],
        "repo_id": repo_id,
        "test_command": list(test_command or []),
        "assumptions": [
            item.strip() for item in (assumptions or []) if item.strip()
        ],
        "plan_id": plan_id,
        "plan_goal": plan_goal,
        "release_id": release_id.strip(),
        "release_class": release_class.strip().lower(),
        "order": order,
        "external_dependencies": [
            dict(item) for item in (external_dependencies or [])
            if isinstance(item, dict)
        ],
        "e2e": [
            {
                "command": str(item.get("command") or "").strip(),
                "scenarios": [
                    str(value).strip()
                    for value in (item.get("scenarios") or [])
                    if str(value).strip()
                ],
            }
            for item in (e2e or [])
            if isinstance(item, dict)
            and str(item.get("command") or "").strip()
        ],
        "language": language.strip().lower(),
        "carry_over": dict(carry_over or {}),
        "status": "pending",
        "state_history": [{"status": "pending", "at": created_at}],
        "created_at": created_at,
        "started_at": "",
        "finished_at": "",
        "result": {},
    }
    write_json(task_path(layout, task_id), data)
    return data


def list_tasks(layout: ProjectLayout) -> list[dict[str, Any]]:
    directory = tasks_dir(layout)
    if not directory.exists():
        return []
    tasks: list[dict[str, Any]] = []
    for path in sorted(directory.glob("*.json")):
        try:
            data = read_json(path)
        except (OSError, ValueError):
            continue
        if isinstance(data, dict) and data.get("id"):
            tasks.append(data)
    return tasks


def get_task(
    layout: ProjectLayout, task_id: str
) -> dict[str, Any] | None:
    path = task_path(layout, task_id)
    if not path.exists():
        return None
    try:
        data = read_json(path)
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def reached_checks_or_review(task: Mapping[str, Any]) -> bool:
    """Whether the task's failure came from its own checks or its review."""

    result = task.get("result")
    result = result if isinstance(result, Mapping) else {}
    qa = result.get("qa")
    qa = qa if isinstance(qa, Mapping) else {}
    review = result.get("review")
    review = review if isinstance(review, Mapping) else {}
    failure = result.get("failure")
    failure = (
        failure
        if isinstance(failure, Mapping)
        else result.get("last_failure")
    )
    failure = failure if isinstance(failure, Mapping) else {}
    return (
        str(qa.get("status") or "") == "fail"
        or str(review.get("status") or "") in {"fail", "error"}
        or str(failure.get("kind") or "") in {"qa", "check", "review"}
    )


def release_plan_tasks(
    layout: ProjectLayout, task: Mapping[str, Any]
) -> list[dict[str, Any]]:
    """The live tasks of the task's release plan."""

    release_id = str(task.get("release_id") or "")
    if not release_id:
        return []
    return [
        item
        for item in list_tasks(layout)
        if str(item.get("release_id") or "") == release_id
        and str(item.get("status") or "") != "cancelled"
    ]


def release_plan_size(layout: ProjectLayout, task: Mapping[str, Any]) -> int:
    """How many live tasks the task's release plan holds."""

    return len(release_plan_tasks(layout, task))


def premature_release_failure(
    layout: ProjectLayout, task: Mapping[str, Any]
) -> bool:
    """A later release task ended as failed before its checks and review.

    The release session takes the plan's tasks in plan order, so a task is a
    later task once the earlier tasks of its plan are complete. Ending such a
    task as failed before its own checks and its review have run would drop
    planned work that was never verified.
    """

    plan = release_plan_tasks(layout, task)
    if len(plan) < 2:
        return False
    order = int(task.get("order") or 0)
    earlier = [
        item for item in plan if 0 < int(item.get("order") or 0) < order
    ]
    if not earlier:
        return False
    if any(str(item.get("status") or "") != "done" for item in earlier):
        return False
    return not reached_checks_or_review(task)


def update_task(
    layout: ProjectLayout, task_id: str, **updates: Any
) -> dict[str, Any]:
    """Apply updates to a task record.

    A status change is appended to the task's own state history, so the
    states the task passed through stay readable after later ones replace
    them. In a release plan holding several tasks, a task whose work has not
    reached its own checks and its independent review is kept pending
    instead of being recorded as failed.
    """

    task = get_task(layout, task_id)
    if task is None:
        raise ValueError(f"unknown task {task_id!r}")
    if "status" in updates and updates["status"] not in VALID_STATUSES:
        raise ValueError(f"unknown task status {updates['status']!r}")
    if str(updates.get("status") or "") == "failed":
        candidate = dict(task)
        candidate.update(updates)
        if premature_release_failure(layout, candidate):
            updates["status"] = "pending"
            updates["started_at"] = ""
            updates["finished_at"] = ""
            result = dict(candidate.get("result") or {})
            if "failure" in result:
                result["last_failure"] = result.pop("failure")
            updates["result"] = result
    previous = str(task.get("status") or "")
    changed_at = ""
    changed_index = 0
    if (
        "status" in updates
        and str(updates["status"]) != previous
    ):
        history = [
            dict(item)
            for item in (task.get("state_history") or [])
            if isinstance(item, dict)
        ]
        changed_at = _now()
        history.append({"status": str(updates["status"]), "at": changed_at})
        changed_index = len(history)
        updates["state_history"] = history[-STATE_HISTORY_LIMIT:]
    task.update(updates)
    write_json(task_path(layout, task_id), task)
    if changed_at:
        activity.transition(
            layout,
            work="task",
            work_id=task_id,
            title=str(task.get("title") or ""),
            status=str(task.get("status") or ""),
            previous=previous,
            at=changed_at,
            index=changed_index,
        )
    return task


def state_history(task: Mapping[str, Any]) -> list[dict[str, str]]:
    """The states a task passed through, oldest first."""

    return [
        {"status": str(item.get("status") or ""), "at": str(item.get("at") or "")}
        for item in (task.get("state_history") or [])
        if isinstance(item, dict)
    ]


def recover_running(
    layout: ProjectLayout, max_resumes: int = 3
) -> list[dict[str, Any]]:
    """Requeue tasks left running by an interrupted process.

    A single daemon is assumed. The durable agent state file, when present, is
    read by the next coding-agent session; the task record keeps the resume
    count so a crash loop stops after ``max_resumes`` attempts.
    """

    recovered: list[dict[str, Any]] = []
    for task in list_tasks(layout):
        if task.get("status") != "running":
            continue
        result = dict(task.get("result") or {})
        count = int(result.get("resume_count", 0)) + 1
        if count > max_resumes:
            result["summary"] = (
                f"interrupted {count - 1} times; not retried again"
            )
            recovered.append(
                update_task(
                    layout,
                    str(task["id"]),
                    status="failed",
                    finished_at=_now(),
                    result=result,
                )
            )
            continue
        result["resume_count"] = count
        result["resumed_at"] = _now()
        if result.get("summary"):
            result["last_summary"] = result["summary"]
        recovered.append(
            update_task(
                layout,
                str(task["id"]),
                status="pending",
                started_at="",
                finished_at="",
                result=result,
            )
        )
    return recovered


def blocked_pending(layout: ProjectLayout) -> list[dict[str, Any]]:
    """Tasks explicitly blocked and waiting for a decision."""

    return [
        task
        for task in list_tasks(layout)
        if task.get("status") == "blocked"
    ]


def unblock_for_retry(
    layout: ProjectLayout, task_id: str
) -> list[dict[str, Any]]:
    """Return the tasks stopped by ``task_id`` to pending."""

    changed: list[dict[str, Any]] = []
    for task in list_tasks(layout):
        if task.get("status") != "blocked":
            continue
        data = dict(task.get("result") or {})
        if data.get("blocked_by") != task_id:
            continue
        data.pop("blocked_by", None)
        changed.append(
            update_task(
                layout, str(task["id"]), status="pending", result=data
            )
        )
    return changed


def task_stage(task: Mapping[str, Any]) -> str:
    """The stage a stopped task should resume from.

    A task that already produced its change resumes at the stage that judged
    it: QA after a QA failure and review after a review failure or an errored
    review. Review is the last stage, so a task whose review already passed
    has no stage left to wait for: it runs again from implementation, like a
    task that never got past it.
    """

    result = dict(task.get("result") or {})
    status = str(task.get("status") or "")
    existing = str(result.get("resume_stage") or "")
    if existing in {"qa", "review"} and status in {
        "pending",
        "running",
        "failed",
        "paused",
    }:
        return existing
    if status == "review":
        review = (
            result.get("review")
            if isinstance(result.get("review"), dict)
            else {}
        )
        if str(review.get("status") or "") in {"error", "fail"}:
            return "review"
        return "developer"
    if status == "paused":
        previous = str(result.get("paused_from") or "")
        if previous == "review":
            return "review"
        if previous in {"pending", "running", "blocked"}:
            return "developer"
        # A pause recorded by an older task has no previous status: infer it
        # from the recorded result below.
    if status not in {"failed", "paused"}:
        return "developer"
    failure = dict(
        result.get("failure") or result.get("last_failure") or {}
    )
    kind = str(failure.get("kind") or "").strip().lower()
    qa = result.get("qa") if isinstance(result.get("qa"), dict) else {}
    review = (
        result.get("review") if isinstance(result.get("review"), dict) else {}
    )
    if kind == "review" or str(review.get("status") or "") == "fail":
        # A review verdict is a concrete defect: the change goes back to
        # implementation with the reviewer's findings, not through the same
        # review again.
        return "developer"
    if str(review.get("status") or "") == "error":
        # No verdict was produced: the review itself is what must run again.
        return "review"
    if kind in {"qa", "check", "environment"} or str(
        qa.get("status") or ""
    ) == "fail":
        return "qa"
    if (
        status == "paused"
        and str(qa.get("status") or "") == "pass"
    ):
        return "review"
    return "developer"


def retry_task(
    layout: ProjectLayout, task_id: str
) -> dict[str, Any]:
    """Manually requeue a task and release what its failure stopped.

    Any status can be requeued: a running task that a human or controller
    wants to run again, a task in review, or a finished one. The task keeps
    its specification and its result; only the execution counters reset.
    """

    task = get_task(layout, task_id)
    if task is None:
        raise ValueError(f"unknown task {task_id!r}")
    if task.get("status") == "cancelled":
        raise ValueError(f"task {task_id} is cancelled")
    data = dict(task.get("result") or {})
    if data.get("failure"):
        data["last_failure"] = data["failure"]
    stage = task_stage(task)
    data.pop("failure", None)
    data.pop("retry_after", None)
    data.pop("resume_stage", None)
    data.pop("pause_reason", None)
    data.pop("paused_from", None)
    if stage in {"qa", "review"}:
        data["resume_stage"] = stage
    data["attempts"] = 0
    data["rework_count"] = 0
    data["manual_retries"] = int(data.get("manual_retries", 0)) + 1
    updated = update_task(
        layout,
        task_id,
        status="pending",
        started_at="",
        finished_at="",
        result=data,
    )
    unblock_for_retry(layout, task_id)
    return updated


def reconcile_accepted(layout: ProjectLayout) -> list[dict[str, Any]]:
    """Settle a task whose acceptance is already recorded in review.

    Resume and handover paths can return an accepted task to review. The
    acceptance is the final verdict, so the state is corrected to done
    instead of leaving the task among the live review work.
    """

    settled: list[dict[str, Any]] = []
    for task in list_tasks(layout):
        if str(task.get("status") or "") != "review":
            continue
        result = dict(task.get("result") or {})
        acceptance = result.get("acceptance")
        if not isinstance(acceptance, dict):
            continue
        if str(acceptance.get("status") or "") != "accepted":
            continue
        settled.append(
            update_task(
                layout,
                str(task["id"]),
                status="done",
                finished_at=_now(),
                result=result,
            )
        )
    return settled


def pause_task(
    layout: ProjectLayout, task_id: str, reason: str = ""
) -> dict[str, Any]:
    """Pause a task without cancelling it.

    The task leaves the runnable queue and keeps its place in the plan; a
    later retry resumes it from the stage its result shows.
    """

    task = get_task(layout, task_id)
    if task is None:
        raise ValueError(f"unknown task {task_id!r}")
    status = str(task.get("status") or "")
    if status == "cancelled":
        raise ValueError(f"task {task_id} is cancelled")
    if status == "done":
        raise ValueError(f"task {task_id} is finished and cannot be paused")
    if status == "paused":
        return task
    data = dict(task.get("result") or {})
    data["pause_reason"] = str(reason or "").strip()
    data["paused_from"] = status
    return update_task(
        layout,
        task_id,
        status="paused",
        result=data,
    )


def rework_task(
    layout: ProjectLayout,
    task_id: str,
    feedback: list[str],
) -> dict[str, Any]:
    """Return a task to implementation with concrete review feedback.

    The specification is the contract and stays as it is: the same work runs
    again against the same requirements, guided by the findings. This is the
    reviewer's channel, so the feedback may name files, lines and evidence.
    """

    task = get_task(layout, task_id)
    if task is None:
        raise ValueError(f"unknown task {task_id!r}")
    if task.get("status") == "cancelled":
        raise ValueError(f"task {task_id} is cancelled")
    findings = [str(item).strip() for item in feedback if str(item).strip()]
    if not findings:
        raise ValueError("task_rework needs at least one finding")
    data = dict(task.get("result") or {})
    if data.get("failure"):
        data["last_failure"] = data["failure"]
    data.pop("failure", None)
    data.pop("retry_after", None)
    data["feedback"] = findings
    data["attempts"] = 0
    data["rework_count"] = int(data.get("rework_count", 0)) + 1
    updated = update_task(
        layout,
        task_id,
        status="pending",
        started_at="",
        finished_at="",
        result=data,
    )
    unblock_for_retry(layout, task_id)
    return updated


def restart_task(
    layout: ProjectLayout, task_id: str
) -> dict[str, Any]:
    """Clear a task's result and put it back to pending, from the beginning.

    The caller rewrites the specification first; this only resets the task
    state. Any status is accepted, including a running or finished task.
    """

    task = get_task(layout, task_id)
    if task is None:
        raise ValueError(f"unknown task {task_id!r}")
    if task.get("status") == "cancelled":
        raise ValueError(f"task {task_id} is cancelled")
    previous = dict(task.get("result") or {})
    updated = update_task(
        layout,
        task_id,
        status="pending",
        started_at="",
        finished_at="",
        result={
            "manual_restarts": int(
                previous.get("manual_restarts", 0)
            )
            + 1,
            "restarted_at": _now(),
        },
    )
    unblock_for_retry(layout, task_id)
    return updated


def retry_moment(task: dict[str, Any]) -> datetime | None:
    """When a delayed retry becomes runnable, or ``None``."""

    value = (task.get("result") or {}).get("retry_after")
    if not value:
        return None
    try:
        moment = datetime.fromisoformat(str(value))
    except ValueError:
        return None
    if moment.tzinfo is None:
        moment = moment.replace(tzinfo=timezone.utc)
    return moment


def waiting_pending(
    layout: ProjectLayout, now: datetime | None = None
) -> list[dict[str, Any]]:
    """Pending tasks whose backoff has not elapsed yet."""

    moment = now or datetime.now(timezone.utc)
    return [
        task
        for task in list_tasks(layout)
        if task.get("status") == "pending"
        and (retry_moment(task) or moment) > moment
    ]


def retry_times(layout: ProjectLayout) -> list[datetime]:
    return [
        moment
        for task in list_tasks(layout)
        if task.get("status") == "pending"
        for moment in [retry_moment(task)]
        if moment is not None
    ]


def attempt_number(task: Mapping[str, Any]) -> int:
    """The rework attempt of a task: 0 for the first run."""

    result = task.get("result") or {}
    try:
        return max(0, int(result.get("rework_count") or 0))
    except (TypeError, ValueError):
        return 0


def _retry_ready(
    task: dict[str, Any], now: datetime | None = None
) -> bool:
    moment = retry_moment(task)
    if moment is None:
        return True
    return (now or datetime.now(timezone.utc)) >= moment


def schedule_key(task: Mapping[str, Any]) -> tuple[Any, ...]:
    """Ordered tasks first, by plan order; unordered tasks keep time order."""

    try:
        order = int(task.get("order") or 0)
    except (TypeError, ValueError):
        order = 0
    ordered = order > 0
    return (
        0 if ordered else 1,
        order if ordered else 0,
        str(task.get("created_at") or ""),
        str(task.get("id") or ""),
    )


def next_pending_task(
    layout: ProjectLayout,
    now: datetime | None = None,
    release_id: str = "",
) -> dict[str, Any] | None:
    candidates: list[dict[str, Any]] = []
    for task in list_tasks(layout):
        if task.get("status") != "pending":
            continue
        if release_id and str(task.get("release_id") or "") != release_id:
            continue
        if not _retry_ready(task, now):
            continue
        candidates.append(task)
    if not candidates:
        return None
    return min(candidates, key=schedule_key)


def listed_tasks(layout: ProjectLayout) -> list[dict[str, Any]]:
    """The task list shown to the user: cancelled work is removed from it."""

    return [
        task
        for task in list_tasks(layout)
        if task.get("status") != "cancelled"
    ]


def latest_task(layout: ProjectLayout) -> dict[str, Any] | None:
    """The task launched most recently, or the latest created when none was."""

    tasks = listed_tasks(layout)
    if not tasks:
        return None
    return max(
        tasks,
        key=lambda task: (
            _launch_moment(task),
            _task_touch(layout, task),
        ),
    )


def current_task(layout: ProjectLayout) -> dict[str, Any] | None:
    """The task the runtime is working on now: a running task, else the last
    launched one.

    An implicit operation ("restart the current task") targets the running
    task first, then the task launched most recently. File-name order is never
    used to decide which task is current.
    """

    tasks = listed_tasks(layout)
    running = [
        task for task in tasks if task.get("status") == "running"
    ]
    if running:
        return max(
            running,
            key=lambda task: (
                _launch_moment(task),
                _task_touch(layout, task),
            ),
        )
    return latest_task(layout)


def _moment(value: Any) -> datetime | None:
    text = str(value or "").strip()
    if not text:
        return None
    try:
        moment = datetime.fromisoformat(text)
    except ValueError:
        return None
    if moment.tzinfo is None:
        moment = moment.replace(tzinfo=timezone.utc)
    return moment


def _launch_moment(task: Mapping[str, Any]) -> tuple[bool, datetime]:
    """The latest launch and whether the task was launched at all.

    A task that was never launched sorts behind any launched task; its
    creation time is used only when no task has a launch time.
    """

    result = task.get("result") or {}
    launched = [
        _moment(task.get("started_at")),
        _moment(result.get("restarted_at")),
    ]
    latest = max(
        (moment for moment in launched if moment is not None),
        default=None,
    )
    if latest is not None:
        return True, latest
    return (
        False,
        _moment(task.get("created_at"))
        or datetime.min.replace(tzinfo=timezone.utc),
    )


def _task_touch(layout: ProjectLayout, task: Mapping[str, Any]) -> float:
    try:
        return task_path(
            layout, str(task.get("id") or "")
        ).stat().st_mtime
    except OSError:
        return 0.0


def _task_content(layout: ProjectLayout, task: Mapping[str, Any]) -> str:
    """The task's own text: title, description, requirements and document."""

    parts = [
        str(task.get("title") or ""),
        str(task.get("summary") or ""),
    ]
    for key in ("requirements", "acceptance", "constraints"):
        parts.extend(str(item) for item in task.get(key) or [])
    spec_ref = str(task.get("spec") or "").strip()
    if spec_ref:
        try:
            parts.append(layout.artifact(spec_ref).read_text(encoding="utf-8"))
        except OSError:
            pass
    return "\n".join(parts).casefold()


def _content_matches(
    layout: ProjectLayout, tasks: list[dict[str, Any]], needle: str
) -> list[dict[str, Any]]:
    matches: list[dict[str, Any]] = []
    for item in tasks:
        if needle in _task_content(layout, item):
            matches.append(item)
    return matches


def resolve_task(
    layout: ProjectLayout, reference: str
) -> dict[str, Any] | None:
    """Resolve a task reference: id/file name, title, description or content.

    An empty reference means the current or last launched task. An ambiguous
    reference raises ``ValueError`` naming the candidates instead of guessing.
    """

    value = str(reference or "").strip()
    if not value:
        return current_task(layout)
    task = get_task(layout, value)
    if task is not None:
        return task
    needle = value.casefold()
    tasks = listed_tasks(layout)
    matches: list[dict[str, Any]] = []
    for item in tasks:
        title = str(item.get("title") or "").casefold()
        summary = str(item.get("summary") or "").casefold()
        if needle in title or needle in summary:
            matches.append(item)
    exact = [
        item
        for item in matches
        if needle
        in {
            str(item.get("title") or "").casefold(),
            str(item.get("summary") or "").casefold(),
        }
    ]
    if len(exact) == 1:
        return exact[0]
    if len(matches) == 1:
        return matches[0]
    if not matches:
        matches = _content_matches(layout, tasks, needle)
        exact = [
            item
            for item in matches
            if needle
            in {
                str(item.get("title") or "").casefold(),
                str(item.get("summary") or "").casefold(),
            }
        ]
        if len(exact) == 1:
            return exact[0]
        if len(matches) == 1:
            return matches[0]
    if not matches:
        return None
    names = ", ".join(
        f"{item['id']} ({item.get('title')})"
        for item in matches[:5]
    )
    raise ValueError(
        f"task reference {value!r} is ambiguous: {names}"
    )


def cancel_task(
    layout: ProjectLayout, task_id: str, notes: str = ""
) -> dict[str, Any]:
    """Cancel a task in any status.

    The record and its result stay: the task's commits are kept for the
    release audit, which decides whether to keep or revert them.
    """

    task = get_task(layout, task_id)
    if task is None:
        raise ValueError(f"unknown task {task_id!r}")
    if task.get("status") == "cancelled":
        return task
    summary = "cancelled by the user"
    if notes:
        summary += f": {notes}"
    data = dict(task.get("result") or {})
    data["summary"] = summary
    data["cancelled_at"] = _now()
    return update_task(
        layout,
        task_id,
        status="cancelled",
        finished_at=_now(),
        result=data,
    )


def task_control_paths(
    layout: ProjectLayout, task: Mapping[str, Any]
) -> list[Path]:
    """The control artifacts the runtime wrote for one task."""

    task_id = str(task.get("id") or "").strip()
    if not task_id:
        return []
    paths = [layout.artifact(f"docs/program/tasks/{task_id}.json")]
    spec = str(task.get("spec") or "").strip()
    if spec:
        paths.append(layout.artifact(spec))
    for folder in ("agent", "escalations", "specs"):
        directory = layout.artifact(f"docs/program/{folder}")
        if directory.exists():
            paths.extend(sorted(directory.glob(f"{task_id}*")))
    return paths


def release_control_paths(
    layout: ProjectLayout,
    release_id: str,
    tasks: list[Mapping[str, Any]] | None = None,
) -> list[Path]:
    """The control artifacts the runtime wrote for one release."""

    if not release_id:
        return []
    paths = [layout.artifact(f"docs/program/releases/{release_id}")]
    for task in tasks or []:
        paths.extend(task_control_paths(layout, task))
    return paths


def commit_control(
    layout: ProjectLayout,
    message: str,
    paths: list[Path | str],
) -> None:
    """Commit the control artifacts the runtime wrote, best effort.

    Only the explicit paths are committed. A control file the runtime did not
    write stays dirty for the finalizer; a blanket ``docs/program`` commit
    would publish a manual or invalid edit without a decision.
    """

    base = layout.control
    if not (base / ".git").exists():
        return
    relative: list[str] = []
    for item in paths:
        path = Path(item)
        try:
            value = str(path.resolve().relative_to(base.resolve()))
        except ValueError:
            continue
        if value and value not in relative:
            relative.append(value)
    if not relative:
        return
    try:
        git_ops.commit_paths(base, relative, message)
    except git_ops.GitOperationError:
        return


def commit_task(
    layout: ProjectLayout, task_id: str, message: str
) -> None:
    """Commit a task's own control artifacts, best effort."""

    task = get_task(layout, task_id)
    paths = (
        task_control_paths(layout, task)
        if task is not None
        else [layout.artifact(f"docs/program/tasks/{task_id}.json")]
    )
    commit_control(layout, message, paths)
    if not layout.is_linked and (layout.control / ".git").exists():
        try:
            git_ops.tag_baseline(layout.control)
        except git_ops.GitOperationError:
            return
