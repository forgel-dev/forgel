"""A usable summary of work carried over from superseded tasks.

A task that continues work carried over from superseded tasks used to receive
every earlier specification, recorded state and repository diff pasted whole,
which for a large record is far larger than any model's context window. The
summary here is produced when the request for the role is built, from what is
recorded for the superseded tasks and for the work in progress, so a record
that already exists is condensed without being rewritten, migrated or
re-planned.

The summary names which earlier tasks were superseded, which files changed,
what state was reached, which actions were taken and what work remains. Every
carried file stays in the continuing task's change set. Material left out of
the summary stays stored and is read in full, tail included, through the same
``context_page`` path every role already uses.
"""

from __future__ import annotations

from typing import Any, Mapping, Sequence

from .context_window import CONTEXT_ACTION, PAGE_CHARS, remember

# A short record is shown as it is recorded; anything beyond this is condensed.
SMALL_PART_CHARS = 2_000
SMALL_TOTAL_CHARS = 6_000
# The diff excerpt shows its beginning and its end, never a fixed cut.
EXCERPT_LINES = 8
EXCERPT_CHARS = 1_200
# How many recorded actions and remaining steps the summary lists whole.
LIST_HEAD = 4
LIST_TAIL = 8


def _bounded(values: Sequence[str], head: int, tail: int, what: str) -> list[str]:
    if len(values) <= head + tail:
        return list(values)
    hidden = len(values) - head - tail
    return [
        *values[:head],
        f"... {hidden} more {what} recorded in the superseded task's state",
        *values[-tail:],
    ]


def _bullets(lines: Sequence[str]) -> list[str]:
    found: list[str] = []
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("- "):
            text = stripped[2:].strip()
            if text and text != "none":
                found.append(text)
    return found


def _sections(text: str) -> dict[str, list[str]]:
    """The named sections of a recorded session state, in order."""

    sections: dict[str, list[str]] = {}
    current: list[str] | None = None
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("## "):
            current = sections.setdefault(stripped[3:].strip().lower(), [])
            continue
        if current is not None:
            current.append(line)
    return sections


def _first_line(lines: Sequence[str]) -> str:
    for line in lines:
        stripped = " ".join(line.split())
        if stripped and stripped != "none":
            return stripped
    return ""


def _title(text: str) -> str:
    for line in text.splitlines():
        stripped = " ".join(line.strip().lstrip("#").split())
        if stripped:
            return stripped[:160]
    return ""


def _excerpt(text: str, lines: int = EXCERPT_LINES, chars: int = EXCERPT_CHARS) -> str:
    """The beginning and the end of a long text, never a fixed cut."""

    rows = text.splitlines()
    beginning = "\n".join(rows[:lines])[:chars]
    end = "\n".join(rows[-lines:])[-chars:]
    if not end:
        return beginning
    if not beginning:
        return end
    return f"{beginning}\n[... middle of the diff not shown ...]\n{end}"


def _listed_files(carry_over: Mapping[str, Any], sections: Sequence[dict[str, list[str]]]) -> list[str]:
    files: list[str] = [
        str(item).strip()
        for item in (carry_over.get("files") or [])
        if str(item).strip()
    ]
    for part in sections:
        for item in _bullets(part.get("files changed") or []):
            files.append(item.strip())
    seen: list[str] = []
    for item in files:
        if item and item not in seen:
            seen.append(item)
    return seen


def carry_over_summary(
    carry_over: Mapping[str, Any] | None,
) -> str:
    """The usable summary of carried-over work for the continuing role."""

    carry = dict(carry_over or {})
    if not carry:
        return ""
    superseded = [
        str(item).strip()
        for item in (carry.get("from_tasks") or [])
        if str(item).strip()
    ]
    spec = str(carry.get("spec") or "")
    state = str(carry.get("state") or "")
    diff = str(carry.get("diff") or "")
    sections = _sections(state) if state else {}
    files = _listed_files(carry, [sections])
    status = ""
    for line in state.splitlines():
        stripped = line.strip()
        if stripped.lower().startswith("- status:"):
            status = stripped.split(":", 1)[1].strip()
            break
    last_test = _first_line(sections.get("last test outcome") or [])
    failing = _first_line(sections.get("failing check") or [])
    actions = _bullets(sections.get("actions") or [])
    next_steps = _bullets(sections.get("next step") or []) or [
        " ".join(line.split())
        for line in (sections.get("next step") or [])
        if " ".join(line.split())
    ]
    total_material = len(spec) + len(state) + len(diff)
    small = (
        total_material <= SMALL_TOTAL_CHARS
        and len(spec) <= SMALL_PART_CHARS
        and len(state) <= SMALL_PART_CHARS
        and len(diff) <= SMALL_PART_CHARS
    )
    lines: list[str] = [
        "",
        "## Carry-over from a superseded task",
        "",
        "This work is already partially done. Continue it; do not start from "
        "scratch, and do not discard the existing changes.",
        "",
        "Superseded task(s): " + (", ".join(superseded) or "—"),
        "",
        "Carried files (they belong to this task's change set; never drop "
        "one):",
        ("\n".join(f"- {item}" for item in files) if files else "- none"),
        "",
    ]
    if state:
        reached = [f"- status: {status}" if status else ""]
        if last_test:
            reached.append(f"- last test outcome: {last_test}")
        if failing:
            reached.append(f"- failing check: {failing}")
        reached = [item for item in reached if item]
        if reached:
            lines.extend(["State reached:", *reached, ""])
    if actions:
        lines.extend(
            [
                "Actions taken:",
                *(
                    f"- {item}"
                    for item in _bounded(actions, LIST_HEAD, LIST_TAIL, "actions")
                ),
                "",
            ]
        )
    if next_steps:
        lines.extend(
            [
                "Work that remains:",
                *(
                    f"- {item}"
                    for item in _bounded(
                        next_steps, LIST_HEAD, LIST_TAIL, "steps"
                    )
                ),
                "- the requirements and acceptance criteria of this task",
                "",
            ]
        )
    if small:
        if spec:
            lines.extend(["Old specification:", spec, ""])
        if state:
            lines.extend(["Old state:", state, ""])
        if diff:
            lines.extend(["Current diff:", diff, ""])
        return "\n".join(lines)
    full_parts: list[str] = []
    if spec:
        full_parts.append(f"## Superseded specification\n{spec}")
    if state:
        full_parts.append(f"## Recorded state\n{state}")
    if diff:
        full_parts.append(f"## Current diff\n{diff}")
    key = remember(
        "\n\n".join(full_parts),
        "the carry-over material of the superseded task(s)",
    )
    pages = max(
        1, (len(spec) + len(state) + len(diff) + PAGE_CHARS - 1) // PAGE_CHARS
    )
    lines.extend(
        [
            "Earlier material of the superseded task(s) is not pasted whole:",
            f"- old specification: {len(spec)} chars"
            + (f" ({_title(spec)})" if _title(spec) else ""),
            f"- recorded state: {len(state)} chars",
            f"- current diff: {len(diff)} chars",
            "The full text of all of it stays stored as "
            f"{key} ({pages} page(s)) and any part, tail included, is read "
            "with " + CONTEXT_ACTION.replace("<item key>", key) + " instead "
            "of repeating the work that produced it.",
            "",
        ]
    )
    if diff:
        lines.extend(
            ["Current diff, its beginning and its end:", _excerpt(diff), ""]
        )
    return "\n".join(lines)
