"""Validity judgement of a returned audit or review result.

The gate checks a returned result against the recorded evidence it was
produced on. It never adds findings of its own and never replaces the audit
or the review: it only names why the returned result cannot be accepted.
"""

from __future__ import annotations

import json
import re
from typing import Any, Callable, Mapping, Sequence

from .model import ModelMessage
from .model_output import json_objects
from .native_tools import Action, ActionDeclaration, ParsedAction

BLOCKING_SEVERITIES = {"critical", "major"}
FINDING_ACTIONS = {"new_task", "rework", "product", "none"}
FAILED_QA = {"fail", "failed", "error"}

GATE_AGREE = "agree"
GATE_RETURN = "return"

FINDING_JUDGEMENT_SCHEMA = {
    "type": "object",
    "properties": {
        "index": {
            "type": "integer",
            "description": "1-based position of the finding in the returned "
            "verdict.",
        },
        "supported": {
            "type": "boolean",
            "description": "Whether the recorded evidence supports the "
            "finding.",
        },
        "reason": {
            "type": "string",
            "description": "Why the finding is retained or rejected.",
        },
        "evidence": {
            "type": "string",
            "description": "The recorded evidence relied on.",
        },
    },
    "required": ["index", "supported", "reason", "evidence"],
}


def _text(value: Any) -> str:
    return str(value or "").strip()


def _verdict(result: Mapping[str, Any]) -> str:
    return _text(result.get("verdict")).lower()


def _normalize(value: Any) -> str:
    text = re.sub(r"\s+", " ", _text(value)).strip().lower()
    return text.rstrip(".!?;:")


def _criterion_matches(requirement: Any, criterion: Any) -> bool:
    left = _normalize(requirement)
    right = _normalize(criterion)
    if not left or not right:
        return False
    if left == right:
        return True
    if min(len(left), len(right)) < 4:
        return False
    return left in right or right in left


def blocking_findings(
    result: Mapping[str, Any],
) -> list[tuple[int, Mapping[str, Any]]]:
    """Every critical or major finding, with its 1-based position."""

    found: list[tuple[int, Mapping[str, Any]]] = []
    for index, finding in enumerate(result.get("findings") or [], 1):
        if not isinstance(finding, Mapping):
            continue
        severity = _text(finding.get("severity")).lower()
        if severity in BLOCKING_SEVERITIES:
            found.append((index, finding))
    return found


def _check_label(check: Mapping[str, Any]) -> str:
    kind = _text(check.get("kind")).lower()
    label = "unit suite" if kind == "unit" else "program end-to-end"
    return f"{label} check `{_text(check.get('command'))}`"


def _check_exit_code(check: Mapping[str, Any]) -> int:
    try:
        return int(check.get("exit_code") or 0)
    except (TypeError, ValueError):
        return 1


def _task_evidence(
    task: Mapping[str, Any],
) -> tuple[bool, str]:
    """Whether a release task records evidence for its acceptance criteria."""

    status = _text(task.get("status")).lower()
    if status == "cancelled":
        return True, ""
    review = _text(
        task.get("review_status")
        if task.get("review_status") is not None
        else task.get("review")
    ).lower()
    qa = _text(
        task.get("qa_status")
        if task.get("qa_status") is not None
        else task.get("qa")
    ).lower()
    if status != "done":
        return False, f"the task is {status or 'not done'}"
    if review not in {"pass", "skipped"}:
        return False, f"the review is {review or 'missing'}"
    if qa not in {"pass", "review", "skipped"}:
        return False, f"QA is {qa or 'missing'}"
    return True, ""


def _finding_text(finding: Mapping[str, Any]) -> str:
    return (
        _text(finding.get("issue"))
        or _text(finding.get("behavior"))
        or _text(finding.get("evidence"))
    )


def audit_result_errors(
    result: Mapping[str, Any],
    evidence: Mapping[str, Any],
) -> list[str]:
    """Concrete reasons an audit result contradicts its recorded evidence."""

    verdict = _verdict(result)
    if verdict not in {"pass", "fail"}:
        return [
            "the audit result carries no valid verdict: \"verdict\" must be "
            "\"pass\" or \"fail\""
        ]
    findings = [
        item
        for item in (result.get("findings") or [])
        if isinstance(item, Mapping)
    ]
    blocking = blocking_findings(result)
    errors: list[str] = []
    if verdict == "pass":
        for check in evidence.get("required_checks") or []:
            if not isinstance(check, Mapping):
                continue
            code = _check_exit_code(check)
            if code != 0:
                errors.append(
                    "the verdict is pass while the required "
                    f"{_check_label(check)} failed with exit code {code}"
                )
        for index, finding in blocking:
            errors.append(
                "the verdict is pass while finding "
                f"{index} is blocking "
                f"({_text(finding.get('severity')).lower()}): "
                + (_finding_text(finding) or "no issue stated")
            )
        for row_index, row in enumerate(result.get("coverage") or [], 1):
            if not isinstance(row, Mapping):
                continue
            acceptance = [
                _text(item)
                for item in (row.get("acceptance") or [])
                if _text(item)
            ]
            evidence_text = _text(row.get("evidence"))
            requirement = (
                _text(row.get("requirement")) or f"row {row_index}"
            )
            if not acceptance:
                errors.append(
                    "the verdict is pass while coverage row "
                    f"{requirement!r} states no acceptance criterion"
                )
            elif not evidence_text:
                for criterion in acceptance:
                    errors.append(
                        "the verdict is pass while acceptance criterion "
                        f"{criterion!r} has no evidence in coverage row "
                        f"{requirement!r}"
                    )
        for task in evidence.get("tasks") or []:
            if not isinstance(task, Mapping):
                continue
            task_id = _text(task.get("id")) or "unknown task"
            criteria = [
                _text(item)
                for item in (task.get("acceptance") or [])
                if _text(item)
            ]
            has_evidence, reason = _task_evidence(task)
            if has_evidence:
                continue
            for criterion in criteria:
                errors.append(
                    "the verdict is pass while acceptance criterion "
                    f"{criterion!r} of task {task_id} has no evidence: "
                    f"{reason}"
                )
    else:
        if not findings:
            errors.append(
                "the verdict is fail but the result states no finding"
            )
        known_repos = {
            _text(item)
            for item in (evidence.get("known_repos") or [])
            if _text(item)
        }
        for index, finding in enumerate(findings, 1):
            text = _finding_text(finding)
            if not text:
                errors.append(
                    f"finding {index} states no concrete issue or evidence"
                )
            repo_id = _text(finding.get("repo_id"))
            if repo_id and known_repos and repo_id not in known_repos:
                errors.append(
                    f"finding {index} names repository {repo_id!r}, which is "
                    "not one of the project repositories: "
                    + (", ".join(sorted(known_repos)) or "(none)")
                )
            action = _text(finding.get("action")).lower()
            if action and action not in FINDING_ACTIONS:
                errors.append(
                    f"finding {index} names an unknown action "
                    f"{action!r}: " + (text or "no issue stated")
                )
            severity = _text(finding.get("severity")).lower()
            if severity in BLOCKING_SEVERITIES:
                if action not in {"new_task", "rework", "product"}:
                    errors.append(
                        f"finding {index} is blocking but has no usable "
                        f"action (action: {action or 'missing'}): "
                        + (text or "no issue stated")
                    )
    return errors


def review_result_errors(
    result: Mapping[str, Any],
    evidence: Mapping[str, Any],
) -> list[str]:
    """Concrete reasons a review result contradicts its recorded evidence."""

    verdict = _verdict(result)
    if verdict not in {"pass", "fail"}:
        return [
            "the review carries no valid verdict: \"verdict\" must be "
            "\"pass\" or \"fail\""
        ]
    requirements = [
        item
        for item in (result.get("requirements") or [])
        if isinstance(item, Mapping)
    ]
    blocking = [
        _text(item)
        for item in (result.get("blocking") or [])
        if _text(item)
    ]
    errors: list[str] = []
    criteria = [
        _text(item)
        for item in (evidence.get("criteria") or [])
        if _text(item)
    ]
    missing = [
        criterion
        for criterion in criteria
        if not any(
            _criterion_matches(item.get("requirement"), criterion)
            for item in requirements
        )
    ]
    if missing:
        errors.append(
            "the review does not cover every acceptance criterion: missing "
            + "; ".join(repr(item) for item in missing)
        )
    failed_requirements: list[str] = []
    for item in requirements:
        criterion = _text(item.get("requirement")) or "an acceptance criterion"
        item_verdict = _text(item.get("verdict")).lower()
        if item_verdict not in {"pass", "fail"}:
            errors.append(
                f"acceptance criterion {criterion!r} has no valid verdict"
            )
        elif item_verdict == "fail":
            failed_requirements.append(criterion)
    if verdict == "pass":
        if blocking:
            errors.append(
                "the verdict is pass while blocking states: "
                + "; ".join(blocking)
            )
        for criterion in failed_requirements:
            errors.append(
                "the verdict is pass while acceptance criterion "
                f"{criterion!r} failed"
            )
        qa_status = _text(evidence.get("qa_status")).lower()
        if qa_status in FAILED_QA:
            errors.append(
                f"the verdict is pass while the recorded QA outcome is "
                f"{qa_status}"
            )
        for check in evidence.get("checks") or []:
            if not isinstance(check, Mapping):
                continue
            criterion = (
                _text(check.get("criterion"))
                or _text(check.get("command"))
                or "a recorded check"
            )
            check_verdict = _text(check.get("verdict")).lower()
            code = check.get("exit_code")
            nonzero = False
            if code is not None:
                try:
                    nonzero = int(code) != 0
                except (TypeError, ValueError):
                    nonzero = True
            if check_verdict in {"fail", "failed", "skipped"} or nonzero:
                outcome = (
                    f"exit {code}"
                    if code is not None
                    else f"verdict {check_verdict or 'unknown'}"
                )
                errors.append(
                    "the verdict is pass while the recorded check for "
                    f"{criterion!r} did not pass ({outcome})"
                )
    else:
        if not blocking and not failed_requirements:
            errors.append(
                "the verdict is fail but the review states no blocking "
                "finding or failed criterion"
            )
    return errors


def verdict_gate_declaration(kind: str) -> ActionDeclaration:
    """The stage-allowed decisions of the verdict gate for one verdict kind.

    The decisions are exactly confirming the returned verdict as correct,
    with finding-level judgements, or returning it as incorrect with concrete
    errors. The audit gate may additionally read a page of its paged context;
    that is a read action, not a decision.
    """

    if kind not in {"audit", "review"}:
        raise ValueError(f"unknown verdict kind: {kind!r}")
    actions = [
        Action(
            GATE_AGREE,
            "Confirm the returned verdict as correct: it is consistent with "
            "the recorded evidence. For each finding the returned verdict "
            "carries, state whether the recorded evidence supports it, with "
            "the reason and the evidence relied on.",
            {
                "reason": {
                    "type": "string",
                    "description": "One short sentence saying why the "
                    "returned verdict is correct.",
                },
                "findings": {
                    "type": "array",
                    "items": FINDING_JUDGEMENT_SCHEMA,
                    "description": "One judgement for each finding the "
                    "returned verdict carries: its 1-based index, whether the "
                    "recorded evidence supports it, the reason and the "
                    "evidence relied on.",
                },
            },
            ["reason"],
            decision=True,
        ),
        Action(
            GATE_RETURN,
            "Return the returned verdict as incorrect, with the concrete "
            "errors its producer must correct.",
            {
                "reason": {
                    "type": "string",
                    "description": "One short sentence saying why the "
                    "returned verdict is not correct.",
                },
                "errors": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Concrete errors the producer must "
                    "correct.",
                },
            },
            ["reason", "errors"],
            decision=True,
        ),
    ]
    if kind == "audit":
        actions.append(
            Action(
                "context_page",
                "Read one page of a paged context item when the first page "
                "is not enough.",
                {
                    "key": {
                        "type": "string",
                        "description": "Context item key from the manifest.",
                    },
                    "page": {
                        "type": "integer",
                        "description": "1-based page number.",
                    },
                },
                ["key", "page"],
            )
        )
    return ActionDeclaration(actions)


def supports_native_tools(client: Any) -> bool:
    return bool(getattr(client, "supports_tools", False)) and callable(
        getattr(client, "complete_with_tools", None)
    )


def parse_action_call(
    call: Any, declaration: ActionDeclaration
) -> tuple[ParsedAction | None, str]:
    name = str(getattr(call, "name", "") or "").strip()
    if name not in declaration:
        return None, (
            "call failed: unknown action "
            f"{name!r}; available actions: " + ", ".join(declaration.names)
        )
    raw_arguments = getattr(call, "arguments", "{}")
    if isinstance(raw_arguments, Mapping):
        arguments: Any = dict(raw_arguments)
    elif isinstance(raw_arguments, str) or raw_arguments is None:
        try:
            arguments = json.loads(raw_arguments or "{}")
        except (json.JSONDecodeError, TypeError) as exc:
            return None, (
                f"call failed: arguments for {name!r} are not valid JSON: "
                f"{exc}"
            )
    else:
        return None, (
            f"call failed: arguments for {name!r} cannot be interpreted"
        )
    if not isinstance(arguments, dict):
        return None, (
            "call failed: arguments for "
            f"{name!r} must be a JSON object"
        )
    return ParsedAction(name, arguments), ""


def _finding_judgements(
    findings: Any,
    finding_count: int,
) -> tuple[list[dict[str, Any]] | None, str]:
    if findings is None:
        return [], ""
    if not isinstance(findings, (list, tuple)):
        return None, "findings judgements must be a list"
    items: list[dict[str, Any]] = []
    seen: set[int] = set()
    for item in findings:
        if not isinstance(item, Mapping):
            return None, "each finding judgement must be an object"
        try:
            index = int(item.get("index"))
        except (TypeError, ValueError):
            return None, "a finding judgement needs a 1-based index"
        if index < 1:
            return None, "a finding judgement needs a 1-based index"
        if finding_count and index > finding_count:
            return None, (
                f"finding judgement index {index} is outside the returned "
                f"verdict's {finding_count} finding(s)"
            )
        if index in seen:
            return None, (
                f"duplicate finding judgement for index {index}"
            )
        seen.add(index)
        raw_supported = item.get("supported")
        if isinstance(raw_supported, bool):
            supported = raw_supported
        elif isinstance(raw_supported, str) and raw_supported.strip().lower():
            value = raw_supported.strip().lower()
            if value not in {"true", "false"}:
                return None, (
                    f"finding judgement {index} needs supported true or false"
                )
            supported = value == "true"
        else:
            return None, (
                f"finding judgement {index} needs supported true or false"
            )
        reason = str(item.get("reason") or "").strip()
        if not reason:
            return None, (
                f"finding judgement {index} needs a non-empty reason"
            )
        evidence = str(item.get("evidence") or "").strip()
        if not evidence:
            return None, (
                f"finding judgement {index} needs the evidence relied on"
            )
        items.append(
            {
                "index": index,
                "supported": supported,
                "reason": reason,
                "evidence": evidence,
            }
        )
    return items, ""


def normalize_gate_decision(
    decision: str,
    reason: Any,
    errors: Any,
    findings: Any = None,
    *,
    finding_count: int = 0,
) -> tuple[dict[str, Any] | None, str]:
    """One confirmed or returned verdict decision, or why it is unusable."""

    name = str(decision or "").strip().lower()
    if name not in {GATE_AGREE, GATE_RETURN}:
        return None, "the decision must be \"agree\" or \"return\""
    reason_text = str(reason or "").strip()
    if not reason_text:
        return None, f"a {name} decision needs a non-empty reason"
    if isinstance(errors, str):
        error_list = [errors.strip()] if errors.strip() else []
    elif isinstance(errors, (list, tuple)):
        error_list = [
            str(entry).strip() for entry in errors if str(entry).strip()
        ]
    else:
        error_list = []
    if name == GATE_RETURN:
        if not error_list:
            return None, (
                "a return decision needs at least one concrete error"
            )
        return (
            {
                "decision": name,
                "reason": reason_text,
                "errors": error_list,
                "findings": [],
            },
            "",
        )
    judgements, problem = _finding_judgements(findings, finding_count)
    if judgements is None:
        return None, problem
    return (
        {
            "decision": name,
            "reason": reason_text,
            "errors": [],
            "findings": judgements,
        },
        "",
    )


def gate_findings(
    kind: str, result: Mapping[str, Any]
) -> list[dict[str, Any]]:
    """The findings a returned verdict carries, with their 1-based index."""

    entries: list[dict[str, Any]] = []
    if kind == "audit":
        for index, item in enumerate(result.get("findings") or [], 1):
            if not isinstance(item, Mapping):
                continue
            entries.append(
                {
                    "index": index,
                    "text": _finding_text(item),
                    "finding": item,
                }
            )
    elif kind == "review":
        for index, item in enumerate(result.get("blocking") or [], 1):
            text = _text(item)
            if not text:
                continue
            entries.append(
                {"index": index, "text": text, "finding": text}
            )
    return entries


def _default_judgement(
    kind: str, entry: Mapping[str, Any], evidence: Mapping[str, Any]
) -> dict[str, Any]:
    if kind == "audit":
        finding = entry.get("finding")
        repo_id = (
            _text(finding.get("repo_id"))
            if isinstance(finding, Mapping)
            else ""
        )
        subject = (
            f"the project repository {repo_id!r}"
            if repo_id
            else "the project repositories"
        )
        return {
            "supported": True,
            "reason": "The finding is consistent with the recorded evidence.",
            "evidence": (
                "recorded release checks, task acceptance evidence and "
                + subject
            ),
        }
    qa_status = _text(evidence.get("qa_status")) or "not recorded"
    checks = len(
        [
            item
            for item in (evidence.get("checks") or [])
            if isinstance(item, Mapping)
        ]
    )
    return {
        "supported": True,
        "reason": "The blocking finding is supported by the recorded evidence.",
        "evidence": (
            f"recorded QA outcome {qa_status!r} and {checks} recorded "
            "acceptance check(s)"
        ),
    }


def resolve_findings(
    kind: str,
    result: Mapping[str, Any],
    evidence: Mapping[str, Any],
    judgements: Sequence[Mapping[str, Any]] = (),
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], str]:
    """Split the verdict's findings into retained and rejected, with reasons."""

    supplied = {
        int(item.get("index")): item
        for item in judgements
        if isinstance(item, Mapping) and item.get("index") is not None
    }
    retained: list[dict[str, Any]] = []
    rejected: list[dict[str, Any]] = []
    for entry in gate_findings(kind, result):
        decided = supplied.get(entry["index"]) or _default_judgement(
            kind, entry, evidence
        )
        supported = bool(decided.get("supported"))
        record = {
            "index": entry["index"],
            "finding": entry["finding"],
            "text": entry["text"],
            "supported": supported,
            "reason": str(decided.get("reason") or "").strip(),
            "evidence": str(decided.get("evidence") or "").strip(),
        }
        if supported:
            retained.append(record)
        else:
            rejected.append(record)
    if _verdict(result) == "fail" and gate_findings(kind, result) and not retained:
        return (
            [],
            rejected,
            "an agree decision on a failing verdict needs at least one "
            "finding the recorded evidence supports",
        )
    return retained, rejected, ""


def evidence_record(
    kind: str, evidence: Mapping[str, Any]
) -> dict[str, Any]:
    """The recorded evidence a verdict was judged against, in a compact form."""

    if kind == "audit":
        checks: list[dict[str, Any]] = []
        for check in evidence.get("required_checks") or []:
            if not isinstance(check, Mapping):
                continue
            checks.append(
                {
                    "kind": _text(check.get("kind")),
                    "command": _text(check.get("command")),
                    "exit_code": check.get("exit_code"),
                }
            )
        tasks: list[dict[str, Any]] = []
        for task in evidence.get("tasks") or []:
            if not isinstance(task, Mapping):
                continue
            tasks.append(
                {
                    "id": _text(task.get("id")),
                    "status": _text(task.get("status")),
                    "acceptance": [
                        str(item)
                        for item in (task.get("acceptance") or [])
                    ],
                    "qa_status": _text(task.get("qa_status")),
                    "review_status": _text(task.get("review_status")),
                }
            )
        return {
            "required_checks": checks,
            "tasks": tasks,
            "known_repos": [
                str(item) for item in (evidence.get("known_repos") or [])
            ],
        }
    if kind == "review":
        checks = []
        for check in evidence.get("checks") or []:
            if not isinstance(check, Mapping):
                continue
            checks.append(
                {
                    "criterion": _text(check.get("criterion")),
                    "command": _text(check.get("command")),
                    "verdict": _text(check.get("verdict")),
                    "exit_code": check.get("exit_code"),
                }
            )
        return {
            "criteria": [
                str(item) for item in (evidence.get("criteria") or [])
            ],
            "qa_status": _text(evidence.get("qa_status")),
            "checks": checks,
        }
    return dict(evidence)


def evidence_return_decision(
    kind: str,
    result: Mapping[str, Any],
    evidence: Mapping[str, Any],
    errors: Sequence[Any],
    reason: str = "",
) -> dict[str, Any]:
    """A gate return decision derived from the recorded evidence alone."""

    return {
        "decision": GATE_RETURN,
        "reason": reason or "The returned verdict contradicts the recorded evidence.",
        "errors": [
            str(entry).strip() for entry in errors if str(entry).strip()
        ],
        "retained_findings": [],
        "rejected_findings": [],
        "evidence": evidence_record(kind, evidence),
        "calls": 0,
    }


def deterministic_decision(
    kind: str,
    result: Mapping[str, Any],
    evidence: Mapping[str, Any],
) -> dict[str, Any]:
    """The decision the recorded evidence alone gives for a valid verdict."""

    retained, rejected, problem = resolve_findings(kind, result, evidence)
    if problem:
        return evidence_return_decision(
            kind, result, evidence, [problem]
        )
    return {
        "decision": GATE_AGREE,
        "reason": "The returned verdict is consistent with the recorded evidence.",
        "errors": [],
        "retained_findings": retained,
        "rejected_findings": rejected,
        "evidence": evidence_record(kind, evidence),
        "calls": 0,
    }


def _finalize_decision(
    decision: Mapping[str, Any],
    kind: str,
    result: Mapping[str, Any],
    evidence: Mapping[str, Any],
) -> tuple[dict[str, Any] | None, str]:
    final = dict(decision)
    if final.get("decision") == GATE_AGREE:
        retained, rejected, problem = resolve_findings(
            kind, result, evidence, final.get("findings") or []
        )
        if problem:
            return None, problem
        final["retained_findings"] = retained
        final["rejected_findings"] = rejected
    else:
        final["retained_findings"] = []
        final["rejected_findings"] = []
    final["evidence"] = evidence_record(kind, evidence)
    return final, ""


def decision_from_text(
    raw: str, *, finding_count: int = 0
) -> tuple[dict[str, Any] | None, str]:
    error = ""
    for item in reversed(json_objects(raw)):
        if not isinstance(item, Mapping):
            continue
        if "action" in item:
            continue
        name = str(item.get("decision") or "").strip()
        if name.lower() not in {GATE_AGREE, GATE_RETURN}:
            continue
        decision, error = normalize_gate_decision(
            name,
            item.get("reason"),
            item.get("errors"),
            item.get("findings"),
            finding_count=finding_count,
        )
        if decision is not None:
            return decision, ""
    return None, error or "no gate decision"


def _page_request(raw: str) -> tuple[str, int] | None:
    for item in reversed(json_objects(raw)):
        if not isinstance(item, dict):
            continue
        action = str(item.get("action") or "").strip().lower()
        key = item.get("key") or item.get("item") or item.get("context")
        page = item.get("page")
        if action in {"context_page", "read_page", "page"}:
            try:
                number = int(page or 1)
            except (TypeError, ValueError):
                number = 0
            return str(key or ""), number
        if key is not None and page is not None and not action:
            try:
                number = int(page)
            except (TypeError, ValueError):
                continue
            return str(key), number
    return None


def judge_verdict(
    kind: str,
    result: Mapping[str, Any],
    evidence: Mapping[str, Any],
    messages: Sequence[ModelMessage],
    declaration: ActionDeclaration,
    client: Any,
    model: str | None = None,
    *,
    page_reader: Callable[[str, Any], str] | None = None,
    call_with_tools: Callable[..., Any] | None = None,
    call_text: Callable[..., str] | None = None,
    log: Callable[[str], None] | None = None,
    gate_label: str = "the verdict gate",
    native_hint: str = "Call the agree or return tool now.",
    text_fallback: Callable[[], dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Judge one returned verdict against its recorded evidence.

    A tool-capable service receives the stage-allowed decision declaration as
    native tools; the returned structured selection is the gate's decision.
    A text-only service reaches the same decision through the text path (or
    the recorded-evidence decision when the caller supplies one). An answer
    without a usable decision is asked again; the loop has no turn limit.
    """

    conversation = list(messages)
    finding_count = len(gate_findings(kind, result))
    native = supports_native_tools(client)
    if native:
        complete_with_tools = call_with_tools or (
            lambda conversation, tools, model: client.complete_with_tools(
                conversation, tools, model=model
            )
        )
        tools = declaration.tool_specs()
        calls = 0
        while True:
            reply = complete_with_tools(conversation, tools, model)
            calls += 1
            reply_calls = tuple(getattr(reply, "tool_calls", ()) or ())
            reply_text = str(getattr(reply, "text", "") or "")
            if not reply_calls:
                error = "no gate decision" if reply_text else ""
                if log is not None:
                    log(
                        f"{gate_label} returned no usable decision; "
                        "asking again"
                    )
                conversation.append(ModelMessage("assistant", reply_text))
                conversation.append(
                    ModelMessage(
                        "user",
                        (
                            "That reply contained no valid gate decision: "
                            + error
                            + ". "
                            if error
                            else "That reply contained no gate decision. "
                        )
                        + native_hint,
                    )
                )
                continue
            conversation.append(
                ModelMessage("assistant", reply_text, tool_calls=reply_calls)
            )
            decisions: list[tuple[str, dict[str, Any]]] = []
            page_requested = False
            for call in reply_calls:
                call_id = str(getattr(call, "id", "") or "")
                action, failure = parse_action_call(call, declaration)
                if action is None:
                    conversation.append(
                        ModelMessage("tool", failure, tool_call_id=call_id)
                    )
                    continue
                if action.name == "context_page":
                    page_requested = True
                    key = str(action.arguments.get("key") or "").strip()
                    text = (
                        page_reader(key, action.arguments.get("page"))
                        if page_reader is not None
                        else "call failed: no paged context is available"
                    )
                    conversation.append(
                        ModelMessage("tool", text, tool_call_id=call_id)
                    )
                    continue
                decision, error = normalize_gate_decision(
                    action.name,
                    action.arguments.get("reason"),
                    action.arguments.get("errors"),
                    action.arguments.get("findings"),
                    finding_count=finding_count,
                )
                if decision is None:
                    conversation.append(
                        ModelMessage(
                            "tool",
                            "call failed: " + error,
                            tool_call_id=call_id,
                        )
                    )
                    continue
                final, problem = _finalize_decision(
                    decision, kind, result, evidence
                )
                if final is None:
                    conversation.append(
                        ModelMessage(
                            "tool",
                            "call failed: " + problem,
                            tool_call_id=call_id,
                        )
                    )
                    continue
                decisions.append((call_id, final))
            if decisions and page_requested:
                for call_id, _decision in decisions:
                    conversation.append(
                        ModelMessage(
                            "tool",
                            "decision not recorded: read the requested "
                            "context page first, then call agree or return.",
                            tool_call_id=call_id,
                        )
                    )
                continue
            if decisions:
                decision = decisions[-1][1]
                decision["calls"] = calls
                return decision
            continue
    if text_fallback is not None:
        return text_fallback()
    complete_text = call_text or (
        lambda conversation, model: str(
            client.complete(conversation, model=model) or ""
        )
    )
    calls = 0
    while True:
        raw = complete_text(conversation, model)
        calls += 1
        actions = declaration.parse_text(raw)
        if actions:
            conversation.append(ModelMessage("assistant", raw.strip()))
            decisions = []
            page_requested = False
            for action in actions:
                label = action.name or "action"
                if action.error:
                    conversation.append(
                        ModelMessage(
                            "user",
                            f"Result of {label}:\ncall failed: "
                            f"{action.error}",
                        )
                    )
                    continue
                if action.name == "context_page":
                    page_requested = True
                    key = str(action.arguments.get("key") or "").strip()
                    text = (
                        page_reader(key, action.arguments.get("page"))
                        if page_reader is not None
                        else "call failed: no paged context is available"
                    )
                    conversation.append(
                        ModelMessage(
                            "user", f"Result of context_page:\n{text}"
                        )
                    )
                    continue
                decision, error = normalize_gate_decision(
                    action.name,
                    action.arguments.get("reason"),
                    action.arguments.get("errors"),
                    action.arguments.get("findings"),
                    finding_count=finding_count,
                )
                if decision is None:
                    conversation.append(
                        ModelMessage(
                            "user",
                            f"Result of {action.name}:\ncall failed: {error}",
                        )
                    )
                    continue
                final, problem = _finalize_decision(
                    decision, kind, result, evidence
                )
                if final is None:
                    conversation.append(
                        ModelMessage(
                            "user",
                            f"Result of {action.name}:\ncall failed: {problem}",
                        )
                    )
                    continue
                decisions.append(final)
            if decisions and page_requested:
                conversation.append(
                    ModelMessage(
                        "user",
                        "decision not recorded: read the requested context "
                        "page first, then call agree or return.",
                    )
                )
                continue
            if decisions:
                decision = decisions[-1]
                decision["calls"] = calls
                return decision
            continue
        request = _page_request(raw) if page_reader is not None else None
        if request is not None:
            key, page = request
            text = page_reader(key, page) if page_reader else ""
            conversation.append(ModelMessage("assistant", raw))
            conversation.append(
                ModelMessage(
                    "user",
                    text
                    + "\n\nReturn the gate JSON now, or request another "
                    "page.",
                )
            )
            continue
        decision, error = decision_from_text(
            raw, finding_count=finding_count
        )
        if decision is not None:
            final, problem = _finalize_decision(
                decision, kind, result, evidence
            )
            if final is not None:
                final["calls"] = calls
                return final
            error = problem
        if log is not None:
            log(f"{gate_label} returned no usable decision; asking again")
        conversation.append(ModelMessage("assistant", raw))
        conversation.append(
            ModelMessage(
                "user",
                (
                    "Your previous message contained an invalid gate "
                    "decision: " + error + ". "
                    if error
                    else "Your previous message contained no gate decision. "
                )
                + "Return exactly one JSON object with \"decision\" set to "
                "\"agree\" or \"return\", \"reason\" and \"errors\", and "
                "nothing else.",
            )
        )


def effective_findings(
    gate: Mapping[str, Any] | None,
    result: Mapping[str, Any],
) -> list[Mapping[str, Any]]:
    """The supported findings of a confirmed audit verdict, or all findings."""

    if isinstance(gate, Mapping) and "retained_findings" in gate:
        retained = gate.get("retained_findings")
        if isinstance(retained, list):
            return [
                entry["finding"]
                for entry in retained
                if isinstance(entry, Mapping)
                and isinstance(entry.get("finding"), Mapping)
            ]
    return [
        item
        for item in (result.get("findings") or [])
        if isinstance(item, Mapping)
    ]


def effective_review_blocking(
    gate: Mapping[str, Any] | None,
    result: Mapping[str, Any],
) -> list[str]:
    """The supported blocking findings of a confirmed review verdict."""

    if isinstance(gate, Mapping) and "retained_findings" in gate:
        retained = gate.get("retained_findings")
        if isinstance(retained, list):
            return [
                str(entry.get("finding") or "")
                for entry in retained
                if isinstance(entry, Mapping)
                and str(entry.get("finding") or "").strip()
            ]
    return [
        _text(item)
        for item in (result.get("blocking") or [])
        if _text(item)
    ]
