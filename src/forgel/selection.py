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
from dataclasses import replace
from datetime import datetime, timezone
from typing import Any, Callable, Iterator, Mapping, Sequence

from . import product, tasks
from .artifacts import read_json, write_json
from .config import Settings
from .layout import ProjectLayout
from .ledger import Ledger
from .context_window import read_stored_page
from .model import ModelClient, ModelError, ModelMessage, project_model_name
from .model_output import json_objects
from .native_tools import (
    Action,
    ActionDeclaration,
    DecisionRule,
    context_page_action,
    run_decision,
)
from .release_train import (
    STOPPED_RELEASE_STATUS,
    TERMINAL_RELEASE_STATUSES,
    fix_release_versions,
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

SELECTION_DECISION = "select"

_SELECTION_ROLE = """You are the selection agent. You choose which next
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
""".format(**{name: text for name, text in CRITERIA})

SELECTION_SYSTEM = _SELECTION_ROLE + """
Return exactly one JSON object and nothing else:
{{"candidate": "<offered candidate id>",
 "criterion": "<one of: {names}>",
 "reason": "<one short sentence>"}}
""".format(names=", ".join(name for name, _text in CRITERIA))

SELECTION_NATIVE_SYSTEM = _SELECTION_ROLE + """
The actions allowed at this stage are declared natively: call the provided
action to choose one offered candidate and state the criterion that decided
the choice. Never write an action as text and never emit tool-call markup.
"""


def selection_declaration() -> ActionDeclaration:
    """The actions the selection agent may take in its stage.

    Choosing exactly one of the offered candidates and stating the criterion
    that decided the choice; no action that invents, adds, removes or alters
    a candidate is offered.
    """

    return ActionDeclaration(
        [
            Action(
                SELECTION_DECISION,
                "Choose exactly one of the offered candidates and state the "
                "criterion that decided the choice.",
                {
                    "candidate": {
                        "type": "string",
                        "description": (
                            "The offered candidate that was chosen, named "
                            "exactly as it was offered."
                        ),
                    },
                    "criterion": {
                        "type": "string",
                        "description": (
                            "The criterion that decided the choice, one of: "
                            + ", ".join(name for name, _text in CRITERIA)
                            + "."
                        ),
                    },
                    "reason": {
                        "type": "string",
                        "description": "One short sentence stating why.",
                    },
                },
                ["candidate", "criterion"],
                decision=True,
            ),
            context_page_action(),
        ]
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


def current_release(layout: ProjectLayout) -> dict[str, Any] | None:
    """The release new unrelated requests are recorded against.

    A release is current whenever it is open and neither finished nor
    stopped by the owner: planned and not started, running, between its
    tasks, paused, blocked, failed or awaiting publication. Unlike
    active_release, a planned release that has not started is current here
    while it remains a candidate for the next-release selection stage.
    """

    for release in reversed(list_releases(layout)):
        status = str(release.get("status") or "")
        if status in TERMINAL_RELEASE_STATUSES:
            continue
        if status == STOPPED_RELEASE_STATUS:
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
    known_requests: set[str] = set()
    for release in releases:
        for value in (release.get("id"), release.get("title")):
            key = _norm(value)
            if key:
                known.add(key)
        request = _norm(release.get("request"))
        if request:
            known_requests.add(request)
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
        description = _norm(item.get("functionality"))
        if description and description in known_requests:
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


def _validated_choice(
    named: Any,
    criterion: Any,
    reason: Any,
    offered: Sequence[Mapping[str, Any]],
) -> tuple[tuple[dict[str, Any], str, str] | None, str]:
    chosen = _match_candidate(named, offered)
    if chosen is None:
        return None, (
            "the chosen candidate is not one of the offered candidates"
        )
    name = _criterion(criterion)
    if name not in {key for key, _text in CRITERIA}:
        return None, (
            "the criterion that decided the choice must be one of: "
            + ", ".join(key for key, _text in CRITERIA)
        )
    return (chosen, name, str(reason or "").strip()), ""


def _model_choice(
    client: ModelClient,
    offered: Sequence[Mapping[str, Any]],
    model: str | None = None,
) -> tuple[dict[str, Any] | None, str, str]:
    """Ask the selection agent; return candidate, criterion and reason."""

    native = bool(getattr(client, "supports_tools", False)) and callable(
        getattr(client, "complete_with_tools", None)
    )
    payload = json.dumps(list(offered), indent=2, ensure_ascii=False)
    prompt = (
        "State: no release is active.\n\n"
        "The offered candidates, in queue order:\n"
        f"{payload}\n\n"
        "Choose one offered candidate by applying the criteria in "
        "priority order."
    )
    if native:
        prompt += (
            " Call the declared action with the chosen candidate and the "
            "criterion that decided the choice."
        )
    messages = [
        ModelMessage(
            "system",
            SELECTION_NATIVE_SYSTEM if native else SELECTION_SYSTEM,
        ),
        ModelMessage("user", prompt),
    ]

    def from_call(
        name: str, arguments: Mapping[str, Any]
    ) -> tuple[tuple[dict[str, Any], str, str] | None, str]:
        if name != SELECTION_DECISION:
            return None, f"unknown action {name!r}"
        return _validated_choice(
            arguments.get("candidate"),
            arguments.get("criterion"),
            arguments.get("reason"),
            offered,
        )

    def from_text(
        raw: str,
    ) -> tuple[tuple[dict[str, Any], str, str] | None, str]:
        answer: Mapping[str, Any] | None = None
        for item in reversed(json_objects(raw)):
            if any(
                key in item
                for key in ("candidate", "candidate_id", "chosen")
            ):
                answer = item
                break
        if answer is None:
            return None, "the answer names no offered candidate"
        named = answer.get(
            "candidate", answer.get("candidate_id", answer.get("chosen"))
        )
        return _validated_choice(
            named,
            answer.get("criterion"),
            answer.get("reason"),
            offered,
        )

    def dispatch(name: str, arguments: Mapping[str, Any]) -> str:
        if name == "context_page":
            return read_stored_page(
                arguments.get("key"), arguments.get("page")
            )
        return f"call failed: unknown action {name!r}"

    chosen, criterion, reason = run_decision(
        client,
        messages,
        selection_declaration(),
        DecisionRule(from_call=from_call, from_text=from_text),
        dispatch,
        model=model,
    )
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
    origin = release.get("roadmap_entry")
    if isinstance(origin, Mapping) and str(origin.get("title") or "").strip():
        # A release activated from a roadmap entry reconciles the roadmap if
        # the transition was interrupted before the entry left it.
        _remove_roadmap_entry(
            layout,
            str(origin.get("title") or ""),
            str(origin.get("functionality") or ""),
            int(origin.get("index") or 0),
        )
    if str(release.get("status") or "") == "planned":
        # Active work begins now: the version is fixed from the latest actual
        # version at this moment, never from the planning record.
        fix_release_versions(layout, release)
    release["status"] = "running"
    release["detail"] = ""
    release["next_at"] = ""
    save_release(layout, release)
    return True


def _find_roadmap_position(
    milestones: Sequence[Mapping[str, Any]],
    title: str,
    functionality: str = "",
    index: int = 0,
) -> int:
    """The position of one recorded roadmap entry, matched by identity."""

    wanted = _norm(title)
    if 1 <= index <= len(milestones):
        item = milestones[index - 1]
        if _norm(item.get("title")) == wanted and (
            not functionality
            or _norm(item.get("functionality")) == _norm(functionality)
        ):
            return index - 1
    for position, item in enumerate(milestones):
        if _norm(item.get("title")) == wanted:
            return position
    if functionality:
        for position, item in enumerate(milestones):
            if _norm(item.get("functionality")) == _norm(functionality):
                return position
    return -1


def _remove_roadmap_entry(
    layout: ProjectLayout,
    title: str,
    functionality: str = "",
    index: int = 0,
) -> bool:
    """Take one consumed roadmap entry off the product roadmap, losslessly."""

    data = product.load(layout)
    milestones = [
        dict(item)
        for item in (data.get("roadmap") or {}).get("milestones") or []
    ]
    position = _find_roadmap_position(
        milestones, title, functionality, index
    )
    if position < 0:
        return False
    milestones.pop(position)
    data["roadmap"] = {"milestones": milestones}
    product.save(layout, data)
    return True


def _roadmap_entry_recorded(
    layout: ProjectLayout, title: str, functionality: str
) -> bool:
    """Whether the entry being planned is still recorded unchanged."""

    data = product.load(layout)
    wanted_title = _norm(title)
    wanted_functionality = _norm(functionality)
    for item in (data.get("roadmap") or {}).get("milestones") or []:
        if _norm(item.get("title")) != wanted_title:
            continue
        if wanted_functionality and (
            _norm(item.get("functionality")) != wanted_functionality
        ):
            continue
        return True
    return False


class _RoadmapEntryChanged(RuntimeError):
    """The roadmap entry being planned was removed or changed."""


class _RoadmapEntryGuard:
    """Stop a planning run when its roadmap entry disappears or changes."""

    preemption_aware = True

    def __init__(
        self,
        inner: ModelClient,
        layout: ProjectLayout,
        title: str,
        functionality: str,
    ) -> None:
        self.inner = inner
        self.layout = layout
        self.title = title
        self.functionality = functionality

    def _ensure(self) -> None:
        if not _roadmap_entry_recorded(
            self.layout, self.title, self.functionality
        ):
            raise _RoadmapEntryChanged(
                f"the roadmap entry '{self.title}' was removed or changed "
                "while it was being planned"
            )

    def __getattr__(self, name: str) -> Any:
        return getattr(self.inner, name)

    def complete(self, messages: Any, model: str | None = None) -> str:
        self._ensure()
        answer = self.inner.complete(messages, model=model)
        self._ensure()
        return answer

    def complete_with_tools(
        self, messages: Any, tools: Any, model: str | None = None
    ) -> Any:
        self._ensure()
        reply = self.inner.complete_with_tools(
            messages, tools, model=model
        )
        self._ensure()
        return reply

    def stream(self, messages: Any, model: str | None = None) -> Any:
        self._ensure()
        source = self.inner.stream(messages, model=model)

        def pieces() -> Iterator[Any]:
            for piece in source:
                self._ensure()
                yield piece
            self._ensure()

        return pieces()


def _activate_roadmap_entry(
    layout: ProjectLayout,
    chosen: Mapping[str, Any],
    settings: Settings | None,
    ledger: Ledger | None,
    project: Mapping[str, Any] | None,
    client: ModelClient | None,
    log: Callable[[str], None],
) -> str:
    """Plan a chosen roadmap entry as the active release and consume it.

    The entry's recorded description is the request the planner receives, and
    the release is recorded before the entry leaves the roadmap so a failure
    never loses the work. Other roadmap entries keep their recorded order.
    """

    if settings is None:
        log("[selection] no project settings are available to plan the entry")
        return ""
    data = product.load(layout)
    milestones = [
        dict(item)
        for item in (data.get("roadmap") or {}).get("milestones") or []
    ]
    title = str(chosen.get("title") or "").strip()
    functionality = str(chosen.get("functionality") or "").strip()
    index = int(chosen.get("roadmap_index") or 0)
    position = _find_roadmap_position(
        milestones, title, functionality, index
    )
    if position < 0:
        log(f"[selection] the roadmap entry '{title}' is no longer recorded")
        return ""
    entry = milestones[position]
    title = str(entry.get("title") or "").strip()
    functionality = str(entry.get("functionality") or "").strip()
    description = functionality or title
    if project is None:
        metadata = layout.metadata()
        project = {
            "id": str(metadata.get("id") or layout.root.name),
            "name": str(metadata.get("name") or layout.root.name),
            "brief": str(metadata.get("brief") or ""),
        }
    own_ledger = None
    if ledger is None:
        own_ledger = Ledger(settings.db_path)
        ledger = own_ledger
    try:
        from .planner import plan_project

        # The roadmap entry is already recorded in the product description;
        # planning it neither refreshes the product nor sizes it again.
        planning_client = (
            _RoadmapEntryGuard(client, layout, title, functionality)
            if client is not None
            else None
        )
        planned = plan_project(
            replace(settings, product_agent=False),
            ledger,
            dict(project),
            description,
            client=planning_client,
            log=log,
        )
    except Exception as exc:  # noqa: BLE001 - the entry stays on the roadmap
        log(
            f"[selection] the roadmap entry '{title}' could not be planned: "
            f"{exc}"
        )
        return ""
    finally:
        if own_ledger is not None:
            own_ledger.close()
    if not _roadmap_entry_recorded(layout, title, functionality):
        log(
            f"[selection] the roadmap entry '{title}' was removed or changed "
            "while it was being planned"
        )
        return ""
    release_id = str(planned.release_id or "")
    release = load_release(layout, release_id)
    if release is None:
        return ""
    release["title"] = title
    release["request"] = description
    release["roadmap_entry"] = {
        "title": title,
        "functionality": functionality,
        "index": position + 1,
    }
    save_release(layout, release)
    _remove_roadmap_entry(layout, title, functionality, position + 1)
    _activate_release(layout, release_id)
    return release_id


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
        if record["chosen"].get("kind") == "roadmap_entry":
            commit_paths.extend(
                [
                    layout.artifact(product.PRODUCT_FILE),
                    layout.artifact(product.PRODUCT_DOC),
                    layout.artifact(product.DECISIONS_FILE),
                ]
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
    settings: Settings | None = None,
) -> dict[str, Any]:
    """Run the next-release selection stage once.

    The stage runs only when no release is active. It selects nothing when
    there are no candidates, selects the only candidate automatically, and
    asks the selection agent when several candidates exist. A choice that is
    not one of the offered candidates is not applied and no candidate is
    substituted for it. A chosen roadmap entry is consumed from the roadmap
    and becomes the active release planned from its recorded description.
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
            chosen, criterion, reason = _model_choice(
                client, offered, project_model_name(layout.control)
            )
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
    if chosen.get("kind") == "roadmap_entry":
        release_id = _activate_roadmap_entry(
            layout,
            chosen,
            settings,
            ledger,
            project,
            client,
            log,
        )
        if not release_id:
            return {
                "status": "error",
                "chosen": None,
                "offered": offered,
                "changed": False,
                "detail": "the roadmap entry could not be activated",
            }
        chosen = {**dict(chosen), "release_id": release_id}
    existing = latest_selection(layout)
    if (
        chosen.get("kind") != "roadmap_entry"
        and _same_choice(existing, offered, chosen)
    ):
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
    applied = "active_release"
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
        + f": release {chosen.get('release_id')} is now active"
    )
    result = dict(record)
    result["changed"] = True
    return result
