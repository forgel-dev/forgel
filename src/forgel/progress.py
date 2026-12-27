"""The work in progress of one project, reported from its own records.

A caller that follows a session's work is told what the engine is doing for
that session's project while it does it: the actions the models and the
runtime take, the task the engine works on and, when one runs, its release.
Every report states the actor, the stage, what was done and how it ended; a
task status change names the task and its new status, and a release stage
change names the stage entered. Reports come back as the work happens, so the
caller sees each step instead of waiting for the closing answer.

Every report is read from the records the project already keeps: the actions
and transitions from the project's activity journal, and the current task and
release state from the work's own records. A transition is reported only after
the work's own record holds the state it names, in the order the work recorded
them, so a report never anticipates a state and never contradicts the result
the work finally records. While one action runs for a long time, the follower
keeps receiving on-going progress for that action, so work still in progress
is distinguishable from a stalled action.

Reading progress changes nothing: work is not started, advanced, delayed or
altered by a caller that follows it, stops following it, stalls or never
arrives. A follower that starts following while work is already running first
receives the recent sequence of actions and then the current stage, task and
status without waiting for the next action.

With nothing running for the project, the caller is told plainly that the work
is idle, when it starts following and again when the last work stops. Another
project's work is never part of these reports.

A caller that follows every project instead of one receives the reports of all
of them in one order, each stating the project it belongs to, and is told that
nothing runs only when no project has work — when it starts following and
again when the last work of the last project stops. That statement belongs to
no single project, so it names none. Reading the records of several projects
changes no project's work, exactly as reading one project's records does.
"""

from __future__ import annotations

import json
import threading
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping

from . import activity, release_train, tasks
from .i18n import has as _has
from .i18n import t as _t
from .layout import ProjectLayout
from .project_resolution import ACTIVE_TASK_STATES

TASK = "task"
RELEASE = "release"

PROGRESS = "progress"
IDLE = "idle"
ACTIVITY = "activity"
ACTIVITY_PROGRESS = "activity_progress"
HISTORY = "history"

# The recorded release states in which the release train is doing the work. The
# record itself says when it starts and stops working.
RELEASE_WORKING_STATES = ("running", "ready", "finalizing")

# The concrete stages a task passes through, named by the stage of the action
# its own record carries: writing the requirements, implementing the change,
# running the quality checks and the independent review.
TASK_STAGE_ACTIVITY = {
    "planning": "planning",
    "execution": "execution",
    "verification": "verification",
    "review": "review",
}

# Actions that record the release audit; an action of the auditor or the audit
# verdict gate, or a runtime step naming the audit, means the release is in its
# audit stage.
AUDIT_ACTORS = frozenset({"release auditor", "audit verdict gate"})
AUDIT_ACTIONS = frozenset(
    {
        "start the release audit",
        "run the project unit suite",
        "run the project end-to-end checks",
        "examine the change set",
        "split the change set for reviewer subagents",
        "review delegated change chunk",
        "audit the change set",
        "audit the release",
        "conclude the release audit",
        "review the audit result",
    }
)

# Reports are written in the project's own language of its artifacts.
LANG = "en"

# How often the records are read again. A record changes only when the work
# changes, so this bounds the delay between the work and its report.
INTERVAL = 0.2

# How long one running action may stay silent before on-going progress is
# reported for it, and how many recent actions a newly attached follower sees.
HEARTBEAT = 1.0
RECENT_ACTIONS = 20


@dataclass(frozen=True)
class Work:
    """One task or release of the project and the states it passed through."""

    work: str
    id: str
    title: str
    history: tuple[dict[str, str], ...]

    @property
    def key(self) -> tuple[str, str]:
        return (self.work, self.id)

    @property
    def stage(self) -> str:
        return self.history[-1]["status"] if self.history else ""

    @property
    def running(self) -> bool:
        return _working(self.work, self.stage)


def _working(work: str, stage: str) -> bool:
    """Whether a recorded state means the engine is working on it right now."""

    if work == TASK:
        return stage in ACTIVE_TASK_STATES
    return stage in RELEASE_WORKING_STATES


def _ends(work: str, stage: str) -> bool:
    """Whether a recorded state is where that work stops.

    A task stops in any state that is not its being worked on; a release stops
    in the states its own record calls terminal, because a stopped release that
    is not terminal is still waiting for the train to carry it on.
    """

    if work == TASK:
        return bool(stage) and not _working(work, stage)
    return stage in release_train.TERMINAL_RELEASE_STATUSES


def _float(value: Any, default: float = 0.0) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def _parse_at(value: Any, default: float = 0.0) -> float:
    text = str(value or "").strip()
    if not text:
        return default
    try:
        moment = datetime.fromisoformat(text.replace("Z", "+00:00"))
    except ValueError:
        return default
    if moment.tzinfo is None:
        moment = moment.replace(tzinfo=timezone.utc)
    return moment.timestamp()


def _task_history(task: Mapping[str, Any]) -> tuple[dict[str, str], ...]:
    """The states a task's own record shows it passed through, oldest first."""

    history = [
        {
            "status": str(item.get("status") or ""),
            "at": str(item.get("at") or ""),
        }
        for item in (task.get("state_history") or [])
        if isinstance(item, dict) and str(item.get("status") or "")
    ]
    if not history:
        status = str(task.get("status") or "")
        if not status:
            return ()
        history = [
            {
                "status": status,
                "at": str(
                    task.get("started_at") or task.get("created_at") or ""
                ),
            }
        ]
    return tuple(history)


def _release_history(
    release: Mapping[str, Any],
) -> tuple[dict[str, str], ...]:
    """The states a release's record shows it passed through, oldest first."""

    history = [
        {
            "status": str(item.get("status") or ""),
            "at": str(item.get("at") or ""),
        }
        for item in (release.get("state_history") or [])
        if isinstance(item, dict) and str(item.get("status") or "")
    ]
    if history:
        return tuple(history)
    status = str(release.get("status") or "")
    if not status:
        return ()
    return ({"status": status, "at": str(release.get("created_at") or "")},)


class _Reader:
    """The project's own task and release records, re-read when they change."""

    def __init__(self, layout: ProjectLayout) -> None:
        self.layout = layout
        self._records: dict[str, tuple[tuple[int, int], Any]] = {}
        self._task_records: dict[str, dict[str, Any]] = {}
        self._release_records: dict[str, dict[str, Any]] = {}

    def works(self) -> list[Work]:
        """Every task and release of the project, in a stable order."""

        self._task_records = {}
        self._release_records = {}
        items = list(self._tasks()) + list(self._releases())
        return sorted(items, key=lambda item: (item.work, item.id))

    def task_records(self) -> dict[str, dict[str, Any]]:
        """The full task records read for the latest works() call."""

        return dict(self._task_records)

    def release_records(self) -> dict[str, dict[str, Any]]:
        """The full release records read for the latest works() call."""

        return dict(self._release_records)

    def _tasks(self) -> Iterable[Work]:
        directory = tasks.tasks_dir(self.layout)
        for path in sorted(directory.glob("*.json")):
            record = self._record(path)
            if record is None or not record.get("id"):
                continue
            self._task_records[str(record["id"])] = record
            history = _task_history(record)
            if history:
                yield Work(
                    TASK,
                    str(record["id"]),
                    str(record.get("title") or ""),
                    history,
                )

    def _releases(self) -> Iterable[Work]:
        root = self.layout.artifact(release_train.RELEASES_DIR)
        for path in sorted(root.glob("*/release.json")):
            record = self._record(path)
            if record is None or not record.get("id"):
                continue
            self._release_records[str(record["id"])] = record
            history = _release_history(record)
            if history:
                yield Work(
                    RELEASE,
                    str(record["id"]),
                    str(record.get("title") or ""),
                    history,
                )

    def _record(self, path: Path) -> dict[str, Any] | None:
        """One record, read again only when the file changed.

        A record is written whole, so a read that catches it being written is
        not a state of the work: the last state read stays in force until the
        record can be read again.
        """

        try:
            info = path.stat()
        except OSError:
            return None
        signature = (info.st_mtime_ns, info.st_size)
        cached = self._records.get(str(path))
        if cached is not None and cached[0] == signature:
            return cached[1]
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            if cached is not None:
                return cached[1]
            return None
        if not isinstance(data, dict):
            return None
        self._records[str(path)] = (signature, data)
        return data


class _Journal:
    """The project's activity journal, read forward as it grows."""

    def __init__(self, layout: ProjectLayout) -> None:
        self.layout = layout
        self._offset = 0
        self._partial = b""

    def read_new(self) -> list[dict[str, Any]]:
        path = activity.journal_path(self.layout)
        try:
            size = path.stat().st_size
        except OSError:
            return []
        if size < self._offset:
            self._offset = 0
            self._partial = b""
        if size == self._offset:
            return []
        try:
            with path.open("rb") as handle:
                handle.seek(self._offset)
                data = handle.read()
        except OSError:
            return []
        self._offset += len(data)
        data = self._partial + data
        lines = data.split(b"\n")
        self._partial = lines.pop() if lines else b""
        records: list[dict[str, Any]] = []
        for raw in lines:
            raw = raw.strip()
            if not raw:
                continue
            try:
                item = json.loads(raw.decode("utf-8"))
            except (ValueError, UnicodeDecodeError):
                continue
            if isinstance(item, dict) and item.get("kind"):
                records.append(item)
        return records


def read_journal(layout: ProjectLayout) -> list[dict[str, Any]]:
    """Every record of a project's journal, oldest first."""

    return _Journal(layout).read_new()


class JournalHints:
    """What the recorded actions say about the stages of each work item."""

    def __init__(self) -> None:
        self.count = 0
        self.task_action_order: dict[str, int] = {}
        self.task_action_stage: dict[str, str] = {}
        self.planning_order: dict[str, int] = {}
        self.task_transition_order: dict[str, int] = {}
        self.release_action: dict[str, dict[str, Any]] = {}

    def observe(self, record: Mapping[str, Any]) -> None:
        self.count += 1
        kind = str(record.get("kind") or "")
        work = str(record.get("work") or "")
        work_id = str(record.get("work_id") or "")
        if kind == activity.KIND_ACTION:
            stage = str(record.get("stage") or "")
            if work == TASK and work_id:
                concrete = TASK_STAGE_ACTIVITY.get(stage)
                if concrete:
                    self.task_action_order[work_id] = self.count
                    self.task_action_stage[work_id] = concrete
            elif (
                not work
                and not work_id
                and stage == "planning"
                and str(record.get("actor") or "") == "requirements writer"
            ):
                target = str(record.get("target") or "")
                if target:
                    self.planning_order[target] = self.count
            if work == RELEASE and work_id:
                self.release_action[work_id] = dict(record)
        elif kind == activity.KIND_TASK_STATUS and work_id:
            self.task_transition_order[work_id] = self.count


def _first_state(record: Mapping[str, Any]) -> str:
    for item in record.get("state_history") or []:
        if isinstance(item, Mapping) and str(item.get("status") or ""):
            return str(item["status"])
    return ""


def _stage_from_status(record: Mapping[str, Any], status: str) -> str:
    """The concrete stage the task's own record names for its state."""

    result = record.get("result")
    result = result if isinstance(result, Mapping) else {}
    resume = str(result.get("resume_stage") or "")
    if status in {"pending", "running"} and resume == "qa":
        return "verification"
    if status in {"pending", "running"} and resume == "review":
        return "review"
    if status == "review":
        return "review"
    if status != "running":
        return status
    review = result.get("review")
    review = review if isinstance(review, Mapping) else {}
    qa = result.get("qa")
    qa = qa if isinstance(qa, Mapping) else {}
    review_status = str(review.get("status") or "")
    qa_status = str(qa.get("status") or "")
    if review_status == "error":
        return "review"
    if review_status == "fail":
        return "execution"
    if qa_status == "pass" and not review_status:
        return "review"
    return "execution"


def concrete_task_stage(
    record: Mapping[str, Any],
    hints: JournalHints,
    status_override: str = "",
) -> str:
    """The concrete stage a task is at, from its record and its actions."""

    status = status_override or str(record.get("status") or "")
    if status not in ACTIVE_TASK_STATES:
        return status
    task_id = str(record.get("id") or "")
    title = str(record.get("title") or "")
    transition = hints.task_transition_order.get(task_id)
    best_order: int | None = None
    best_stage = ""
    action_order = hints.task_action_order.get(task_id)
    if action_order is not None and (
        transition is None or action_order > transition
    ):
        best_order = action_order
        best_stage = hints.task_action_stage.get(task_id, "")
    if title:
        plan_order = hints.planning_order.get(title)
        if plan_order is not None and (
            transition is None or plan_order > transition
        ):
            if best_order is None or plan_order > best_order:
                best_order = plan_order
                best_stage = "planning"
    if best_stage:
        return best_stage
    return _stage_from_status(record, status)


def _transition_task_stage(status: str) -> str:
    """The concrete stage a recorded task state transition enters."""

    if status not in ACTIVE_TASK_STATES:
        return status
    if status == "review":
        return "review"
    return "execution"


def release_task_records(
    release: Mapping[str, Any], task_list: Iterable[Mapping[str, Any]]
) -> list[Mapping[str, Any]]:
    """The tasks the current plan of one release carries."""

    release_id = str(release.get("id") or "")
    if not release_id:
        return []
    plan_id = str(release.get("plan_id") or "")
    superseded = {
        str(item) for item in (release.get("superseded_tasks") or [])
    }
    items: list[Mapping[str, Any]] = []
    for task in task_list:
        if str(task.get("release_id") or "") != release_id:
            continue
        task_id = str(task.get("id") or "")
        if task_id in superseded:
            continue
        result = task.get("result")
        result = result if isinstance(result, Mapping) else {}
        if str(result.get("superseded_by") or "") == "release_replan":
            continue
        task_plan = str(task.get("plan_id") or "")
        if plan_id and task_plan and task_plan != plan_id:
            continue
        items.append(task)

    def order(task: Mapping[str, Any]) -> tuple[int, str]:
        try:
            number = int(task.get("order") or 0)
        except (TypeError, ValueError):
            number = 0
        return (number, str(task.get("id") or ""))

    return sorted(items, key=order)


def audit_started(
    release: Mapping[str, Any],
    release_action: Mapping[str, Any] | None,
) -> bool:
    """Whether the release's own record or actions show its audit began."""

    audit = release.get("audit")
    if isinstance(audit, Mapping):
        try:
            rounds = int(audit.get("rounds") or 0)
        except (TypeError, ValueError):
            rounds = 0
        if (
            rounds > 0
            or str(audit.get("phase") or "")
            or str(audit.get("verdict") or "")
            or audit.get("task_ids")
        ):
            return True
    if not release_action:
        return False
    actor = str(release_action.get("actor") or "")
    action = str(release_action.get("action") or "").lower()
    if actor in AUDIT_ACTORS:
        return True
    if action in AUDIT_ACTIONS:
        return True
    return actor == activity.ACTOR_RUNTIME and "audit" in action


def _release_stage_value(
    status: str,
    tasks_state: Iterable[tuple[str, str]],
    auditing: bool,
) -> str:
    if status == "planned":
        return "planning"
    if status in {"ready", "finalizing"}:
        return "finalization"
    if status in {"released", "tagged"}:
        return "released"
    if status in {"failed", "blocked", "stopped", "cancelled", "partial"}:
        return status
    if status != "running":
        return status
    states = list(tasks_state)
    active = [
        stage for task_status, stage in states
        if task_status in ACTIVE_TASK_STATES
    ]
    if active:
        if any(stage in {"verification", "review"} for stage in active):
            return "verification"
        return "execution"
    unfinished = [
        task_status for task_status, _stage in states
        if task_status not in {"done", "cancelled"}
    ]
    if unfinished:
        return "execution"
    if auditing:
        return "audit"
    return "execution"


class LiveState:
    """The derived concrete stages and task counts of one project's records."""

    def __init__(
        self,
        task_list: Iterable[Mapping[str, Any]],
        releases: Iterable[Mapping[str, Any]],
        hints: JournalHints | None = None,
    ) -> None:
        self.task_list = list(task_list)
        self.release_list = list(releases)
        self.tasks = {
            str(task.get("id") or ""): task
            for task in self.task_list
            if str(task.get("id") or "")
        }
        self.releases = {
            str(release.get("id") or ""): release
            for release in self.release_list
            if str(release.get("id") or "")
        }
        self.hints = hints if hints is not None else JournalHints()
        self.task_stages = {
            task_id: concrete_task_stage(record, self.hints)
            for task_id, record in self.tasks.items()
        }
        self.release_info: dict[str, dict[str, Any]] = {}
        for release_id, release in self.releases.items():
            items = release_task_records(release, self.task_list)
            task_states = [
                (
                    str(task.get("status") or ""),
                    self.task_stages.get(str(task.get("id") or ""), ""),
                )
                for task in items
            ]
            stage = _release_stage_value(
                str(release.get("status") or ""),
                task_states,
                audit_started(release, self.hints.release_action.get(release_id)),
            )
            self.release_info[release_id] = {
                "stage": stage,
                "finished": sum(
                    1
                    for task in items
                    if str(task.get("status") or "") == "done"
                ),
                "total": len(items),
            }
        for task_id, task in self.tasks.items():
            release_id = str(task.get("release_id") or "")
            if not release_id or release_id in self.release_info:
                continue
            items = [
                item
                for item in self.task_list
                if str(item.get("release_id") or "") == release_id
            ]
            self.release_info[release_id] = {
                "stage": "",
                "finished": sum(
                    1
                    for item in items
                    if str(item.get("status") or "") == "done"
                ),
                "total": len(items),
            }

    def task_release(self, task_id: str) -> str:
        task = self.tasks.get(task_id) or {}
        return str(task.get("release_id") or "")

    def counts_for(
        self,
        release_id: str,
        task_id: str = "",
        status_override: str = "",
    ) -> tuple[int, int] | None:
        """The finished and total task counts, with one task's status given."""

        if not release_id:
            return None
        release = self.releases.get(release_id)
        if release is not None:
            items = release_task_records(release, self.task_list)
        else:
            items = [
                task
                for task in self.task_list
                if str(task.get("release_id") or "") == release_id
            ]
        if not items and release is None:
            return None
        finished = 0
        for task in items:
            item_id = str(task.get("id") or "")
            status = (
                status_override
                if task_id and item_id == task_id
                else str(task.get("status") or "")
            )
            if status == "done":
                finished += 1
        return finished, len(items)


def progress_fields(
    state: LiveState, work: str, work_id: str
) -> dict[str, Any]:
    """The concrete stage and task counts a progress report carries."""

    fields: dict[str, Any] = {}
    if work == TASK:
        if work_id in state.task_stages:
            fields["task_stage"] = state.task_stages[work_id]
        release_id = state.task_release(work_id)
        info = state.release_info.get(release_id)
        if info:
            fields["tasks_finished"] = info["finished"]
            fields["tasks_total"] = info["total"]
    elif work == RELEASE:
        info = state.release_info.get(work_id)
        if info:
            fields["release_stage"] = info["stage"]
            fields["tasks_finished"] = info["finished"]
            fields["tasks_total"] = info["total"]
    return fields


class _ReplayHistory:
    """The history of one release, in the order its journal recorded it."""

    def __init__(
        self,
        project: str,
        release: Mapping[str, Any],
        task_list: Iterable[Mapping[str, Any]],
    ) -> None:
        self.project = project
        self.release = release
        self.release_id = str(release.get("id") or "")
        self.release_title = str(release.get("title") or "")
        all_tasks = list(task_list)
        self.task_records = {
            str(task.get("id") or ""): task
            for task in all_tasks
            if str(task.get("id") or "")
        }
        self.release_items = release_task_records(release, all_tasks)
        self.task_ids = {
            str(task.get("id") or "") for task in self.release_items
        }
        self.task_titles = {
            str(task.get("id") or ""): str(task.get("title") or "")
            for task in self.release_items
        }
        self.hints = JournalHints()
        self.release_status = _first_state(release) or str(
            release.get("status") or ""
        )
        self.task_status = {
            task_id: _first_state(self.task_records.get(task_id) or {})
            or "pending"
            for task_id in self.task_ids
        }
        self.auditing = False
        self.last_release_stage = self._release_stage()
        self.last_task_stage = {
            task_id: concrete_task_stage(
                self.task_records.get(task_id) or {},
                self.hints,
                status_override=self.task_status[task_id],
            )
            for task_id in self.task_ids
        }

    def _task_stage(self, task_id: str) -> str:
        record = self.task_records.get(task_id) or {
            "id": task_id,
            "title": self.task_titles.get(task_id, ""),
        }
        return concrete_task_stage(
            record,
            self.hints,
            status_override=self.task_status.get(task_id, ""),
        )

    def _release_stage(self) -> str:
        states = [
            (self.task_status.get(task_id, "pending"), self._task_stage(task_id))
            for task_id in self.task_ids
        ]
        return _release_stage_value(
            self.release_status, states, self.auditing
        )

    def _counts(self) -> tuple[int, int]:
        finished = sum(
            1 for status in self.task_status.values() if status == "done"
        )
        return finished, len(self.task_ids)

    def _belongs(self, record: Mapping[str, Any]) -> bool:
        kind = str(record.get("kind") or "")
        work = str(record.get("work") or "")
        work_id = str(record.get("work_id") or "")
        if kind == activity.KIND_RELEASE_STAGE:
            return work_id == self.release_id
        if kind == activity.KIND_TASK_STATUS:
            return (work == TASK or not work) and work_id in self.task_ids
        if kind != activity.KIND_ACTION:
            return False
        if work == RELEASE:
            return work_id == self.release_id
        if work == TASK:
            return work_id in self.task_ids
        if work or work_id:
            return False
        target = str(record.get("target") or "")
        return (
            str(record.get("actor") or "") == "requirements writer"
            and bool(target)
            and (
                target == self.release_title
                or target in self.task_titles.values()
            )
        )

    def entries(
        self, journal_records: Iterable[Mapping[str, Any]]
    ) -> list[dict[str, Any]]:
        entries: list[dict[str, Any]] = []
        for record in journal_records:
            if not self._belongs(record):
                continue
            kind = str(record.get("kind") or "")
            if kind == activity.KIND_RELEASE_STAGE:
                self.release_status = str(
                    record.get("state") or self.release_status
                )
                self.hints.observe(record)
                stage = self._release_stage()
                entries.append(self._release_entry(record, stage))
                self.last_release_stage = stage
            elif kind == activity.KIND_TASK_STATUS:
                task_id = str(record.get("work_id") or "")
                self.task_status[task_id] = str(record.get("state") or "")
                self.hints.observe(record)
                stage = self._task_stage(task_id)
                entries.append(self._task_entry(record, task_id, stage))
                self.last_task_stage[task_id] = stage
                self._note_release(record, entries)
            else:
                self.hints.observe(record)
                if _audit_action(record):
                    self.auditing = True
                entries.append(
                    _activity_event(self.project, record, history=True)
                )
                self._note_task_stages(record, entries)
                self._note_release(record, entries)
        return entries

    def _release_entry(
        self, record: Mapping[str, Any], stage: str
    ) -> dict[str, Any]:
        finished, total = self._counts()
        return _history_progress(
            self.project,
            RELEASE,
            self.release_id,
            self.release_title,
            self.release_status,
            record,
            _ends(RELEASE, self.release_status),
            release_stage=stage,
            finished=finished,
            total=total,
        )

    def _task_entry(
        self, record: Mapping[str, Any], task_id: str, stage: str
    ) -> dict[str, Any]:
        finished, total = self._counts()
        status = self.task_status.get(task_id, "")
        return _history_progress(
            self.project,
            TASK,
            task_id,
            self.task_titles.get(task_id, ""),
            status,
            record,
            _ends(TASK, status),
            task_stage=stage,
            finished=finished,
            total=total,
        )

    def _note_task_stages(
        self, record: Mapping[str, Any], entries: list[dict[str, Any]]
    ) -> None:
        finished, total = self._counts()
        for task_id in self.task_ids:
            status = self.task_status.get(task_id, "pending")
            if status not in ACTIVE_TASK_STATES:
                continue
            stage = self._task_stage(task_id)
            if self.last_task_stage.get(task_id) == stage:
                continue
            self.last_task_stage[task_id] = stage
            entries.append(
                _history_progress(
                    self.project,
                    TASK,
                    task_id,
                    self.task_titles.get(task_id, ""),
                    status,
                    record,
                    False,
                    task_stage=stage,
                    finished=finished,
                    total=total,
                )
            )

    def _note_release(
        self, record: Mapping[str, Any], entries: list[dict[str, Any]]
    ) -> None:
        stage = self._release_stage()
        if stage == self.last_release_stage:
            return
        self.last_release_stage = stage
        entries.append(self._release_entry(record, stage))


def _audit_action(record: Mapping[str, Any]) -> bool:
    actor = str(record.get("actor") or "")
    action = str(record.get("action") or "").lower()
    if actor in AUDIT_ACTORS:
        return True
    if action in AUDIT_ACTIONS:
        return True
    return actor == activity.ACTOR_RUNTIME and "audit" in action


def _history_progress(
    project: str,
    work: str,
    work_id: str,
    title: str,
    status: str,
    record: Mapping[str, Any],
    final: bool,
    *,
    task_stage: str = "",
    release_stage: str = "",
    finished: int | None = None,
    total: int | None = None,
) -> dict[str, Any]:
    moment = str(record.get("at") or "")
    event = _progress_event(
        project,
        work,
        work_id,
        title,
        {"status": status, "at": moment},
        final,
        task_stage=task_stage,
        release_stage=release_stage,
        finished=finished,
        total=total,
    )
    event["history"] = True
    return event


def release_history(
    project: str,
    release: Mapping[str, Any] | None,
    task_list: Iterable[Mapping[str, Any]],
    journal_records: Iterable[Mapping[str, Any]],
) -> list[dict[str, Any]]:
    """The history of one release: its stages, tasks and actions in order."""

    if release is None:
        return []
    replay = _ReplayHistory(project, release, task_list)
    entries = replay.entries(journal_records)
    if entries:
        return entries
    fallback: list[dict[str, Any]] = []
    release_id = str(release.get("id") or "")
    title = str(release.get("title") or "")
    for item in _release_history(release):
        start = str(item.get("status") or "")
        fallback.append(
            _history_progress(
                project,
                RELEASE,
                release_id,
                title,
                start,
                item,
                _ends(RELEASE, start),
                release_stage=_release_stage_value(start, [], False),
            )
        )
    for task in release_task_records(release, list(task_list)):
        task_id = str(task.get("id") or "")
        task_title = str(task.get("title") or "")
        for item in _task_history(task):
            start = str(item.get("status") or "")
            fallback.append(
                _history_progress(
                    project,
                    TASK,
                    task_id,
                    task_title,
                    start,
                    item,
                    _ends(TASK, start),
                    task_stage=_stage_from_status(task, start),
                )
            )
    return fallback


def _activity(work: str, stage: str, concrete: str = "") -> str:
    """What the work does in a recorded stage, in the project's language."""

    keys: list[str] = []
    if concrete and concrete != stage:
        keys.append(f"live_activity_{work}_{concrete}")
    keys.extend((f"live_activity_{work}_{stage}", f"live_activity_{stage}", stage))
    for key in keys:
        if _has(LANG, key):
            return _t(LANG, key)
    return stage


def _progress_event(
    project: str,
    work: str,
    work_id: str,
    title: str,
    entry: Mapping[str, str],
    final: bool,
    *,
    task_stage: str = "",
    release_stage: str = "",
    finished: int | None = None,
    total: int | None = None,
) -> dict[str, Any]:
    """One task status or release stage the work's own record entered."""

    stage = str(entry.get("status") or "")
    concrete = task_stage if work == TASK else release_stage
    activity_text = _activity(work, stage, concrete)
    event: dict[str, Any] = {
        "event": PROGRESS,
        "work": work,
        "project": project,
        "id": work_id,
        "title": title,
        "stage": stage,
        "activity": activity_text,
        "final": bool(final),
        "text": _t(
            LANG,
            f"live_progress_{work}",
            title=title or work_id,
            activity=activity_text,
        ),
    }
    if work == TASK:
        event["task_stage"] = task_stage
    elif work == RELEASE:
        event["release_stage"] = release_stage
    if finished is not None and total is not None:
        event["tasks_finished"] = int(finished)
        event["tasks_total"] = int(total)
    moment = str(entry.get("at") or "")
    if moment:
        event["at"] = moment
    return event


def _with_concrete(
    event: dict[str, Any],
    work: str,
    status: str,
    title: str,
    work_id: str,
    concrete: str,
) -> dict[str, Any]:
    """State the concrete stage the recorded transition entered."""

    if work == TASK:
        event["task_stage"] = concrete
    elif work == RELEASE:
        event["release_stage"] = concrete
    else:
        return event
    activity_text = _activity(work, status, concrete)
    event["activity"] = activity_text
    event["text"] = _t(
        LANG,
        f"live_progress_{work}",
        title=title or work_id,
        activity=activity_text,
    )
    return event


def _activity_text(
    actor: str, action: str, target: str, state: str, detail: str
) -> str:
    parts: list[str] = []
    if actor:
        parts.append(f"{actor}:")
    if action:
        parts.append(action)
    if target:
        parts.append(f"[{target}]")
    text = " ".join(parts)
    if state:
        text += f" — {state}"
    if detail:
        text += f": {detail}"
    return text


def _activity_event(
    project: str, record: Mapping[str, Any], history: bool = False
) -> dict[str, Any]:
    """One action the model or the runtime actually took."""

    actor = str(record.get("actor") or "")
    stage = str(record.get("stage") or "")
    action = str(record.get("action") or "")
    target = str(record.get("target") or "")
    state = str(record.get("state") or "")
    detail = str(record.get("detail") or "")
    event: dict[str, Any] = {
        "event": ACTIVITY,
        "project": project,
        "id": str(record.get("id") or ""),
        "actor": actor,
        "stage": stage,
        "action": action,
        "state": state,
        "text": _activity_text(actor, action, target, state, detail),
    }
    for key in ("target", "detail", "work", "work_id", "title"):
        value = str(record.get(key) or "")
        if value:
            event[key] = value
    if record.get("retry_of"):
        event["retry_of"] = str(record["retry_of"])
        event["retry"] = True
    if record.get("attempt") not in (None, "", 1, "1"):
        try:
            event["attempt"] = int(record["attempt"])
        except (TypeError, ValueError):
            event["attempt"] = record["attempt"]
    moment = str(record.get("at") or "")
    if moment:
        event["at"] = moment
    if history:
        event["history"] = True
    return event


def _activity_progress_event(
    project: str, record: Mapping[str, Any], elapsed: float
) -> dict[str, Any]:
    """On-going progress of one action that is still running."""

    actor = str(record.get("actor") or "")
    stage = str(record.get("stage") or "")
    action = str(record.get("action") or "")
    target = str(record.get("target") or "")
    event: dict[str, Any] = {
        "event": ACTIVITY_PROGRESS,
        "project": project,
        "id": str(record.get("id") or ""),
        "actor": actor,
        "stage": stage,
        "action": action,
        "state": activity.STATE_RUNNING,
        "elapsed": round(max(0.0, elapsed), 1),
        "text": (
            f"{actor}: {action}"
            + (f" [{target}]" if target else "")
            + f" — still in progress ({round(max(0.0, elapsed), 1):g}s)"
        ),
    }
    for key in ("target", "work", "work_id", "title"):
        value = str(record.get(key) or "")
        if value:
            event[key] = value
    return event


class _Watch:
    """Report the work of the followed projects as its records change.

    One project reports only its own work. Several projects report each
    project's work labelled with that project, in one order, and state that
    nothing runs only when none of them has work.

    Each report is handed to the session's stream and never waits for its
    reader, so a reader that stops reading, stalls or never arrives neither
    stalls the work nor changes what the work records.
    """

    def __init__(
        self,
        projects: Iterable[tuple[str, ProjectLayout]],
        emit: Callable[[dict[str, Any]], None],
        interval: float = INTERVAL,
        all_projects: bool = False,
        heartbeat: float = HEARTBEAT,
        history_event: bool = False,
    ) -> None:
        self._targets = [
            (str(project), layout) for project, layout in projects
        ]
        self._readers = {
            project: _Reader(layout) for project, layout in self._targets
        }
        self._journals = {
            project: _Journal(layout) for project, layout in self._targets
        }
        self._emit = emit
        self._interval = interval
        self._all_projects = bool(all_projects)
        self._heartbeat = float(heartbeat)
        self._history_event = bool(history_event)
        # How many states of each work were already reported, so a state is
        # reported once and in the order the work recorded it.
        self._seen: dict[tuple[str, str, str], int] = {}
        # Task status and release stage fingerprints already reported, so a
        # transition is never reported twice in one run.
        self._emitted_transitions: set[
            tuple[str, str, str, str, str, str]
        ] = set()
        # The action each project is still running, for on-going progress.
        self._active: dict[str, dict[str, dict[str, Any]]] = {
            project: {} for project, _layout in self._targets
        }
        # What the recorded actions say about each work item's stage.
        self._hints = {
            project: JournalHints() for project, _layout in self._targets
        }
        # The concrete stage and counts last reported for each active work.
        self._live: dict[tuple[str, str, str], tuple[Any, ...]] = {}
        self._busy = False
        self._lock = threading.RLock()
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None

    # ------------------------------------------------------------- lifecycle

    def attach(self) -> None:
        """Report the recent actions, the stage each work reached, or idle.

        A follower that starts following while work is already running first
        receives the recent sequence of actions and then the current stage,
        task and status, so it does not wait for the next action. A follower
        that starts with nothing running is told plainly that work is idle.
        """

        now = time.monotonic()
        works = self._works()
        journal_actions: list[
            tuple[float, int, int, str, dict[str, Any]]
        ] = []
        journal_records: dict[str, list[dict[str, Any]]] = {}
        for project_order, (project, _layout) in enumerate(self._targets):
            entries = self._journals[project].read_new()
            journal_records[project] = entries
            active: dict[str, dict[str, Any]] = {}
            for index, record in enumerate(entries):
                self._hints[project].observe(record)
                if str(record.get("kind") or "") != activity.KIND_ACTION:
                    continue
                journal_actions.append(
                    (
                        _float(record.get("time"), 0.0),
                        project_order,
                        index,
                        project,
                        record,
                    )
                )
                aid = str(record.get("id") or "")
                if not aid:
                    continue
                if str(record.get("state") or "") == activity.STATE_RUNNING:
                    active[aid] = {
                        "record": record,
                        "since": _float(record.get("time"), time.time()),
                        "last": now,
                    }
                else:
                    active.pop(aid, None)
            self._active[project] = active
        states = self._states()
        busy = any(work.running for _, work in works)
        has_active = any(self._active[project] for project, _ in self._targets)
        if busy or has_active:
            journal_actions.sort(key=lambda item: (item[0], item[1], item[2]))
            for _time, _order, _index, project, record in journal_actions[
                -RECENT_ACTIONS:
            ]:
                self._emit(_activity_event(project, record, history=True))
        for project, work in works:
            if work.running:
                self._publish(
                    project,
                    work,
                    work.history[-1],
                    final=False,
                    state=states[project],
                )
            else:
                self._live.pop((project, work.work, work.id), None)
        if self._history_event:
            for project, _layout in self._targets:
                self._publish_history(
                    project, journal_records.get(project, [])
                )
        self._seen.update(
            {
                (project, work.work, work.id): len(work.history)
                for project, work in works
            }
        )
        self._busy = busy
        if not self._busy and not has_active:
            self._idle()

    def flush(self) -> None:
        """Report everything already written since the last cycle."""

        with self._lock:
            try:
                self._cycle()
            except Exception:  # noqa: BLE001 - progress never stops the work
                return

    def start(self) -> None:
        if self._thread is not None:
            return
        self._thread = threading.Thread(
            target=self._run, name="forgel-progress", daemon=True
        )
        self._thread.start()

    def stop(self) -> None:
        self._stop.set()
        thread = self._thread
        if thread is not None and thread is not threading.current_thread():
            thread.join(timeout=max(1.0, self._interval * 10))
        self._thread = None

    def _run(self) -> None:
        while not self._stop.wait(self._interval):
            with self._lock:
                try:
                    self._cycle()
                except Exception:  # noqa: BLE001 - progress never stops the work
                    continue

    # ---------------------------------------------------------------- reports

    def _works(self) -> list[tuple[str, Work]]:
        """Every work of every followed project, in a stable order."""

        return [
            (project, work)
            for project, _layout in self._targets
            for work in self._readers[project].works()
        ]

    def _transition_key(
        self,
        project: str,
        work: str,
        work_id: str,
        status: str,
        at: str,
        position: str = "",
    ) -> tuple[str, str, str, str, str, str]:
        return (project, work, work_id, status, at, str(position))

    def _states(self) -> dict[str, LiveState]:
        """The derived live state of every followed project."""

        return {
            project: LiveState(
                list(self._readers[project].task_records().values()),
                list(self._readers[project].release_records().values()),
                self._hints[project],
            )
            for project, _layout in self._targets
        }

    def _live_event(
        self,
        project: str,
        work: str,
        work_id: str,
        title: str,
        state: LiveState,
        status: str,
        final: bool,
        at: str = "",
    ) -> dict[str, Any]:
        fields = progress_fields(state, work, work_id)
        return _progress_event(
            project,
            work,
            work_id,
            title,
            {"status": status, "at": at},
            final,
            task_stage=str(fields.get("task_stage") or ""),
            release_stage=str(fields.get("release_stage") or ""),
            finished=fields.get("tasks_finished"),
            total=fields.get("tasks_total"),
        )

    def _remember_live(self, event: Mapping[str, Any]) -> None:
        if event.get("event") != PROGRESS:
            return
        project = str(event.get("project") or "")
        work = str(event.get("work") or "")
        work_id = str(event.get("id") or "")
        if not project or not work_id:
            return
        if work == TASK:
            self._live[(project, work, work_id)] = (
                "task",
                str(event.get("task_stage") or ""),
            )
        elif work == RELEASE:
            self._live[(project, work, work_id)] = (
                "release",
                str(event.get("release_stage") or ""),
                event.get("tasks_finished"),
                event.get("tasks_total"),
            )

    def _live_signature(
        self, work: str, state: LiveState, work_id: str
    ) -> tuple[Any, ...]:
        if work == TASK:
            return ("task", state.task_stages.get(work_id, ""))
        info = state.release_info.get(work_id) or {}
        return (
            "release",
            info.get("stage", ""),
            info.get("finished"),
            info.get("total"),
        )

    def _cycle(self) -> None:
        """Report every action and transition gained since the last read."""

        now_wall = time.time()
        actions: list[
            tuple[
                float,
                int,
                dict[str, Any],
                tuple[str, str, str, str, str, str] | None,
            ]
        ] = []
        transitions: list[
            tuple[
                float,
                int,
                str,
                str,
                str,
                str,
                str,
                str,
                bool,
                str,
                tuple[str, str, str, str, str, str],
            ]
        ] = []
        order = 0
        journal_transitions: set[
            tuple[str, str, str, str, str, str]
        ] = set()
        for project, _layout in self._targets:
            entries = self._journals[project].read_new()
            for record in entries:
                self._hints[project].observe(record)
                kind = str(record.get("kind") or "")
                when = _float(record.get("time"), 0.0)
                if not when:
                    when = _parse_at(record.get("at"), now_wall)
                if kind == activity.KIND_ACTION:
                    order += 1
                    actions.append(
                        (
                            when,
                            order,
                            _activity_event(project, record),
                            None,
                        )
                    )
                    self._track_active(project, record)
                    continue
                if kind not in (
                    activity.KIND_TASK_STATUS,
                    activity.KIND_RELEASE_STAGE,
                ):
                    continue
                work = str(
                    record.get("work")
                    or (
                        TASK
                        if kind == activity.KIND_TASK_STATUS
                        else RELEASE
                    )
                )
                work_id = str(record.get("work_id") or "")
                status = str(record.get("state") or "")
                if not work_id or not status:
                    continue
                title = str(record.get("title") or "")
                if work == TASK:
                    concrete = ""
                else:
                    concrete = _release_stage_value(
                        status,
                        [],
                        audit_started(
                            {},
                            self._hints[project].release_action.get(work_id),
                        ),
                    )
                moment = str(record.get("at") or "")
                key = self._transition_key(
                    project,
                    work,
                    work_id,
                    status,
                    moment,
                    str(record.get("index") or ""),
                )
                journal_transitions.add(key)
                if key in self._emitted_transitions:
                    continue
                order += 1
                transitions.append(
                    (
                        when,
                        order,
                        project,
                        work,
                        work_id,
                        title,
                        status,
                        moment,
                        _ends(work, status),
                        concrete,
                        key,
                    )
                )
        works = self._works()
        states = self._states()
        candidates = list(actions)
        for (
            when,
            order_no,
            project,
            work,
            work_id,
            title,
            status,
            moment,
            final,
            concrete,
            key,
        ) in transitions:
            if work == TASK:
                task_record = states[project].tasks.get(work_id) or {}
                concrete = (
                    _stage_from_status(task_record, status)
                    if task_record
                    else _transition_task_stage(status)
                )
            event = self._live_event(
                project,
                work,
                work_id,
                title,
                states[project],
                status,
                final,
                at=moment,
            )
            event = _with_concrete(
                event, work, status, title, work_id, concrete
            )
            if work == TASK:
                state = states[project]
                release_id = state.task_release(work_id)
                counts = state.counts_for(release_id, work_id, status)
                if counts is not None:
                    event["tasks_finished"] = counts[0]
                    event["tasks_total"] = counts[1]
            candidates.append((when, order_no, event, key))
        for project, work in works:
            for when, event, key in self._record_transitions(
                project, work, now_wall, states[project]
            ):
                if (
                    key in self._emitted_transitions
                    or key in journal_transitions
                ):
                    continue
                order += 1
                candidates.append((when, order, event, key))
        candidates.sort(key=lambda item: (item[0], item[1]))
        for _when, _order, event, key in candidates:
            if key is not None:
                if key in self._emitted_transitions:
                    continue
                self._emitted_transitions.add(key)
            self._emit(event)
            self._remember_live(event)
        for project, work in works:
            live_key = (project, work.work, work.id)
            if not work.running:
                self._live.pop(live_key, None)
                continue
            state = states[project]
            signature = self._live_signature(work.work, state, work.id)
            if self._live.get(live_key) == signature:
                continue
            event = self._live_event(
                project,
                work.work,
                work.id,
                work.title,
                state,
                work.stage,
                False,
            )
            self._emit(event)
            self._remember_live(event)
        busy = any(work.running for _, work in works)
        if self._busy and not busy:
            self._idle()
        self._busy = busy
        self._pump_progress()

    def _record_transitions(
        self,
        project: str,
        work: Work,
        now: float,
        state: LiveState,
    ) -> list[
        tuple[
            float,
            dict[str, Any],
            tuple[str, str, str, str, str, str],
        ]
    ]:
        """States the work's own record gained since the last read."""

        history = work.history
        key = (project, work.work, work.id)
        start = self._seen.get(key)
        if start is None:
            if not work.running:
                # Work this follower never saw running: only the stage it is
                # in now would be part of its progress.
                self._seen[key] = len(history)
                return []
            # Followed from now on: the stage already reached comes first.
            start = len(history) - 1
        if len(history) < start:
            # The record keeps a bounded history; report what it still shows.
            start = max(0, len(history) - 1)
        self._seen[key] = len(history)
        items: list[
            tuple[
                float,
                dict[str, Any],
                tuple[str, str, str, str, str, str],
            ]
        ] = []
        for index in range(start, len(history)):
            entry = history[index]
            latest = index == len(history) - 1
            moment = str(entry.get("at") or "")
            status = str(entry.get("status") or "")
            event = self._live_event(
                project,
                work.work,
                work.id,
                work.title,
                state,
                status,
                final=bool(latest and _ends(work.work, entry["status"])),
                at=moment,
            )
            if work.work == TASK:
                counts = state.counts_for(
                    state.task_release(work.id), work.id, status
                )
                if counts is not None:
                    event["tasks_finished"] = counts[0]
                    event["tasks_total"] = counts[1]
            fingerprint = self._transition_key(
                project,
                work.work,
                work.id,
                str(entry.get("status") or ""),
                moment,
                str(index + 1),
            )
            items.append(
                (_parse_at(moment, now), event, fingerprint)
            )
        return items

    def _track_active(self, project: str, record: Mapping[str, Any]) -> None:
        if str(record.get("kind") or "") != activity.KIND_ACTION:
            return
        aid = str(record.get("id") or "")
        if not aid:
            return
        bucket = self._active.setdefault(project, {})
        if str(record.get("state") or "") == activity.STATE_RUNNING:
            bucket[aid] = {
                "record": record,
                "since": _float(record.get("time"), time.time()),
                "last": time.monotonic(),
            }
        else:
            bucket.pop(aid, None)

    def _pump_progress(self) -> None:
        """Report on-going progress while an action keeps running."""

        if self._heartbeat <= 0:
            return
        now = time.monotonic()
        for project, bucket in self._active.items():
            for _aid, item in list(bucket.items()):
                last = float(item.get("last") or now)
                if now - last < self._heartbeat:
                    continue
                item["last"] = now
                record = item.get("record") or {}
                elapsed = max(
                    0.0, time.time() - float(item.get("since") or time.time())
                )
                self._emit(
                    _activity_progress_event(project, record, elapsed)
                )

    def _publish_history(
        self, project: str, journal: Iterable[Mapping[str, Any]]
    ) -> None:
        """Report the ordered history of the project's current release."""

        releases = list(self._readers[project].release_records().values())
        active = [
            release
            for release in releases
            if str(release.get("status") or "") in RELEASE_WORKING_STATES
        ]
        if not active:
            return
        release = max(active, key=lambda item: str(item.get("id") or ""))
        title = str(release.get("title") or release.get("id") or "")
        entries = release_history(
            project,
            release,
            list(self._readers[project].task_records().values()),
            journal,
        )
        if not entries:
            return
        self._emit(
            {
                "event": HISTORY,
                "project": project,
                "release": str(release.get("id") or ""),
                "title": title,
                "entries": entries,
                "text": _t(
                    LANG,
                    "live_history",
                    title=title,
                    count=len(entries),
                ),
            }
        )

    def _publish(
        self,
        project: str,
        work: Work,
        entry: Mapping[str, str],
        final: bool,
        state: LiveState,
    ) -> None:
        event = self._live_event(
            project,
            work.work,
            work.id,
            work.title,
            state,
            str(entry.get("status") or ""),
            final,
            at=str(entry.get("at") or ""),
        )
        self._emit(event)
        self._remember_live(event)

    def _idle(self) -> None:
        """State that nothing runs: for the project, or for every project."""

        if self._all_projects:
            # The statement covers every project, so it belongs to none.
            self._emit(
                {
                    "event": IDLE,
                    "project": "",
                    "text": _t(LANG, "live_idle_all"),
                }
            )
            return
        self._emit(
            {
                "event": IDLE,
                "project": self._targets[0][0] if self._targets else "",
                "text": _t(LANG, "live_idle"),
            }
        )


class ProgressWatch(_Watch):
    """Report the work of one project as its own records change."""

    def __init__(
        self,
        layout: ProjectLayout,
        emit: Callable[[dict[str, Any]], None],
        project: str = "",
        interval: float = INTERVAL,
        heartbeat: float = HEARTBEAT,
        history_event: bool = False,
    ) -> None:
        super().__init__(
            [(str(project), layout)],
            emit,
            interval=interval,
            heartbeat=heartbeat,
            history_event=history_event,
        )


class AllProjectsWatch(_Watch):
    """Report the work of every followed project as its own records change."""

    def __init__(
        self,
        projects: Iterable[tuple[str, ProjectLayout]],
        emit: Callable[[dict[str, Any]], None],
        interval: float = INTERVAL,
        heartbeat: float = HEARTBEAT,
        history_event: bool = False,
    ) -> None:
        super().__init__(
            projects,
            emit,
            interval=interval,
            all_projects=True,
            heartbeat=heartbeat,
            history_event=history_event,
        )
