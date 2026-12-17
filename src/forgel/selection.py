"""Next-release selection when no release is active.

When no release is active the runtime inspects the candidates for what comes
next: releases that are already planned and still pending, and roadmap entries
that have never been planned. The stage selects nothing when there are none,
selects the single candidate on its own, and asks a model-backed selection
agent when several candidates exist. The chosen candidate and the criterion
that decided it are recorded so the choice can be audited and reproduced from
the offered candidates and their order.
"""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from typing import Any, Callable, Mapping, Sequence

from . import product, tasks
from .artifacts import read_json, write_json
from .layout import ProjectLayout
from .ledger import Ledger
from .model import ModelClient, ModelError, ModelMessage
from .model_output import json_objects
from .release_train import (
    TERMINAL_RELEASE_STATUSES,
    list_releases,
    load_release,
    release_task_ids,
    save_release,
)

SELECTIONS_DIR = "docs/program/selections"

# The owner's criteria in priority order: name, statement.
CRITERIA: tuple[tuple[str, str], ...] = (
    (
        "dependency-free",
        "a candidate that depends on no other candidate comes before one "
        "that depends on another",
    ),
    (
        "direct continuation",
        "a candidate that directly continues the preceding work comes "
        "before one that does not",
    ),
    (
        "importance",
        "the candidate whose affected functionality is more important comes "
        "first",
    ),
    (
        "queue order",
        "otherwise the existing queue order, the order in which the entries "
        "were added",
    ),
)
ONLY_CRITERION = "only candidate"

# Task statuses that mean work on a planned release has already begun.
_STARTED_TASK_STATUSES = {
    "running",
    "review",
    "done",
    "failed",
    "blocked",
    "paused",
}

SELECTION_SYSTEM = """You are the selection agent. You choose which next
piece of work the runtime continues with when no release is active.

Your role boundary:
- You choose exactly one of the offered candidates and state the criterion
  that decided the choice.
- You do not invent, add, remove or alter a candidate: a candidate you name
  must be one of the offered candidates.
- You do not edit code, plan a release, create a task or perform another stage.

Selection criteria, in priority order:
1. dependency-free: {dependency-free}
2. direct continuation: {direct continuation}
3. importance: {importance}
4. queue order: {queue order}

A candidate carries only the information recorded for it. When a criterion
cannot be decided from the offered information, it does not decide and the
next criterion in the order applies.

Return exactly one JSON object and nothing else:
{{"candidate": "<offered candidate id>",
 "criterion": "<one of: {names}>",
 "reason": "<one short sentence>"}}
""".format(
    **{name: text for name, text in CRITERIA},
    names=", ".join(name for name, _text in CRITERIA),
)


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _norm(value: Any) -> str:
    return " ".join(str(value or "").split()).casefold()


def _slug(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug[:48] or "selection"


def _release_started(layout: ProjectLayout, release: Mapping[str, Any]) -> bool:
    """Whether any current task of the release has already been worked on."""

    for task_id in release_task_ids(layout, release):
        task = tasks.get_task(layout, task_id)
        if task is None:
            continue
        status = str(task.get("status") or "")
        if status in _STARTED_TASK_STATUSES:
            return True
    return False


def active_release(layout: ProjectLayout) -> dict[str, Any] | None:
    """The release currently being worked on, including a paused one.

    A release that is planned but not yet started is not active; it is a
    candidate for the selection stage.
    """

    for release in reversed(list_releases(layout)):
        status = str(release.get("status") or "")
        if status in TERMINAL_RELEASE_STATUSES:
            continue
        if status == "planned" and not _release_started(layout, release):
            continue
        return release
    return None


def _release_candidate(release: Mapping[str, Any]) -> dict[str, Any]:
    release_id = str(release.get("id") or "")
    candidate = dict(release)
    candidate.update(
        {
            "id": f"release:{release_id}",
            "kind": "planned_release",
            "release_id": release_id,
        }
    )
    return candidate


def _roadmap_candidate(
    item: Mapping[str, Any], index: int
) -> dict[str, Any]:
    title = str(item.get("title") or "").strip()
    candidate = dict(item)
    candidate.update(
        {
            "id": f"roadmap:{index + 1}:{_slug(title)}",
            "kind": "roadmap_entry",
            "release_id": "",
            "roadmap_index": index + 1,
        }
    )
    return candidate


def candidates(layout: ProjectLayout) -> list[dict[str, Any]]:
    """The candidates of the selection stage, in queue order.

    Candidates are pending planned releases and roadmap entries that have
    never been planned. A release being worked on, paused, released or
    cancelled is never a candidate, and neither is a roadmap entry that
    already has a planned release. Pending planned releases come first in the
    order they were recorded, then never-planned roadmap entries in roadmap
    order; the combined sequence is the queue order used as the final
    criterion.
    """

    releases = list_releases(layout)
    known: set[str] = set()
    for release in releases:
        for value in (release.get("id"), release.get("title")):
            key = _norm(value)
            if key:
                known.add(key)
    offered: list[dict[str, Any]] = []
    for release in releases:
        status = str(release.get("status") or "")
        if status != "planned":
            continue
        if _release_started(layout, release):
            continue
        offered.append(_release_candidate(release))
    data = product.load(layout)
    for index, item in enumerate(
        (data.get("roadmap") or {}).get("milestones") or []
    ):
        title = str(item.get("title") or "").strip()
        if not title:
            continue
        if str(item.get("release") or "").strip():
            continue
        if _norm(title) in known:
            continue
        offered.append(_roadmap_candidate(item, index))
    for position, candidate in enumerate(offered, 1):
        candidate["queue_position"] = position
    return offered


def _criterion(raw: Any) -> str:
    text = " ".join(str(raw or "").split())
    key = text.casefold()
    if not key:
        return ""
    if "depend" in key:
        return "dependency-free"
    if "continu" in key:
        return "direct continuation"
    if "importan" in key or "priorit" in key:
        return "importance"
    if "queue" in key or "order" in key:
        return "queue order"
    return text


def _match_candidate(
    named: Any, offered: Sequence[Mapping[str, Any]]
) -> dict[str, Any] | None:
    if isinstance(named, int) and not isinstance(named, bool):
        if 1 <= named <= len(offered):
            return dict(offered[named - 1])
        return None
    text = str(named or "").strip()
    if not text:
        return None
    key = _norm(text)
    for candidate in offered:
        if _norm(candidate.get("id")) == key:
            return dict(candidate)
    for candidate in offered:
        if _norm(candidate.get("title")) == key:
            return dict(candidate)
        if _norm(candidate.get("release_id")) == key:
            return dict(candidate)
    if text.isdigit():
        position = int(text)
        if 1 <= position <= len(offered):
            return dict(offered[position - 1])
    return None


def _model_choice(
    client: ModelClient,
    offered: Sequence[Mapping[str, Any]],
) -> tuple[dict[str, Any] | None, str, str]:
    """Ask the selection agent; return candidate, criterion and reason."""

    payload = json.dumps(list(offered), indent=2, ensure_ascii=False)
    messages = [
        ModelMessage("system", SELECTION_SYSTEM),
        ModelMessage(
            "user",
            "State: no release is active.\n\n"
            "The offered candidates, in queue order:\n"
            f"{payload}\n\n"
            "Choose one offered candidate by applying the criteria in "
            "priority order.",
        ),
    ]
    raw = client.complete(messages)
    answer: Mapping[str, Any] | None = None
    for item in reversed(json_objects(raw)):
        if any(
            key in item
            for key in ("candidate", "candidate_id", "chosen")
        ):
            answer = item
            break
    if answer is None:
        return None, "", ""
    named = answer.get(
        "candidate", answer.get("candidate_id", answer.get("chosen"))
    )
    chosen = _match_candidate(named, offered)
    criterion = _criterion(answer.get("criterion"))
    reason = str(answer.get("reason") or "").strip()
    return chosen, criterion, reason


def selection_dir(layout: ProjectLayout):
    return layout.artifact(SELECTIONS_DIR)


def list_selections(layout: ProjectLayout) -> list[dict[str, Any]]:
    root = selection_dir(layout)
    if not root.is_dir():
        return []
    items: list[dict[str, Any]] = []
    for path in sorted(root.glob("*.json")):
        try:
            data = read_json(path)
        except (OSError, ValueError):
            continue
        if isinstance(data, dict) and data.get("id"):
            items.append(data)
    return items


def latest_selection(layout: ProjectLayout) -> dict[str, Any] | None:
    items = list_selections(layout)
    return items[-1] if items else None


def _new_selection_id(
    layout: ProjectLayout, chosen: Mapping[str, Any]
) -> str:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S%f")
    base = f"{stamp}_{_slug(str(chosen.get('title') or 'next'))}"
    candidate = base
    counter = 2
    while (selection_dir(layout) / f"{candidate}.json").exists():
        candidate = f"{base}_{counter}"
        counter += 1
    return candidate


def _same_choice(
    existing: Mapping[str, Any] | None,
    offered: Sequence[Mapping[str, Any]],
    chosen: Mapping[str, Any],
) -> bool:
    if not existing or str(existing.get("status") or "") != "selected":
        return False
    recorded_offered = [
        dict(item)
        for item in existing.get("offered") or []
        if isinstance(item, Mapping)
    ]
    if recorded_offered != [dict(item) for item in offered]:
        return False
    recorded_chosen = existing.get("chosen") or {}
    return dict(recorded_chosen) == dict(chosen)


def _activate_release(layout: ProjectLayout, release_id: str) -> bool:
    """Make a chosen pending planned release the active release."""

    release = load_release(layout, release_id)
    if release is None:
        return False
    if str(release.get("status") or "") == "running":
        return False
    release["status"] = "running"
    release["detail"] = ""
    release["next_at"] = ""
    save_release(layout, release)
    return True


def _record_selection(
    layout: ProjectLayout,
    offered: Sequence[Mapping[str, Any]],
    chosen: Mapping[str, Any],
    criterion: str,
    reason: str,
    source: str,
    applied: str,
    ledger: Ledger | None = None,
    project: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    record = {
        "id": _new_selection_id(layout, chosen),
        "at": _now(),
        "status": "selected",
        "source": source,
        "criterion": criterion,
        "reason": reason,
        "chosen": dict(chosen),
        "offered": [dict(item) for item in offered],
        "applied": applied,
        "release_id": str(chosen.get("release_id") or ""),
    }
    if applied == "active_release" and record["release_id"]:
        _activate_release(layout, record["release_id"])
    path = selection_dir(layout) / f"{record['id']}.json"
    write_json(path, record)
    commit_paths = [path]
    if applied == "active_release" and record["release_id"]:
        commit_paths.append(
            layout.artifact(
                f"docs/program/releases/{record['release_id']}"
            )
        )
    tasks.commit_control(
        layout,
        f"Record next-release selection {record['id']}",
        commit_paths,
    )
    if ledger is not None and project is not None:
        ledger.append_event(
            str(project["id"]),
            "release_selection",
            status="completed",
            idempotency_key=(
                f"{project['id']}:selection:{record['id']}"
            ),
            artifact_refs=[layout.control_ref(path)],
            payload={
                "selection": record["id"],
                "candidate": record["chosen"].get("id"),
                "kind": record["chosen"].get("kind"),
                "criterion": criterion,
                "source": source,
                "offered": [
                    item.get("id") for item in record["offered"]
                ],
            },
            generation=ledger.current_generation(str(project["id"])),
        )
    return record


def run_selection(
    layout: ProjectLayout,
    client: ModelClient | None = None,
    log: Callable[[str], None] = print,
    ledger: Ledger | None = None,
    project: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """Run the next-release selection stage once.

    The stage runs only when no release is active. It selects nothing when
    there are no candidates, selects the only candidate automatically, and
    asks the selection agent when several candidates exist. A choice that is
    not one of the offered candidates is not applied and no candidate is
    substituted for it.
    """

    active = active_release(layout)
    if active is not None:
        return {
            "status": "skipped",
            "chosen": None,
            "offered": [],
            "changed": False,
            "detail": (
                "a release is active: " + str(active.get("id") or "")
            ),
        }
    offered = candidates(layout)
    if not offered:
        return {
            "status": "none",
            "chosen": None,
            "offered": [],
            "changed": False,
        }
    if len(offered) == 1:
        chosen = dict(offered[0])
        criterion = ONLY_CRITERION
        reason = ""
        source = "automatic"
    else:
        if client is None:
            log(
                "[selection] several candidates exist but no model is "
                "available; nothing was selected"
            )
            return {
                "status": "unavailable",
                "chosen": None,
                "offered": offered,
                "changed": False,
                "detail": "no model is available for the selection agent",
            }
        try:
            chosen, criterion, reason = _model_choice(client, offered)
        except ModelError as exc:
            log(
                "[selection] the selection agent was unavailable: "
                f"{exc}; nothing was selected"
            )
            return {
                "status": "unavailable",
                "chosen": None,
                "offered": offered,
                "changed": False,
                "detail": str(exc),
            }
        if chosen is None:
            log(
                "[selection] the selection agent named no offered "
                "candidate; nothing was selected"
            )
            return {
                "status": "rejected",
                "chosen": None,
                "offered": offered,
                "changed": False,
                "detail": "the answer named no offered candidate",
            }
        if not criterion:
            criterion = "not stated"
        source = "model"
    existing = latest_selection(layout)
    if _same_choice(existing, offered, chosen):
        if (
            chosen.get("kind") == "planned_release"
            and _activate_release(
                layout, str(chosen.get("release_id") or "")
            )
        ):
            result = dict(existing or {})
            result["changed"] = True
            return result
        result = dict(existing or {})
        result["changed"] = False
        return result
    applied = (
        "active_release"
        if chosen.get("kind") == "planned_release"
        else "handed_on"
    )
    record = _record_selection(
        layout,
        offered,
        chosen,
        criterion,
        reason,
        source,
        applied,
        ledger,
        project,
    )
    log(
        f"[selection] {record['id']}: {chosen.get('kind')} "
        f"'{chosen.get('title')}' chosen ({criterion})"
        + (
            f": release {chosen.get('release_id')} is now active"
            if applied == "active_release"
            else ": handed on as the chosen next piece of work"
        )
    )
    result = dict(record)
    result["changed"] = True
    return result
