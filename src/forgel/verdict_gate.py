"""Validity judgement of a returned audit or review result.

The gate checks a returned result against the recorded evidence it was
produced on. It never adds findings of its own and never replaces the audit
or the review: it only names why the returned result cannot be accepted.
"""

from __future__ import annotations

import re
from typing import Any, Mapping

BLOCKING_SEVERITIES = {"critical", "major"}
FINDING_ACTIONS = {"new_task", "rework", "product", "none"}
FAILED_QA = {"fail", "failed", "error"}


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
