"""Long-running control-plane loop.

Forgel is a daemon, not a one-shot CLI: it picks projects with pending work,
runs one finite iteration, and then waits. A completed project is never looped
on again; new work starts a new iteration.
"""

from __future__ import annotations

import contextlib
import os
import queue
import shlex
import signal
import socket
import subprocess
import sys
import threading
import time
import traceback
from collections import deque
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable

from . import (
    activity,
    dependencies,
    escalation_routing,
    model_adapters,
    project_resolution,
    questions,
    selection as release_selection,
    specs,
    tasks,
    test_wrapper,
)
from . import session as session_store
from .artifacts import write_text
from .approvals import awaits_approval, latest_approval
from .agent import ProjectAgent
from .coding_agent import CodingAgent
from . import pending, preemption
from .task_review import (
    process_task_result,
    retry_failed_pushes,
)
from .config import Settings
from .control import is_paused
from .layout import ProjectLayout
from .ledger import Ledger
from .model import (
    ModelClient,
    answers_supplied_locally,
    build_model_client,
    project_model_name,
)
from .model_profiles import adapter_for
from .orchestrator import Orchestrator
from .release_train import (
    ReleaseConflict,
    eligible_pending_task,
    list_releases,
    load_release,
    process_releases,
    stopped_release,
)
from .state import STAGES

# Release actions after which the train has moved work and needs another
# pass. Terminal stops (``blocked:``/``failed:``) and self-retrying audit
# actions stay out so the loop can idle instead of spinning.
RELEASE_WORK_ACTIONS = (
    "released:",
    "controller:",
    "retry:",
    "respec:",
    "review:",
    "handover:",
    "finalize:",
    "task_retry:",
    "task_restart:",
    "escalation:",
)


def project_is_done(ledger: Ledger, project_id: str) -> bool:
    state = ledger.checkpoint_state(project_id)
    if state is None:
        return False
    stage, generation = state
    return stage == "done" and ledger.has_completed(project_id, "done", generation)


def has_blocking_reconciliation(workspace: Path) -> bool:
    path = ProjectLayout.detect(workspace).artifact(
        "docs/program/reconciliation.md"
    )
    if not path.exists():
        return False
    text = path.read_text(encoding="utf-8")
    return "- Status: pending" in text or "- Status: fix_required" in text


def _hold_reason(task: dict[str, Any]) -> str:
    """The reason a task is held back, as it was recorded with the task."""

    data = task.get("result") or {}
    reason = str(data.get("summary") or "").strip()
    if reason.lower().startswith("blocked:"):
        reason = reason[len("blocked:") :].strip()
    if not reason:
        reason = str(data.get("blocked_by") or "").strip()
    return reason


def _held_back_state(task: dict[str, Any]) -> str:
    """The project state for work the engine cannot place, with its reason."""

    reason = _hold_reason(task)
    return f"task blocked: {reason}" if reason else "task blocked"


def project_state(ledger: Ledger, project: dict[str, Any]) -> str:
    """Return a short human-readable state used by status and notifications."""

    project_id = project["id"]
    layout = ProjectLayout.detect(project["workspace"])
    if has_blocking_reconciliation(Path(project["workspace"])):
        return "reconciliation pending"
    task = tasks.latest_task(layout)
    if task is not None and task.get("status") == "blocked":
        return _held_back_state(task)
    task_list = tasks.list_tasks(layout)
    if any(str(item.get("status") or "") == "running" for item in task_list):
        return "task running"
    stopped = stopped_release(layout)
    if stopped is not None:
        stopped_id = str(stopped.get("stopped_at_task") or "").strip()
        if stopped_id:
            return f"release stopped at task {stopped_id}"
        return "release stopped"
    if any(str(item.get("status") or "") == "paused" for item in task_list):
        return "task paused"
    if task is not None and task.get("status") == "pending":
        moment = tasks.retry_moment(task)
        if moment is not None and moment > datetime.now(timezone.utc):
            return f"task retry at {moment.strftime('%H:%M UTC')}"
    if task is not None and task.get("status") in {
        "pending",
        "running",
        "review",
        "failed",
    }:
        return f"task {task['status']}"
    blocked = tasks.blocked_pending(layout)
    if tasks.next_pending_task(layout) is None and blocked:
        return _held_back_state(blocked[0])
    state = ledger.checkpoint_state(project_id)
    if state is None:
        if task is not None and task.get("status") == "done":
            return "task done"
        if task is not None and task.get("status") == "cancelled":
            return "task cancelled"
        return "adopted" if layout.metadata().get("mode") == "brownfield" else "queued"
    stage, generation = state
    if stage == "approval":
        approval = latest_approval(ledger, project_id, "staging", generation)
        if approval is None:
            return "awaiting staging approval"
        if approval["decision"] != "approved":
            return f"staging {approval['decision']}"
    stage_events = [
        event
        for event in ledger.events(project_id, generation)
        if event["stage"] in STAGES
    ]
    if stage_events and stage_events[-1]["status"] == "failed":
        return f"failed at {stage_events[-1]['stage']}"
    return stage


def cycle_running(ledger: Ledger, layout: ProjectLayout) -> bool:
    """Whether a working cycle of the engine is running for the project now.

    The project's own record names the work the engine is on, and the live
    runtime lease shows that the engine is at it right now instead of a stopped
    engine having left its record where it stopped.
    """

    if not project_resolution.work_in_progress(layout):
        return False
    stale = _timed_seconds(
        _ledger_home(ledger), "FORGEL_DAEMON_STALE", DAEMON_STALE_SECONDS
    )
    return ledger.daemon_lock_owner(stale) is not None


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _next_attempt_at(settings: Settings, attempt: int) -> str:
    """When the next retry of a failed task is due.

    ``settings.retry_backoff`` is a ladder of minutes; later attempts move one
    rung further so each waits longer than the one before. The recorded moment
    is what the task record and the project state report.
    """

    ladder = settings.retry_backoff or (1,)
    minutes = ladder[min(max(attempt, 1) - 1, len(ladder) - 1)]
    return (
        datetime.now(timezone.utc) + timedelta(minutes=int(minutes))
    ).isoformat(timespec="seconds")


def _failure(
    kind: str, message: str, retryable: bool | None = None
) -> dict[str, Any]:
    # ``retryable`` is a fact the caller may know; the kind alone never
    # decides it. The controlling agent reads the failure and chooses.
    return {
        "kind": kind,
        "message": message,
        "retryable": retryable,
    }


def _classify_crash(exc: Exception) -> dict[str, Any]:
    message = str(exc)
    lowered = message.lower()
    if "sandbox" in lowered or "docker" in lowered:
        return _failure("infrastructure", message)
    if any(
        marker in lowered
        for marker in (
            "incompleteread",
            "remote disconnected",
            "connection reset",
            "connection aborted",
            "connection refused",
            "timed out",
            "timeout",
            "temporarily unavailable",
            "model call failed",
            "model request failed",
        )
    ):
        return _failure("infrastructure", message)
    return _failure("external", message, retryable=False)


def _feedback_from(data: dict[str, Any]) -> list[str]:
    feedback: list[str] = []
    review = data.get("review") if isinstance(data.get("review"), dict) else {}
    for item in review.get("blocking") or []:
        feedback.append(f"review: {item}")
    if review.get("summary"):
        feedback.append(f"review summary: {review['summary']}")
    qa = data.get("qa") if isinstance(data.get("qa"), dict) else {}
    failure_kind = str(qa.get("failure_kind") or "").strip()
    if failure_kind in {"spec", "environment", "infrastructure"}:
        feedback.append(
            f"QA failure kind: {failure_kind}. This is not a code defect; "
            "the runtime routes it away from the coding agent."
        )
    for item in qa.get("checks") or []:
        if item.get("verdict") != "fail":
            continue
        lines = [
            f"QA check failed: {item.get('criterion')}",
            f"  repository: {item.get('repo') or 'project root'}",
            f"  cwd: {item.get('workdir') or '-'}",
            f"  command: {item.get('command') or '-'}",
            f"  exit: {item.get('exit_code')}",
        ]
        output = str(item.get("output") or "").strip()
        if output:
            lines.append("  output:\n" + output)
        if item.get("scope") == "e2e":
            lines.append(
                "  note: program e2e failure; fix the integration, not only "
                "the unit test"
            )
        feedback.append("\n".join(lines))
    if not feedback:
        feedback.append(
            str(data.get("summary") or "the previous attempt failed")
        )
    return feedback


def _review_findings(data: dict[str, Any]) -> list[str]:
    """The review's concrete findings, without the prose summary."""

    review = data.get("review") if isinstance(data.get("review"), dict) else {}
    findings: list[str] = []
    for item in review.get("blocking") or []:
        text = str(item).strip()
        if text:
            findings.append(text)
    for item in review.get("requirements") or []:
        if not isinstance(item, dict):
            continue
        if str(item.get("verdict") or "") in {"pass", ""}:
            continue
        requirement = str(item.get("requirement") or "").strip()
        note = str(item.get("note") or "").strip()
        if requirement:
            findings.append(
                f"{requirement}: {note}" if note else requirement
            )
    seen: set[str] = set()
    unique: list[str] = []
    for finding in findings:
        if finding not in seen:
            seen.add(finding)
            unique.append(finding)
    return unique


def _handle_spec_issues(
    settings: Settings,
    ledger: Ledger,
    project: dict[str, Any],
    layout: ProjectLayout,
    task: dict[str, Any],
    issues: list[dict[str, Any]],
    client: ModelClient,
    log: Callable[[str], None],
) -> None:
    """Route a coder's specification deviation through the planner gate."""

    from . import protocol

    task_id = str(task["id"])
    try:
        decisions = protocol.assess_spec_issues(
            ledger, project, layout, task, issues, client, log
        )
    except Exception as exc:  # noqa: BLE001 - the gate must not crash the daemon
        data = dict(task.get("result") or {})
        data["failure"] = _failure(
            "infrastructure",
            f"the planner could not assess the specification issue: {exc}",
        )
        tasks.update_task(
            layout,
            task_id,
            status="failed",
            finished_at=_now(),
            result=data,
        )
        log(
            f"[planner] {project['id']}: task {task_id}: "
            f"specification gate failed: {exc}"
        )
        return
    accepted = [item for item in decisions if item.rewrite]
    rejected = [item for item in decisions if not item.rewrite]
    reasons = "; ".join(item.reason for item in rejected)
    if accepted:
        issue_text = "\n".join(
            f"- {issues[item.index].get('problem') or 'specification issue'}: "
            f"{item.reason}"
            + (
                f" (proposal: {issues[item.index].get('proposal')})"
                if issues[item.index].get("proposal")
                else ""
            )
            for item in accepted
        )
        try:
            protocol.rewrite_task_spec(
                settings,
                ledger,
                project,
                layout,
                task,
                client,
                issue_text,
                log,
            )
        except Exception as exc:  # noqa: BLE001
            data = dict(task.get("result") or {})
            data["failure"] = _failure(
                "infrastructure",
                "the planner accepted a specification issue but the "
                f"rewrite failed: {exc}",
            )
            tasks.update_task(
                layout,
                task_id,
                status="failed",
                finished_at=_now(),
                result=data,
            )
            log(
                f"[planner] {project['id']}: task {task_id}: "
                f"specification rewrite failed: {exc}"
            )
            return
        message = (
            "the planner accepted the specification issue and rewrote the "
            "specification; implement the new version"
        )
        if reasons:
            message += f". Rejected deviations: {reasons}"
    else:
        message = (
            "the planner rejected the deviation; follow the accepted "
            "specification"
            + (f": {reasons}" if reasons else "")
        )
    data = dict(task.get("result") or {})
    data["failure"] = _failure("spec", message, retryable=False)
    data["spec_feedback"] = [message]
    data.pop("spec_issues", None)
    tasks.update_task(
        layout,
        task_id,
        status="failed",
        finished_at=_now(),
        result=data,
    )
    log(f"[planner] {project['id']}: task {task_id}: {message}")


def _dismiss_review(
    settings: Settings,
    ledger: Ledger,
    project: dict[str, Any],
    layout: ProjectLayout,
    task_id: str,
    data: dict[str, Any],
    log: Callable[[str], None],
) -> None:
    """The planner rejected every finding; the review counts as passed."""

    from .task_review import finish_reviewed

    data["review_filter"]["dismissed"] = True
    task = tasks.update_task(layout, task_id, result=data)
    attempt = tasks.attempt_number(task)
    ledger.append_event(
        str(project["id"]),
        "review_dismissed",
        status="completed",
        idempotency_key=(
            f"{project['id']}:review_dismissed:{task_id}:r{attempt}"
        ),
        artifact_refs=[],
        payload={
            "dismissed": [
                item["finding"]
                for item in data["review_filter"]["decisions"]
                if not item["valid"]
            ]
        },
        generation=ledger.current_generation(str(project["id"])),
    )
    finish_reviewed(settings, ledger, project, task)
    log(
        f"[planner] {project['id']}: task {task_id}: "
        "all review findings rejected; the review passes"
    )


def _record_failure(
    settings: Settings,
    ledger: Ledger,
    project: dict[str, Any],
    layout: ProjectLayout,
    task_id: str,
    failure: dict[str, Any],
    attempts: int,
    log: Callable[[str], None],
) -> None:
    stored = tasks.get_task(layout, task_id) or {}
    attempt = tasks.attempt_number(stored)
    ledger.append_event(
        str(project["id"]),
        "task_failure",
        status="failed",
        idempotency_key=(
            f"{project['id']}:task_failure:{task_id}:"
            f"{failure.get('kind')}:{attempts}:r{attempt}"
        ),
        artifact_refs=[],
        payload={
            "task": task_id,
            "kind": failure.get("kind"),
            "attempts": attempts,
            "rework": attempt,
        },
        generation=ledger.current_generation(str(project["id"])),
    )
    log(
        f"[task] {project['id']}: {task_id} failed "
        f"({failure.get('kind')})"
    )


def _rewrite_spec_from_failure(
    settings: Settings,
    ledger: Ledger,
    project: dict[str, Any],
    layout: ProjectLayout,
    task: dict[str, Any],
    client: ModelClient,
    failure: dict[str, Any],
    log: Callable[[str], None],
) -> bool:
    """Repair an invalid check or criterion without sending the coder back.

    A specification defect is the planner's problem, not the code's. Rewriting
    the spec keeps ``rework_count`` for code failures only and prevents a
    coder from being asked to fix a check that cannot pass.
    """

    task_id = str(task["id"])
    data = dict(task.get("result") or {})
    reworks = int(data.get("spec_rework_count", 0))
    issue = str(failure.get("message") or "").strip() or (
        "the specification has an invalid acceptance check"
    )
    from . import protocol

    try:
        protocol.rewrite_task_spec(
            settings, ledger, project, layout, task, client, issue, log
        )
    except Exception as exc:  # noqa: BLE001 - the failure path must not crash
        log(
            f"[spec] {project['id']}: task {task_id}: "
            f"specification rewrite failed: {exc}"
        )
        return False
    data["spec_rework_count"] = reworks + 1
    data["feedback"] = [
        "The specification was rewritten after an invalid check: "
        + str(issue),
        "Implement the new specification. Do not change code only to "
        "satisfy the old check.",
    ]
    data["last_failure"] = failure
    data.pop("failure", None)
    tasks.update_task(
        layout,
        task_id,
        status="pending",
        started_at="",
        finished_at="",
        result=data,
    )
    log(
        f"[spec] {project['id']}: task {task_id}: invalid check; "
        f"specification rewritten; spec rework {reworks + 1}"
    )
    return True



def _apply_controller_decision(
    settings: Settings,
    ledger: Ledger,
    project: dict[str, Any],
    layout: ProjectLayout,
    task: dict[str, Any],
    task_id: str,
    data: dict[str, Any],
    failure: dict[str, Any],
    attempts: int,
    client: ModelClient | None,
    decision: Any,
    log: Callable[[str], None],
) -> bool:
    """Execute the controlling agent's next step for a failed task."""

    from . import controller

    operation = str(decision.operation)
    if operation not in controller.decision_operations("task_failure"):
        log(
            f"[controller] task {task_id}: operation {operation!r} is not "
            "offered at task_failure; refused"
        )
        return False
    if operation in {
        "task_finalize",
        "task_pause",
        "task_handover",
    }:
        from . import runtime_ops

        operation_args = dict(getattr(decision, "args", None) or {})
        operation_args.setdefault("task_id", task_id)
        try:
            text = runtime_ops.run_operation(
                settings,
                ledger,
                project,
                operation,
                operation_args,
                client,
                log,
            )
        except ValueError as exc:
            log(f"[controller] task {task_id}: {operation}: {exc}")
            return False
        log(f"[controller] task {task_id}: {operation}: {text}")
        return True
    if operation in {"task_retry", "task_restart"}:
        from . import runtime_ops

        try:
            text = runtime_ops.run_operation(
                settings,
                ledger,
                project,
                operation,
                {"task_id": task_id},
                client,
                log,
            )
        except ValueError as exc:
            log(f"[controller] task {task_id}: {operation}: {exc}")
            return False
        log(f"[controller] task {task_id}: {operation}: {text}")
        return True
    action = controller.task_action(operation)
    if action == "retry":
        data["attempts"] = attempts + 1
        data["last_failure"] = failure
        data.pop("failure", None)
        data["retry_after"] = _next_attempt_at(settings, attempts + 1)
        if operation == "run_task":
            data["feedback"] = decision.feedback or [
                "The specification was rewritten; implement the new version."
            ]
        tasks.update_task(
            layout,
            task_id,
            status="pending",
            started_at="",
            finished_at="",
            result=data,
        )
        log(f"[controller] task {task_id}: {operation}")
        return True
    if action == "rework":
        data["rework_count"] = int(data.get("rework_count", 0)) + 1
        review = data.get("review") or {}
        review_feedback: list[str] = []
        if (
            str(failure.get("kind") or "") == "review"
            and str(review.get("status") or "") == "fail"
        ):
            review_feedback = [
                str(item)
                for item in (review.get("blocking") or [])
                if str(item).strip()
            ] or [str(review.get("summary") or "task review failed")]
        data["feedback"] = (
            review_feedback
            or decision.feedback
            or ([decision.reason] if decision.reason else [])
            or _feedback_from(data)
        )
        data["last_failure"] = failure
        data.pop("failure", None)
        tasks.update_task(
            layout,
            task_id,
            status="pending",
            started_at="",
            finished_at="",
            result=data,
        )
        log(f"[controller] task {task_id}: rework")
        return True
    if action == "respec":
        issue = str(decision.issue or failure.get("message") or "")
        if client is not None and _rewrite_spec_from_failure(
            settings,
            ledger,
            project,
            layout,
            task,
            client,
            dict(failure, message=issue),
            log,
        ):
            return True
        # The spec could not be rewritten; send the work back with the issue
        # instead of stopping on an operation that did not run.
        data["rework_count"] = int(data.get("rework_count", 0)) + 1
        data["feedback"] = [
            issue or "the specification could not be rewritten"
        ]
        data["last_failure"] = failure
        data.pop("failure", None)
        tasks.update_task(
            layout,
            task_id,
            status="pending",
            started_at="",
            finished_at="",
            result=data,
        )
        log(f"[controller] task {task_id}: respec failed; rework")
        return True
    if action in {"task_process", "task_qa", "task_review"}:
        from . import runtime_ops

        operation_args: dict[str, Any] = {"task_id": task_id}
        if action == "task_review":
            note = str(
                decision.reason
                or " ".join(decision.feedback or [])
            ).strip()
            if note:
                operation_args["note"] = note
        try:
            text = runtime_ops.run_operation(
                settings,
                ledger,
                project,
                action,
                operation_args,
                client,
                log,
            )
        except ValueError as exc:
            log(f"[controller] task {task_id}: {operation}: {exc}")
            return False
        log(f"[controller] task {task_id}: {action}: {text}")
        return True
    if action == "cancel":
        data["summary"] = "cancelled by the controller"
        tasks.update_task(
            layout,
            task_id,
            status="cancelled",
            finished_at=_now(),
            result=data,
        )
        log(f"[controller] task {task_id}: cancelled")
        return True
    if action == "ask_user":
        note = str(
            decision.question
            or decision.reason
            or "the controller needs the owner"
        )
        data["summary"] = "needs the owner: " + note
        data["blocked_by"] = "owner"
        tasks.update_task(
            layout, task_id, status="blocked", result=data
        )
        log(f"[controller] task {task_id}: needs the owner: {note}")
        return True
    if action == "block":
        result = dict(data)
        result.pop("failure", None)
        result["summary"] = "stopped by the controller: " + (
            decision.reason
            or decision.summary
            or "no reason"
        )
        tasks.update_task(
            layout,
            task_id,
            status="blocked",
            finished_at=_now(),
            result=result,
        )
        _record_failure(
            settings,
            ledger,
            project,
            layout,
            task_id,
            failure,
            attempts,
            log,
        )
        log(f"[controller] task {task_id}: {action}")
        return True
    return False


def handle_failure(
    settings: Settings,
    ledger: Ledger,
    project: dict[str, Any],
    layout: ProjectLayout,
    task_id: str,
    client: ModelClient | None,
    log: Callable[[str], None],
) -> None:
    """Hand a failure to the controlling agent."""

    task = tasks.get_task(layout, task_id)
    if task is None or task.get("status") != "failed":
        return
    data = dict(task.get("result") or {})
    failure = dict(
        data.get("failure")
        or _failure("external", "unknown failure", retryable=False)
    )
    attempts = int(data.get("attempts", 0))
    if client is None:
        _controller_stopped(
            settings,
            ledger,
            project,
            layout,
            task_id,
            data,
            "no model is configured for the controlling agent; "
            "try again later",
            log,
        )
        return
    from . import controller

    while True:
        task = tasks.get_task(layout, task_id)
        if task is None or task.get("status") != "failed":
            return
        data = dict(task.get("result") or {})
        failure = dict(
            data.get("failure")
            or data.get("last_failure")
            or _failure("external", "unknown failure", retryable=False)
        )
        attempts = int(data.get("attempts", 0))
        try:
            decision = controller.decide(
                settings,
                ledger,
                project,
                layout,
                "task_failure",
                {
                    "task": {
                        "id": task_id,
                        "title": task.get("title"),
                        "repo_id": task.get("repo_id"),
                        "status": task.get("status"),
                        "requirements": task.get("requirements") or [],
                        "acceptance": task.get("acceptance") or [],
                        "constraints": task.get("constraints") or [],
                    },
                    "failure": failure,
                    "result": {
                        "summary": data.get("summary") or "",
                        "test_output": str(
                            data.get("test_output") or ""
                        ),
                        "escalated": data.get("escalated") or [],
                        "qa": data.get("qa"),
                        "review": data.get("review"),
                        "feedback": data.get("feedback") or [],
                        "files_changed": data.get("files_changed") or [],
                        "commands": data.get("commands") or [],
                        "attempts": attempts,
                        "rework_count": data.get("rework_count", 0),
                    },
                },
                client,
                log,
            )
        except controller.ControllerOperationRefused as exc:
            # An operation not offered at this stop is refused with no change
            # to the task, its findings or its history; the controlling agent
            # keeps the work.
            log(f"[controller] task {task_id}: {exc}")
            return
        except controller.ControllerError as exc:
            # The decision ended without an answer: the work stops with that
            # failure instead of the same decision being asked again.
            _controller_stopped(
                settings,
                ledger,
                project,
                layout,
                task_id,
                data,
                f"{exc}; try again later",
                log,
            )
            return
        except Exception as exc:  # noqa: BLE001 - the daemon must stay up
            _controller_stopped(
                settings,
                ledger,
                project,
                layout,
                task_id,
                data,
                f"the model request failed ({exc}); try again later",
                log,
            )
            return
        if decision.operation not in controller.decision_operations(
            "task_failure"
        ):
            log(
                f"[controller] task {task_id}: operation "
                f"{decision.operation!r} is not offered at task_failure; "
                "refused"
            )
            return
        try:
            applied = _apply_controller_decision(
                settings,
                ledger,
                project,
                layout,
                task,
                task_id,
                data,
                failure,
                attempts,
                client,
                decision,
                log,
            )
            error = ""
        except Exception as exc:  # noqa: BLE001 - the daemon must stay up
            applied = False
            error = str(exc)
        if not applied:
            _controller_stopped(
                settings,
                ledger,
                project,
                layout,
                task_id,
                data,
                "the chosen step failed "
                f"({error or decision.operation}); try again later",
                log,
            )
            return
        stored = tasks.get_task(layout, task_id)
        if stored is None or stored.get("status") != "failed":
            return
        log(
            f"[controller] task {task_id}: still failed after "
            f"{decision.operation}; asking the controller again"
        )

def _controller_stopped(
    settings: Settings,
    ledger: Ledger,
    project: dict[str, Any],
    layout: ProjectLayout,
    task_id: str,
    data: dict[str, Any],
    reason: str,
    log: Callable[[str], None],
) -> None:
    """Stop the task with a description the owner can act on."""

    result = dict(data)
    result.pop("blocked_by", None)
    result["summary"] = "the controlling agent stopped: " + str(reason)
    result["failure"] = {
        "kind": "external",
        "message": str(reason),
        "retryable": True,
    }
    tasks.update_task(
        layout,
        task_id,
        status="failed",
        finished_at=_now(),
        result=result,
    )
    ledger.append_event(
        str(project["id"]),
        "controller_stopped",
        status="failed",
        idempotency_key=(
            f"{project['id']}:controller_stopped:{task_id}:"
            f"{tasks.attempt_number(result)}"
        ),
        payload={
            "task": task_id,
            "reason": str(reason),
        },
        generation=ledger.current_generation(str(project["id"])),
    )
    log(f"[controller] task {task_id}: stopped: {reason}")


def _ensure_formal_spec(
    settings: Settings,
    ledger: Ledger,
    project: dict[str, Any],
    layout: ProjectLayout,
    task: dict[str, Any],
    client: ModelClient,
    log: Callable[[str], None],
) -> dict[str, Any]:
    """Give a free-text task a formal specification and dependency report."""

    current = str(task.get("spec") or "")
    if current.startswith("docs/program/specs/"):
        return task
    task_id = str(task["id"])
    requirements = [str(item) for item in task.get("requirements") or []]
    acceptance = [str(item) for item in task.get("acceptance") or []]
    intent = {
        "title": task.get("title") or task_id,
        "summary": (
            "; ".join(requirements + acceptance)
            or task.get("title")
            or task_id
        ),
        "repo_id": task.get("repo_id") or "",
        "requirements": requirements,
        "acceptance": acceptance,
    }
    goal = str(task.get("plan_goal") or task.get("title") or task_id)
    spec = specs.write_task_spec(
        settings, layout, goal, "", intent, client, log=log
    )
    if spec.get("external_dependencies"):
        spec["external_dependencies"] = dependencies.investigate(
            layout, intent, spec, client, log
        )
    ref = specs.spec_path(task_id)
    write_text(
        layout.artifact(ref),
        specs.render_spec(
            spec,
            task_id,
            str(task.get("plan_id") or ""),
            intent["repo_id"],
        ),
    )
    updated = tasks.update_task(
        layout,
        task_id,
        spec=ref,
        request=current,
        work_packages=list(spec.get("work_packages") or []),
        requirements=list(spec.get("requirements") or []),
        acceptance=list(spec.get("acceptance") or []),
        external_dependencies=list(
            spec.get("external_dependencies") or []
        ),
    )
    tasks.commit_control(
        layout,
        f"Spec {task_id}",
        tasks.task_control_paths(layout, task),
    )
    ledger.append_event(
        str(project["id"]),
        "spec",
        status="completed",
        idempotency_key=(
            f"{project['id']}:spec:{task_id}:"
            f"r{tasks.attempt_number(task)}"
        ),
        artifact_refs=[ref],
        payload={
            "request": current,
            "requirements": list(spec.get("requirements") or []),
            "dependencies": [
                {
                    "name": item.get("name"),
                    "mode": item.get("mode"),
                }
                for item in (spec.get("external_dependencies") or [])
            ],
        },
        generation=ledger.current_generation(str(project["id"])),
    )
    log(
        f"[spec] {project['id']}: task {task_id}: formal specification "
        f"written ({ref})"
    )
    return updated


def _apply_progress_decision(
    settings: Settings,
    ledger: Ledger,
    project: dict[str, Any],
    layout: ProjectLayout,
    task: dict[str, Any],
    task_id: str,
    control: dict[str, Any],
    client: ModelClient | None,
    log: Callable[[str], None],
) -> None:
    """Apply the controlling agent's decision at a progress checkpoint.

    The attempt stopped where it was; the task keeps its status until this
    decision changes it. Continue is handled inside the agent and never
    reaches here.
    """

    from . import runtime_ops

    from . import controller

    operation = str(control.get("operation") or "").strip().lower()
    reason = str(
        control.get("reason") or control.get("summary") or ""
    ).strip()
    feedback = [
        str(item).strip()
        for item in (control.get("feedback") or [])
        if str(item).strip()
    ]
    issue = str(control.get("issue") or "").strip()
    question = str(control.get("question") or "").strip()
    if operation not in controller.decision_operations("task_progress"):
        log(
            f"[controller] task {task_id}: operation {operation!r} is not "
            "offered at task_progress; refused"
        )
        return
    if operation in {"task_cancel", "cancel"}:
        tasks.cancel_task(layout, task_id)
        log(f"[controller] task {task_id}: cancelled at a progress checkpoint")
        return
    if operation in {"block", "stop", "ask_user"}:
        stored = tasks.get_task(layout, task_id) or task
        data = dict(stored.get("result") or {})
        data["summary"] = (
            question or reason or "stopped by the controlling agent"
        )
        tasks.update_task(
            layout,
            task_id,
            status="blocked",
            finished_at=_now(),
            result=data,
        )
        log(
            f"[controller] task {task_id}: {operation}: "
            f"{data['summary'][:200]}"
        )
        return
    if operation in {"task_restart", "task_respec", "respec"}:
        try:
            runtime_ops._rewrite_specification(
                settings,
                ledger,
                project,
                layout,
                task,
                client,
                log,
                requested_changes=issue or reason,
                restart=operation == "task_restart",
                run=False,
            )
        except Exception as exc:  # noqa: BLE001 - keep the task runnable
            log(f"[controller] task {task_id}: {operation}: {exc}")
        tasks.update_task(
            layout,
            task_id,
            status="pending",
            started_at="",
            finished_at="",
        )
        log(
            f"[controller] task {task_id}: {operation}: queued with the "
            "rewritten specification"
        )
        return
    if operation in {"task_rework", "rework", "reject"}:
        tasks.rework_task(
            layout,
            task_id,
            feedback
            or [reason or "The controlling agent returned the work."],
        )
        log(f"[controller] task {task_id}: rework")
        return
    if operation in {
        "task_finalize",
        "task_pause",
        "task_handover",
    }:
        operation_args = dict(control.get("args") or {})
        operation_args.setdefault("task_id", task_id)
        try:
            text = runtime_ops.run_operation(
                settings,
                ledger,
                project,
                operation,
                operation_args,
                client,
                log,
            )
        except ValueError as exc:
            log(f"[controller] task {task_id}: {operation}: {exc}")
        else:
            log(f"[controller] task {task_id}: {operation}: {text}")
        return
    if operation in {"retry", "task_retry"}:
        tasks.retry_task(layout, task_id)
        log(f"[controller] task {task_id}: retry")
        return
    log(
        f"[controller] task {task_id}: operation {operation!r} cannot be "
        "applied at task_progress; refused"
    )


def _commit_task_control(
    layout: ProjectLayout, task_id: str, message: str
) -> None:
    """Commit only the control artifacts the runtime wrote for this task."""

    task = tasks.get_task(layout, task_id)
    paths = (
        tasks.task_control_paths(layout, task)
        if task is not None
        else []
    )
    tasks.commit_control(layout, message, paths)


def _run_task(
    settings: Settings,
    ledger: Ledger,
    project: dict[str, Any],
    layout: ProjectLayout,
    task: dict[str, Any],
    client: ModelClient | None,
    log: Callable[[str], None],
) -> bool:
    with preemption.project_scope(
        project,
        layout,
        settings=settings,
        ledger=ledger,
        client=client,
        log=log,
    ) as slot:
        return _run_task_in_scope(
            settings,
            ledger,
            project,
            layout,
            task,
            client,
            log,
            slot,
        )


def _run_task_in_scope(
    settings: Settings,
    ledger: Ledger,
    project: dict[str, Any],
    layout: ProjectLayout,
    task: dict[str, Any],
    client: ModelClient | None,
    log: Callable[[str], None],
    slot: preemption.ProjectSlot | None,
) -> bool:
    task_id = str(task["id"])
    if str(task.get("status") or "") == "cancelled" or specs.cancelled(
        layout, task
    ):
        stored = tasks.get_task(layout, task_id) or task
        if stored.get("status") != "cancelled":
            tasks.cancel_task(layout, task_id)
        log(
            f"[daemon] {project['id']}: task {task_id} is cancelled; "
            "not started"
        )
        return True
    release_id = str(task.get("release_id") or "")
    if release_id:
        release = load_release(layout, release_id)
        if (
            release is not None
            and str(release.get("status") or "") == "stopped"
        ):
            log(
                f"[daemon] {project['id']}: release {release_id} is stopped "
                f"by the owner; task {task_id} is not started"
            )
            return True
    adapter = adapter_for(
        project_model_name(layout.control)
    )
    policy = model_adapters.project_policy(settings, layout.control)
    local_answers = answers_supplied_locally(client)
    if not local_answers and adapter.defer(policy, settings.peak_hours):
        log(
            f"[daemon] {project['id']}: "
            + adapter.defer_message(
                policy,
                settings.peak_hours,
                tz_name=settings.timezone,
            )
        )
        return False
    stored = dict(task.get("result") or {})
    stored.pop("retry_after", None)
    tasks.update_task(
        layout,
        task_id,
        status="running",
        started_at=_now(),
        result=stored,
    )
    log(f"[daemon] {project['id']}: starting task {task_id}")
    activity.step(
        layout,
        actor=activity.ACTOR_RUNTIME,
        stage="execution",
        action="start the task",
        target=str(task.get("title") or task_id),
        work="task",
        work_id=task_id,
        title=str(task.get("title") or ""),
    )
    raced = tasks.get_task(layout, task_id) or task
    if str(raced.get("status") or "") == "paused":
        tasks.update_task(
            layout,
            task_id,
            status="paused",
            result=dict(raced.get("result") or {}),
        )
        log(f"[daemon] {project['id']}: task {task_id} paused before start")
        return True
    step_gate = (
        None
        if local_answers
        else adapter.step_gate(policy, settings.peak_hours, log=log)
    )
    if client is None:
        model = build_model_client(
            settings.home, log=log, gate=step_gate
        )
    else:
        model = client
        set_gate = getattr(model, "set_gate", None)
        if callable(set_gate):
            set_gate(step_gate)
    if model is not None:
        model = preemption.wrap_model_client(model)
        if slot is not None:
            slot.set_client(model)
    if model is None:
        tasks.update_task(
            layout,
            task_id,
            status="failed",
            finished_at=_now(),
            result={
                "summary": "no model configured for the coding agent",
                "failure": _failure(
                    "external",
                    "no model configured",
                    retryable=False,
                ),
            },
        )
        log(f"[daemon] {project['id']}: task {task_id} has no model client")
        handle_failure(
            settings, ledger, project, layout, task_id, None, log
        )
        return True
    resume_stage = str(stored.pop("resume_stage", "") or "").strip()
    if resume_stage == "developer":
        # Files routed back to the task's own change set need the
        # implementation and completion steps, not a later pipeline stage.
        tasks.update_task(layout, task_id, result=stored)
        resume_stage = ""
    if resume_stage not in {"qa", "review"}:
        # Any stage that no longer exists starts from implementation.
        resume_stage = ""
    if resume_stage:
        tasks.update_task(layout, task_id, result=stored)
        log(
            f"[daemon] {project['id']}: resuming task {task_id} at "
            f"{resume_stage}"
        )
        try:
            process_task_result(
                settings,
                ledger,
                project,
                task,
                model,
                log,
                skip_qa=(resume_stage == "review"),
            )
        except Exception as exc:  # noqa: BLE001 - the daemon stays up
            current = tasks.get_task(layout, task_id) or task
            tasks.update_task(
                layout,
                task_id,
                status="failed",
                finished_at=_now(),
                result={
                    **dict(current.get("result") or {}),
                    "summary": f"resumed pipeline failed: {exc}",
                    "failure": _failure(
                        "external",
                        f"resumed pipeline failed: {exc}",
                        retryable=False,
                    ),
                },
            )
            log(
                f"[daemon] {project['id']}: task {task_id} resume "
                f"failed: {exc}"
            )
        handle_failure(
            settings, ledger, project, layout, task_id, model, log
        )
        try:
            _commit_task_control(layout, task_id, f"Task {task_id}: result")
        except Exception:  # noqa: BLE001 - a commit must not stop the daemon
            pass
        return True
    try:
        if settings.free_text_spec:
            task = _ensure_formal_spec(
                settings,
                ledger,
                project,
                layout,
                task,
                model,
                log,
            )
    except (specs.SpecError, dependencies.DependencyError) as exc:
        data = dict(task.get("result") or {})
        data["summary"] = f"specification blocked: {exc}"
        data["failure"] = _failure(
            "external", str(exc), retryable=False
        )
        tasks.update_task(
            layout,
            task_id,
            status="failed",
            finished_at=_now(),
            result=data,
        )
        log(
            f"[spec] {project['id']}: task {task_id} blocked: {exc}"
        )
        handle_failure(
            settings, ledger, project, layout, task_id, model, log
        )
        try:
            _commit_task_control(layout, task_id, f"Task {task_id}: result")
        except Exception:  # noqa: BLE001 - a commit must not stop the daemon
            pass
        return True
    try:
        result = CodingAgent(settings, ledger, model).run(
            project, task, log
        )
        if getattr(result, "control", None):
            try:
                _apply_progress_decision(
                    settings,
                    ledger,
                    project,
                    layout,
                    task,
                    task_id,
                    result.control,
                    model,
                    log,
                )
            except Exception as exc:  # noqa: BLE001 - keep the task runnable
                log(
                    f"[controller] task {task_id}: progress decision "
                    f"failed: {exc}; queued again"
                )
                tasks.retry_task(layout, task_id)
            try:
                _commit_task_control(layout, task_id, f"Task {task_id}: result")
            except Exception:  # noqa: BLE001
                pass
            return True
        if result.status == "paused":
            tasks.update_task(
                layout, task_id, status="paused", finished_at=""
            )
            log(
                f"[daemon] {project['id']}: task {task_id} paused "
                "while it ran"
            )
            return True
        spec_blocked = False
        if result.status == "done":
            stored = tasks.get_task(layout, task_id) or task
            issues = [
                item
                for item in (
                    (stored.get("result") or {}).get("spec_issues") or []
                )
                if isinstance(item, dict)
            ]
            if issues:
                spec_blocked = True
                _handle_spec_issues(
                    settings,
                    ledger,
                    project,
                    layout,
                    stored,
                    issues,
                    model,
                    log,
                )
        if (
            result.status == "done"
            and not spec_blocked
            and (settings.task_qa or settings.task_review)
        ):
            # The agent's own "done" is not the final state: QA and review
            # still have to run. Keep the task running so an interrupted
            # process is recovered instead of being finished unchecked.
            tasks.update_task(layout, task_id, status="running")
            try:
                process_task_result(
                    settings, ledger, project, task, model, log
                )
            except Exception as exc:  # noqa: BLE001 - the pipeline must not crash
                stored = tasks.get_task(layout, task_id) or task
                tasks.update_task(
                    layout,
                    task_id,
                    status="failed",
                    result={
                        **dict(stored.get("result") or {}),
                        "summary": f"post-agent pipeline failed: {exc}",
                        "failure": _failure(
                            "external",
                            f"post-agent pipeline failed: {exc}",
                            retryable=False,
                        ),
                    },
                )
                log(
                    f"[task] {project['id']}: {task_id} "
                    f"post-agent pipeline crashed: {exc}"
                )
    except Exception as exc:  # noqa: BLE001 - one task must not kill the daemon
        trace = traceback.format_exc(limit=12)
        failure = _classify_crash(exc)
        failure["traceback"] = trace[-4000:]
        tasks.update_task(
            layout,
            task_id,
            status="failed",
            finished_at=_now(),
            result={
                "summary": f"agent crashed: {exc}",
                "failure": failure,
            },
        )
        log(
            f"[daemon] {project['id']}: task {task_id} "
            f"crashed: {exc}\n{trace}"
        )
    handle_failure(
        settings, ledger, project, layout, task_id, model, log
    )
    try:
        _commit_task_control(layout, task_id, f"Task {task_id}: result")
    except Exception:  # noqa: BLE001 - a commit must not stop the daemon
        pass
    return True


def _project_client(
    settings: Settings,
    layout: ProjectLayout,
    client: ModelClient | None,
    log: Callable[[str], None],
) -> ModelClient | None:
    """The model client for one project, with its per-step peak gate attached."""

    adapter = adapter_for(
        project_model_name(layout.control)
    )
    policy = model_adapters.project_policy(settings, layout.control)
    gate = (
        None
        if answers_supplied_locally(client)
        else adapter.step_gate(policy, settings.peak_hours, log=log)
    )
    if client is None:
        model = build_model_client(settings.home, log=log, gate=gate)
    else:
        model = client
        set_gate = getattr(model, "set_gate", None)
        if callable(set_gate):
            set_gate(gate)
    model = preemption.wrap_model_client(model)
    if model is not None:
        preemption.set_current_client(model)
    return model


def _select_next_release(
    settings: Settings,
    ledger: Ledger,
    project: dict[str, Any],
    layout: ProjectLayout,
    client: ModelClient | None,
    log: Callable[[str], None],
) -> dict[str, Any]:
    """Run the next-release selection stage when no release is active."""

    try:
        if release_selection.active_release(layout) is not None:
            return {"status": "skipped", "chosen": None, "changed": False}
        offered = release_selection.candidates(layout)
        if len(offered) > 1 or any(
            item.get("kind") == "roadmap_entry" for item in offered
        ):
            client = _project_client(settings, layout, client, log)
        return release_selection.run_selection(
            layout,
            client=client,
            log=log,
            ledger=ledger,
            project=project,
            settings=settings,
        )
    except Exception as exc:  # noqa: BLE001 - keep the daemon up
        log(f"[selection] {project['id']}: failed: {exc}")
        return {"status": "error", "chosen": None, "changed": False}


def _take_up_message(
    settings: Settings,
    ledger: Ledger,
    project: dict[str, Any],
    layout: ProjectLayout,
    path: Path,
    message: dict[str, Any],
    client: ModelClient,
    log: Callable[[str], None],
) -> bool:
    """Act on one kept owner message, once, at a working-cycle boundary.

    The message is claimed before it is acted on, so a later cycle or a restart
    of the engine between the two never acts on it a second time. It goes
    through the same router every other surface uses, so the action it asks for
    is decided against the result the finished cycle recorded. The router used
    here acts instead of keeping the message again: the engine holds its
    runtime lease for the whole time it works, and the project's work in
    progress outlives the cycle that just closed, so the ingest guard would
    otherwise defer the message to the end of the release.
    """

    from .chat import CommandRouter

    project_id = str(project["id"])
    taken = pending.take_up(layout, path)
    if taken is None:
        log(
            f"[daemon] {project_id}: a kept owner message could not be "
            "taken up"
        )
        return False
    chat_id = session_store.ledger_key(message.get("session"))
    ledger.set_session(chat_id, project_id)
    router = CommandRouter(
        settings,
        ledger,
        daemon_enabled=True,
        agent=ProjectAgent(settings, ledger, client),
        keep_when_running=False,
    )
    try:
        with preemption.owner_message_guard():
            reply = router.handle(
                chat_id,
                str(message.get("text") or ""),
                str(message.get("actor") or "local"),
            )
    except Exception as exc:  # noqa: BLE001 - one message must not stop the daemon
        pending.settle(taken, "failed", str(exc))
        log(f"[daemon] {project_id}: a kept owner message failed: {exc}")
        return True
    if reply.failed:
        pending.settle(taken, "failed", reply.text)
        log(
            f"[daemon] {project_id}: a kept owner message failed: "
            f"{reply.text}"
        )
        return True
    pending.settle(taken, "acted", reply.text)
    log(f"[daemon] {project_id}: took up a kept owner message")
    return True


def _project_releases(
    settings: Settings,
    ledger: Ledger,
    project: dict[str, Any],
    layout: ProjectLayout,
    client: ModelClient | None,
    log: Callable[[str], None],
) -> list[str]:
    with preemption.project_scope(
        project,
        layout,
        settings=settings,
        ledger=ledger,
        client=client,
        log=log,
    ) as slot:
        scoped = _project_client(settings, layout, client, log)
        if slot is not None and scoped is not None:
            slot.set_client(scoped)
        return process_releases(
            settings, ledger, project, layout, scoped, log
        )


def run_once(
    settings: Settings,
    ledger: Ledger,
    log: Callable[[str], None] = print,
    client: ModelClient | None = None,
) -> list[str]:
    """Run every project that has pending work. Returns processed project ids."""

    with preemption.daemon_scope(
        settings, ledger, log, client=client
    ) as controller:
        return _run_once_in_scope(
            settings, ledger, log, client, controller=controller
        )


def _unique_projects(
    ledger: Ledger, log: Callable[[str], None]
) -> list[dict[str, Any]]:
    """The projects to work on, skipping a second record of one workspace."""

    projects: list[dict[str, Any]] = []
    seen: dict[str, str] = {}
    for project in ledger.list_projects():
        project_id = project["id"]
        workspace = str(Path(project["workspace"]).resolve())
        owner = seen.get(workspace)
        if owner is not None:
            log(
                f"[daemon] {project_id}: duplicate workspace of "
                f"{owner}; skipped"
            )
            continue
        seen[workspace] = project_id
        projects.append(project)
    return projects


def _project_has_work(
    ledger: Ledger, project: dict[str, Any], layout: ProjectLayout
) -> bool:
    """Whether the project has work to advance now.

    A waiting project - one waiting for an owner answer, a human decision at a
    staging gate, a paused task, a blocked task or a stopped release - has no
    work in progress and never takes one of the places kept for projects being
    worked on.
    """

    project_id = str(project["id"])
    if pending.waiting(layout):
        return True
    if project_is_done(ledger, project_id):
        return True
    if eligible_pending_task(layout) is not None:
        return True
    if any(
        str(task.get("status") or "") in {"running", "review", "failed"}
        for task in tasks.list_tasks(layout)
    ):
        return True
    if (
        release_selection.active_release(layout) is None
        and release_selection.candidates(layout)
    ):
        return True
    if questions.pending(layout):
        return False
    if tasks.waiting_pending(layout):
        return False
    if tasks.blocked_pending(layout):
        return False
    if stopped_release(layout) is not None:
        return False
    if any(
        str(task.get("status") or "") == "paused"
        for task in tasks.list_tasks(layout)
    ):
        return False
    if awaits_approval(ledger, project_id):
        return False
    if has_blocking_reconciliation(Path(project["workspace"])):
        return False
    if layout.metadata().get("mode") == "brownfield":
        return False
    return True


def _run_project_once(
    settings: Settings,
    ledger: Ledger,
    project: dict[str, Any],
    client: ModelClient | None,
    log: Callable[[str], None],
) -> bool:
    """Advance one project through one synchronous iteration."""

    project_id = str(project["id"])
    processed = False
    for task_id in retry_failed_pushes(settings, ledger, project):
        log(
            f"[daemon] {project_id}: pushed {task_id} "
            "after an earlier failure"
        )
    layout = ProjectLayout.detect(project["workspace"])
    adapter = adapter_for(project_model_name(layout.control))
    policy = model_adapters.project_policy(settings, layout.control)
    held = not answers_supplied_locally(client) and adapter.defer(
        policy, settings.peak_hours
    )
    if not held:
        # The boundary of the previous working cycle: nothing is running
        # for this project now, so its result is recorded and the owner's
        # messages are decided against it before new work begins.
        waiting = pending.waiting(layout)
        if waiting:
            queued_client = _project_client(
                settings, layout, client, log
            )
            if queued_client is not None:
                for path, message in waiting:
                    if not _take_up_message(
                        settings,
                        ledger,
                        project,
                        layout,
                        path,
                        message,
                        queued_client,
                        log,
                    ):
                        break
                processed = True
    try:
        routed = escalation_routing.route_escalated_files(
            settings,
            ledger,
            project,
            layout,
            log,
        )
    except Exception as exc:  # noqa: BLE001 - keep the daemon up
        log(
            f"[escalations] {project_id}: routing failed: {exc}"
        )
        routed = []
    if routed:
        for action in routed:
            log(f"[escalations] {project_id}: {action}")
        processed = True
    if project_is_done(ledger, project_id):
        actions = _project_releases(
            settings, ledger, project, layout, client, log
        )
        if any(
            action.startswith(RELEASE_WORK_ACTIONS)
            for action in actions
        ):
            processed = True
        return processed
    layout = ProjectLayout.detect(project["workspace"])
    recovered = tasks.recover_running(layout)
    for task in recovered:
        log(
            f"[daemon] {project_id}: recovered interrupted task "
            f"{task['id']} ({task['status']})"
        )
    release_actions = _project_releases(
        settings, ledger, project, layout, client, log
    )
    if any(
        action.startswith(RELEASE_WORK_ACTIONS)
        for action in release_actions
    ):
        processed = True
    with preemption.project_scope(
        project,
        layout,
        settings=settings,
        ledger=ledger,
        client=client,
        log=log,
    ):
        chosen_next = _select_next_release(
            settings, ledger, project, layout, client, log
        )
    if chosen_next.get("changed"):
        processed = True
    if chosen_next.get("status") in {
        "rejected",
        "unavailable",
        "error",
    }:
        # Candidates exist and none was chosen; starting pending work
        # would substitute an arbitrary choice for the selection.
        return processed
    task = eligible_pending_task(layout)
    if task is None and tasks.waiting_pending(layout):
        return processed
    if task is None and stopped_release(layout) is not None:
        # The owner stopped the release: no further task of it starts
        # work until the owner resumes it.
        log(f"[daemon] {project_id}: release stopped by the owner")
        return processed
    if task is not None:
        if _run_task(
            settings, ledger, project, layout, task, client, log
        ):
            processed = True
        return processed
    if any(
        str(item.get("status") or "") == "paused"
        for item in tasks.list_tasks(layout)
    ):
        # A pause holds only its own task; other pending tasks were
        # already offered above. With nothing runnable left, report it.
        log(f"[daemon] {project['id']}: task paused")
        return processed
    if layout.metadata().get("mode") == "brownfield":
        # No pending task: idle. A blocked/retrying task is visible in
        # the project state instead of a log line on every cycle.
        return processed
    if awaits_approval(ledger, project_id):
        log(f"[daemon] {project_id}: waiting for staging approval")
        return processed
    workspace = Path(project["workspace"])
    if has_blocking_reconciliation(workspace):
        log(f"[daemon] {project_id}: waiting for a reconciliation decision")
        return processed
    try:
        log(f"[daemon] {project_id}: running iteration")
        Orchestrator(settings, ledger).run(project_id)
        processed = True
    except Exception as exc:  # noqa: BLE001 - one project must not kill the daemon
        log(f"[daemon] {project_id}: stopped: {exc}")
    return processed


_worker_lock = threading.Lock()
_active_workers: dict[str, threading.Thread] = {}


def project_work_running(project_id: str | None = None) -> bool:
    """Whether daemon worker threads are advancing project work right now.

    With a project id, whether a worker thread of the running cycle is working
    on that project.
    """

    with _worker_lock:
        if project_id is None:
            return bool(_active_workers)
        return str(project_id) in _active_workers


def project_worker_elsewhere(project_id: str) -> bool:
    """Whether a worker thread other than this one is working on the project."""

    if preemption.holds_project(str(project_id)):
        # The caller holds the project for its own operation.
        return False
    with _worker_lock:
        thread = _active_workers.get(str(project_id))
    return thread is not None and thread is not threading.current_thread()


def _run_once_in_scope(
    settings: Settings,
    ledger: Ledger,
    log: Callable[[str], None] = print,
    client: ModelClient | None = None,
    *,
    controller: preemption.Controller | None = None,
) -> list[str]:
    """Work on every project now, each in its own synchronous worker thread.

    At most the configured number of projects with work in progress run at
    once; a waiting project holds no place and never delays the others. A
    cycle that already drives the projects owns their work, so a nested call -
    such as a runtime operation triggered by a request served at a step
    boundary - starts no second worker for any project.
    """

    from . import daemon_config

    if project_work_running():
        log("[daemon] a cycle is already working on the projects")
        return []
    limit = daemon_config.max_projects(Path(settings.home))
    projects = _unique_projects(ledger, log)
    ordered_ids = [str(project["id"]) for project in projects]
    results: dict[str, bool] = {}
    results_lock = threading.Lock()
    completed: queue.Queue[str] = queue.Queue()
    fatal: list[BaseException] = []
    conflicts: list[ReleaseConflict] = []
    fatal_lock = threading.Lock()
    threads: list[threading.Thread] = []
    working: deque[dict[str, Any]] = deque()
    waiting: list[dict[str, Any]] = []
    held = preemption.held_projects()
    for project in projects:
        if str(project["id"]) in held:
            # This thread is serving an operation of the project now; its
            # own work waits until that operation ends.
            continue
        try:
            layout = ProjectLayout.detect(project["workspace"])
            has_work = _project_has_work(ledger, project, layout)
        except Exception:  # noqa: BLE001 - the worker reports its failure
            has_work = True
        if has_work:
            working.append(project)
        else:
            waiting.append(project)

    server = getattr(controller, "server", None)
    supervise = bool(
        server is not None and not getattr(controller, "project_id", "")
    )

    def serve_supervisor() -> None:
        """Answer the supervisor's own operations while the workers run."""

        if not supervise:
            return
        try:
            server.serve_pending()
        except Exception as exc:  # noqa: BLE001 - a report never stops the cycle
            log(
                "[daemon] request failed: "
                f"{type(exc).__name__}: {exc}"
            )

    def run_project(project: dict[str, Any], counted: bool) -> None:
        project_id = str(project["id"])
        processed = False
        scope = (
            preemption.worker_scope(controller, project_id=project_id)
            if controller is not None
            else contextlib.nullcontext()
        )
        try:
            # The whole iteration is this project's own work, so a step
            # boundary anywhere inside it - in a stage or between stages -
            # takes up a waiting owner message of this project.
            with (
                scope,
                preemption.project_work(project_id),
                preemption.project_scope(
                    project,
                    ProjectLayout.detect(str(project["workspace"])),
                    settings=settings,
                    ledger=ledger,
                    client=client,
                    log=log,
                ),
            ):
                processed = _run_project_once(
                    settings, ledger, project, client, log
                )
                # Requests that arrived for this project after its last step
                # wait in its queue. The project's own worker takes them up
                # before the cycle ends, so a message or command is never left
                # queued while the daemon finishes its cycle.
                preemption.checkpoint()
        except ReleaseConflict as exc:
            # An owner message changed the same release while a background
            # step still held its older copy. The newer state on disk stands
            # and the caller reloads it.
            with fatal_lock:
                conflicts.append(exc)
        except Exception as exc:  # noqa: BLE001 - one project must not stop the daemon
            log(
                f"[daemon] {project_id}: iteration failed: "
                f"{type(exc).__name__}: {exc}"
            )
        except BaseException as exc:  # noqa: BLE001 - engine stops propagate
            with fatal_lock:
                fatal.append(exc)
        finally:
            with results_lock:
                results[project_id] = processed
            with _worker_lock:
                if _active_workers.get(project_id) is threading.current_thread():
                    del _active_workers[project_id]
            if counted:
                completed.put(project_id)

    def start(project: dict[str, Any], counted: bool) -> None:
        project_id = str(project["id"])
        thread = threading.Thread(
            target=run_project,
            args=(project, counted),
            name=f"forgel-project-{project_id}",
            daemon=True,
        )
        with _worker_lock:
            if project_id in _active_workers:
                log(f"[daemon] {project_id}: already being worked on; skipped")
                if counted:
                    completed.put(project_id)
                return
            _active_workers[project_id] = thread
        threads.append(thread)
        try:
            thread.start()
        except BaseException:
            with _worker_lock:
                if _active_workers.get(project_id) is thread:
                    del _active_workers[project_id]
            raise

    def failed() -> bool:
        with fatal_lock:
            return bool(fatal)

    for project in waiting:
        start(project, False)
    running = 0

    def finished_project() -> bool:
        while True:
            try:
                completed.get(timeout=0.02)
                return True
            except queue.Empty:
                serve_supervisor()
                if failed():
                    return False

    while working or running:
        while working and running < limit and not failed():
            start(working.popleft(), True)
            running += 1
        if running == 0 or failed():
            break
        if not finished_project():
            break
        running -= 1
    for thread in threads:
        while thread.is_alive():
            thread.join(timeout=0.02)
            serve_supervisor()
    if failed():
        raise fatal[0]
    if conflicts:
        raise conflicts[0]
    return [project_id for project_id in ordered_ids if results.get(project_id)]


def next_retry_wait(ledger: Ledger) -> float | None:
    """Seconds until the earliest pending retry, if any."""

    now = datetime.now(timezone.utc)
    moments: list[datetime] = []
    for project in ledger.list_projects():
        layout = ProjectLayout.detect(project["workspace"])
        moments.extend(tasks.retry_times(layout))
        for release in list_releases(layout):
            status = str(release.get("status") or "")
            if status == "tagged":
                # A tagged release may still be missing its provider
                # publication; retry it on the same schedule.
                moment = str(
                    release.get("provider_retry_at") or ""
                ).strip()
            elif status in {"failed", "partial"}:
                moment = str(release.get("next_at") or "").strip()
            else:
                continue
            if not moment:
                continue
            try:
                moments.append(datetime.fromisoformat(moment))
            except ValueError:
                continue
    future = [moment for moment in moments if moment > now]
    if not future:
        return None
    return max(1.0, min((min(future) - now).total_seconds(), 3600.0))


DAEMON_HEARTBEAT_SECONDS = 300.0
DAEMON_STALE_SECONDS = 1_200.0
DAEMON_STOP_SECONDS = 10.0


def _timed_seconds(
    home: Path | None, name: str, default: float
) -> float:
    """One daemon timing, resolved through the engine settings catalog."""

    from . import settings as settings_store

    try:
        value = float(settings_store.value(name, home=home))
    except (settings_store.SettingsError, TypeError, ValueError):
        return default
    return value if value > 0 else default


def _ledger_home(ledger: Ledger) -> Path:
    """The engine home a ledger belongs to."""

    return Path(getattr(ledger, "path", Path.cwd())).expanduser().parent


def _poll_seconds(settings: Settings, fallback: float) -> float:
    """How long the daemon waits between control cycles."""

    from . import settings as settings_store

    try:
        return float(
            settings_store.value(
                "daemon.interval", home=Path(settings.home)
            )
        )
    except settings_store.SettingsError:
        return fallback


def daemon_identity() -> tuple[int, str]:
    return os.getpid(), socket.gethostname()


def _worker_version() -> str:
    """The installed engine version a worker records when it starts."""

    try:
        from .engine_version import engine_version

        return engine_version()
    except Exception:  # noqa: BLE001 - a worker still runs without a version
        return ""


def _process_state(pid: int) -> str:
    """One-letter process state, or an empty string when it cannot be read."""

    try:
        stat = Path(f"/proc/{pid}/stat").read_text(encoding="utf-8")
    except OSError:
        stat = ""
    if stat:
        tail = stat.rsplit(")", 1)[-1].split()
        if tail:
            return tail[0]
    for _attempt in range(2):
        try:
            completed = subprocess.run(
                ["ps", "-o", "stat=", "-p", str(pid)],
                capture_output=True,
                text=True,
                timeout=10,
            )
        except (OSError, subprocess.SubprocessError):
            continue
        lines = completed.stdout.strip().splitlines()
        if lines:
            return lines[0].strip()[:1]
    return ""


def _process_alive(pid: int) -> bool:
    if pid <= 0:
        return False
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    except OSError:
        return True
    return not _process_state(pid).startswith("Z")


def _process_tokens(pid: int) -> list[str]:
    """The command line of one process, or an empty list."""

    try:
        raw = Path(f"/proc/{pid}/cmdline").read_bytes()
    except OSError:
        raw = b""
    if raw:
        tokens = [
            part.decode("utf-8", "replace")
            for part in raw.split(b"\0")
            if part
        ]
        if tokens:
            return tokens
    try:
        completed = subprocess.run(
            ["ps", "-ww", "-o", "args=", "-p", str(pid)],
            capture_output=True,
            text=True,
            timeout=10,
        )
    except (OSError, subprocess.SubprocessError):
        return []
    lines = completed.stdout.strip().splitlines()
    args = lines[0].strip() if lines else ""
    if not args:
        return []
    try:
        return shlex.split(args)
    except ValueError:
        return args.split()


def _same_path(left: str | Path, right: str | Path) -> bool:
    try:
        first = Path(left).expanduser().resolve()
        second = Path(right).expanduser().resolve()
    except (OSError, RuntimeError):
        return str(left) == str(right)
    return first == second


def _is_engine_launcher(token: str) -> bool:
    path = Path(token)
    name = path.name.lower()
    if name in {"forgel", "forgel.exe", "forgel-launcher.py"}:
        return True
    return name == "__main__.py" and path.parent.name == "forgel"


def _is_own_worker(pid: int, home: Path) -> bool:
    """Whether ``pid`` is this engine's own background daemon for ``home``.

    The recorded lock names the candidate; the command line confirms it is the
    engine's daemon rather than an unrelated process that reused the pid.
    """

    tokens = _process_tokens(pid)
    if not tokens:
        return False
    if any(token in {"--status", "--stop", "--ensure"} for token in tokens):
        return False
    joined = " ".join(tokens)
    if "daemon" in tokens:
        engine = any(_is_engine_launcher(token) for token in tokens)
        if not engine:
            engine = any(
                tokens[index] == "-m" and tokens[index + 1] == "forgel"
                for index in range(len(tokens) - 1)
            )
        if not engine:
            return False
    elif not (
        "run_daemon" in joined
        and ("forgel" in joined or "forgel.daemon" in joined)
    ):
        return False
    explicit = ""
    for index, token in enumerate(tokens):
        if token == "--home" and index + 1 < len(tokens):
            explicit = tokens[index + 1]
        elif token.startswith("--home="):
            explicit = token.split("=", 1)[1]
    if explicit and not _same_path(explicit, home):
        return False
    return True


def _live_daemon_owner(ledger: Ledger) -> dict[str, Any] | None:
    """The live worker recorded for this home, or None when it is gone."""

    stale_seconds = _timed_seconds(
        _ledger_home(ledger), "FORGEL_DAEMON_STALE", DAEMON_STALE_SECONDS
    )
    owner = ledger.daemon_lock_owner(stale_seconds)
    if owner is None:
        return None
    host = str(owner.get("host") or "")
    try:
        pid = int(owner.get("pid") or 0)
    except (TypeError, ValueError):
        pid = 0
    if host == socket.gethostname() and (
        pid <= 0 or not _process_alive(pid)
    ):
        return None
    return owner


def daemon_status(settings: Settings, ledger: Ledger) -> dict[str, Any]:
    """Whether this engine's background worker runs, and its version."""

    owner = _live_daemon_owner(ledger)
    if owner is None:
        return {
            "running": False,
            "pid": 0,
            "host": "",
            "version": "",
            "network_access": False,
        }
    try:
        pid = int(owner.get("pid") or 0)
    except (TypeError, ValueError):
        pid = 0
    return {
        "running": True,
        "pid": pid,
        "host": str(owner.get("host") or ""),
        "version": str(owner.get("version") or ""),
        "network_access": bool(owner.get("network_access") or 0),
    }


def stop_daemon(
    settings: Settings,
    ledger: Ledger,
    limit: float | None = None,
) -> dict[str, Any]:
    """End this engine's own background worker and report the outcome."""

    owner = _live_daemon_owner(ledger)
    if owner is None:
        return {
            "ok": True,
            "stopped": False,
            "running": False,
            "pid": 0,
            "host": "",
            "version": "",
            "reason": "",
        }
    try:
        pid = int(owner.get("pid") or 0)
    except (TypeError, ValueError):
        pid = 0
    host = str(owner.get("host") or "")
    version = str(owner.get("version") or "")
    result: dict[str, Any] = {
        "ok": False,
        "stopped": False,
        "running": True,
        "pid": pid,
        "host": host,
        "version": version,
        "reason": "",
    }
    if pid <= 0:
        result["reason"] = (
            "the recorded background worker has no valid process id"
        )
        return result
    if host != socket.gethostname():
        result["reason"] = (
            f"the background worker (pid {pid}) runs on host '{host}' and "
            "cannot be stopped from this machine"
        )
        return result
    if pid == os.getpid():
        result["reason"] = (
            "the background worker is the process that issued the request "
            f"(pid {pid}) and is not stopped"
        )
        return result
    if not _is_own_worker(pid, settings.home):
        result["reason"] = (
            f"the recorded background worker (pid {pid}) is not this "
            "engine's own daemon and is not stopped"
        )
        return result
    from .daemon_http import local_access_paths

    endpoints: dict[Path, int] = {}
    for endpoint in local_access_paths(settings.home):
        try:
            endpoints[endpoint] = endpoint.stat().st_ino
        except OSError:
            continue
    try:
        os.kill(pid, signal.SIGTERM)
    except ProcessLookupError:
        pass
    except OSError as exc:
        result["reason"] = (
            f"the background worker (pid {pid}) could not be stopped: {exc}"
        )
        return result
    wait = (
        limit
        if limit is not None
        else _timed_seconds(
            Path(settings.home), "FORGEL_DAEMON_STOP", DAEMON_STOP_SECONDS
        )
    )
    deadline = time.monotonic() + wait
    while time.monotonic() < deadline:
        if not _process_alive(pid):
            break
        time.sleep(0.1)
    if _process_alive(pid):
        result["reason"] = (
            f"the background worker (pid {pid}) did not stop when asked"
        )
        return result
    try:
        ledger.release_daemon_lock(pid, host)
    except Exception:  # noqa: BLE001 - the process is already gone
        pass
    for endpoint, endpoint_inode in endpoints.items():
        try:
            current = endpoint.stat().st_ino
        except OSError:
            current = None
        if current == endpoint_inode:
            try:
                endpoint.unlink()
            except OSError:
                pass
    return {
        "ok": True,
        "stopped": True,
        "running": False,
        "pid": pid,
        "host": host,
        "version": version,
        "reason": "",
    }


def acquire_daemon(
    ledger: Ledger, log: Callable[[str], None] = print
) -> tuple[int, str, threading.Event, threading.Event, threading.Thread] | None:
    """Take the single runtime slot, renewing it in the background.

    Returns the lease, or None when a live runtime already holds it. A lock
    whose heartbeat stopped arriving for the stale interval is taken over, so
    a crashed or frozen process never blocks the runtime forever.
    """

    pid, host = daemon_identity()
    home = _ledger_home(ledger)
    stale = _timed_seconds(home, "FORGEL_DAEMON_STALE", DAEMON_STALE_SECONDS)
    if not ledger.acquire_daemon_lock(pid, host, stale, _worker_version()):
        owner = ledger.daemon_lock_owner(stale)
        if owner is not None:
            log(
                "[daemon] another runtime holds the lock "
                f"(pid {owner['pid']} on {owner['host']}, "
                f"heartbeat {owner['heartbeat_at']})"
            )
        else:
            log("[daemon] another runtime holds the lock")
        return None
    stop = threading.Event()
    lost = threading.Event()
    interval = _timed_seconds(
        home, "FORGEL_DAEMON_HEARTBEAT", DAEMON_HEARTBEAT_SECONDS
    )

    def beat() -> None:
        while not stop.wait(interval):
            try:
                renewed = ledger.heartbeat_daemon_lock(pid, host)
            except Exception as exc:  # noqa: BLE001 - the lock decides
                # A transient database failure must not kill the heartbeat;
                # retry on the next interval instead of losing the lock.
                log(
                    f"[daemon] heartbeat failed: {exc}; retrying "
                    f"in {interval:g}s"
                )
                continue
            if not renewed:
                lost.set()
                log("[daemon] the lock was taken over; stopping")
                return

    thread = threading.Thread(target=beat, daemon=True)
    thread.start()
    from . import watchdog

    def renew() -> None:
        ledger.heartbeat_daemon_lock(pid, host)

    watchdog.set_lock_renewer(renew)
    return pid, host, stop, lost, thread


def release_daemon(
    ledger: Ledger,
    lease: tuple[int, str, threading.Event, threading.Event, threading.Thread],
    *,
    delete_lock: bool = True,
) -> None:
    pid, host, stop, _lost, thread = lease
    from . import watchdog

    watchdog.set_lock_renewer(None)
    stop.set()
    thread.join(5)
    if not delete_lock:
        # A signal-stopped daemon leaves the recorded slot to the stopping
        # command; a dead owner is already treated as absent by the ledger,
        # and a write here could stall the stop on a busy disk.
        return
    try:
        ledger.release_daemon_lock(pid, host)
    except Exception:  # noqa: BLE001 - the process is ending anyway
        pass


def _daemon_spawn_environment() -> dict[str, str]:
    """The caller's environment with relative paths pinned to its directory.

    The daemon runs in its own home so a malformed local file in the caller's
    directory cannot stop it from starting; relative path entries that named
    this engine copy or its files must keep pointing where the caller saw them.
    """

    environment = dict(os.environ)
    try:
        root = Path.cwd()
    except OSError:
        return environment
    raw_pythonpath = environment.get("PYTHONPATH")
    if raw_pythonpath:
        entries: list[str] = []
        for item in raw_pythonpath.split(os.pathsep):
            path = Path(item or ".")
            if not path.is_absolute():
                path = (root / path).resolve()
            entries.append(str(path))
        environment["PYTHONPATH"] = os.pathsep.join(entries)
    for name in (
        "FORGEL_HOME",
        "FORGEL_REGISTRY",
        "FORGEL_JURISDICTIONS",
        "FORGEL_SANDBOX_PROJECTS_ROOT",
    ):
        raw = environment.get(name, "").strip()
        if not raw:
            continue
        path = Path(raw).expanduser()
        if not path.is_absolute():
            environment[name] = str((root / path).resolve())
    return environment


def ensure_daemon(
    settings: Settings,
    ledger: Ledger,
    log: Callable[[str], None] = print,
) -> dict[str, Any]:
    """Start the daemon in the background when no live one is running.

    The daemon itself takes the lock, so two clients asking at the same time
    still leave exactly one daemon: the loser sees a live lock and exits.
    """

    from . import sqlite_requirement

    sqlite_requirement.require_supported()

    def _daemon_seconds(name: str, default: float) -> float:
        """Daemon timings resolved from this engine home."""

        return _timed_seconds(Path(settings.home), name, default)

    stale = _daemon_seconds("FORGEL_DAEMON_STALE", DAEMON_STALE_SECONDS)
    owner = ledger.daemon_lock_owner(stale)
    if owner is not None:
        return {
            "running": True,
            "started": False,
            "pid": owner["pid"],
            "host": owner["host"],
            "log": "",
        }
    log_path = Path(settings.home) / "daemon.log"
    log_path.parent.mkdir(parents=True, exist_ok=True)
    home_root = Path(settings.home).expanduser().resolve()
    launcher = Path(str(sys.argv[0] if sys.argv else "forgel"))
    if launcher.name == "__main__.py" and launcher.parent.name == "forgel":
        # The engine was started as ``python -m forgel``; the module entry is
        # the only way to start it again with the same package.
        prefix = [sys.executable, "-m", "forgel"]
    elif launcher.name.lower() in {
        "forgel",
        "forgel.exe",
        "forgel-launcher.py",
    } or _is_engine_launcher(str(launcher)):
        if not launcher.is_absolute():
            launcher = (Path.cwd() / launcher).resolve()
        prefix = [sys.executable, str(launcher)]
    else:
        # Started from a library call or an unrelated launcher (a test runner,
        # an interactive interpreter): the module entry uses the same
        # installed package or source tree.
        prefix = [sys.executable, "-m", "forgel"]
    argv = [*prefix, "daemon", "--home", str(home_root)]
    environment = _daemon_spawn_environment()
    with log_path.open("ab") as handle:
        child = subprocess.Popen(
            argv,
            cwd=str(home_root),
            env=environment,
            stdin=subprocess.DEVNULL,
            stdout=handle,
            stderr=subprocess.STDOUT,
            start_new_session=True,
            close_fds=True,
        )
    deadline = time.monotonic() + 3.0
    while time.monotonic() < deadline:
        owner = ledger.daemon_lock_owner(stale)
        if owner is not None:
            return {
                "running": True,
                "started": True,
                "pid": owner["pid"],
                "child": child.pid,
                "host": owner["host"],
                "log": str(log_path),
            }
        time.sleep(0.1)
    return {
        "running": False,
        "started": True,
        "pid": child.pid,
        "host": socket.gethostname(),
        "log": str(log_path),
    }


class _DaemonStopped(BaseException):
    """The daemon was asked to stop by a signal."""


# Listening endpoints left behind by a signal-stopped daemon stay open until
# the process exits; the kernel closes the descriptors, and the next start or
# the stopping command removes the endpoint file. Keeping the server object
# referenced prevents a slow close or unlink from delaying the stop.
_ABANDONED_SERVERS: list[Any] = []


def close_stale_activity(
    ledger: Ledger, log: Callable[[str], None] = print
) -> int:
    """Close the actions a previous process left running in each journal.

    The daemon holds the single runtime slot, so no other process is working
    on these projects: a running record whose owner is gone stopped with it
    and must not be reported as work still in progress.
    """

    closed = 0
    for project in ledger.list_projects():
        workspace = str(project.get("workspace") or "").strip()
        if not workspace:
            continue
        try:
            layout = ProjectLayout.detect(Path(workspace))
            closed += activity.close_stale(layout)
        except Exception:  # noqa: BLE001 - one journal never stops the loop
            continue
    if closed:
        log(f"[daemon] closed {closed} stale activity record(s)")
    return closed


def run_daemon(
    settings: Settings,
    ledger: Ledger,
    interval: float | None = None,
    once: bool = False,
    max_cycles: int | None = None,
    log: Callable[[str], None] = print,
    client: ModelClient | None = None,
) -> int:
    """Run the control-plane loop. Returns the number of cycles executed.

    ``interval`` overrides the configured cycle cadence; without one the
    ``daemon.interval`` setting applies and is read again on every cycle.
    """

    from . import settings as settings_store

    with settings_store.use_home(settings.home):
        return _run_daemon(
            settings,
            ledger,
            interval=interval,
            once=once,
            max_cycles=max_cycles,
            log=log,
            client=client,
        )


def _run_daemon(
    settings: Settings,
    ledger: Ledger,
    interval: float | None = None,
    once: bool = False,
    max_cycles: int | None = None,
    log: Callable[[str], None] = print,
    client: ModelClient | None = None,
) -> int:
    """The control-plane loop itself; see :func:`run_daemon`."""

    from . import daemon_config, settings as settings_store, sqlite_requirement

    sqlite_requirement.require_supported()
    if log is print:
        daemon_stream = sys.stdout

        def stable_log(message: str) -> None:
            try:
                print(message, file=daemon_stream, flush=True)
            except (OSError, ValueError):
                pass

        log = stable_log
    configured_interval = interval is None
    try:
        daemon_config.max_projects(Path(settings.home))
        if interval is None:
            interval = float(
                settings_store.value(
                    "daemon.interval", home=Path(settings.home)
                )
            )
    except (
        daemon_config.DaemonConfigError,
        settings_store.SettingsError,
    ) as exc:
        log(f"[daemon] {exc}")
        return 0
    lease = acquire_daemon(ledger, log)
    if lease is None:
        return 0
    pid, host, _stop, lost, _thread = lease
    cycles = 0
    previous: dict[int, Any] = {}
    server: Any = None
    stopped_by_signal = False
    network_access = False
    run_marker = test_wrapper.new_marker()
    previous_marker = os.environ.get(test_wrapper.RUN_MARKER_ENV)
    os.environ[test_wrapper.RUN_MARKER_ENV] = test_wrapper.markers_with(
        run_marker, previous_marker
    )
    try:
        try:
            close_stale_activity(ledger, log)
        except Exception as exc:  # noqa: BLE001 - startup never stops on it
            log(f"[daemon] stale activity could not be closed: {exc}")
        try:
            network_access = bool(
                daemon_config.get_value(
                    Path(settings.home), "daemon.network_access"
                )
            )
        except Exception as exc:  # noqa: BLE001 - exposure stays off
            log(f"[daemon] network access setting could not be read: {exc}")
            network_access = False
        if threading.current_thread() is threading.main_thread():

            def stop_on_signal(_signum: int, _frame: Any) -> None:
                nonlocal stopped_by_signal
                stopped_by_signal = True
                raise _DaemonStopped()

            previous[signal.SIGTERM] = signal.getsignal(signal.SIGTERM)
            signal.signal(signal.SIGTERM, stop_on_signal)
            # An inherited ignored disposition (a background launch or a
            # supervisor) never stops the daemon on the operator's interrupt.
            previous[signal.SIGINT] = signal.getsignal(signal.SIGINT)
            signal.signal(signal.SIGINT, stop_on_signal)
        from .forwarding import DaemonRequestServer

        try:
            server = DaemonRequestServer(
                settings.home, log, network_access=network_access
            )
        except OSError as exc:  # noqa: BLE001 - background work still runs
            log(f"[daemon] could not open the local HTTP interface: {exc}")
        if server is not None:
            try:
                ledger.set_daemon_network_access(
                    pid, host, network_access
                )
            except Exception:  # noqa: BLE001 - status never stops the loop
                pass
        with preemption.daemon_scope(
            settings, ledger, log, server=server, client=client
        ):
            while True:
                if lost.is_set():
                    log("[daemon] the lock was taken over; stopping")
                    return cycles
                if server is not None:
                    server.serve_pending()
                changed_while_running = False
                if is_paused(settings.home):
                    processed = []
                    log("[daemon] paused")
                else:
                    try:
                        processed = run_once(settings, ledger, log, client)
                    except ReleaseConflict as exc:
                        # An owner message changed the same release while a
                        # background step still held its older copy. The
                        # newer state on disk stands; reload and continue.
                        log(
                            "[daemon] work state changed while the "
                            f"iteration ran; reloading: {exc}"
                        )
                        processed = []
                        changed_while_running = True
                    except Exception as exc:  # noqa: BLE001 - the loop keeps serving
                        log(
                            "[daemon] iteration failed: "
                            f"{type(exc).__name__}: {exc}"
                        )
                        processed = []
                if server is not None:
                    server.serve_pending()
                cycles += 1
                if once or (max_cycles is not None and cycles >= max_cycles):
                    return cycles
                wait = (
                    _poll_seconds(settings, interval)
                    if configured_interval
                    else interval
                )
                if changed_while_running:
                    wait = 0.1
                elif not processed:
                    retry_wait = next_retry_wait(ledger)
                    if retry_wait is not None:
                        wait = retry_wait
                    log(f"[daemon] idle; next poll in {wait:g}s")
                if server is None:
                    time.sleep(wait)
                else:
                    deadline = time.monotonic() + wait
                    while True:
                        remaining = deadline - time.monotonic()
                        if remaining <= 0:
                            break
                        if server.wait(remaining):
                            break
    except _DaemonStopped:
        log("[daemon] stopped")
        return cycles
    finally:
        from . import activity, watchdog

        try:
            # The worker threads stop with the process; an action one of them
            # left open must not stay reported as running afterwards.
            activity.close_open()
        except Exception:  # noqa: BLE001 - stopping never fails on a report
            pass
        try:
            # Every process a task started, detached or not, ends with the
            # daemon that owned it; the stop still reports success.
            test_wrapper.terminate_marked([run_marker], grace=2.0)
        except Exception:  # noqa: BLE001 - stopping never fails on cleanup
            pass
        try:
            watchdog.cleanup_temp_files()
        except Exception:  # noqa: BLE001 - stopping never fails on cleanup
            pass
        try:
            test_wrapper.terminate_marked([run_marker], grace=0.2)
        except Exception:  # noqa: BLE001 - stopping never fails on cleanup
            pass
        if previous_marker is None:
            os.environ.pop(test_wrapper.RUN_MARKER_ENV, None)
        else:
            os.environ[test_wrapper.RUN_MARKER_ENV] = previous_marker
        for signum, handler in previous.items():
            signal.signal(signum, handler)
        release_daemon(ledger, lease, delete_lock=not stopped_by_signal)
        if server is not None:
            if stopped_by_signal:
                _ABANDONED_SERVERS.append(server)
            else:
                server.close()
