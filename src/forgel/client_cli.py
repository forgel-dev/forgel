"""Machine-readable client commands.

Every operation the local client shows is a parameterized ``forgel`` subcommand.
With ``--json`` a command writes one JSON object to stdout as its closing answer
and nothing else; a request from a caller that reads its input as a stream
reports the work it does as further JSON objects before that answer. Without the
flag the command keeps the human-readable text.

The envelope is flat: ``ok``, ``kind``, ``text``, ``error`` plus one
operation-specific field (``task``, ``tasks``, ``plan``, ``project``,
``projects``, ``history``, ``questions``, ``answer``, ``paused`` or
``cycles``). Free text goes through
:func:`forgel.outcome.handle_outcome`, which delegates to the same
``CommandRouter`` the console and clients use; the CLI never reimplements a
command.
"""

from __future__ import annotations

import contextlib
import json
import os
import stat
import sys
import threading
from pathlib import Path
from typing import Any, Iterator

from . import api_requests
from . import language
from . import model_adapters
from . import pending
from . import progress
from . import project_resolution
from . import work_state
from . import questions as question_store
from . import release_train
from . import session as session_store
from . import tasks as task_store
from .agent import ProjectAgent, RequestInterrupted, append_history
from .approvals import latest_approval
from .artifacts import read_json
from .chat import CommandRouter
from .config import Settings
from .control import is_paused, set_paused
from .daemon import (
    daemon_status,
    ensure_daemon,
    project_state,
    run_daemon,
    stop_daemon,
)
from .file_changes import ChangeError, apply_proposal, create_proposals
from .i18n import has as _has
from .i18n import t as _t
from .layout import ProjectLayout
from .ledger import Ledger
from .live import LiveSession, LiveSessionError, open_session
from .model import (
    answers_supplied_locally,
    build_model_client,
    project_model_name,
)
from .model_profiles import adapter_for
from .outcome import handle_outcome
from .planner import PlanningError, plan_project, plan_status
from .projects import ProjectError, resolve_project
from .proposals import summarize_proposals
from .sync import reconciliation_status_path


def _values(value: Any) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, (list, tuple)):
        result: list[str] = []
        for item in value:
            result.extend(_values(item))
        return result
    return []


def _lang(args: Any) -> str:
    values: list[str] = []
    for value in vars(args).values():
        values.extend(_values(value))
    return (
        "ru"
        if any(
            language.detect(value, "en") == "ru"
            for value in values
        )
        else "en"
    )


def _say(args: Any, key: str, **values: Any) -> str:
    return _t(_lang(args), key, **values)


def _status_name(args: Any, status: object) -> str:
    key = str(status or "")
    lang = _lang(args)
    return _t(lang, key) if _has(lang, key) else key


def _plan_status_name(args: Any, status: object) -> str:
    key = f"plan_{status or 'none'}"
    lang = _lang(args)
    return (
        _t(lang, key) if _has(lang, key) else str(status or "")
    )


def envelope(
    ok: bool, kind: str, text: str = "", error: str = "", **payload: Any
) -> dict[str, Any]:
    """Build the stable envelope: flags, kind, reply text, payload."""

    data: dict[str, Any] = {
        "ok": bool(ok),
        "kind": kind,
        "text": text,
        "error": error,
    }
    data.update(payload)
    return data


class _ResultSink:
    """Records the closing envelope of one operation served by the daemon."""

    def __init__(self) -> None:
        self.result: dict[str, Any] | None = None


_result_state = threading.local()
_reported_state = threading.local()


@contextlib.contextmanager
def capture_result() -> Iterator[_ResultSink]:
    """Record the structured result of the operation executed now."""

    sink = _ResultSink()
    previous = getattr(_result_state, "sink", None)
    _result_state.sink = sink
    try:
        yield sink
    finally:
        _result_state.sink = previous


@contextlib.contextmanager
def reported_result() -> Iterator[_ResultSink]:
    """Record the answer a client command reports while it prints it."""

    sink = _ResultSink()
    previous = getattr(_reported_state, "sink", None)
    _reported_state.sink = sink
    try:
        yield sink
    finally:
        _reported_state.sink = previous


def _result_sink() -> _ResultSink | None:
    sink = getattr(_result_state, "sink", None)
    return sink if isinstance(sink, _ResultSink) else None


def _reported_sink() -> _ResultSink | None:
    sink = getattr(_reported_state, "sink", None)
    return sink if isinstance(sink, _ResultSink) else None


def _record_result(data: dict[str, Any]) -> None:
    sink = _result_sink()
    if sink is not None:
        sink.result = data
    reported = _reported_sink()
    if reported is not None:
        reported.result = data


def write(data: dict[str, Any]) -> None:
    """Write exactly one JSON object."""

    _record_result(data)
    print(json.dumps(data, ensure_ascii=False))


def emit(args: Any, data: dict[str, Any]) -> None:
    """JSON with ``--json``; the human-readable text otherwise."""

    _record_result(data)
    if getattr(args, "json", False):
        if _result_sink() is not None:
            return
        write(data)
    else:
        print(data.get("text") or "")


class StepEvents:
    """Report the steps of one request to a caller that reads the stream.

    A caller that hands the request an input it can answer on reads the request
    as a stream: every action the request takes is reported as it begins and
    again when it ends, in the shape the client shows, so the work is visible
    while it happens and its whole target and result stay readable afterwards.
    A caller whose input cannot carry an answer keeps the single closing object.
    """

    def __init__(self) -> None:
        self.number = 0
        self._open: dict[int, list[tuple[str, str, str]]] = {}
        self._lock = threading.Lock()

    def __call__(
        self, action: str, target: str, state: str, detail: str
    ) -> None:
        source = threading.get_ident()
        with self._lock:
            pending = self._open.setdefault(source, [])
            if state == "running":
                self.number += 1
                event_id = "say.%d" % self.number
                pending.append((event_id, str(action), str(target)))
            else:
                index = next(
                    (
                        position
                        for position in range(len(pending) - 1, -1, -1)
                        if pending[position][1] == str(action)
                        and pending[position][2] == str(target)
                    ),
                    len(pending) - 1,
                )
                if index >= 0:
                    event_id = pending.pop(index)[0]
                else:
                    event_id = "say.%d" % self.number
                if not pending:
                    self._open.pop(source, None)
            event: dict[str, Any] = {
                "kind": "tool" if state == "running" else "tool_result",
                "id": event_id,
                "tool": str(action),
                "state": "started" if state == "running" else str(state),
            }
            if target:
                event["target"] = str(target)
            if state != "running" and detail:
                event["error"] = {"message": str(detail)}
            try:
                print(json.dumps(event, ensure_ascii=False), flush=True)
            except Exception:  # noqa: BLE001 - a failing reader never stops work
                return


class _ReleaseStageWatcher(threading.Thread):
    """Report release stage transitions that happen while a request runs.

    The client shows each reported step while the request is still open, so a
    release that moves to another stage during the request reaches the client
    at once rather than after the request ends.
    """

    def __init__(self, layout: ProjectLayout, report: Any) -> None:
        super().__init__(daemon=True)
        self.layout = layout
        self.report = report
        # The request thread's own view, so reports reach the request's caller.
        from . import process_state

        self._view = process_state.capture_view()
        self._stop_event = threading.Event()
        self._known: dict[str, tuple[str, str]] = {}
        self._primed = False
        try:
            self._known = self._read()
            self._primed = True
        except Exception:  # noqa: BLE001 - observation never stops the work
            pass

    def _read(self) -> dict[str, tuple[str, str]]:
        return {
            str(release.get("id") or ""): (
                str(release.get("title") or ""),
                str(release.get("status") or ""),
            )
            for release in release_train.list_releases(self.layout)
        }

    def poll(self) -> None:
        """Report every release stage that changed since the last read."""

        try:
            current = self._read()
        except Exception:  # noqa: BLE001 - observation never stops the work
            return
        if not self._primed:
            self._known = current
            self._primed = True
            return
        for release_id, (title, status) in current.items():
            previous = self._known.get(release_id, ("", ""))[1]
            if previous == status:
                continue
            self._known[release_id] = (title, status)
            target = (
                f"{title or release_id}: {previous or 'planned'} "
                f"\u2192 {status}"
            )
            try:
                self.report("release stage", target, "running", "")
                self.report("release stage", target, "completed", "")
            except Exception:  # noqa: BLE001 - a failing reader never stops work
                continue

    def run(self) -> None:
        from . import process_state

        with process_state.use_view(self._view):
            while not self._stop_event.wait(0.2):
                try:
                    self.poll()
                except Exception:  # noqa: BLE001 - observation never stops the work
                    continue

    def stop(self) -> None:
        self._stop_event.set()


def fail(args: Any, kind: str, message: str) -> int:
    """Report an error; a JSON client still gets exactly one object."""

    print(_say(args, "cli_error", error=message), file=sys.stderr)
    data = envelope(False, kind, "", message)
    _record_result(data)
    if getattr(args, "json", False):
        if _result_sink() is not None:
            return 1
        write(data)
    return 1


def _log(message: str) -> None:
    print(message, file=sys.stderr)


def project_ref(project: dict[str, Any]) -> dict[str, Any]:
    return {"id": project["id"], "name": project["name"]}


def target(ledger: Ledger, args: Any) -> dict[str, Any]:
    """Resolve an explicit project id or the project selected for the session."""

    token = str(getattr(args, "project_id", "") or "").strip()
    if not token:
        token = (
            session_store.get_session_project(
                ledger, getattr(args, "session", None)
            )
            or ""
        )
    if not token:
        raise ProjectError(_say(args, "client_no_project"))
    return resolve_project(ledger, token)


def _live_state(
    layout: ProjectLayout,
    task_list: list[dict[str, Any]],
    releases: list[dict[str, Any]],
) -> progress.LiveState:
    """The concrete stage and task counts of every task and release."""

    hints = progress.JournalHints()
    for record in progress.read_journal(layout):
        hints.observe(record)
    return progress.LiveState(task_list, releases, hints)


def _concrete_stages(
    layout: ProjectLayout,
    task_list: list[dict[str, Any]],
    releases: list[dict[str, Any]],
) -> tuple[dict[str, str], dict[str, str]]:
    """The concrete stage of every task and every release the records hold."""

    state = _live_state(layout, task_list, releases)
    release_stages = {
        release_id: str(info.get("stage") or "")
        for release_id, info in state.release_info.items()
    }
    return dict(state.task_stages), release_stages


def _task_stage(task: dict[str, Any], stages: dict[str, str]) -> str:
    """The concrete stage a task is being worked at, or nothing when idle."""

    status = str(task.get("status") or "")
    stage = stages.get(str(task.get("id") or ""), "")
    if status not in project_resolution.ACTIVE_TASK_STATES and (
        stage not in progress.TASK_STAGE_ACTIVITY
    ):
        return ""
    return work_state.stage_words(progress.TASK, stage, status) or stage


def task_view(task: dict[str, Any], stage: str = "") -> dict[str, Any]:
    result = dict(task.get("result") or {})
    return {
        "id": task.get("id"),
        "title": task.get("title"),
        "status": task.get("status"),
        "stage": stage,
        "repo_id": task.get("repo_id") or "",
        "plan_id": task.get("plan_id") or "",
        "release_id": task.get("release_id") or "",
        "summary": str(result.get("summary") or ""),
        "requirements": [
            str(item) for item in (task.get("requirements") or []) if str(item)
        ],
        "acceptance": [
            str(item) for item in (task.get("acceptance") or []) if str(item)
        ],
        "constraints": [
            str(item) for item in (task.get("constraints") or []) if str(item)
        ],
        "spec": str(task.get("spec") or ""),
        "created_at": task.get("created_at") or "",
    }


def _answer_stream() -> bool:
    """Whether the request's own input is a stream that can carry an answer.

    A caller that hands the request a stream can answer a proposal on it. A
    request read from a terminal, or with no input at all, cannot, and keeps the
    outcome it had without a proposal.
    """

    stream = sys.stdin
    if stream is None or stream.isatty():
        return False
    try:
        mode = os.fstat(stream.fileno()).st_mode
    except (AttributeError, OSError, ValueError):
        answerable = getattr(stream, "answerable", None)
        if answerable is not None:
            return bool(answerable)
        # An input without a descriptor is a buffer the caller filled.
        return True
    return not stat.S_ISCHR(mode)


def _interrupted(
    args: Any,
    layout: ProjectLayout,
    key: str,
    actor: str,
    partial: list[str],
) -> int:
    """Report one interrupted message and keep the part already delivered."""

    partial_text = "".join(partial)
    if partial_text.strip():
        append_history(
            layout,
            "assistant",
            partial_text,
            actor,
            session=str(session_store.ledger_key(key)),
            interrupted=True,
        )
    emit(
        args,
        envelope(
            False,
            "interrupted",
            partial_text,
            "the request was interrupted",
            interrupted=True,
        ),
    )
    return 1


def say(settings: Settings, ledger: Ledger, args: Any) -> int:
    """Route one free-text message through the shared command router."""

    text = str(getattr(args, "text", "") or "").strip()
    if not text:
        text = " ".join(getattr(args, "words", None) or []).strip()
    marker = "\nEarlier turns of this conversation, in order:"
    if marker in text:
        # The client embeds the history it already sent; the engine keeps
        # the one continuous stream, so only the new message is recorded.
        text = text.split(marker, 1)[0].strip()
    if not text:
        return fail(
            args,
            "say",
            _say(args, "client_say_requires"),
        )
    try:
        project = target(ledger, args)
    except ProjectError as exc:
        return fail(args, "say", str(exc))
    key = session_store.set_session_project(
        ledger, getattr(args, "session", None), project["id"]
    )
    actor = str(getattr(args, "actor", "") or "local")
    layout = ProjectLayout.detect(project["workspace"])
    adapter = adapter_for(project_model_name(layout.control))
    policy = model_adapters.project_policy(settings, layout.control)
    from . import preemption

    held = not answers_supplied_locally(
        preemption.current_client()
    ) and adapter.defer(policy, settings.peak_hours)
    if held:
        pending.queue_message(
            layout, str(project["id"]), str(key), actor, text
        )
        emit(
            args,
            envelope(
                True,
                "answer",
                adapter.defer_message(
                    policy,
                    settings.peak_hours,
                    tz_name=settings.timezone,
                ),
                queued=True,
            ),
        )
        return 0
    # Only a request whose input can carry the owner's decision may propose a
    # change of the project's files; every other caller keeps its outcome.
    answer_stream = _answer_stream()
    decidable = bool(getattr(args, "json", False) and answer_stream)
    agent = None
    client = preemption.current_client() or preemption.wrap_model_client(
        build_model_client(settings.home, log=_log)
    )
    # A named request served by the daemon can be interrupted by its client.
    ticket = api_requests.current_request()
    partial: list[str] = []
    if client is not None:
        agent = ProjectAgent(settings, ledger, client)
        agent.change_proposals = decidable
        if decidable:
            # The caller reads this request as a stream, so the work it does
            # is reported to it as it happens, not only in the closing answer.
            agent.on_step = StepEvents()
        if ticket is not None and ticket.interruptible:
            agent.should_stop = ticket.stop.is_set
            # Per-piece answer text is reported only to a JSON caller whose
            # answer input is answerable; other callers keep one closing
            # outcome.
            streaming = bool(
                getattr(args, "json", False)
                and (answer_stream or ticket.answerable)
            )

            def _on_text(piece: str, live: bool) -> None:
                partial.append(piece)
                if not streaming:
                    return
                try:
                    print(
                        json.dumps(
                            {
                                "kind": "text",
                                "text": piece,
                                "live": bool(live),
                                "project": str(project["id"]),
                            },
                            ensure_ascii=False,
                        ),
                        flush=True,
                    )
                except Exception:  # noqa: BLE001 - a reader never stops work
                    return

            agent.on_text = _on_text
    router = CommandRouter(
        settings,
        ledger,
        daemon_enabled=True,
        agent=agent,
        keep_when_running=False,
    )
    watcher: _ReleaseStageWatcher | None = None
    if decidable and agent is not None:
        report = getattr(agent, "_step_taken", None)
        if callable(report):
            try:
                watcher = _ReleaseStageWatcher(layout, report)
                watcher.start()
            except Exception:  # noqa: BLE001 - observation never stops work
                watcher = None
    try:
        outcome = handle_outcome(
            router, session_store.ledger_key(key), text, actor
        )
    except RequestInterrupted:
        return _interrupted(args, layout, key, actor, partial)
    except Exception as exc:  # noqa: BLE001 - one bad turn must not crash
        return fail(args, "say", str(exc))
    finally:
        if watcher is not None:
            watcher.stop()
            watcher.join()
    if outcome.kind == "file_changes" and decidable:
        try:
            return settle_changes(args, project, key, outcome)
        except RequestInterrupted:
            return _interrupted(args, layout, key, actor, partial)
    payload = dict(outcome.payload)
    if payload.get("task") is not None:
        payload["task"] = task_view(payload["task"])
        payload["task_id"] = payload["task"].get("id")
    emit(args, envelope(True, outcome.kind, outcome.text, **payload))
    return 0


def _proposal_event(proposal: Any) -> dict[str, Any]:
    """One proposed change, as the event the client shows and decides on."""

    view = proposal.view()
    return {
        "kind": "proposal",
        "id": proposal.id,
        "files": view["files"],
        "files_count": view["files_count"],
        "added_lines": view["added_lines"],
        "removed_lines": view["removed_lines"],
    }


def _decision(proposal: str) -> str:
    """The owner's decision on one proposed change, from the request's input.

    The client answers on the input of the request that showed the proposal,
    one JSON object per line. An input that carries no answer — a closed input,
    or a caller that cannot answer — leaves the proposal undecided.
    """

    stream = sys.stdin
    if stream is None or stream.isatty():
        return ""
    try:
        line = stream.readline()
    except (OSError, ValueError):
        return ""
    try:
        item = json.loads(str(line or "").strip() or "{}")
    except json.JSONDecodeError:
        return ""
    if not isinstance(item, dict):
        return ""
    decision = str(item.get("decision") or "").strip().lower()
    named = str(item.get("proposal") or "").strip()
    if decision not in {"accept", "reject"}:
        return ""
    if named and named != proposal:
        return ""
    return decision


def settle_changes(
    args: Any, project: dict[str, Any], key: str, outcome: Any
) -> int:
    """Show each change one request proposes and apply the decision taken on it.

    A request of the client is open while the engine works: the proposed change
    is reported on that request before any of it is written, and the owner's
    decision arrives on the same request's input. A request whose input carries
    no answer changes no file.
    """

    from . import preemption

    preemption.check_interrupted()
    layout = ProjectLayout.detect(project["workspace"])
    try:
        proposals = create_proposals(
            layout,
            session_store.ledger_key(key),
            "say",
            str(outcome.payload.get("repo") or ""),
            list(outcome.payload.get("changes") or []),
            lang=_lang(args),
        )
    except ChangeError as exc:
        return fail(args, "proposal", str(exc))
    decided: list[dict[str, Any]] = []
    text = outcome.text
    files = 0
    for proposal in proposals:
        write(_proposal_event(proposal))
        sys.stdout.flush()
        decision = _decision(proposal.id)
        preemption.check_interrupted()
        decided.append(
            {"proposal": proposal.id, "decision": decision or "undecided"}
        )
        paths = ", ".join(proposal.paths)
        files = len(proposal.files)
        if decision == "accept":
            result = apply_proposal(layout, proposal)
            if result["stale"]:
                text = _say(
                    args, "proposal_stale", paths=", ".join(result["stale"])
                )
            elif result["failures"]:
                text = _say(
                    args,
                    "proposal_failed",
                    error=result["failures"][0]["error"],
                    state=", ".join(
                        "%s: %s" % (item["path"], item["state"])
                        for item in result["files"]
                    ),
                )
            else:
                text = _say(
                    args, "proposal_applied", files=len(result["applied"]), paths=paths
                )
        elif decision == "reject":
            text = _say(args, "proposal_rejected", files=files)
        else:
            text = _say(args, "proposal_undecided", files=files, paths=paths)
    emit(
        args,
        envelope(True, "answer", text, proposal=decided, files=files),
    )
    return 0


def _live_command(line: str) -> tuple[str, str]:
    """One caller line: a JSON control object, or plain message text."""

    try:
        item = json.loads(line)
    except json.JSONDecodeError:
        return "send", line
    if not isinstance(item, dict):
        return "send", line
    action = str(item.get("action") or "send").strip().lower()
    if action == "interrupt":
        return "interrupt", str(item.get("request") or "").strip()
    if action == "close":
        return "close", ""
    if action in {"accept", "reject"}:
        return action, str(item.get("proposal") or "").strip()
    # A message is kept exactly as the caller sent it, line breaks included.
    return "send", str(item.get("text") or "")


def _read_live_input(session: LiveSession) -> None:
    """Read the caller's lines on stdin while the session streams events."""

    def read() -> None:
        try:
            for line in sys.stdin:
                text = line.rstrip("\r\n")
                if not text.strip():
                    continue
                action, payload = _live_command(text)
                if action == "close":
                    return
                if action == "interrupt":
                    session.interrupt(payload)
                elif action in {"accept", "reject"}:
                    session.decide(payload, accepted=action == "accept")
                elif payload:
                    session.send(payload)
        except (LiveSessionError, OSError, ValueError):
            return
        finally:
            session.close()

    threading.Thread(
        target=read, name="forgel-live-input", daemon=True
    ).start()


def live(settings: Settings, ledger: Ledger, args: Any) -> int:
    """Stream one session's work as ordered JSON events.

    The stream is opened for exactly one project when the caller names one, or
    for every project when it names none. Every event states the project it
    belongs to. A project that does not exist is reported as an error and no
    event is written.

    The caller writes one JSON object per line on stdin — ``send`` with
    ``text``, ``accept`` or ``reject`` with ``proposal``, ``interrupt`` and
    ``close``; a line that is not a JSON object is a message — and reads one
    JSON event per line on stdout, in the order the work happened, until the
    session ends. A ``text`` event carries ``live``: ``True`` for the answer's
    own text while it is written, ``False`` for an answer that could only be
    obtained whole. A request whose answer would change files raises one
    ``proposal`` per change and reports ``awaiting_confirmation`` until every
    change of it is decided; each ``decision`` event states what one decision
    did, and the request's final outcome names each change. A message sent while
    a change awaits its decision is answered after the decisions are taken.

    A session opened for one project also follows that project's work with
    ``--progress``: an ``activity`` event reports one actual action of a model
    role or the runtime as it happens, with its actor, stage, action and state;
    an ``activity_progress`` event keeps reporting an action that is still
    running; a ``progress`` event names the task or release, the status or
    stage it entered and what it is doing there; and an ``idle`` event says
    that nothing runs. A session opened for every project always follows the
    work of all of them: its events state the project of each work, and its
    ``idle`` event states that nothing runs for any project.
    """

    token = str(getattr(args, "project_id", "") or "").strip()
    try:
        session = open_session(
            settings,
            ledger,
            token,
            session=session_store.session_key(
                getattr(args, "session", None)
            ),
            actor=str(getattr(args, "actor", "") or "owner"),
            progress=bool(getattr(args, "progress", False)),
        )
    except (ProjectError, LiveSessionError) as exc:
        print(_say(args, "cli_error", error=str(exc)), file=sys.stderr)
        write(envelope(False, "live", "", str(exc)))
        return 1
    _read_live_input(session)
    for event in session.events():
        print(json.dumps(event, ensure_ascii=False), flush=True)
    return 0


def projects_text(
    items: list[dict[str, Any]], lang: str = "en"
) -> str:
    if not items:
        return _t(lang, "client_no_projects")
    lines = [
        _t(lang, "client_projects_header", count=len(items))
    ]
    for item in items:
        marker = "*" if item["selected"] else " "
        lines.append(
            _t(
                lang,
                "client_project_entry",
                marker=marker,
                id=item["id"],
                name=item["name"],
                generation=item["generation"],
                state=item["state"],
            )
        )
    return "\n".join(lines)


def projects(settings: Settings, ledger: Ledger, args: Any) -> int:
    key = session_store.session_key(getattr(args, "session", None))
    selected = session_store.get_session_project(ledger, key)
    items = [
        {
            "id": project["id"],
            "name": project["name"],
            "generation": ledger.current_generation(project["id"]),
            "state": project_state(ledger, project),
            "selected": project["id"] == selected,
        }
        for project in ledger.list_projects()
    ]
    emit(
        args,
        envelope(
            True, "projects", projects_text(items, _lang(args)), session=key, projects=items
        ),
    )
    return 0


def use(settings: Settings, ledger: Ledger, args: Any) -> int:
    try:
        project = resolve_project(ledger, str(args.project_id or ""))
    except ProjectError as exc:
        return fail(args, "use", str(exc))
    key = session_store.set_session_project(
        ledger, getattr(args, "session", None), project["id"]
    )
    emit(
        args,
        envelope(
            True,
            "use",
            _say(
                args,
                "client_use_selected",
                name=project["name"],
                project=project["id"],
                session=key,
            ),
            session=key,
            project=project_ref(project),
        ),
    )
    return 0


def session(settings: Settings, ledger: Ledger, args: Any) -> int:
    """Read the session, or set its active project when one is given.

    ``--release`` releases the project chosen for the session: the session then
    reports plainly that it has none, and its choice stays released until a
    later command records one.
    """

    token = str(getattr(args, "project_id", "") or "").strip()
    if getattr(args, "release", False):
        key = session_store.clear_session_project(
            ledger, getattr(args, "session", None)
        )
    elif token:
        try:
            project = resolve_project(ledger, token)
        except ProjectError as exc:
            return fail(args, "session", str(exc))
        key = session_store.set_session_project(
            ledger, getattr(args, "session", None), project["id"]
        )
    else:
        key = session_store.session_key(getattr(args, "session", None))
    view = session_store.session_view(ledger, key)
    record = (
        {"id": view["project"], "name": view["name"]}
        if view["project"]
        else None
    )
    if record is not None:
        text = _say(
            args,
            "client_session_selects",
            session=key,
            name=record["name"],
            project=record["id"],
        )
    else:
        text = _say(
            args, "client_session_none", session=key
        )
    questions: list[dict[str, Any]] = []
    if record is not None:
        chosen = ledger.get_project(record["id"])
        if chosen is not None:
            questions = [
                item.payload()
                for item in question_store.pending(
                    ProjectLayout.detect(chosen["workspace"])
                )
            ]
    emit(
        args,
        envelope(
            True,
            "session",
            text,
            session=key,
            project=record,
            questions=questions,
        ),
    )
    return 0


def active(settings: Settings, ledger: Ledger, args: Any) -> int:
    """Report the project holding the engine's active work, or none."""

    project = project_resolution.active_project(ledger)
    record = project_ref(project) if project is not None else None
    if record is None:
        text = _say(args, "client_active_none")
    else:
        text = _say(
            args,
            "client_active_project",
            name=record["name"],
            project=record["id"],
        )
    emit(args, envelope(True, "active", text, project=record))
    return 0


def project_for(settings: Settings, ledger: Ledger, args: Any) -> int:
    """Report the project that owns the asked folder, or none."""

    folder = str(getattr(args, "folder", "") or "")
    try:
        project = project_resolution.project_for_folder(ledger, folder)
    except project_resolution.FolderError as exc:
        return fail(args, "project_for", str(exc))
    record = project_ref(project) if project is not None else None
    if record is None:
        text = _say(args, "client_project_for_none", folder=folder)
    else:
        text = _say(
            args,
            "client_project_for",
            folder=folder,
            name=record["name"],
            project=record["id"],
        )
    emit(
        args,
        envelope(True, "project_for", text, folder=folder, project=record),
    )
    return 0


def history(settings: Settings, ledger: Ledger, args: Any) -> int:
    key = session_store.session_key(getattr(args, "session", None))
    view = session_store.session_view(ledger, key)
    limit = max(1, int(getattr(args, "limit", 20) or 20))
    items = session_store.conversation(ledger, key, limit=limit)
    record = (
        {"id": view["project"], "name": view["name"]}
        if view["project"]
        else None
    )
    project = (
        record["id"] if record else _say(args, "client_no_project_word")
    )
    emit(
        args,
        envelope(
            True,
            "history",
            _say(
                args,
                "client_history",
                session=key,
                count=len(items),
                project=project,
            ),
            session=key,
            project=record,
            history=items,
        ),
    )
    return 0


def tasks(settings: Settings, ledger: Ledger, args: Any) -> int:
    """List the task queue of one project."""

    try:
        project = target(ledger, args)
    except ProjectError as exc:
        return fail(args, "tasks", str(exc))
    layout = ProjectLayout.detect(project["workspace"])
    listed = task_store.listed_tasks(layout)
    stages, _release_stages = _concrete_stages(
        layout, listed, release_train.list_releases(layout)
    )
    items = [task_view(task, _task_stage(task, stages)) for task in listed]
    if items:
        lines = [
            _say(args, "client_tasks_header", count=len(items))
        ]
        for item in items:
            lines.append(
                f"{item['id']}  "
                f"{_status_name(args, item['status'])}  "
                f"{item['title']}"
            )
            if item["summary"]:
                lines.append(f"  {item['summary']}")
        text = "\n".join(lines)
    else:
        text = _say(args, "client_tasks_none")
    emit(
        args,
        envelope(
            True, "tasks", text, project=project_ref(project), tasks=items
        ),
    )
    return 0


def _question_text(args: Any, item: dict[str, Any]) -> str:
    """One question and its options, for a person reading the answer."""

    lines = [str(item.get("prompt") or "")]
    if item.get("multi_select"):
        lines.append("   " + _say(args, "client_question_multi"))
    for index, option in enumerate(item.get("options") or []):
        label = f"{chr(97 + index)}) {option.get('label', '')}"
        description = str(option.get("description") or "").strip()
        if description:
            label += " — " + description
        lines.append("   " + label)
    lines.append("   " + _say(args, "client_question_free_text"))
    return "\n".join(lines)


def questions(settings: Settings, ledger: Ledger, args: Any) -> int:
    """The decisions the agents wait for the owner to make, oldest first."""

    try:
        project = target(ledger, args)
    except ProjectError as exc:
        return fail(args, "questions", str(exc))
    layout = ProjectLayout.detect(project["workspace"])
    items = [
        question.payload()
        for question in question_store.pending(layout)
    ]
    if items:
        lines = [_say(args, "client_questions_header", count=len(items))]
        for number, item in enumerate(items, 1):
            lines.append(
                f"{number}. " + _question_text(args, item)
            )
            lines.append(f"   [{item['id']}]")
        text = "\n".join(lines)
    else:
        text = _say(args, "client_questions_none")
    emit(
        args,
        envelope(
            True,
            "questions",
            text,
            project=project_ref(project),
            questions=items,
        ),
    )
    return 0


def answer(settings: Settings, ledger: Ledger, args: Any) -> int:
    """Record the owner's answer to one pending question."""

    try:
        project = target(ledger, args)
    except ProjectError as exc:
        return fail(args, "answer", str(exc))
    layout = ProjectLayout.detect(project["workspace"])
    question_id = str(getattr(args, "question_id", "") or "").strip()
    actor = str(getattr(args, "actor", "") or "owner")
    options = list(getattr(args, "option", None) or [])
    text = str(getattr(args, "text", "") or "")
    try:
        if getattr(args, "decline", False):
            item = question_store.decline(layout, question_id, actor)
        else:
            item = question_store.answer(
                layout, question_id, options, text, actor
            )
    except question_store.QuestionNotFound as exc:
        return fail(args, "answer", str(exc))
    except question_store.AnswerError as exc:
        # The question stays open: hand it back so the owner is asked again.
        try:
            open_question = question_store.get(layout, question_id)
        except question_store.QuestionNotFound:
            return fail(args, "answer", str(exc))
        emit(
            args,
            envelope(
                False,
                "answer",
                str(exc),
                str(exc),
                project=project_ref(project),
                question=open_question.payload(),
            ),
        )
        return 1
    emit(
        args,
        envelope(
            True,
            "answer",
            _say(args, "client_answer_recorded", question=item.id),
            project=project_ref(project),
            question=item.payload(),
            decision=question_store.decision(item),
        ),
    )
    return 0


def _finish_task(
    args: Any,
    project: dict[str, Any],
    layout: ProjectLayout,
    updated: dict[str, Any],
    text: str,
) -> int:
    stages, _release_stages = _concrete_stages(
        layout, task_store.list_tasks(layout), release_train.list_releases(layout)
    )
    emit(
        args,
        envelope(
            True,
            "task",
            text,
            project=project_ref(project),
            task=task_view(updated, _task_stage(updated, stages)),
        ),
    )
    return 0


def task(settings: Settings, ledger: Ledger, args: Any) -> int:
    """Accept, reject, retry, cancel or queue a task."""

    try:
        project = target(ledger, args)
    except ProjectError as exc:
        return fail(args, "task", str(exc))
    layout = ProjectLayout.detect(project["workspace"])
    action = str(args.action)
    if action == "add":
        try:
            created = task_store.create_task(
                layout,
                title=args.title,
                requirements=args.require,
                acceptance=args.accept,
                constraints=args.constraint,
                repo_id=args.repo,
                test_command=(
                    args.test_command.split() if args.test_command else []
                ),
            )
        except ValueError as exc:
            return fail(args, "task", str(exc))
        task_store.commit_task(
            layout, created["id"], f"Add task {created['id']}"
        )
        return _finish_task(
            args,
            project,
            layout,
            created,
            _say(args, "client_queued", task=created["id"]),
        )
    task_id = str(getattr(args, "task_id", "") or "").strip()
    if not task_id:
        return fail(
            args,
            "task",
            _say(args, "client_task_requires", action=action),
        )
    if action in {"accept", "reject"}:
        from .task_review import confirm_complete

        stored = task_store.get_task(layout, task_id)
        if stored is None:
            return fail(
                args,
                "task",
                _say(args, "client_unknown_task", task=task_id),
            )
        actor = str(getattr(args, "actor", "") or "owner")
        notes = str(getattr(args, "notes", "") or "").strip()
        try:
            if action == "accept":
                updated = confirm_complete(
                    ledger,
                    project,
                    stored,
                    actor=actor,
                    notes=notes,
                )
                message = _say(
                    args, "client_task_accepted", task=updated["id"]
                )
                commit_message = (
                    f"Confirm task {updated['id']} complete"
                )
            else:
                if not notes:
                    return fail(
                        args,
                        "task",
                        _say(
                            args,
                            "client_task_reason_required",
                            task=task_id,
                        ),
                    )
                updated = task_store.rework_task(
                    layout, task_id, [notes]
                )
                message = _say(
                    args,
                    "client_task_sent_back",
                    task=updated["id"],
                    reason=notes,
                )
                commit_message = (
                    f"Send task {updated['id']} back to implementation"
                )
        except ValueError as exc:
            return fail(args, "task", str(exc))
        task_store.commit_task(layout, updated["id"], commit_message)
        return _finish_task(args, project, layout, updated, message)
    if action == "review":
        from .model import build_model_client
        from .task_review import rerun_review

        client = build_model_client(settings.home, log=_log)
        if client is None:
            return fail(
                args, "task", _say(args, "client_review_no_model")
            )
        try:
            updated = rerun_review(
                settings, ledger, project, task_id, client, _log
            )
        except ValueError as exc:
            return fail(args, "task", str(exc))
        task_store.commit_task(
            layout,
            updated["id"],
            f"Review task {updated['id']}",
        )
        return _finish_task(
            args,
            project,
            layout,
            updated,
            _say(
                args,
                "client_task_reviewed",
                task=updated["id"],
                status=_status_name(args, updated["status"]),
            ),
        )
    if action in {"retry", "cancel"}:
        try:
            updated = (
                task_store.retry_task(layout, task_id)
                if action == "retry"
                else task_store.cancel_task(layout, task_id)
            )
        except ValueError as exc:
            return fail(args, "task", str(exc))
        task_store.commit_task(
            layout,
            updated["id"],
            f"{action.capitalize()} task {updated['id']}",
        )
        verb_key = (
            "client_task_requeued"
            if action == "retry"
            else "client_task_cancelled"
        )
        return _finish_task(
            args,
            project,
            layout,
            updated,
            _say(args, verb_key, task=updated["id"]),
        )
def project_view(ledger: Ledger, project: dict[str, Any]) -> dict[str, Any]:
    project_id = project["id"]
    layout = ProjectLayout.detect(project["workspace"])
    state = ledger.checkpoint_state(project_id)
    checkpoint = state[0] if state is not None else "none"
    generation = (
        state[1] if state is not None else ledger.current_generation(project_id)
    )
    latest = task_store.latest_task(layout)
    listed = sorted(
        task_store.list_tasks(layout), key=task_store.schedule_key
    )
    stages, _release_stages = _concrete_stages(
        layout, listed, release_train.list_releases(layout)
    )
    tasks = [task_view(item, _task_stage(item, stages)) for item in listed]
    staging: dict[str, Any] | None = None
    staging_path = layout.artifact("staging.json")
    if staging_path.exists():
        try:
            data = read_json(staging_path)
        except (OSError, json.JSONDecodeError):
            data = {}
        if data:
            staging = {
                "status": data.get("status"),
                "url": data.get("url"),
            }
    approvals: dict[str, Any] = {}
    for scope in ("staging", "production"):
        approval = latest_approval(ledger, project_id, scope, generation)
        approvals[scope] = (
            {
                "decision": approval["decision"],
                "actor": approval["actor"],
                "at": approval["created_at"],
            }
            if approval is not None
            else None
        )
    return {
        "id": project_id,
        "name": project["name"],
        "layout": layout.kind,
        "recipe": project.get("recipe_id") or None,
        "generation": generation,
        "checkpoint": checkpoint,
        "state": project_state(ledger, project),
        "task": (
            task_view(latest, _task_stage(latest, stages))
            if latest is not None
            else None
        ),
        "tasks": tasks,
        "staging": staging,
        "approvals": approvals,
        "reconciliation": reconciliation_status_path(
            layout.artifact("docs/program/reconciliation.md")
        ),
        "proposals": len(summarize_proposals(layout.control)),
        "events": [
            {"stage": event["stage"], "status": event["status"]}
            for event in ledger.events(project_id, generation)[-8:]
        ],
    }


def release_view(layout: ProjectLayout) -> dict[str, Any] | None:
    """The release the engine is working on for the project, or ``None``.

    The current release is the one the engine is working on: a running release
    or the planned release the train will start. The project has none to show
    once every release is published, so nothing is named as the current one.
    """

    releases = release_train.list_releases(layout)
    state = _live_state(layout, task_store.list_tasks(layout), releases)
    for release in releases:
        status = str(release.get("status") or "")
        if status in progress.RELEASE_WORKING_STATES or status == "planned":
            release_id = str(release.get("id") or "")
            info = state.release_info.get(release_id) or {}
            stage = str(info.get("stage") or "") or status
            return {
                "id": release_id,
                "title": str(release.get("title") or ""),
                "status": status,
                "stage": work_state.stage_words(
                    progress.RELEASE, stage, status
                )
                or stage,
                "finished": info.get("finished"),
                "total": info.get("total"),
            }
    return None


def status(settings: Settings, ledger: Ledger, args: Any) -> int:
    try:
        project = target(ledger, args)
    except ProjectError as exc:
        return fail(args, "status", str(exc))
    view = project_view(ledger, project)
    release = release_view(ProjectLayout.detect(project["workspace"]))
    emit(
        args,
        envelope(
            True,
            "status",
            _say(
                args,
                "client_status_line",
                project=project["id"],
                state=view["state"],
                generation=view["generation"],
                checkpoint=view["checkpoint"],
            ),
            project=view,
            release=release,
        ),
    )
    return 0


def plan(settings: Settings, ledger: Ledger, args: Any) -> int:
    try:
        project = target(ledger, args)
    except ProjectError as exc:
        return fail(args, "plan", str(exc))
    layout = ProjectLayout.detect(project["workspace"])
    if getattr(args, "status", False):
        summary = plan_status(layout)
        if summary["status"] == "none":
            text = _say(args, "cli_no_plans")
        else:
            text = _say(
                args,
                "chat_plan_status_header",
                plan=summary["plan_id"],
                status=_plan_status_name(args, summary["status"]),
                count=len(summary["tasks"]),
            )
        emit(
            args,
            envelope(
                True,
                "plan",
                text,
                project=project_ref(project),
                plan=summary,
            ),
        )
        return 0
    goal = str(getattr(args, "goal", "") or "").strip()
    if not goal:
        return fail(
            args, "plan", _say(args, "client_plan_requires")
        )
    try:
        result = plan_project(
            settings,
            ledger,
            project,
            goal,
            max_tasks=args.max_tasks,
            dry_run=bool(getattr(args, "dry_run", False)),
            release_class=str(
                getattr(args, "release_class", "minor") or "minor"
            ),
        )
    except PlanningError as exc:
        return fail(args, "plan", str(exc))
    if getattr(result, "paused", False):
        text = str(
            getattr(result, "paused_reason", "")
            or "The plan waits for your answer."
        )
        emit(
            args,
            envelope(
                True,
                "plan",
                text,
                project=project_ref(project),
                plan={
                    "id": "",
                    "goal": getattr(result, "goal", goal),
                    "paused": True,
                    "questions": list(
                        getattr(result, "questions", []) or []
                    ),
                },
            ),
        )
        return 0
    header = _say(
        args,
        "cli_plan_header",
        plan=result.plan_id,
        count=len(result.tasks),
        dry_run=(
            _say(args, "cli_plan_dry_run_suffix")
            if result.dry_run
            else ""
        ),
    )
    statement = getattr(result, "sizing_statement", "")
    text = f"{statement}\n\n{header}" if statement else header
    emit(
        args,
        envelope(
            True,
            "plan",
            text,
            project=project_ref(project),
            plan={
                "id": result.plan_id,
                "goal": result.goal,
                "notes": result.notes,
                "dry_run": result.dry_run,
                "artifact": result.artifact,
                "tasks": [
                    {
                        "title": item.get("title"),
                        "repo_id": item.get("repo_id") or "",
                        "task_id": item.get("task_id") or "",
                    }
                    for item in result.tasks
                ],
            },
        ),
    )
    return 0


def pause(settings: Settings, ledger: Ledger, args: Any) -> int:
    set_paused(settings.home, True)
    emit(
        args,
        envelope(
            True, "control", _say(args, "cli_daemon_paused"), paused=True
        ),
    )
    return 0


def resume(settings: Settings, ledger: Ledger, args: Any) -> int:
    """Continue the picked project's session, or resume the daemon alone.

    A resume that follows a project picked through the client carries that
    project: the same session is continued for it, with its earlier
    conversation, instead of a fresh session or another project's session. A
    project that cannot be resolved is reported with its reason, and the picked
    project stays selected for the next request.
    """

    token = str(getattr(args, "project_id", "") or "").strip()
    if not token:
        token = (
            session_store.get_session_project(
                ledger, getattr(args, "session", None)
            )
            or ""
        )
    project = None
    key = session_store.session_key(getattr(args, "session", None))
    if token:
        try:
            project = resolve_project(ledger, token)
        except ProjectError as exc:
            return fail(
                args,
                "resume",
                _say(args, "cli_resume_failed", error=exc),
            )
    try:
        set_paused(settings.home, False)
    except OSError as exc:
        return fail(
            args,
            "resume",
            _say(args, "cli_resume_failed", error=exc),
        )
    payload: dict[str, Any] = {"paused": False, "session": key}
    text = _say(args, "cli_daemon_resumed")
    if project is not None:
        # The picked project's own session row keeps the earlier conversation;
        # nothing new is created and no other project's session is used.
        key = session_store.set_session_project(
            ledger, getattr(args, "session", None), project["id"]
        )
        payload["session"] = key
        payload["project"] = project_ref(project)
        text = _say(
            args,
            "cli_daemon_resumed_project",
            project=project["name"],
        )
    emit(args, envelope(True, "control", text, **payload))
    return 0


def _daemon_lifecycle_conflict(args: Any) -> int:
    message = _say(args, "client_daemon_lifecycle_conflict")
    print(_say(args, "cli_error", error=message), file=sys.stderr)
    if getattr(args, "json", False):
        write(envelope(False, "daemon", message, message))
    return 1


def _worker_engine(pid: int) -> str:
    """The engine copy the running background worker executes from."""

    if pid <= 0:
        return ""
    try:
        from .daemon import _process_tokens

        tokens = _process_tokens(pid)
    except Exception:  # noqa: BLE001 - identity is reported when it is known
        tokens = []
    for token in tokens:
        path = Path(str(token))
        if path.name.lower() == "forgel-launcher.py":
            parent = path.parent
            if (parent / "src" / "forgel").is_dir() or (
                parent / "pyproject.toml"
            ).is_file():
                return str(parent)
    try:
        import forgel

        package = Path(forgel.__file__).resolve().parents[1]
    except Exception:  # noqa: BLE001 - an unknown copy stays unnamed
        return ""
    if package.name == "src" and (package.parent / "pyproject.toml").is_file():
        return str(package.parent)
    return str(package)


def _daemon_state(settings: Settings, ledger: Ledger, args: Any) -> int:
    try:
        info = daemon_status(settings, ledger)
    except Exception as exc:  # noqa: BLE001 - report the failure as a result
        message = _say(args, "client_daemon_status_failed", error=exc)
        print(_say(args, "cli_error", error=message), file=sys.stderr)
        if getattr(args, "json", False):
            write(
                envelope(
                    False,
                    "daemon",
                    message,
                    str(exc),
                    operation="status",
                    running=False,
                    pid=0,
                    host="",
                    version="",
                    engine="",
                )
            )
        return 1
    running = bool(info.get("running"))
    version = str(info.get("version") or "")
    pid = int(info.get("pid") or 0)
    host = str(info.get("host") or "")
    engine = str(info.get("engine") or "")
    network_access = bool(info.get("network_access"))
    if running and not engine:
        engine = _worker_engine(pid)
    network = _say(
        args,
        "client_daemon_network_access_enabled"
        if network_access
        else "client_daemon_network_access_disabled",
    )
    if running:
        key = (
            "client_daemon_status_running"
            if version
            else "client_daemon_status_running_unknown"
        )
    else:
        key = "client_daemon_status_stopped"
    text = _say(args, key, pid=pid, version=version, network=network)
    emit(
        args,
        envelope(
            True,
            "daemon",
            text,
            operation="status",
            running=running,
            pid=pid,
            host=host,
            version=version,
            engine=engine,
            network_access=network_access,
        ),
    )
    return 0


def _daemon_stop(settings: Settings, ledger: Ledger, args: Any) -> int:
    try:
        outcome = stop_daemon(settings, ledger)
    except Exception as exc:  # noqa: BLE001 - report the failure as a result
        message = _say(args, "client_daemon_stop_failed", error=exc)
        print(_say(args, "cli_error", error=message), file=sys.stderr)
        if getattr(args, "json", False):
            write(
                envelope(
                    False,
                    "daemon",
                    message,
                    str(exc),
                    operation="stop",
                    running=True,
                    stopped=False,
                    pid=0,
                    host="",
                    version="",
                )
            )
        return 1
    ok = bool(outcome.get("ok"))
    stopped = bool(outcome.get("stopped"))
    pid = int(outcome.get("pid") or 0)
    host = str(outcome.get("host") or "")
    version = str(outcome.get("version") or "")
    reason = str(outcome.get("reason") or "")
    if not ok:
        text = _say(args, "client_daemon_stop_failed", error=reason)
        print(_say(args, "cli_error", error=reason), file=sys.stderr)
        if getattr(args, "json", False):
            write(
                envelope(
                    False,
                    "daemon",
                    text,
                    reason,
                    operation="stop",
                    running=bool(outcome.get("running")),
                    stopped=False,
                    pid=pid,
                    host=host,
                    version=version,
                )
            )
        return 1
    key = (
        "client_daemon_stopped" if stopped else "client_daemon_nothing_to_stop"
    )
    text = _say(args, key, pid=pid)
    emit(
        args,
        envelope(
            True,
            "daemon",
            text,
            operation="stop",
            running=False,
            stopped=stopped,
            pid=pid,
            host=host,
            version=version,
        ),
    )
    return 0


def daemon(settings: Settings, ledger: Ledger, args: Any) -> int:
    status = bool(getattr(args, "status", False))
    stop = bool(getattr(args, "stop", False))
    ensure = bool(getattr(args, "ensure", False))
    if status or stop:
        if sum((status, stop, ensure)) > 1:
            return _daemon_lifecycle_conflict(args)
        if status:
            return _daemon_state(settings, ledger, args)
        return _daemon_stop(settings, ledger, args)
    if ensure:
        info = ensure_daemon(settings, ledger, _log)
        running = bool(info.get("running"))
        key = "client_daemon_running" if not info.get("started") else "client_daemon_started"
        if not running:
            key = "client_daemon_failed"
        emit(
            args,
            envelope(
                running,
                "daemon",
                _say(
                    args,
                    key,
                    pid=info.get("pid") or "",
                    log=info.get("log") or "",
                ),
                running=running,
                started=bool(info.get("started")),
                pid=info.get("pid") or 0,
                log=info.get("log") or "",
            ),
        )
        return 0 if running else 1
    daemon_stream = sys.stderr
    cycles = run_daemon(
        settings,
        ledger,
        interval=args.interval,
        once=args.once,
        max_cycles=args.max_cycles,
        log=lambda message: print(
            message, file=daemon_stream, flush=True
        ),
    )
    emit(
        args,
        envelope(
            True,
            "daemon",
            _say(args, "client_daemon_ran", count=cycles),
            cycles=cycles,
            paused=is_paused(settings.home),
        ),
    )
    return 0
