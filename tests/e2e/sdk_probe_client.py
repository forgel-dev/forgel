#!/usr/bin/env python3
"""The driving client of the SDK end-to-end scenario.

This program is a separate process whose only path to the daemon is the SDK:
it imports only the Python standard library and the ``sdk`` package from the
project's separate SDK repository. It never imports the engine, never reads
the engine's state files and never calls the engine's command line. Every
connection, operation, stream, question, interruption and protocol version
request goes through ``sdk``.

It reads one JSON configuration file and writes one JSON observation file.
The observations contain only what the SDK returned; no access token or local
credential is ever written to them.
"""

from __future__ import annotations

import json
import os
import sys
import threading
import traceback
from collections.abc import Mapping
from pathlib import Path
from typing import Any

import sdk

_CHECKPOINT: dict[str, Any] = {"path": None, "out": None}


def _write_json(path: Path, data: Mapping[str, Any]) -> None:
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(
        json.dumps(data, ensure_ascii=False, default=str, indent=2),
        encoding="utf-8",
    )
    try:
        os.chmod(temporary, 0o600)
    except OSError:
        pass
    os.replace(temporary, path)


def _checkpoint() -> None:
    """Keep the observations made so far, so a timed-out run still reports."""

    path = _CHECKPOINT.get("path")
    out = _CHECKPOINT.get("out")
    if isinstance(path, Path) and isinstance(out, dict):
        try:
            out["engine_modules"] = sorted(
                name
                for name in sys.modules
                if name == "forgel" or name.startswith("forgel.")
            )
            _write_json(path, out)
        except OSError:
            pass


def _category(error: BaseException) -> str:
    category = getattr(error, "category", None)
    if category is None:
        return ""
    return str(getattr(category, "value", category))


def _sdk_info() -> dict[str, Any]:
    file_name = str(getattr(sdk, "__file__", "") or "")
    return {
        "version": str(getattr(sdk, "__version__", "")),
        "file": str(Path(file_name).resolve()) if file_name else "",
        "api_version": sdk.API_VERSION,
        "supported_api_versions": list(sdk.SUPPORTED_API_VERSIONS),
        "operations": sorted(sdk.OPERATIONS),
        "common_result_fields": list(sdk.COMMON_RESULT_FIELDS),
    }


def _summarize_result(result: Any) -> dict[str, Any]:
    data = result.to_dict()
    return {
        "structured": isinstance(result, sdk.OperationResult),
        "operation_name": str(getattr(result, "operation_name", "")),
        "ok": result.ok is True,
        "kind": result.kind,
        "text": result.text,
        "error": result.error,
        "fields": sorted(data),
        "result": data,
    }


def _summarize_error(error: BaseException) -> dict[str, Any]:
    details = getattr(error, "details", None)
    summary: dict[str, Any] = {
        "raised": True,
        "class": type(error).__name__,
        "code": str(getattr(error, "code", "") or ""),
        "message": str(getattr(error, "message", "") or str(error)),
        "category": _category(error),
        "operation": getattr(error, "operation", None),
        "details": dict(details) if isinstance(details, Mapping) else {},
        "has_result": getattr(error, "result", None) is not None,
    }
    result = getattr(error, "result", None)
    if isinstance(result, sdk.OperationResult):
        summary["result"] = result.to_dict()
    if isinstance(error, sdk.VersionMismatchError):
        summary["client_version"] = error.client_version
        summary["supported_versions"] = list(error.supported_versions)
        summary["incompatibility_text"] = error.incompatibility_text()
    if isinstance(error, sdk.DaemonRefusedFailure):
        summary["daemon_code"] = str(error.code)
    return summary


def _connection_info(connection: Any) -> dict[str, Any]:
    return {
        "mode": str(connection.mode),
        "is_remote": bool(connection.is_remote),
        "base_url": str(connection.base_url),
        "engine_home": (
            str(connection.engine_home)
            if connection.engine_home is not None
            else None
        ),
        "instance": str(connection.instance),
        "api_version": connection.api_version,
    }


def _invoke(
    out: dict[str, Any],
    operation: str,
    action: Any,
    *,
    store: bool = True,
) -> tuple[Any, dict[str, Any]]:
    try:
        result = action()
    except Exception as error:  # noqa: BLE001 - reported as an observation
        summary = _summarize_error(error)
        out["calls"].append(
            {"operation": operation, "ok": False, "error": summary}
        )
        _checkpoint()
        return None, summary
    summary = _summarize_result(result)
    out["calls"].append(
        {
            "operation": operation,
            "ok": summary["ok"],
            "kind": summary["kind"],
            "operation_name": summary["operation_name"],
        }
    )
    if store and summary["ok"] and summary["structured"]:
        out["operations"][operation] = summary
    _checkpoint()
    return result, summary


def _snapshot_summary(state: Any) -> dict[str, Any]:
    data = state.to_dict()
    tasks = data.get("tasks")
    releases = data.get("releases")
    task_items = tasks if isinstance(tasks, list) else []
    release_items = releases if isinstance(releases, list) else []
    return {
        "project": state.project,
        "work": data.get("work"),
        "tasks_is_list": isinstance(tasks, list),
        "releases_is_list": isinstance(releases, list),
        "tasks_count": len(task_items),
        "task_titles": [
            str(item.get("title") or "")
            for item in task_items
            if isinstance(item, Mapping)
        ],
        "releases_count": len(release_items),
        "has_work_field": "work" in data,
        "to_dict_keys": sorted(data),
    }


def _ack_summary(ack: Any) -> dict[str, Any]:
    data = ack.to_dict()
    return {
        "project": ack.project,
        "all_projects": bool(ack.all_projects),
        "type": str(data.get("type") or ""),
        "operation": str(data.get("operation") or ""),
        "api_version": data.get("api_version"),
    }


def _event_summary(event: Any) -> dict[str, Any]:
    data = event.to_dict()
    return {
        "kind": event.kind,
        "project": event.project,
        "release": event.release,
        "task": event.task,
        "stage": event.stage,
        "actor": data.get("actor"),
        "action": data.get("action"),
        "target": data.get("target"),
        "state": data.get("state"),
        "id": data.get("id"),
    }


def _exercise_question(
    out: dict[str, Any],
    client: Any,
    config: Mapping[str, Any],
    key: str,
) -> dict[str, Any]:
    spec = config["questions"][key]
    project = config[spec["project"]]
    observation: dict[str, Any] = {"project": project["id"]}
    _plan_result, attempt = _invoke(
        out,
        "plan",
        lambda: client.plan(
            project=project["id"], goal=spec["goal"], dry_run=True
        ),
        store=False,
    )
    observation["plan_attempt"] = attempt
    listing, listing_summary = _invoke(
        out,
        "questions",
        lambda: client.questions(project=project["id"]),
    )
    items: list[Any] = []
    if isinstance(listing, sdk.OperationResult):
        raw = listing.get("questions")
        items = raw if isinstance(raw, list) else []
    question = items[0] if items else {}
    observation["questions"] = {
        "ok": listing_summary.get("ok"),
        "kind": listing_summary.get("kind"),
        "count": len(items),
        "prompt": str(question.get("prompt") or ""),
        "options": [
            option.get("label")
            for option in (question.get("options") or [])
            if isinstance(option, Mapping)
        ],
        "multi_select": question.get("multi_select"),
        "free_text": question.get("free_text"),
        "status": str(question.get("status") or ""),
        "project_matches": (
            isinstance(question.get("project"), Mapping)
            and str((question.get("project") or {}).get("id") or "")
            == project["id"]
        ),
        "names_question_in_attempt": bool(
            str(question.get("prompt") or "")
            and str(question.get("prompt") or "")
            in str(attempt.get("message") or "")
        ),
    }
    question_id = str(question.get("id") or "")
    answer_arguments = dict(spec.get("answer") or {})
    answer_result, answer_summary = _invoke(
        out,
        "answer",
        lambda: client.answer(
            project=project["id"],
            question_id=question_id,
            **answer_arguments,
        ),
    )
    decision: dict[str, Any] = {}
    recorded: dict[str, Any] = {}
    if isinstance(answer_result, sdk.OperationResult):
        raw_decision = answer_result.get("decision")
        raw_recorded = answer_result.get("question")
        decision = raw_decision if isinstance(raw_decision, Mapping) else {}
        recorded = raw_recorded if isinstance(raw_recorded, Mapping) else {}
    observation["answer"] = {
        "call": answer_summary,
        "question_status": str(recorded.get("status") or ""),
        "choices": [
            item.get("label")
            for item in (decision.get("choices") or [])
            if isinstance(item, Mapping)
        ],
        "text": str(decision.get("text") or ""),
        "own_text": bool(decision.get("own_text")),
        "declined": bool(decision.get("declined")),
    }
    _after, after_summary = _invoke(
        out,
        "questions",
        lambda: client.questions(project=project["id"]),
        store=False,
    )
    after_items: list[Any] = []
    after_result = _after
    if isinstance(after_result, sdk.OperationResult):
        raw_after = after_result.get("questions")
        after_items = raw_after if isinstance(raw_after, list) else []
    observation["questions_after"] = {
        "ok": after_summary.get("ok"),
        "count": len(after_items),
    }
    continuation, continuation_summary = _invoke(
        out,
        "plan",
        lambda: client.plan(project=project["id"], goal=spec["goal"]),
    )
    plan_payload: Mapping[str, Any] = {}
    if isinstance(continuation, sdk.OperationResult):
        raw_plan = continuation.get("plan")
        plan_payload = raw_plan if isinstance(raw_plan, Mapping) else {}
    plan_tasks = plan_payload.get("tasks")
    observation["continuation"] = {
        "call": continuation_summary,
        "has_plan_id": bool(str(plan_payload.get("id") or "")),
        "paused": plan_payload.get("paused"),
        "tasks_count": len(plan_tasks) if isinstance(plan_tasks, list) else -1,
    }
    return observation


def _exercise_live(
    out: dict[str, Any],
    client: Any,
    connection: Any,
    config: Mapping[str, Any],
) -> dict[str, Any]:
    alpha = config["alpha"]
    live = config["live"]
    signal_path = Path(live["signal"])
    observation: dict[str, Any] = {}
    state = {
        "partial_seen": False,
        "partial_before_result": False,
        "event_running": False,
        "event_before_result": False,
        "say_done": False,
    }
    events = {
        "ack": threading.Event(),
        "snapshot": threading.Event(),
        "partial": threading.Event(),
        "work_running": threading.Event(),
        "say_done": threading.Event(),
    }

    # First subscription: live events while the message is handled.
    stream1 = client.work_events(project=alpha["id"])
    sub1: dict[str, Any] = {
        "ack": {},
        "snapshot": {},
        "events": [],
        "order": [],
        "error": "",
        "stopped": False,
    }
    stop1 = threading.Event()

    def consume1() -> None:
        try:
            for item in stream1:
                if stop1.is_set():
                    break
                if isinstance(item, sdk.SubscriptionAcknowledgement):
                    sub1["ack"] = _ack_summary(item)
                    sub1["order"].append("ack")
                    events["ack"].set()
                elif isinstance(item, sdk.ProjectState):
                    sub1["snapshot"] = _snapshot_summary(item)
                    sub1["order"].append("snapshot")
                    events["snapshot"].set()
                elif isinstance(item, sdk.WorkEvent):
                    summary = _event_summary(item)
                    if len(sub1["events"]) < 100:
                        sub1["events"].append(summary)
                    sub1["order"].append("event:" + summary["kind"])
                    if (
                        summary["kind"] == "activity"
                        and summary["action"] == "handle the owner message"
                        and summary["target"] == live["message"]
                        and summary["project"] == alpha["id"]
                        and summary["state"] == "running"
                        and not state["event_running"]
                    ):
                        state["event_running"] = True
                        state["event_before_result"] = not state["say_done"]
                        events["work_running"].set()
        except Exception as error:  # noqa: BLE001 - reported as observation
            sub1["error"] = f"{type(error).__name__}: {error}"

    thread1 = threading.Thread(
        target=consume1, name="sdk-work-events-1", daemon=True
    )
    thread1.start()

    # The running operation: partial output and live events before the result.
    say: dict[str, Any] = {
        "request_id": "",
        "pieces": [],
        "result": None,
        "error": None,
    }

    def run_say() -> None:
        try:
            with client.stream(
                "say",
                {
                    "text": live["message"],
                    "project": alpha["id"],
                    "actor": "owner",
                },
                request_id=live["request_id"],
            ) as stream:
                say["request_id"] = str(stream.request_id or "")
                for item in stream:
                    if isinstance(item, sdk.OutputPiece):
                        progress_kind = (
                            item.progress.get("kind")
                            if isinstance(item.progress, Mapping)
                            else None
                        )
                        if len(say["pieces"]) < 100:
                            say["pieces"].append(
                                {
                                    "channel": item.channel,
                                    "text": item.text,
                                    "live": item.live,
                                    "progress_kind": progress_kind,
                                }
                            )
                        if not state["partial_seen"] and (
                            item.live or progress_kind == "text"
                        ):
                            state["partial_seen"] = True
                            state["partial_before_result"] = (
                                not state["say_done"]
                                and say["result"] is None
                            )
                            events["partial"].set()
                    elif isinstance(item, sdk.AnswerInputRequest):
                        say["pieces"].append(
                            {"answer_input_request": item.request_id}
                        )
                    elif isinstance(item, sdk.OperationResult):
                        say["result"] = _summarize_result(item)
                        state["say_done"] = True
                        events["say_done"].set()
        except Exception as error:  # noqa: BLE001 - reported as observation
            say["error"] = _summarize_error(error)
            state["say_done"] = True
            events["say_done"].set()

    thread_say = threading.Thread(
        target=run_say, name="sdk-live-say", daemon=True
    )
    thread_say.start()

    events["snapshot"].wait(25.0)
    events["partial"].wait(40.0)
    events["work_running"].wait(40.0)
    _checkpoint()
    partial_while_held = (
        bool(state["partial_seen"])
        and not state["say_done"]
        and not signal_path.exists()
    )
    in_flight_before = not state["say_done"]
    mismatch: dict[str, Any] = {}
    in_flight_after = False
    try:
        if (
            state["partial_seen"]
            and state["event_running"]
            and in_flight_before
        ):
            _mismatch_result, mismatch = _invoke(
                out,
                "projects",
                lambda: client.projects(api_version=2),
                store=False,
            )
            in_flight_after = not state["say_done"]
        else:
            mismatch = {
                "raised": False,
                "reason": "the live operation was not in flight",
            }
    finally:
        try:
            signal_path.write_text("release\n", encoding="utf-8")
        except OSError:
            pass
    events["say_done"].wait(60.0)
    _checkpoint()
    thread_say.join(timeout=10.0)
    stop1.set()
    stream1.stop()
    thread1.join(timeout=5.0)
    sub1["stopped"] = True
    if say["result"] is not None:
        out["operations"]["say"] = say["result"]

    _after_mismatch_result, after_mismatch = _invoke(
        out, "projects", lambda: client.projects(), store=False
    )
    observation["subscription"] = sub1
    observation["say"] = {
        "request_id": say["request_id"],
        "pieces": say["pieces"],
        "pieces_count": len(say["pieces"]),
        "result": say["result"],
        "error": say["error"],
        "partial_seen": state["partial_seen"],
        "partial_before_result": state["partial_before_result"],
        "partial_while_held": partial_while_held,
        "stream_in_flight": in_flight_before,
    }
    observation["event_before_result"] = state["event_before_result"]
    observation["version"] = {
        "error": mismatch,
        "daemon_reported_api_version": connection.api_version,
        "still_in_flight_after_mismatch": in_flight_after,
        "valid_after_mismatch": after_mismatch,
        "say_completed_after_mismatch": bool(
            say["result"] is not None
            and say["result"].get("ok") is True
            and str(say["result"].get("kind") or "") == "answer"
        ),
    }

    # A fresh subscription on rejoining: fresh snapshot first, then new events.
    stream2 = client.work_events(project=alpha["id"])
    sub2: dict[str, Any] = {
        "ack": {},
        "snapshot": {},
        "events": [],
        "order": [],
        "error": "",
        "stopped": False,
    }
    stop2 = threading.Event()
    events2 = {
        "ack": threading.Event(),
        "snapshot": threading.Event(),
        "further": threading.Event(),
    }

    def consume2() -> None:
        try:
            for item in stream2:
                if stop2.is_set():
                    break
                if isinstance(item, sdk.SubscriptionAcknowledgement):
                    sub2["ack"] = _ack_summary(item)
                    sub2["order"].append("ack")
                    events2["ack"].set()
                elif isinstance(item, sdk.ProjectState):
                    sub2["snapshot"] = _snapshot_summary(item)
                    sub2["order"].append("snapshot")
                    events2["snapshot"].set()
                elif isinstance(item, sdk.WorkEvent):
                    summary = _event_summary(item)
                    if len(sub2["events"]) < 100:
                        sub2["events"].append(summary)
                    sub2["order"].append("event:" + summary["kind"])
                    if (
                        summary["kind"] == "activity"
                        and summary["action"] == "serve the client operation"
                        and summary["target"] == "projects"
                        and summary["project"] == alpha["id"]
                        and summary["state"] == "running"
                    ):
                        events2["further"].set()
        except Exception as error:  # noqa: BLE001 - reported as observation
            sub2["error"] = f"{type(error).__name__}: {error}"

    thread2 = threading.Thread(
        target=consume2, name="sdk-work-events-2", daemon=True
    )
    thread2.start()
    history_before_rejoin = sum(
        1 for call in out["calls"] if call.get("operation") == "history"
    )
    events2["ack"].wait(25.0)
    events2["snapshot"].wait(25.0)
    order_before_event = list(sub2["order"])
    _further_result, further_summary = _invoke(
        out, "projects", lambda: client.projects(), store=False
    )
    events2["further"].wait(25.0)
    stop2.set()
    stream2.stop()
    thread2.join(timeout=5.0)
    sub2["stopped"] = True
    observation["rejoined"] = {
        "subscription": sub2,
        "order_before_event": order_before_event,
        "snapshot_before_further_events": (
            sub2["order"][:2] == ["ack", "snapshot"]
            and all(item != "snapshot" for item in sub2["order"][2:])
            and any(
                str(item).startswith("event:") for item in sub2["order"][2:]
            )
        ),
        "further_event_after_snapshot": events2["further"].is_set(),
        "history_requested_on_rejoin": (
            sum(
                1
                for call in out["calls"]
                if call.get("operation") == "history"
            )
            != history_before_rejoin
        ),
        "projects_after_rejoin": further_summary,
    }
    return observation


def _exercise_interrupt(
    out: dict[str, Any],
    client: Any,
    config: Mapping[str, Any],
) -> dict[str, Any]:
    alpha = config["alpha"]
    spec = config["interrupt"]
    observation: dict[str, Any] = {
        "pieces": [],
        "request_id": "",
        "interrupt_result": None,
        "partial_before_interrupt": False,
        "error": None,
        "unexpected_result": None,
    }
    interrupted = False
    try:
        with client.stream(
            "say",
            {
                "text": spec["message"],
                "project": alpha["id"],
                "actor": "owner",
            },
            request_id=spec["request_id"],
        ) as stream:
            observation["request_id"] = str(stream.request_id or "")
            for item in stream:
                if isinstance(item, sdk.OutputPiece):
                    progress_kind = (
                        item.progress.get("kind")
                        if isinstance(item.progress, Mapping)
                        else None
                    )
                    if len(observation["pieces"]) < 100:
                        observation["pieces"].append(
                            {
                                "channel": item.channel,
                                "text": item.text,
                                "live": item.live,
                                "progress_kind": progress_kind,
                            }
                        )
                    if not interrupted and (
                        item.live or progress_kind == "text"
                    ):
                        observation["partial_before_interrupt"] = True
                        _result, summary = _invoke(
                            out,
                            "interrupt",
                            lambda: client.interrupt(
                                request_id=stream.request_id,
                                project=alpha["id"],
                            ),
                        )
                        observation["interrupt_result"] = summary
                        interrupted = True
                elif isinstance(item, sdk.OperationResult):
                    observation["unexpected_result"] = _summarize_result(
                        item
                    )
    except sdk.OperationInterruptedError as error:
        observation["error"] = _summarize_error(error)
    except Exception as error:  # noqa: BLE001 - reported as observation
        observation["error"] = _summarize_error(error)
    observation["pieces_count"] = len(observation["pieces"])

    history_result, history_summary = _invoke(
        out,
        "history",
        lambda: client.history(session="local"),
        store=False,
    )
    turns: list[Any] = []
    if isinstance(history_result, sdk.OperationResult):
        raw_turns = history_result.get("history")
        turns = raw_turns if isinstance(raw_turns, list) else []
    interrupted_turn = next(
        (
            turn
            for turn in turns
            if isinstance(turn, Mapping)
            and turn.get("role") == "assistant"
            and turn.get("interrupted")
        ),
        {},
    )
    observation["history"] = {
        "ok": history_summary.get("ok"),
        "kind": history_summary.get("kind"),
        "has_interrupted": bool(interrupted_turn),
        "text": str(interrupted_turn.get("text") or ""),
    }
    _later, later_summary = _invoke(
        out,
        "say",
        lambda: client.say(
            text=config["after"]["message"],
            project=alpha["id"],
            actor="owner",
        ),
        store=False,
    )
    observation["after"] = later_summary
    _projects, projects_summary = _invoke(
        out,
        "projects",
        lambda: client.projects(),
        store=False,
    )
    observation["still_serving"] = {
        "ok": projects_summary.get("ok"),
        "kind": projects_summary.get("kind"),
    }
    return observation


def run_local(config: Mapping[str, Any], out: dict[str, Any]) -> None:
    connection = sdk.connect()
    client = sdk.Client(connection)
    out["connection"] = _connection_info(connection)
    out["connection"]["called_without_access_configuration"] = True
    out["connection"]["connect_call"] = "sdk.connect()"
    _checkpoint()
    alpha = config["alpha"]

    _invoke(out, "resume", lambda: client.resume(session="local"))
    _invoke(out, "pause", lambda: client.pause(session="local"))
    _invoke(out, "projects", lambda: client.projects())
    _invoke(
        out,
        "use",
        lambda: client.use(project=alpha["id"], session="local"),
    )
    _invoke(out, "session", lambda: client.session(session="local"))
    _invoke(out, "active", lambda: client.active(session="local"))
    _invoke(
        out,
        "project-for",
        lambda: client.project_for(
            folder=str(alpha["workspace"]), session="local"
        ),
    )
    _invoke(out, "history", lambda: client.history(session="local"))
    _invoke(
        out,
        "task",
        lambda: client.task(
            project=alpha["id"],
            action="add",
            title=config["task"]["title"],
            requirements=[config["task"]["requirement"]],
            acceptance=[config["task"]["acceptance"]],
            repo=alpha["repo_id"],
        ),
    )
    _invoke(out, "tasks", lambda: client.tasks(project=alpha["id"]))
    _invoke(out, "status", lambda: client.status(project=alpha["id"]))
    # The command passthrough is not one of the base client operations; it is
    # still invoked to observe its documented structured command result.
    _, command_summary = _invoke(
        out,
        "command",
        lambda: client.command(argv=["projects", "--json"]),
        store=False,
    )

    observations: dict[str, Any] = {"command": command_summary}
    observations["questions"] = {
        "choice": _exercise_question(out, client, config, "choice"),
        "free": _exercise_question(out, client, config, "free"),
    }
    observations["live"] = _exercise_live(out, client, connection, config)
    observations["interrupt"] = _exercise_interrupt(out, client, config)
    _refusal_result, refusal = _invoke(
        out,
        "status",
        lambda: client.status(project=config["missing_project"]),
        store=False,
    )
    observations["structured_refusal"] = refusal
    out["observations"] = observations
    expected = sorted(
        name for name in sdk.OPERATIONS if name != "command"
    )
    invoked = sorted(out["operations"])
    out["base_operations"] = {
        "expected": expected,
        "invoked": invoked,
        "missing": sorted(set(expected) - set(invoked)),
    }


def run_remote_operations(
    config: Mapping[str, Any], out: dict[str, Any]
) -> None:
    connection = sdk.connect(
        remote_address=config["remote_address"],
        token=config["token"],
        timeout=15.0,
    )
    client = sdk.Client(connection)
    info = _connection_info(connection)
    info["representation"] = repr(connection)
    out["connection"] = info
    alpha = config["alpha"]
    _invoke(out, "projects", lambda: client.projects())
    _invoke(
        out,
        "use",
        lambda: client.use(project=alpha["id"], session="local"),
    )
    _invoke(out, "session", lambda: client.session(session="local"))
    _invoke(out, "status", lambda: client.status(project=alpha["id"]))
    _invoke(
        out,
        "say",
        lambda: client.say(
            text=config["remote"]["message"],
            project=alpha["id"],
            actor="owner",
        ),
    )
    out["observations"] = {
        "operations": {
            name: {
                "ok": summary.get("ok"),
                "kind": summary.get("kind"),
                "text": summary.get("text"),
            }
            for name, summary in out["operations"].items()
        }
    }


def probe_missing_token(
    config: Mapping[str, Any], out: dict[str, Any]
) -> None:
    try:
        connection = sdk.connect(remote_address=config["remote_address"])
    except Exception as error:  # noqa: BLE001 - expected structured refusal
        out["connected"] = False
        out["error"] = _summarize_error(error)
        return
    out["connected"] = True
    out["connection"] = _connection_info(connection)


def probe_plaintext(config: Mapping[str, Any], out: dict[str, Any]) -> None:
    try:
        connection = sdk.connect(
            remote_address=config["remote_address"],
            token=config["token"],
            timeout=10.0,
        )
    except Exception as error:  # noqa: BLE001 - expected structured refusal
        out["connected"] = False
        out["error"] = _summarize_error(error)
        return
    out["connected"] = True
    out["connection"] = _connection_info(connection)


def probe_wrong_token(config: Mapping[str, Any], out: dict[str, Any]) -> None:
    try:
        connection = sdk.connect(
            remote_address=config["remote_address"],
            token=config["wrong_token"],
            timeout=15.0,
        )
    except Exception as error:  # noqa: BLE001 - expected structured refusal
        out["connected"] = False
        out["error"] = _summarize_error(error)
        return
    out["connected"] = True
    out["connection"] = _connection_info(connection)


def probe_untrusted_peer(
    config: Mapping[str, Any], out: dict[str, Any]
) -> None:
    try:
        connection = sdk.connect(
            remote_address=config["remote_address"],
            token=config["token"],
            timeout=15.0,
        )
    except Exception as error:  # noqa: BLE001 - expected structured refusal
        out["connected"] = False
        out["error"] = _summarize_error(error)
        return
    out["connected"] = True
    out["connection"] = _connection_info(connection)


RUNNERS = {
    "local_full": run_local,
    "remote_operations": run_remote_operations,
    "remote_missing_token": probe_missing_token,
    "remote_plaintext": probe_plaintext,
    "remote_wrong_token": probe_wrong_token,
    "remote_untrusted_peer": probe_untrusted_peer,
}


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(
            "usage: sdk_probe_client.py <config.json> <output.json>",
            file=sys.stderr,
        )
        return 2
    config_path = Path(argv[1])
    output_path = Path(argv[2])
    out: dict[str, Any] = {
        "mode": "",
        "sdk": _sdk_info(),
        "engine_modules": [],
        "operations": {},
        "calls": [],
        "observations": {},
    }
    _CHECKPOINT["path"] = output_path
    _CHECKPOINT["out"] = out
    fatal = ""
    try:
        config = json.loads(config_path.read_text(encoding="utf-8"))
        mode = str(config.get("mode") or "")
        out["mode"] = mode
        runner = RUNNERS.get(mode)
        if runner is None:
            raise RuntimeError(f"unknown probe mode: {mode!r}")
        _checkpoint()
        runner(config, out)
    except Exception as error:  # noqa: BLE001 - reported as observation
        fatal = f"{type(error).__name__}: {error}"
        out["fatal"] = fatal
        out["traceback"] = traceback.format_exc(limit=8)
    out["engine_modules"] = sorted(
        name
        for name in sys.modules
        if name == "forgel" or name.startswith("forgel.")
    )
    _write_json(output_path, out)
    return 1 if fatal else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
