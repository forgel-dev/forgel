"""Question scope and interruption operations of the daemon API contract.

Pending question listing reads the agent questions of the caller's project
scope and labels each with the project it belongs to without changing any
question. Interruption is served by the running daemon itself: it stops a named
in-flight request through the daemon's request registry. An approval or staging
gate is never a question.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Mapping

from . import daemon_api, questions as question_store
from .i18n import t as _t
from .layout import ProjectLayout
from .ledger import Ledger
from .projects import ProjectError, resolve_project
from .session import get_session_project

# The operations this module serves inside the daemon.
HANDLED_OPERATIONS = frozenset({"questions", "interrupt"})


def _project_ref(project: Mapping[str, Any]) -> dict[str, str]:
    return {"id": str(project["id"]), "name": str(project["name"])}


def _envelope(
    ok: bool, kind: str, text: str = "", error: str = "", **payload: Any
) -> dict[str, Any]:
    data: dict[str, Any] = {
        "ok": bool(ok),
        "kind": kind,
        "text": text,
        "error": error,
    }
    data.update(payload)
    return data


def scope_project(
    ledger: Ledger, params: Mapping[str, Any]
) -> tuple[dict[str, Any] | None, str]:
    """The project the caller set for this request, or ``None`` in no-project mode.

    The project is the one the request names explicitly, or the one selected
    for the request's session. The daemon's active project is never used.
    """

    token = str(params.get("project") or "").strip()
    if not token:
        token = str(
            get_session_project(ledger, params.get("session")) or ""
        ).strip()
    if not token:
        return None, ""
    try:
        return resolve_project(ledger, token), ""
    except ProjectError as exc:
        return None, str(exc)


def pending_questions(
    ledger: Ledger, params: Mapping[str, Any]
) -> tuple[list[dict[str, Any]], dict[str, Any] | None, str]:
    """Every pending question of the caller's scope, oldest first.

    With a project set, only that project's pending questions are returned.
    With no project set, every project's pending questions are returned as one
    ordered list, each carrying the project it belongs to.
    """

    project, error = scope_project(ledger, params)
    if error:
        return [], None, error
    targets = (
        [project] if project is not None else [
            dict(item) for item in ledger.list_projects()
        ]
    )
    items: list[dict[str, Any]] = []
    for target in targets:
        layout = ProjectLayout.detect(str(target["workspace"]))
        ref = _project_ref(target)
        for question in question_store.pending(layout):
            item = question.payload()
            item["project"] = dict(ref)
            items.append(item)
    items.sort(
        key=lambda item: (
            str(item.get("asked_at") or ""),
            str(item.get("id") or ""),
        )
    )
    ref = _project_ref(project) if project is not None else None
    return items, ref, ""


def _question_text(item: Mapping[str, Any]) -> str:
    """One pending question and its options, for a person reading the list."""

    lines = [str(item.get("prompt") or "")]
    if item.get("multi_select"):
        lines.append("   " + _t("en", "client_question_multi"))
    for index, option in enumerate(item.get("options") or []):
        label = f"{chr(97 + index)}) {option.get('label', '')}"
        description = str(option.get("description") or "").strip()
        if description:
            label += " — " + description
        lines.append("   " + label)
    lines.append("   " + _t("en", "client_question_free_text"))
    return "\n".join(lines)


def list_questions(
    home: Path | str, params: Mapping[str, Any]
) -> dict[str, Any]:
    """List every pending question of the caller's scope, oldest first."""

    ledger = Ledger(Path(home) / "ledger.sqlite3")
    try:
        items, project, error = pending_questions(ledger, params)
    finally:
        ledger.close()
    if error:
        return _envelope(False, "questions", "", error)
    if items:
        lines = [_t("en", "client_questions_header", count=len(items))]
        for number, item in enumerate(items, 1):
            label = _question_text(item)
            if project is None:
                belonging = item.get("project") or {}
                label = f"[{belonging.get('id', '')}] " + label
            lines.append(f"{number}. " + label)
            lines.append(f"   [{item['id']}]")
        text = "\n".join(lines)
    else:
        text = _t("en", "client_questions_none")
    return _envelope(
        True, "questions", text, project=project, questions=items
    )


def interrupt_request(
    home: Path | str,
    params: Mapping[str, Any],
    registry: Any,
) -> dict[str, Any]:
    """Ask the daemon to stop the named running request."""

    target = str(params.get("request_id") or "").strip()
    if not target:
        raise daemon_api.ApiError(
            daemon_api.INVALID_PARAMS,
            "operation 'interrupt' requires a non-empty 'request_id'",
        )
    ledger = Ledger(Path(home) / "ledger.sqlite3")
    try:
        project, error = scope_project(ledger, params)
    finally:
        ledger.close()
    if error:
        return _envelope(False, "interrupt", "", error)
    scope = str(project["id"]) if project is not None else ""
    outcome = registry.interrupt(target, scope)
    interrupted = bool(outcome.get("interrupted"))
    reason = str(outcome.get("reason") or "")
    if interrupted:
        text = f"Request {target} was interrupted."
    else:
        detail = {
            "unknown": "no running request has this id",
            "finished": "the request already ended",
            "not_interruptible": "the request cannot be interrupted",
            "already_interrupted": (
                "the request is already being interrupted"
            ),
        }.get(reason, "nothing was interrupted")
        text = f"Nothing was interrupted: {detail}."
    payload: dict[str, Any] = {
        "request_id": target,
        "interrupted": interrupted,
        "reason": reason,
        "operation": str(outcome.get("operation") or ""),
    }
    if project is not None:
        payload["project"] = _project_ref(project)
    return _envelope(True, "interrupt", text, **payload)


def execute(
    operation: str,
    home: Path | str,
    params: Mapping[str, Any],
    registry: Any,
) -> dict[str, Any]:
    """Carry out one API operation this module serves."""

    if operation == "questions":
        return list_questions(home, params)
    if operation == "interrupt":
        return interrupt_request(home, params, registry)
    raise daemon_api.ApiError(
        daemon_api.UNSUPPORTED_OPERATION,
        f"the daemon does not support the operation '{operation}'",
    )
