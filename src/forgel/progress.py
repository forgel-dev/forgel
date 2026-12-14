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

# The recorded release states in which the release train is doing the work. The
# record itself says when it starts and stops working.
RELEASE_WORKING_STATES = ("running", "ready", "finalizing")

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

    def works(self) -> list[Work]:
        """Every task and release of the project, in a stable order."""

        items = list(self._tasks()) + list(self._releases())
        return sorted(items, key=lambda item: (item.work, item.id))

    def _tasks(self) -> Iterable[Work]:
        directory = tasks.tasks_dir(self.layout)
        for path in sorted(directory.glob("*.json")):
            record = self._record(path)
            if record is None or not record.get("id"):
                continue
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


def _activity(work: str, stage: str) -> str:
    """What the work does in a recorded stage, in the project's language."""

    keys = (f"live_activity_{work}_{stage}", f"live_activity_{stage}", stage)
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
) -> dict[str, Any]:
    """One task status or release stage the work's own record entered."""

    stage = str(entry.get("status") or "")
    activity_text = _activity(work, stage)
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
    moment = str(entry.get("at") or "")
    if moment:
        event["at"] = moment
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
        for project_order, (project, _layout) in enumerate(self._targets):
            entries = self._journals[project].read_new()
            active: dict[str, dict[str, Any]] = {}
            for index, record in enumerate(entries):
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
                self._publish(project, work, work.history[-1], final=False)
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

    def _cycle(self) -> None:
        """Report every action and transition gained since the last read."""

        now_wall = time.time()
        candidates: list[
            tuple[
                float,
                int,
                dict[str, Any],
                tuple[str, str, str, str, str, str] | None,
            ]
        ] = []
        order = 0
        journal_transitions: set[
            tuple[str, str, str, str, str, str]
        ] = set()
        for project, _layout in self._targets:
            entries = self._journals[project].read_new()
            for record in entries:
                kind = str(record.get("kind") or "")
                when = _float(record.get("time"), 0.0)
                if not when:
                    when = _parse_at(record.get("at"), now_wall)
                if kind == activity.KIND_ACTION:
                    order += 1
                    candidates.append(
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
                candidates.append(
                    (
                        when,
                        order,
                        _progress_event(
                            project,
                            work,
                            work_id,
                            str(record.get("title") or ""),
                            {"status": status, "at": moment},
                            _ends(work, status),
                        ),
                        key,
                    )
                )
        works = self._works()
        for project, work in works:
            for when, event, key in self._record_transitions(
                project, work, now_wall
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
        busy = any(work.running for _, work in works)
        if self._busy and not busy:
            self._idle()
        self._busy = busy
        self._pump_progress()

    def _record_transitions(
        self, project: str, work: Work, now: float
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
            event = _progress_event(
                project,
                work.work,
                work.id,
                work.title,
                entry,
                final=bool(latest and _ends(work.work, entry["status"])),
            )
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

    def _publish(
        self,
        project: str,
        work: Work,
        entry: Mapping[str, str],
        final: bool,
    ) -> None:
        self._emit(
            _progress_event(
                project, work.work, work.id, work.title, entry, final
            )
        )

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
    ) -> None:
        super().__init__(
            [(str(project), layout)],
            emit,
            interval=interval,
            heartbeat=heartbeat,
        )


class AllProjectsWatch(_Watch):
    """Report the work of every followed project as its own records change."""

    def __init__(
        self,
        projects: Iterable[tuple[str, ProjectLayout]],
        emit: Callable[[dict[str, Any]], None],
        interval: float = INTERVAL,
        heartbeat: float = HEARTBEAT,
    ) -> None:
        super().__init__(
            projects,
            emit,
            interval=interval,
            all_projects=True,
            heartbeat=heartbeat,
        )
