"""The work in progress of one project, reported from its own records.

A caller that follows a session's work is told what the engine is doing for
that session's project while it does it: the task the engine works on and, when
one runs, its release. A report names the work, the stage it is in and what the
work is doing there, and comes back as the records of that work change, so the
caller sees the work move instead of waiting for the closing answer.

Every report is read from the records the project already keeps. A report is
made only after the state it names was recorded, in the order those records
show the work passed through them, so a report never anticipates a state and
never contradicts the result the work finally records. Reading progress
changes nothing: work is not started, advanced, delayed or altered by a caller
that follows it, stops following it, stalls or never arrives.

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
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping

from . import release_train, tasks
from .i18n import has as _has
from .i18n import t as _t
from .layout import ProjectLayout
from .project_resolution import ACTIVE_TASK_STATES

TASK = "task"
RELEASE = "release"

PROGRESS = "progress"
IDLE = "idle"

# The recorded release states in which the release train is doing the work. The
# record itself says when it starts and stops working.
RELEASE_WORKING_STATES = ("running", "ready", "finalizing")

# Reports are written in the project's own language of its artifacts.
LANG = "en"

# How often the records are read again. A record changes only when the work
# changes, so this bounds the delay between the work and its report.
INTERVAL = 0.2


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


def _activity(work: str, stage: str) -> str:
    """What the work does in a recorded stage, in the project's language."""

    keys = (f"live_activity_{work}_{stage}", f"live_activity_{stage}", stage)
    for key in keys:
        if _has(LANG, key):
            return _t(LANG, key)
    return stage


class _Watch:
    """Report the work of the followed projects as their own records change.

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
    ) -> None:
        self._targets = [
            (str(project), layout) for project, layout in projects
        ]
        self._readers = {
            project: _Reader(layout) for project, layout in self._targets
        }
        self._emit = emit
        self._interval = interval
        self._all_projects = bool(all_projects)
        # How many states of each work were already reported, so a state is
        # reported once and in the order the work recorded it.
        self._seen: dict[tuple[str, str, str], int] = {}
        self._busy = False
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None

    # ------------------------------------------------------------- lifecycle

    def attach(self) -> None:
        """Report the stage each work already reached, or that nothing runs."""

        works = self._works()
        for project, work in works:
            if work.running:
                self._publish(project, work, work.history[-1], final=False)
        self._seen.update(
            {
                (project, work.work, work.id): len(work.history)
                for project, work in works
            }
        )
        self._busy = any(work.running for _, work in works)
        if not self._busy:
            self._idle()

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

    def _cycle(self) -> None:
        """Report every state the records gained since the last read."""

        works = self._works()
        for project, work in works:
            self._report(project, work)
        busy = any(work.running for _, work in works)
        if self._busy and not busy:
            self._idle()
        self._busy = busy

    def _report(self, project: str, work: Work) -> None:
        history = work.history
        key = (project, work.work, work.id)
        start = self._seen.get(key)
        if start is None:
            if not work.running:
                # Work this follower never saw running: only the stage it is
                # in now would be part of its progress.
                self._seen[key] = len(history)
                return
            # Followed from now on: the stage already reached comes first.
            start = len(history) - 1
        if len(history) < start:
            # The record keeps a bounded history; report what it still shows.
            start = max(0, len(history) - 1)
        self._seen[key] = len(history)
        for index in range(start, len(history)):
            entry = history[index]
            latest = index == len(history) - 1
            self._publish(
                project,
                work,
                entry,
                final=bool(latest and _ends(work.work, entry["status"])),
            )

    def _publish(
        self,
        project: str,
        work: Work,
        entry: Mapping[str, str],
        final: bool,
    ) -> None:
        stage = str(entry.get("status") or "")
        activity = _activity(work.work, stage)
        event: dict[str, Any] = {
            "event": PROGRESS,
            "work": work.work,
            "project": project,
            "id": work.id,
            "title": work.title,
            "stage": stage,
            "activity": activity,
            "final": bool(final),
            "text": _t(
                LANG,
                f"live_progress_{work.work}",
                title=work.title or work.id,
                activity=activity,
            ),
        }
        moment = str(entry.get("at") or "")
        if moment:
            event["at"] = moment
        self._emit(event)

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
    ) -> None:
        super().__init__(
            [(str(project), layout)], emit, interval=interval
        )


class AllProjectsWatch(_Watch):
    """Report the work of every followed project as its own records change."""

    def __init__(
        self,
        projects: Iterable[tuple[str, ProjectLayout]],
        emit: Callable[[dict[str, Any]], None],
        interval: float = INTERVAL,
    ) -> None:
        super().__init__(projects, emit, interval=interval, all_projects=True)
