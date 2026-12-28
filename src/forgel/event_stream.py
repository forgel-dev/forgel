"""The daemon's live work-event stream.

A subscribed client receives the work the daemon performs as it happens:
every action a model role or the runtime takes, every task status change and
every release stage change, attributed to the project, release, task and work
stage it belongs to. A subscriber that joins while work runs first receives
the current state of that work and then the subsequent events.

Delivery is decoupled from the work. Reports are read from the records the
work already keeps and put on a bounded per-subscriber queue without waiting
for the client; a client that disconnects or reads slower than events arrive
never delays or stops the daemon or its work, and never affects another
client. A subscriber that falls too far behind loses its oldest pending events
rather than holding the stream back.

The daemon's own handling of client requests and commands is recorded in the
project's activity journal as a runtime action, so that work reaches the
stream in the same order as the rest of the project's work.
"""

from __future__ import annotations

import queue
import threading
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping

from . import activity, daemon_api, progress, release_train, tasks
from .layout import ProjectLayout
from .ledger import Ledger
from .project_resolution import (
    ACTIVE_RELEASE_STATES,
    ACTIVE_TASK_STATES,
    project_for_folder,
    request_project_target,
)
from .projects import ProjectError, resolve_project
from .session import get_session_project

# A subscriber's pending events are bounded, so a slow reader can never grow
# the daemon's memory or hold back the work. When the bound is reached the
# oldest pending event is dropped.
QUEUED_EVENTS = 1024
# A blocked socket write is abandoned instead of holding the sender forever.
SEND_TIMEOUT = 5.0
# How often the sender checks whether a quiet subscriber has disconnected.
CHECK_INTERVAL = 0.2
# How long the current work attribution is reused across nearby events.
ATTRIBUTION_TTL = 0.2


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _active_work(
    task_list: Iterable[Mapping[str, Any]],
    releases: Iterable[Mapping[str, Any]],
) -> dict[str, Any]:
    """The work a project is on right now, with its task and release ids."""

    active_tasks = [
        item
        for item in task_list
        if str(item.get("status") or "") in ACTIVE_TASK_STATES
    ]
    active_task = (
        max(
            active_tasks,
            key=lambda item: (
                str(item.get("started_at") or ""),
                str(item.get("id") or ""),
            ),
        )
        if active_tasks
        else None
    )
    active_releases = [
        item
        for item in releases
        if str(item.get("status") or "") in ACTIVE_RELEASE_STATES
    ]
    active_release = (
        max(active_releases, key=lambda item: str(item.get("id") or ""))
        if active_releases
        else None
    )
    task_id = str(active_task.get("id") or "") if active_task else ""
    release_id = (
        str(active_task.get("release_id") or "") if active_task else ""
    )
    if not release_id and active_release is not None:
        release_id = str(active_release.get("id") or "")
    stage = ""
    work = ""
    title = ""
    if active_task is not None:
        work = "task"
        stage = str(active_task.get("status") or "")
        title = str(active_task.get("title") or "")
    elif active_release is not None:
        work = "release"
        stage = str(active_release.get("status") or "")
        title = str(active_release.get("title") or "")
    release_record = None
    if release_id:
        release_record = next(
            (
                item
                for item in releases
                if str(item.get("id") or "") == release_id
            ),
            None,
        )
    return {
        "task": task_id,
        "release": release_id,
        "stage": stage,
        "work": work,
        "title": title,
        "task_record": active_task,
        "release_record": release_record,
    }


def _snapshot_frame(
    project_id: str, layout: ProjectLayout
) -> dict[str, Any]:
    """The current state of one project's work, as the first stream event."""

    try:
        task_list = tasks.listed_tasks(layout)
    except Exception:  # noqa: BLE001 - a snapshot never stops the stream
        task_list = []
    try:
        releases = release_train.list_releases(layout)
    except Exception:  # noqa: BLE001 - a snapshot never stops the stream
        releases = []
    try:
        journal = progress.read_journal(layout)
    except Exception:  # noqa: BLE001 - a snapshot never stops the stream
        journal = []
    hints = progress.JournalHints()
    for record in journal:
        hints.observe(record)
    state = progress.LiveState(task_list, releases, hints)
    active = _active_work(task_list, releases)
    task_id = str(active["task"] or "")
    release_id = str(active["release"] or "")
    task_stage = state.task_stages.get(task_id, "") if task_id else ""
    info = state.release_info.get(release_id) if release_id else None
    release_stage = str((info or {}).get("stage") or "")
    finished = (info or {}).get("finished")
    total = (info or {}).get("total")
    release_record = active.get("release_record")
    history = (
        progress.release_history(
            project_id, release_record, task_list, journal
        )
        if release_record is not None
        else []
    )
    task_rows = [
        {
            "id": str(item.get("id") or ""),
            "title": str(item.get("title") or ""),
            "status": str(item.get("status") or ""),
            "stage": state.task_stages.get(str(item.get("id") or ""), ""),
            "release": str(item.get("release_id") or ""),
        }
        for item in task_list
    ]
    release_rows: list[dict[str, Any]] = []
    for item in releases:
        release_info = state.release_info.get(
            str(item.get("id") or "")
        ) or {}
        release_rows.append(
            {
                "id": str(item.get("id") or ""),
                "title": str(item.get("title") or ""),
                "status": str(item.get("status") or ""),
                "stage": str(release_info.get("stage") or ""),
                "finished": release_info.get("finished"),
                "total": release_info.get("total"),
            }
        )
    return {
        "event": "snapshot",
        "project": project_id,
        "release": release_id,
        "task": task_id,
        "stage": active["stage"],
        "work": active["work"],
        "release_stage": release_stage,
        "task_stage": task_stage,
        "tasks_finished": finished,
        "tasks_total": total,
        "history": history,
        "at": _now_iso(),
        "tasks": task_rows,
        "releases": release_rows,
    }


class _Attribution:
    """Turns a work report into an attributed stream event."""

    def __init__(
        self,
        layouts: Mapping[str, ProjectLayout],
        names: Mapping[str, str] | None = None,
    ) -> None:
        self._layouts = dict(layouts)
        self._names = {
            str(key): str(value) for key, value in (names or {}).items()
        }
        self._tasks: dict[
            tuple[str, str], tuple[tuple[int, int], str]
        ] = {}
        self._active: dict[
            str, tuple[float, dict[str, Any]]
        ] = {}

    def frame(self, event: Mapping[str, Any]) -> dict[str, Any]:
        kind = str(event.get("event") or "")
        project = str(event.get("project") or "")
        layout = self._layouts.get(project)
        release = str(event.get("release") or "")
        task = str(event.get("task") or "")
        stage = str(event.get("stage") or "")
        if kind != "snapshot" and layout is not None:
            if kind in {"activity", "activity_progress"}:
                work = str(event.get("work") or "")
                work_id = str(event.get("work_id") or "")
                if work == "task" and work_id:
                    task = work_id
                    release = self._task_release(layout, work_id) or release
                elif work == "release" and work_id:
                    release = work_id
                else:
                    active = self._active_work(layout)
                    task = active["task"] or task
                    release = active["release"] or release
            elif kind == "progress":
                work = str(event.get("work") or "")
                work_id = str(event.get("id") or "")
                if work == "task" and work_id:
                    task = work_id
                    release = self._task_release(layout, work_id) or release
                elif work == "release" and work_id:
                    release = work_id
        fields = dict(event)
        fields.pop("api_version", None)
        fields.pop("type", None)
        fields.pop("event", None)
        fields.pop("project", None)
        fields.pop("release", None)
        fields.pop("task", None)
        fields.pop("stage", None)
        fields.pop("name", None)
        return daemon_api.event_frame(
            kind,
            project=project,
            release=release,
            task=task,
            stage=stage,
            name=self._names.get(project, ""),
            **fields,
        )

    def _task_release(self, layout: ProjectLayout, task_id: str) -> str:
        key = (str(layout.root), task_id)
        path = tasks.task_path(layout, task_id)
        try:
            info = path.stat()
        except OSError:
            return ""
        signature = (info.st_mtime_ns, info.st_size)
        cached = self._tasks.get(key)
        if cached is not None and cached[0] == signature:
            return cached[1]
        task = tasks.get_task(layout, task_id)
        value = str((task or {}).get("release_id") or "")
        self._tasks[key] = (signature, value)
        return value

    def _active_work(self, layout: ProjectLayout) -> dict[str, Any]:
        project = str(layout.root)
        now = time.monotonic()
        cached = self._active.get(project)
        if cached is not None and now - cached[0] < ATTRIBUTION_TTL:
            return cached[1]
        try:
            task_list = tasks.listed_tasks(layout)
        except Exception:  # noqa: BLE001 - attribution never breaks the stream
            task_list = []
        try:
            releases = release_train.list_releases(layout)
        except Exception:  # noqa: BLE001 - attribution never breaks the stream
            releases = []
        active = _active_work(task_list, releases)
        self._active[project] = (now, active)
        return active


def _operation_project(
    home: Path,
    operation: str,
    params: Mapping[str, Any],
    context: Mapping[str, Any],
) -> dict[str, Any] | None:
    """The project a client request processed by the daemon belongs to."""

    db_path = home / "ledger.sqlite3"
    if not db_path.exists():
        return None
    ledger = Ledger(db_path)
    try:
        token, session = request_project_target(operation, params)
        if token:
            try:
                return resolve_project(ledger, token)
            except ProjectError:
                return None
        project_id = get_session_project(ledger, session or "local")
        if project_id:
            project = ledger.get_project(project_id)
            if project is not None:
                return dict(project)
        cwd = str(context.get("cwd") or "").strip()
        if cwd:
            try:
                project = project_for_folder(ledger, cwd)
            except Exception:  # noqa: BLE001 - an unreadable folder has none
                project = None
            if project is not None:
                return dict(project)
        return None
    finally:
        ledger.close()


def _operation_action(
    operation: str, params: Mapping[str, Any]
) -> tuple[str, str]:
    if operation == "say":
        return (
            "handle the owner message",
            str(params.get("text") or "")[:200],
        )
    if operation == daemon_api.COMMAND_OPERATION:
        argv = " ".join(str(item) for item in (params.get("argv") or []))
        return ("run the command", argv[:200])
    target = operation
    action = str(params.get("action") or "").strip()
    if action:
        target = f"{operation} {action}"
    return ("serve the client operation", target[:200])


def begin_operation(
    home: Path | str,
    operation: str,
    params: Mapping[str, Any],
    context: Mapping[str, Any],
) -> activity.ActivityHandle | None:
    """Report the daemon's handling of one request as a runtime action."""

    if operation == daemon_api.STREAM_OPERATION:
        return None
    if operation in {"status", "tasks", "session", "project-for"}:
        # The terminal client's work feed refreshes these read-only state
        # queries continuously; reporting each refresh as an action of the
        # work would flood the history and feed the refresh loop.
        return None
    try:
        project = _operation_project(
            Path(home), operation, params, context
        )
        if project is None:
            return None
        layout = ProjectLayout.detect(str(project["workspace"]))
        try:
            task_list = tasks.listed_tasks(layout)
        except Exception:  # noqa: BLE001 - reporting never breaks a request
            task_list = []
        try:
            releases = release_train.list_releases(layout)
        except Exception:  # noqa: BLE001 - reporting never breaks a request
            releases = []
        active = _active_work(task_list, releases)
        action, target = _operation_action(operation, params)
        return activity.begin(
            layout,
            actor=activity.ACTOR_RUNTIME,
            stage="intake and control",
            action=action,
            target=target,
            work=active["work"],
            work_id=(
                active["task"]
                if active["work"] == "task"
                else active["release"]
            ),
            title=active["title"],
        )
    except Exception:  # noqa: BLE001 - reporting never breaks a request
        return None


def finish_operation(
    handle: activity.ActivityHandle | None,
    code: int,
    failure: str = "",
) -> None:
    """Report how the daemon's handling of one request ended."""

    if handle is None:
        return
    try:
        if failure or code != 0:
            handle.finish(
                activity.STATE_FAILED,
                failure or f"the request exited with status {code}",
            )
        else:
            handle.finish(activity.STATE_COMPLETED)
    except Exception:  # noqa: BLE001 - reporting never breaks a request
        return


class _Subscriber:
    """One client connection receiving the stream, with its own watcher."""

    def __init__(
        self,
        hub: "DaemonEventStream",
        connection: Any,
        project: str,
        watch: Any,
    ) -> None:
        self._hub = hub
        self.connection = connection
        self.project = project
        self._watch = watch
        self._events: queue.Queue[dict[str, Any]] = queue.Queue(
            maxsize=QUEUED_EVENTS
        )
        self._send_lock = threading.Lock()
        self._close_lock = threading.Lock()
        self._stop = threading.Event()
        self._closed = False
        self._sender = threading.Thread(
            target=self._send_loop, name="forgel-stream-send", daemon=True
        )

    def enqueue(self, frame: dict[str, Any]) -> None:
        """Put one event on the bounded queue without ever blocking."""

        if self._closed:
            return
        try:
            self._events.put_nowait(frame)
        except queue.Full:
            try:
                self._events.get_nowait()
            except queue.Empty:
                pass
            try:
                self._events.put_nowait(frame)
            except queue.Full:
                pass

    def send(self, frame: Mapping[str, Any]) -> None:
        with self._send_lock:
            self.connection.send_frame(dict(frame))

    def start(self) -> None:
        self._sender.start()
        self._watch.start()

    def _send_loop(self) -> None:
        try:
            while not self._stop.is_set():
                try:
                    frame = self._events.get(timeout=CHECK_INTERVAL)
                except queue.Empty:
                    if self._peer_gone():
                        break
                    continue
                if frame is None:
                    break
                self.send(frame)
        except OSError:
            pass
        finally:
            self.close()

    def _peer_gone(self) -> bool:
        try:
            return bool(self.connection.peer_gone())
        except (OSError, ValueError):
            return True

    def close(self) -> None:
        with self._close_lock:
            if self._closed:
                return
            self._closed = True
        self._stop.set()
        # Wake the sender so it ends now instead of at its next quiet check.
        try:
            self._events.put_nowait(None)
        except queue.Full:
            pass
        try:
            self.connection.close()
        except OSError:
            pass
        try:
            self._watch.stop()
        except Exception:  # noqa: BLE001 - closing never stops on a report
            pass
        self._hub.remove(self)
        if (
            self._sender.is_alive()
            and self._sender is not threading.current_thread()
        ):
            self._sender.join(5.0)


class DaemonEventStream:
    """Manage the daemon's event-stream subscribers."""

    def __init__(self, home: Path | str, log: Callable[[str], None]) -> None:
        self.home = Path(home)
        self.log = log
        self._subscribers: list[_Subscriber] = []
        self._lock = threading.Lock()
        self._closed = False

    def subscribe(
        self,
        connection: Any,
        request: Mapping[str, Any],
    ) -> bool:
        """Open the event stream on one connection.

        Returns ``True`` when the connection is now owned by the stream and
        must not be closed by the caller.
        """

        operation = str(request.get("operation") or daemon_api.STREAM_OPERATION)
        params = request.get("params") or {}
        project_filter = str(params.get("project") or "").strip()
        db_path = self.home / "ledger.sqlite3"
        if not db_path.exists():
            self._reject(
                connection,
                operation,
                daemon_api.OPERATION_FAILED,
                "the daemon has no projects to stream against",
            )
            return False
        ledger = Ledger(db_path)
        try:
            if project_filter:
                try:
                    project = resolve_project(ledger, project_filter)
                except ProjectError as exc:
                    self._reject(
                        connection,
                        operation,
                        daemon_api.OPERATION_FAILED,
                        str(exc),
                    )
                    return False
                records = [project]
            else:
                records = list(ledger.list_projects())
        finally:
            ledger.close()
        targets = [
            (
                str(project["id"]),
                ProjectLayout.detect(str(project["workspace"])),
            )
            for project in records
        ]
        names = {
            str(project["id"]): str(project.get("name") or "")
            for project in records
        }
        attribution = _Attribution(dict(targets), names)
        collected: list[dict[str, Any]] = []
        holder: dict[str, Any] = {"subscriber": None}

        def emit(event: dict[str, Any]) -> None:
            try:
                frame = attribution.frame(event)
            except Exception:  # noqa: BLE001 - a report never stops the work
                return
            subscriber = holder.get("subscriber")
            if subscriber is None:
                collected.append(frame)
            else:
                subscriber.enqueue(frame)

        if project_filter:
            selected, layout = targets[0]
            watch: Any = progress.ProgressWatch(
                layout, emit, project=selected
            )
        else:
            selected = ""
            watch = progress.AllProjectsWatch(targets, emit)
        try:
            # Attach first, so the watcher's record offsets start where the
            # snapshot ends and no later event is lost between the two.
            watch.attach()
        except Exception as exc:  # noqa: BLE001 - the stream still opens
            self.log(f"[daemon] event stream attach failed: {exc}")
        subscriber = _Subscriber(
            self, connection, selected, watch
        )
        holder["subscriber"] = subscriber
        try:
            connection.settimeout(SEND_TIMEOUT)
            subscriber.send(
                daemon_api.subscribed_frame(operation, selected)
            )
            for project_id, layout in targets:
                subscriber.enqueue(
                    attribution.frame(_snapshot_frame(project_id, layout))
                )
            for frame in collected:
                subscriber.enqueue(frame)
        except OSError:
            subscriber.close()
            return True
        with self._lock:
            closed = self._closed
            if not closed:
                self._subscribers.append(subscriber)
                subscriber.start()
        if closed:
            # Close outside the hub lock: closing calls back into the hub to
            # unregister this subscriber.
            subscriber.close()
        return True

    def _reject(
        self,
        connection: Any,
        operation: str,
        code: str,
        message: str,
    ) -> None:
        error = daemon_api.ApiError(code, message)
        frame = daemon_api.error_frame(error, operation)
        try:
            connection.send_frame(frame)
        except OSError:
            pass

    def remove(self, subscriber: _Subscriber) -> None:
        with self._lock:
            if subscriber in self._subscribers:
                self._subscribers.remove(subscriber)

    def close(self) -> None:
        with self._lock:
            if self._closed:
                return
            self._closed = True
            subscribers = list(self._subscribers)
            self._subscribers.clear()
        for subscriber in subscribers:
            subscriber.close()
