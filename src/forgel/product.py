"""The product layer: goal, stacks, repository responsibilities and decisions.

The product is one description, not a set of scattered request documents. It
keeps the product goal, the stacks in use, what each repository does, every
product decision the owner made, and an optional roadmap. The decision list is
binding: no agent may add, narrow or rewrite a decision without an explicit
owner decision, and code that contradicts a decision is rejected.
"""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Mapping, Sequence

from . import activity, conversation as conversation_store
from . import questions as question_store
from . import tasks
from .artifacts import write_json, write_text
from .config import Settings
from .context_window import ContextWindow, read_page
from .layout import ProjectLayout
from .ledger import Ledger
from .model import ModelClient, ModelError, ModelMessage, project_model_name
from .model_output import json_objects, looks_like_tool_markup
from .native_tools import (
    Action,
    ActionDeclaration,
    NATIVE_TOOL_INSTRUCTION,
    ParsedAction,
    TOOL_MARKUP_INSTRUCTION,
    context_page_action,
)
from .program_manifest import entries
from .repo_tools import RESEARCH_ACTIONS, RepoActionError, execute_repo_action
from .web_tools import provider_for

PRODUCT_FILE = "docs/program/product.json"
PRODUCT_DOC = "docs/program/product.md"
DECISIONS_FILE = "docs/program/decisions.md"

Log = Callable[[str], None]

_DECISION = re.compile(r"^D-\d{3,}$")

# The status of a roadmap item that records a later release of a split request.
RECORDED_RELEASE = "recorded later release"

# The roadmap changes an owner instruction can ask the chat agent for.
ROADMAP_OPERATIONS = ("add", "remove", "change", "move")

# The product agent's stage actions besides the read-only research actions
# and the shared owner question.
UPDATE_PRODUCT = "update_product"
SIZE_REQUEST = "size_request"


def _text_schema(description: str) -> dict[str, Any]:
    return {"type": "string", "description": description}


def _integer_schema(description: str) -> dict[str, Any]:
    return {"type": "integer", "description": description}


_RESEARCH_ACTION_SPECS: dict[
    str, tuple[str, dict[str, Any], tuple[str, ...]]
] = {
    "list_files": (
        "List the files of a project repository or of one directory in it; "
        "read-only.",
        {
            "repo_id": _text_schema("The repository identifier."),
            "path": _text_schema(
                "The directory to list, relative to the repository root; the "
                "repository root when omitted."
            ),
        },
        (),
    ),
    "read_file": (
        "Read the numbered text of one file in a project repository; "
        "read-only.",
        {
            "repo_id": _text_schema("The repository identifier."),
            "path": _text_schema(
                "The file to read, relative to the repository root."
            ),
            "offset": _integer_schema(
                "The first line to read, starting at 1."
            ),
            "limit": _integer_schema("How many lines to read."),
            "page": _integer_schema(
                "The page of the read range to return, starting at 1."
            ),
        },
        ("path",),
    ),
    "search_files": (
        "Search text or a regular expression in project repository files and "
        "return the matching lines; read-only.",
        {
            "repo_id": _text_schema("The repository identifier."),
            "pattern": _text_schema(
                "The text or regular expression to search for."
            ),
            "path": _text_schema(
                "The directory or file to search, relative to the repository "
                "root; the repository root when omitted."
            ),
            "glob": _text_schema("A file-name pattern to limit the search."),
        },
        ("pattern",),
    ),
    "web_search": (
        "Search the web and return matching results with their links.",
        {
            "query": _text_schema("The search query."),
            "limit": _integer_schema("The maximum number of results."),
        },
        ("query",),
    ),
    "web_fetch": (
        "Fetch the readable text of one web page.",
        {"url": _text_schema("The page address.")},
        ("url",),
    ),
}

_UPDATE_PRODUCT_ACTION = Action(
    UPDATE_PRODUCT,
    (
        "Record the complete updated product description: the goal, the "
        "stacks, what each repository is responsible for, the binding "
        "product decisions and the roadmap. Keep every existing decision "
        "and roadmap item exactly; append only decisions the owner "
        "explicitly stated and record a stated replacement as a new "
        "decision naming the decision it supersedes."
    ),
    {
        "goal": _text_schema("The product goal."),
        "stacks": {
            "type": "array",
            "description": "The stacks the product uses.",
            "items": {
                "type": "object",
                "properties": {
                    "name": _text_schema("The stack name."),
                    "parts": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Where the stack is used.",
                    },
                },
                "required": ["name"],
            },
        },
        "repositories": {
            "type": "array",
            "description": "What each project repository is responsible for.",
            "items": {
                "type": "object",
                "properties": {
                    "id": _text_schema("The repository identifier."),
                    "role": _text_schema("The repository role."),
                    "function": _text_schema(
                        "What the repository is responsible for."
                    ),
                },
                "required": ["id"],
            },
        },
        "decisions": {
            "type": "array",
            "description": (
                "Every product decision in order: the existing ones "
                "unchanged and the new ones appended."
            ),
            "items": {
                "type": "object",
                "properties": {
                    "id": _text_schema(
                        "The decision identifier, such as D-001."
                    ),
                    "decision": _text_schema("The binding decision."),
                    "source": _text_schema(
                        "The owner message that stated it."
                    ),
                    "supersedes": _text_schema(
                        "The earlier decision identifier it replaces, or "
                        "empty."
                    ),
                },
                "required": ["id", "decision", "source"],
            },
        },
        "roadmap": {
            "type": "object",
            "description": "The roadmap of later releases, unchanged.",
            "properties": {
                "milestones": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "title": _text_schema("The release title."),
                            "status": _text_schema(
                                "The roadmap item status."
                            ),
                            "release": _text_schema(
                                "The release identifier when known."
                            ),
                            "functionality": _text_schema(
                                "The functionality the release covers."
                            ),
                            "request_digest": _text_schema(
                                "The request the release belongs to."
                            ),
                        },
                        "required": ["title"],
                    },
                },
            },
        },
        "reason": _text_schema("One sentence on what changed and why."),
    },
    ("goal", "decisions"),
)

_SIZE_REQUEST_ACTION = Action(
    SIZE_REQUEST,
    (
        "Record the volume sizing of the new product request: whether the "
        "request is one release or several releases by the estimated total "
        "volume of work, with every release and the functionality it covers. "
        "For several releases only the first is planned now and the later "
        "releases are placed on the roadmap."
    ),
    {
        "kind": {
            "type": "string",
            "enum": ["one_release", "several_releases"],
            "description": (
                "Whether the request is one release or several releases."
            ),
        },
        "releases": {
            "type": "array",
            "description": (
                "Every release in order; the first one is planned now."
            ),
            "items": {
                "type": "object",
                "properties": {
                    "title": _text_schema("What the release is."),
                    "functionality": _text_schema(
                        "What the release covers."
                    ),
                },
                "required": ["title"],
            },
        },
        "reason": _text_schema(
            "One sentence stating the estimated total volume and why this "
            "number of roughly equal releases."
        ),
    },
    ("kind", "releases"),
)


def product_declaration() -> ActionDeclaration:
    """The actions the product agent may take in its stage.

    Inspecting the project repositories and the public web, recording the
    product description, sizing the new product request and asking the owner
    a contradiction question; no action of another role's stage is offered.
    """

    actions = [
        Action(name, description, properties, required)
        for name, (description, properties, required) in (
            _RESEARCH_ACTION_SPECS.items()
        )
    ]
    actions.extend([_UPDATE_PRODUCT_ACTION, _SIZE_REQUEST_ACTION])
    actions.append(context_page_action())
    return question_store.declaration(question_store.PRODUCT, actions)


def _empty() -> dict[str, Any]:
    return {
        "goal": "",
        "stacks": [],
        "repositories": [],
        "decisions": [],
        "roadmap": {"milestones": []},
        "sizing": {
            "kind": "",
            "request_digest": "",
            "releases": [],
        },
        "request_digest": "",
    }


def _normalize(data: Mapping[str, Any]) -> dict[str, Any]:
    product = _empty()
    product["goal"] = str(data.get("goal") or "").strip()
    stacks = []
    for item in data.get("stacks") or []:
        if isinstance(item, dict):
            name = str(item.get("name") or "").strip()
            if name:
                stacks.append(
                    {
                        "name": name,
                        "parts": [
                            str(part).strip()
                            for part in (item.get("parts") or [])
                            if str(part).strip()
                        ],
                    }
                )
        elif str(item).strip():
            stacks.append({"name": str(item).strip(), "parts": []})
    product["stacks"] = stacks
    repositories = []
    for item in data.get("repositories") or []:
        if not isinstance(item, dict):
            continue
        repo_id = str(item.get("id") or "").strip()
        if not repo_id:
            continue
        repositories.append(
            {
                "id": repo_id,
                "role": str(item.get("role") or "").strip(),
                "function": str(item.get("function") or "").strip(),
            }
        )
    product["repositories"] = repositories
    decisions = []
    for item in data.get("decisions") or []:
        if not isinstance(item, dict):
            continue
        decision_id = str(item.get("id") or "").strip().upper()
        decision = str(item.get("decision") or "").strip()
        if not decision_id or not decision:
            continue
        decisions.append(
            {
                "id": decision_id,
                "decision": decision,
                "source": str(item.get("source") or "").strip(),
                "supersedes": str(
                    item.get("supersedes") or ""
                ).strip().upper(),
            }
        )
    product["decisions"] = decisions
    roadmap = data.get("roadmap")
    milestones = []
    if isinstance(roadmap, dict):
        for item in roadmap.get("milestones") or []:
            if not isinstance(item, dict):
                continue
            title = str(item.get("title") or "").strip()
            if title:
                milestones.append(
                    {
                        "title": title,
                        "status": str(item.get("status") or "").strip(),
                        "release": str(item.get("release") or "").strip(),
                        "functionality": str(
                            item.get("functionality") or ""
                        ).strip(),
                        "request_digest": str(
                            item.get("request_digest") or ""
                        ).strip(),
                    }
                )
    product["roadmap"] = {"milestones": milestones}
    sizing = data.get("sizing")
    kind = ""
    releases: list[dict[str, str]] = []
    request_digest = ""
    if isinstance(sizing, dict):
        kind = str(sizing.get("kind") or "").strip().lower()
        if kind not in {"one_release", "several_releases"}:
            kind = ""
        request_digest = str(
            sizing.get("request_digest") or ""
        ).strip()
        for item in sizing.get("releases") or []:
            if not isinstance(item, dict):
                continue
            title = str(item.get("title") or "").strip()
            if not title:
                continue
            releases.append(
                {
                    "title": title,
                    "functionality": str(
                        item.get("functionality") or ""
                    ).strip(),
                }
            )
    product["sizing"] = {
        "kind": kind,
        "request_digest": request_digest,
        "releases": releases,
    }
    product["request_digest"] = str(
        data.get("request_digest") or ""
    ).strip()
    return product


def load(layout: ProjectLayout) -> dict[str, Any]:
    """The product description; missing or unreadable state is empty."""

    path = layout.artifact(PRODUCT_FILE)
    if not path.is_file():
        return _decision_fallback(layout)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        product = _empty()
        product["decisions"] = _legacy_decisions(layout)
        return product
    product = _normalize(data if isinstance(data, dict) else {})
    known = {item["id"] for item in product["decisions"]}
    for item in _legacy_decisions(layout):
        if item["id"] not in known:
            product["decisions"].append(item)
    return product


def _legacy_decisions(layout: ProjectLayout) -> list[dict[str, Any]]:
    """Read decisions the project agent recorded in the decision table."""

    path = layout.artifact(DECISIONS_FILE)
    if not path.is_file():
        return []
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return []
    decisions = []
    for line in text.splitlines():
        if not line.strip().startswith("| D-"):
            continue
        parts = [item.strip() for item in line.split("|")]
        if len(parts) >= 4 and parts[1] and parts[2]:
            decisions.append(
                {
                    "id": parts[1],
                    "decision": parts[2],
                    "source": parts[3],
                    "supersedes": "",
                }
            )
    return decisions


def _decision_fallback(layout: ProjectLayout) -> dict[str, Any]:
    product = _empty()
    product["decisions"] = _legacy_decisions(layout)
    return product


def has_product(layout: ProjectLayout) -> bool:
    return layout.artifact(PRODUCT_FILE).is_file()


def _commit(layout: ProjectLayout, message: str) -> None:
    """Commit the product artifacts the runtime just wrote."""

    tasks.commit_control(
        layout,
        message,
        [
            layout.artifact(PRODUCT_FILE),
            layout.artifact(PRODUCT_DOC),
            layout.artifact(DECISIONS_FILE),
        ],
    )


def _superseded_by(product: Mapping[str, Any]) -> dict[str, str]:
    """Map an old decision id to the decision that replaced it."""

    return {
        str(item.get("supersedes") or "").strip().upper(): str(
            item.get("id") or ""
        )
        for item in (product.get("decisions") or [])
        if str(item.get("supersedes") or "").strip()
    }


def _active_decisions(product: Mapping[str, Any]) -> list[dict[str, Any]]:
    replaced = set(_superseded_by(product))
    return [
        item
        for item in (product.get("decisions") or [])
        if item.get("id") not in replaced
    ]


def decisions_text(layout: ProjectLayout) -> str:
    product = load(layout)
    return "\n".join(
        f"- {item['id']}: {item['decision']} ({item['source'] or 'recorded'})"
        for item in _active_decisions(product)
    ) or "(no product decisions recorded)"


def request_digest(request: str) -> str:
    """Identify the owner request a sizing belongs to."""

    import hashlib

    return hashlib.sha256(str(request or "").strip().encode("utf-8")).hexdigest()


def current_sizing(
    layout: ProjectLayout, request: str = ""
) -> dict[str, Any]:
    """The recorded sizing, optionally only when it belongs to this request."""

    sizing = load(layout).get("sizing") or {}
    if not sizing.get("kind"):
        return {}
    if request and sizing.get("request_digest") != request_digest(request):
        return {}
    return sizing


def _recorded(product: Mapping[str, Any]) -> list[dict[str, Any]]:
    """The roadmap items that record later releases of split requests."""

    return [
        item
        for item in (product.get("roadmap") or {}).get("milestones") or []
        if item.get("request_digest")
    ]


def _record_releases(
    product: Mapping[str, Any], sizing: Mapping[str, Any]
) -> dict[str, Any]:
    """Put the later releases of a sized request on the roadmap, in order.

    The first release of a request is the one under planning, so only the
    releases after it are recorded. Every later release is a roadmap item that
    names the functionality it covers and the request it belongs to; recording
    the same request again replaces its own items instead of adding duplicates,
    and a request sized as one release records nothing.
    """

    updated = _normalize(product)
    digest = str(sizing.get("request_digest") or "").strip()
    milestones = [
        item
        for item in updated["roadmap"]["milestones"]
        if not digest or item["request_digest"] != digest
    ]
    if digest and str(sizing.get("kind") or "") == "several_releases":
        later = [
            item
            for item in sizing.get("releases") or []
            if isinstance(item, dict) and str(item.get("title") or "").strip()
        ][1:]
        for item in later:
            milestones.append(
                {
                    "title": str(item["title"]).strip(),
                    "status": RECORDED_RELEASE,
                    "release": "",
                    "functionality": str(
                        item.get("functionality") or ""
                    ).strip(),
                    "request_digest": digest,
                }
            )
    updated["roadmap"] = {"milestones": milestones}
    return updated


def release_scope(
    layout: ProjectLayout, request: str = "", title: str = ""
) -> dict[str, Any]:
    """The bounded scope of one release of a request sized into several.

    The scope is read from the product record as it is now: the recorded
    sizing names the releases of the request in order, and the roadmap holds
    the later ones in their recorded order, each with the functionality it
    covers. Without a title the first release of the sizing is the one worked
    on, which is the release a split request hands to planning. A request
    sized as one release, and a record whose sizing belongs to another
    request, have no bounded scope and are worked as a whole.
    """

    product = load(layout)
    sizing = product.get("sizing") or {}
    if str(sizing.get("kind") or "") != "several_releases":
        return {}
    digest = str(sizing.get("request_digest") or "")
    if request and digest != request_digest(request):
        return {}
    releases = [
        item
        for item in sizing.get("releases") or []
        if isinstance(item, dict) and str(item.get("title") or "").strip()
    ]
    if not releases:
        return {}
    wanted = str(title or "").strip().casefold()
    index = 0
    if wanted:
        for position, item in enumerate(releases):
            if str(item["title"]).strip().casefold() == wanted:
                index = position
                break
    current = releases[index]
    recorded = [
        item
        for item in _recorded(product)
        if item["request_digest"] == digest
        and str(item["title"]).strip().casefold() != wanted
    ]
    if recorded:
        later = [
            {
                "title": str(item["title"]),
                "functionality": str(item.get("functionality") or ""),
            }
            for item in recorded
        ]
    else:
        later = [
            {
                "title": str(item["title"]).strip(),
                "functionality": str(
                    item.get("functionality") or ""
                ).strip(),
            }
            for item in releases[index + 1 :]
        ]
    return {
        "release": {
            "title": str(current["title"]).strip(),
            "functionality": str(current.get("functionality") or "").strip(),
            "position": index + 1,
            "count": len(releases),
        },
        "later": later,
    }


def _norm(text: Any) -> str:
    return " ".join(str(text or "").split()).casefold()


def _matches(
    items: Sequence[Mapping[str, Any]], name: str
) -> list[dict[str, Any]]:
    """The roadmap entries a name identifies, exactly first then by substring."""

    wanted = _norm(name)
    if not wanted:
        return []
    exact = [item for item in items if _norm(item["title"]) == wanted]
    if exact:
        return exact
    return [item for item in items if wanted in _norm(item["title"])]


def _place_of(
    items: Sequence[Mapping[str, Any]], item: Mapping[str, Any]
) -> int:
    """The position of one roadmap entry, matched by identity not by value."""

    for index, candidate in enumerate(items):
        if candidate is item:
            return index
    return -1


def _piece_pattern(piece: str) -> re.Pattern[str]:
    return re.compile(
        r"\s+".join(re.escape(part) for part in str(piece).split()),
        re.IGNORECASE,
    )


def _take(text: str, piece: str) -> tuple[str, str] | None:
    """Remove one named piece from a functionality text.

    Returns the remaining text and the piece as the record spells it, or None
    when the text does not contain the piece.
    """

    match = _piece_pattern(piece).search(text)
    if match is None:
        return None
    rest = text[: match.start()] + text[match.end() :]
    rest = re.sub(r"\s+", " ", rest).strip()
    rest = re.sub(r"^[,;.\-\s]+|[,;.\-\s]+$", "", rest)
    rest = re.sub(r"\s*[,;]\s*", "; ", rest).strip(" ;")
    return rest, match.group(0).strip()


def _append(text: str, piece: str) -> str:
    """Add a piece of functionality to a later release's functionality."""

    existing = str(text or "").strip()
    addition = str(piece or "").strip()
    if not existing:
        return addition
    if _norm(addition) in _norm(existing):
        return existing
    return f"{existing}; {addition}"


def _started_releases(layout: ProjectLayout) -> set[str]:
    """The titles of releases that already have a record in the release train."""

    # release_train imports this module, so the import stays local.
    from .release_train import list_releases

    return {
        _norm(item.get("title"))
        for item in list_releases(layout)
        if _norm(item.get("title"))
    }


def _untouched(title: str) -> str:
    return (
        f"The later release '{title}' has already started, so a roadmap edit "
        "leaves its plan, tasks and stage alone; nothing was changed. A change "
        "to work in progress belongs to the agent that owns it."
    )


def _name_the_target(
    matched: Sequence[Mapping[str, Any]], wanted: str, noun: str
) -> str:
    """Ask the owner to name or choose a target, changing nothing."""

    if not matched:
        return (
            f"Nothing on the roadmap matches '{wanted}', so nothing was "
            f"changed. Tell me which {noun} you mean."
        )
    names = ", ".join(f"'{item['title']}'" for item in matched)
    return (
        f"'{wanted}' matches several roadmap entries: {names}. Tell me which "
        f"{noun} you mean; nothing was changed."
    )


def edit_roadmap(
    layout: ProjectLayout,
    operation: str,
    *,
    title: str = "",
    functionality: str = "",
    release: str = "",
    source: str = "",
    destination: str = "",
    position: str = "",
) -> dict[str, Any]:
    """Apply one roadmap change the owner instructed and say what changed.

    The roadmap is part of the product description, so the edit is recorded
    there and read by every role that receives it. Only later releases that
    have not started are changed. A target that matches nothing, or several
    entries, changes nothing and the answer asks the owner to name or choose
    it. The change never plans, starts, resumes or publishes a release and
    never creates a task.
    """

    name = str(operation or "").strip().lower()
    if name not in ROADMAP_OPERATIONS:
        raise ValueError(
            f"unknown roadmap operation {name!r}; "
            f"expected one of {', '.join(ROADMAP_OPERATIONS)}"
        )
    product = load(layout)
    milestones = [dict(item) for item in product["roadmap"]["milestones"]]
    started = _started_releases(layout)
    applied = False
    message = ""

    if name == "add":
        new_title = str(title or release or "").strip()
        covered = str(functionality or "").strip()
        if not new_title or not covered:
            message = (
                "To add a later release I need its name and the functionality "
                "it must cover; nothing was changed."
            )
        elif _norm(new_title) in started:
            message = _untouched(new_title)
        elif any(
            _norm(item["title"]) == _norm(new_title) for item in milestones
        ):
            message = (
                f"The roadmap already has a later release called "
                f"'{new_title}', so nothing was changed. Ask for the change to "
                "that release instead of adding a second one."
            )
        else:
            index = len(milestones)
            place = str(position or "").strip()
            if place.isdigit():
                index = int(place) - 1
            elif place:
                neighbours = _matches(milestones, place)
                if len(neighbours) != 1:
                    message = _name_the_target(
                        neighbours, place, "later release"
                    )
                    return _roadmap_outcome(applied, name, message, milestones)
                index = _place_of(milestones, neighbours[0]) + 1
            if 0 <= index <= len(milestones):
                milestones.insert(
                    index,
                    {
                        "title": new_title,
                        "status": RECORDED_RELEASE,
                        "release": "",
                        "functionality": covered,
                        "request_digest": "",
                    },
                )
                applied = True
                message = (
                    f"Added the later release '{new_title}' at place "
                    f"{index + 1} of {len(milestones)}; it covers: {covered}. "
                    "No release was planned, started or published and no task "
                    "was created."
                )
            else:
                message = (
                    f"Place {place} is outside the roadmap, so nothing was "
                    f"changed. Tell me a place between 1 and "
                    f"{len(milestones) + 1}."
                )

    elif name == "remove":
        wanted = str(release or title or "").strip()
        piece = str(functionality or "").strip()
        if wanted:
            matched = _matches(milestones, wanted)
            if len(matched) != 1:
                message = _name_the_target(matched, wanted, "later release")
            elif _norm(matched[0]["title"]) in started:
                message = _untouched(matched[0]["title"])
            elif piece:
                taken = _take(matched[0]["functionality"], piece)
                if taken is None:
                    message = _name_the_target([], piece, "functionality")
                else:
                    rest, removed = taken
                    matched[0]["functionality"] = rest
                    applied = True
                    message = (
                        f"Removed '{removed}' from the later release "
                        f"'{matched[0]['title']}'; it now covers: "
                        + (rest or "nothing else")
                        + ". No release was planned, started or published and "
                        "no task was created."
                    )
            else:
                removed = milestones.pop(_place_of(milestones, matched[0]))
                applied = True
                message = (
                    f"Removed the later release '{removed['title']}'"
                    + (
                        f" ({removed['functionality']})"
                        if removed["functionality"]
                        else ""
                    )
                    + " from the roadmap. No release was planned, started or "
                    "published and no task was created."
                )
        elif piece:
            matched = [
                item
                for item in milestones
                if _norm(piece) in _norm(item["functionality"])
            ]
            if len(matched) != 1:
                message = _name_the_target(matched, piece, "functionality")
            elif _norm(matched[0]["title"]) in started:
                message = _untouched(matched[0]["title"])
            else:
                taken = _take(matched[0]["functionality"], piece)
                if taken is None:
                    message = _name_the_target([], piece, "functionality")
                else:
                    rest, removed = taken
                    matched[0]["functionality"] = rest
                    applied = True
                    message = (
                        f"Removed '{removed}' from the later release "
                        f"'{matched[0]['title']}'; it now covers: "
                        + (rest or "nothing else")
                        + ". No release was planned, started or published and "
                        "no task was created."
                    )
        else:
            message = (
                "Tell me which later release or which functionality to remove; "
                "nothing was changed."
            )

    elif name == "change":
        wanted = str(release or title or "").strip()
        covered = str(functionality or "").strip()
        matched = _matches(milestones, wanted)
        if not wanted or not covered:
            message = (
                "To change a later release I need which release and the "
                "functionality it must cover; nothing was changed."
            )
        elif len(matched) != 1:
            message = _name_the_target(matched, wanted, "later release")
        elif _norm(matched[0]["title"]) in started:
            message = _untouched(matched[0]["title"])
        else:
            previous = matched[0]["functionality"]
            matched[0]["functionality"] = covered
            applied = True
            message = (
                f"Changed the later release '{matched[0]['title']}': it now "
                f"covers: {covered}"
                + (f", replacing '{previous}'" if previous else "")
                + ". No release was planned, started or published and no task "
                "was created."
            )

    else:  # move
        piece = str(functionality or "").strip()
        source_name = str(source or release or "").strip()
        target_name = str(destination or "").strip()
        if not piece or not target_name:
            message = (
                "To move functionality I need what moves and the later release "
                "it moves to; nothing was changed."
            )
        if not message and source_name:
            sources = _matches(milestones, source_name)
            if len(sources) != 1:
                message = _name_the_target(sources, source_name, "later release")
            elif _norm(piece) not in _norm(sources[0]["functionality"]):
                message = (
                    f"The later release '{sources[0]['title']}' does not "
                    f"contain '{piece}'; nothing was changed."
                )
        elif not message:
            sources = [
                item
                for item in milestones
                if _norm(piece) in _norm(item["functionality"])
            ]
            if len(sources) != 1:
                message = _name_the_target(sources, piece, "functionality")
        if not message:
            source_item = sources[0]
            targets = _matches(milestones, target_name)
            if len(targets) != 1:
                message = _name_the_target(targets, target_name, "later release")
            elif targets[0] is source_item:
                message = (
                    "The source and the destination are the same later "
                    "release; nothing was changed."
                )
            elif _norm(source_item["title"]) in started:
                message = _untouched(source_item["title"])
            elif _norm(targets[0]["title"]) in started:
                message = _untouched(targets[0]["title"])
            else:
                taken = _take(source_item["functionality"], piece)
                if taken is None:
                    message = (
                        f"The later release '{source_item['title']}' does not "
                        f"contain '{piece}'; nothing was changed."
                    )
                else:
                    rest, removed = taken
                    source_item["functionality"] = rest
                    targets[0]["functionality"] = _append(
                        targets[0]["functionality"], removed
                    )
                    applied = True
                    message = (
                        f"Moved '{removed}' from the later release "
                        f"'{source_item['title']}' to '{targets[0]['title']}'. "
                        f"The source now covers: {rest or 'nothing else'}; the "
                        f"destination covers: {targets[0]['functionality']}. "
                        "No release was planned, started or published and no "
                        "task was created."
                    )

    if applied:
        product["roadmap"] = {"milestones": milestones}
        save(layout, product)
        _commit(layout, "Product roadmap")
    return _roadmap_outcome(applied, name, message, milestones)


def _roadmap_outcome(
    applied: bool,
    operation: str,
    message: str,
    milestones: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    return {
        "applied": bool(applied),
        "operation": operation,
        "message": message,
        "roadmap": [dict(item) for item in milestones],
    }


def _roadmap_change(
    current: Mapping[str, Any], proposed: Mapping[str, Any]
) -> str:
    """Whether a proposal changes the owner's roadmap."""

    def shape(data: Mapping[str, Any]) -> list[tuple[str, ...]]:
        return [
            (
                item["title"],
                item["status"],
                item["release"],
                item["functionality"],
                item["request_digest"],
            )
            for item in (data.get("roadmap") or {}).get("milestones") or []
        ]

    if shape(current) == shape(proposed):
        return ""
    return (
        "the roadmap changed; every item on it, including every "
        f"{RECORDED_RELEASE}, is the owner's working tree of later releases "
        "and changes only on an explicit owner instruction"
    )


def sizing_statement(sizing: Mapping[str, Any] | None) -> str:
    """The owner-facing statement of the sizing that was taken."""

    data = sizing or {}
    kind = str(data.get("kind") or "").strip().lower()
    releases = [
        item
        for item in (data.get("releases") or [])
        if isinstance(item, dict) and str(item.get("title") or "").strip()
    ]
    if kind == "one_release":
        lines = ["Sizing: this request is one release."]
        if releases:
            first = releases[0]
            covered = str(first.get("functionality") or "").strip()
            lines.append(
                f"It covers: {str(first['title']).strip()}"
                + (f" — {covered}" if covered else "")
            )
        lines.append("Planning starts now.")
        return "\n".join(lines)
    if kind == "several_releases":
        lines = ["Sizing: this request is several releases."]
        for index, item in enumerate(releases, 1):
            state = "planned now" if index == 1 else "later"
            functionality = str(item.get("functionality") or "").strip()
            lines.append(
                f"- Release {index} ({state}): {str(item['title']).strip()}"
                + (f" — {functionality}" if functionality else "")
            )
        lines.append("Only the first release is planned now.")
        if len(releases) > 1:
            lines.append(
                "The later releases are recorded on the roadmap and are not "
                "planned until the owner brings one forward."
            )
        return "\n".join(lines)
    return ""


def scope_statement(scope: Mapping[str, Any] | None) -> str:
    """The bounded scope of one release stated in words."""

    data = scope or {}
    release = data.get("release") or {}
    title = str(release.get("title") or "").strip()
    if not title:
        return ""
    covered = str(release.get("functionality") or "").strip()
    lines = [
        f"Release {release.get('position')} of {release.get('count')}: "
        + title
        + (f" — {covered}" if covered else "")
    ]
    later = [
        item
        for item in data.get("later") or []
        if isinstance(item, Mapping) and str(item.get("title") or "").strip()
    ]
    if later:
        lines.append(
            "Later releases, in recorded order, out of scope for this "
            "release:"
        )
        for item in later:
            functionality = str(item.get("functionality") or "").strip()
            lines.append(
                "- "
                + str(item.get("title"))
                + (f" — {functionality}" if functionality else "")
            )
    return "\n".join(lines)


def context(layout: ProjectLayout, max_chars: int = 0) -> str:
    """The product block delivered to every role that needs it, whole."""

    product = load(layout)
    lines = ["# Product", ""]
    lines.append("Goal: " + (product["goal"] or "(not recorded)"))
    lines.append("")
    lines.append("Stacks:")
    if product["stacks"]:
        for item in product["stacks"]:
            parts = ", ".join(item["parts"])
            lines.append(
                f"- {item['name']}" + (f": {parts}" if parts else "")
            )
    else:
        lines.append("- (not recorded)")
    lines.append("")
    lines.append("Repositories:")
    if product["repositories"]:
        for item in product["repositories"]:
            role = f" ({item['role']})" if item["role"] else ""
            lines.append(
                f"- {item['id']}{role}: "
                + (item["function"] or "(no responsibility recorded)")
            )
    else:
        lines.append("- (not recorded)")
    lines.append("")
    lines.append("Product decisions (binding; never add, narrow or rewrite "
                 "one without an explicit owner decision):")
    active = _active_decisions(product)
    if active:
        for item in active:
            lines.append(f"- {item['id']}: {item['decision']}")
    else:
        lines.append("- (no product decisions recorded)")
    statement = sizing_statement(product.get("sizing"))
    if statement:
        lines.append("")
        lines.append("Release sizing (binding until the owner asks for another):")
        lines.extend(statement.splitlines())
    milestones = product["roadmap"]["milestones"]
    if milestones:
        lines.append("")
        lines.append("Roadmap:")
        for item in milestones:
            line = item["title"] + (
                f": {item['functionality']}" if item["functionality"] else ""
            )
            line += f" [{item['status']}]" if item["status"] else ""
            line += f" — {item['release']}" if item["release"] else ""
            lines.append(f"- {line}")
    text = "\n".join(lines).strip() + "\n"
    if max_chars and len(text) > max_chars:
        return (
            text[:max_chars]
            + f"\n... [product block truncated; the record has "
            f"{len(text)} characters]"
        )
    return text


def _decision_source(
    product: Mapping[str, Any], item: Mapping[str, Any]
) -> str:
    source = str(item.get("source") or "—").strip()
    supersedes = str(item.get("supersedes") or "").strip()
    if supersedes:
        source += f" (supersedes {supersedes})"
    replaced = _superseded_by(product).get(str(item.get("id") or ""))
    if replaced:
        source += f" (superseded by {replaced})"
    return source


def _render_doc(product: Mapping[str, Any]) -> str:
    lines = ["# Product", "", "## Goal", "", str(product.get("goal") or "—"), ""]
    lines += ["## Stacks", ""]
    stacks = product.get("stacks") or []
    lines += [
        f"- {item['name']}" + (
            ": " + ", ".join(item["parts"]) if item.get("parts") else ""
        )
        for item in stacks
    ] or ["—"]
    lines += ["", "## Repositories", ""]
    repos = product.get("repositories") or []
    lines += [
        f"- **{item['id']}**"
        + (f" ({item['role']})" if item.get("role") else "")
        + ": "
        + (item.get("function") or "—")
        for item in repos
    ] or ["—"]
    lines += ["", "## Product decisions", ""]
    decisions = product.get("decisions") or []
    lines += ["| ID | Decision | Source |", "|---|---|---|"]
    lines += [
        f"| {item['id']} | {item['decision']} | "
        f"{_decision_source(product, item)} |"
        for item in decisions
    ]
    if not decisions:
        lines.append("| — | — | — |")
    statement = sizing_statement(product.get("sizing"))
    if statement:
        lines += ["", "## Release sizing", ""]
        lines += statement.splitlines()
    milestones = (product.get("roadmap") or {}).get("milestones") or []
    if milestones:
        lines += ["", "## Roadmap", ""]
        lines += [
            f"- **{item['title']}**"
            + (
                f": {item['functionality']}"
                if item.get("functionality")
                else ""
            )
            + (f" — {item['status']}" if item.get("status") else "")
            + (f" ({item['release']})" if item.get("release") else "")
            for item in milestones
        ]
    return "\n".join(lines) + "\n"


def seed(
    layout: ProjectLayout,
    goal: str,
    repositories: Sequence[Mapping[str, Any]] | None = None,
) -> dict[str, Any]:
    """Create the product artifact at project creation or adoption.

    Existing decisions are preserved; the goal and the repository list are
    filled from the project records, so the product agent starts from a real
    description instead of an empty file.
    """

    current = load(layout)
    if str(current.get("goal") or "").strip():
        current["goal"] = str(current["goal"]).strip()
    else:
        current["goal"] = str(goal or "").strip()
    if repositories:
        known = {
            item["id"]: item
            for item in current.get("repositories") or []
        }
        merged = []
        for entry in repositories:
            repo_id = str(entry.get("id") or "").strip()
            if not repo_id:
                continue
            existing = known.get(repo_id, {})
            merged.append(
                {
                    "id": repo_id,
                    "role": str(
                        entry.get("role") or existing.get("role") or ""
                    ).strip(),
                    "function": str(
                        existing.get("function")
                        or entry.get("role")
                        or ""
                    ).strip(),
                }
            )
        current["repositories"] = merged
    return save(layout, current)


def save(layout: ProjectLayout, product: Mapping[str, Any]) -> dict[str, Any]:
    """Write the machine-readable product and its rendered documents."""

    normalized = _normalize(product)
    write_json(layout.artifact(PRODUCT_FILE), normalized)
    write_text(layout.artifact(PRODUCT_DOC), _render_doc(normalized))
    rows = "\n".join(
        f"| {item['id']} | {item['decision']} | "
        f"{_decision_source(normalized, item)} |"
        for item in normalized["decisions"]
    )
    write_text(
        layout.artifact(DECISIONS_FILE),
        "# User Decisions\n\n"
        "Product decisions explicitly stated by the user. They are binding "
        "requirements: a requirements or specification document must carry "
        "the relevant decisions and must not re-open them. A later decision "
        "overrides an earlier one.\n\n"
        "| ID | Decision | Source |\n"
        "|----|----------|--------|\n"
        + (rows or "| — | — | — |")
        + "\n",
    )
    return normalized


PRODUCT_SYSTEM = """You are the product agent. You maintain the project's
product description: its goal, stacks, what each repository is responsible
for, the binding product decisions and an optional roadmap. You run when the
owner sets a product request, before any plan is made.

Rules:
- A product decision is recorded only when the owner explicitly stated it, or
  explicitly accepted a concrete option the model proposed. Never infer a
  decision from silence, from code, or from a task technical detail. A pure
  technical fix adds no product decision.
- Existing decisions are binding history. Keep every one exactly as it is,
  with its id. Append new decisions with the next D-xxx number. Never rewrite,
  narrow or remove a decision unless the owner's latest message explicitly
  changes it.
- When the owner's request explicitly replaces, cancels or changes an earlier
  decision, record the new decision with ``supersedes`` naming the replaced
  id. Keep the old entry as history. Do not ask about a replacement the owner
  already stated; a replacement in the request is the owner's answer.
- If a new decision conflicts with an existing one and the request does not
  say what replaces the old decision, do not merge and do not choose a side.
  Return one short question for the owner with 2-4 concrete options, each a
  label and a short description, and stop; the current list stays unchanged.
  Set multi_select only when more than one option may be chosen at once.
  Ask only in that case.
- Goal, stacks and repository responsibilities may be completed or corrected
  only from the owner's messages and the project artifacts. Never invent a
  stack or a repository responsibility.
- The roadmap is the owner's working tree of later releases and changes only
  on an explicit owner roadmap instruction, which the chat agent applies. Keep
  every roadmap item exactly as it is, in its order, with its title, status,
  release and functionality, and never add, rename, reorder, move or remove
  one.
- Return the complete product object, not a fragment.
"""

PRODUCT_TEXT_INSTRUCTION = """Return the complete product JSON now. For a
question to the owner put the question, its ordered options and multi_select
in the question field, or several questions in a questions list.

Return exactly one JSON object:
{"goal": "one paragraph",
 "stacks": [{"name": "stack", "parts": ["where it is used"]}],
 "repositories": [{"id": "repo", "role": "role",
                   "function": "what it is responsible for"}],
 "decisions": [{"id": "D-001", "decision": "binding decision",
                "source": "owner message or accepted proposal",
                "supersedes": "the earlier decision id it replaces, or empty"}],
 "roadmap": {"milestones": [{"title": "...", "status": "...",
                             "release": "...", "functionality": "...",
                             "request_digest": "..."}]},
 "question": null | {"question": "one question",
                     "options": [{"label": "option 1",
                                  "description": "short reason"}],
                     "multi_select": false},
 "reason": "one sentence"}
"""

PRODUCT_NATIVE_INSTRUCTION = """The product actions are declared natively:
inspecting the attached repositories and researching the public web, updating
the product description, sizing the new request and asking the owner a question
are done only by calling the declared actions; never write an action, a
question or a fixed answer shape as text. Call the declared product-description
action with the complete product object, not a fragment. Repeat while actions
are needed, then state your final answer as plain text."""


def _digest(goal: str, conversation: str) -> str:
    import hashlib

    return hashlib.sha256(
        (goal + "\n" + conversation).encode("utf-8")
    ).hexdigest()


def _question_answer(
    current: Mapping[str, Any],
    records: Sequence[question_store.Question],
) -> dict[str, Any]:
    """The product agent's suspended result for one or several questions."""

    entries = [
        {
            "question": record.prompt,
            "options": [item.label for item in record.options],
            "multi_select": record.multi_select,
            "id": record.id,
        }
        for record in records
    ]
    answer: dict[str, Any] = dict(entries[0])
    answer["product"] = current
    if len(entries) > 1:
        answer["questions"] = entries
    return answer


def needs_refresh(layout: ProjectLayout, goal: str) -> bool:
    product = load(layout)
    if not has_product(layout):
        return False
    conversation = _conversation(layout)
    return str(product.get("request_digest") or "") != _digest(
        goal, conversation
    )


def _conversation(layout: ProjectLayout) -> str:
    from .specs import _latest_conversation

    return _latest_conversation(layout)


class _ActionError(Exception):
    """A declared product action cannot be carried out."""


def _call_failed(declaration: ActionDeclaration, reason: str) -> str:
    """The failure result of one call, naming the offered actions."""

    text = str(reason or "").strip() or "the call could not be carried out"
    if "available actions" in text:
        return "call failed: " + text
    return (
        "call failed: "
        + text
        + "; available actions: "
        + ", ".join(declaration.names)
    )


class _ProductTurn:
    """Carries out the product agent's declared actions for one run."""

    def __init__(
        self,
        layout: ProjectLayout,
        current: Mapping[str, Any],
        *,
        repos: Sequence[Mapping[str, Any]],
        provider: Callable[[], Any],
        sizing_digest: str,
        goal: str,
        conversation: str,
        allow_correction: bool = False,
    ) -> None:
        self.layout = layout
        self.current = current
        self.repos = repos
        self._provider = provider
        self._research: Any = None
        self.observations = ContextWindow([])
        self.sizing_digest = sizing_digest
        self.goal = goal
        self.conversation = conversation
        self.allow_correction = allow_correction
        self.product: dict[str, Any] | None = None
        self.sizing: dict[str, Any] | None = None
        self.questions: list[question_store.Question] = []
        self.asked_before = {
            question_store.normalized_prompt(item.prompt): item
            for item in question_store.all_questions(layout)
            if item.agent == question_store.PRODUCT
            and item.status == question_store.ANSWERED
        }

    def _research_provider(self) -> Any:
        if self._research is None:
            self._research = self._provider()
        return self._research

    def execute(self, name: str, arguments: Mapping[str, Any]) -> str:
        if name == "context_page":
            return read_page(
                self.observations,
                arguments.get("key"),
                arguments.get("page"),
                label="observation",
            )
        if name in RESEARCH_ACTIONS:
            payload = dict(arguments)
            payload["action"] = name
            try:
                observation = execute_repo_action(
                    self.layout,
                    self.repos,
                    payload,
                    self._research_provider(),
                    actor="product agent",
                    stage="product",
                    title=self.goal,
                )
            except RepoActionError as exc:
                raise _ActionError(str(exc)) from exc
            if name in {"list_files", "search_files"}:
                return self.observations.store(
                    f"{name} observation", observation
                )
            return observation
        if name == UPDATE_PRODUCT:
            return self._update(arguments)
        if name == SIZE_REQUEST:
            return self._size(arguments)
        if name == question_store.QUESTION_CAPABILITY:
            return self._ask(arguments)
        raise _ActionError(f"unknown action {name!r}")

    def _update(self, arguments: Mapping[str, Any]) -> str:
        raw = arguments.get("product")
        data = raw if isinstance(raw, Mapping) else arguments
        proposed = _normalize(data)
        if not (proposed.get("sizing") or {}).get("kind"):
            proposed["sizing"] = (
                self.current.get("sizing") or _empty()["sizing"]
            )
        problem = _decision_change(
            self.current,
            proposed,
            allow_correction=self.allow_correction,
        )
        if problem:
            raise _ActionError(
                "the proposal changes binding history: "
                + problem
                + ". Keep every existing decision exactly; append new ones "
                "only."
            )
        roadmap_problem = _roadmap_change(self.current, proposed)
        if roadmap_problem:
            raise _ActionError(
                "the proposal changes binding history: "
                + roadmap_problem
                + ". Keep every roadmap item exactly as it is, in its "
                "order, with its title, status, release and functionality."
            )
        proposed["request_digest"] = _digest(self.goal, self.conversation)
        self.product = proposed
        return "product description accepted"

    def _size(self, arguments: Mapping[str, Any]) -> str:
        raw = arguments.get("sizing")
        data = raw if isinstance(raw, Mapping) else arguments
        sizing = _normalize_sizing(data, self.sizing_digest)
        problem = _sizing_problem(sizing)
        if problem:
            raise _ActionError("the sizing is invalid: " + problem)
        self.sizing = sizing
        return (
            "sizing accepted: "
            + sizing["kind"]
            + " with "
            + str(len(sizing["releases"]))
            + " release(s)"
        )

    def _ask(self, arguments: Mapping[str, Any]) -> str:
        try:
            requests = question_store.requests_from_arguments(arguments)
        except question_store.QuestionError as exc:
            raise _ActionError(str(exc)) from exc
        if not requests:
            raise _ActionError("the call names no question to ask the owner")
        repeated = question_store.repeated_request(
            requests, self.asked_before
        )
        if repeated is not None:
            raise _ActionError(
                "that question is already answered by the owner; the "
                "recorded answer is binding. Do not ask it again.\n"
                + question_store.decision_json(repeated)
            )
        try:
            recorded = question_store.record(
                self.layout, question_store.PRODUCT, requests
            )
        except question_store.QuestionError as exc:
            raise _ActionError(str(exc)) from exc
        self.questions.extend(recorded)
        return question_store.action_result(recorded)


def _native_action(
    call: Any, declaration: ActionDeclaration, turn: _ProductTurn
) -> str:
    """Carry out one returned native call and report its result."""

    from . import preemption

    preemption.checkpoint()
    name = str(getattr(call, "name", "") or "").strip()
    if name not in declaration:
        return _call_failed(declaration, f"unknown action {name!r}")
    raw_arguments = getattr(call, "arguments", "{}")
    if isinstance(raw_arguments, Mapping):
        arguments: Any = dict(raw_arguments)
    elif isinstance(raw_arguments, str) or raw_arguments is None:
        try:
            arguments = json.loads(raw_arguments or "{}")
        except (json.JSONDecodeError, TypeError) as exc:
            return _call_failed(
                declaration,
                f"arguments for {name!r} are not valid JSON: {exc}",
            )
    else:
        return _call_failed(
            declaration, f"arguments for {name!r} cannot be interpreted"
        )
    if not isinstance(arguments, dict):
        return _call_failed(
            declaration,
            f"arguments for {name!r} must be a JSON object",
        )
    try:
        result = turn.execute(name, arguments)
    except _ActionError as exc:
        result = _call_failed(declaration, str(exc))
    preemption.checkpoint()
    return str(result)


def _text_action(
    action: ParsedAction,
    declaration: ActionDeclaration,
    turn: _ProductTurn,
) -> tuple[str, str]:
    """Carry out one action object from a free-text answer."""

    from . import preemption

    preemption.checkpoint()
    label = action.name or "action"
    if action.error:
        text = _call_failed(declaration, action.error)
    else:
        try:
            text = str(turn.execute(action.name, action.arguments))
        except _ActionError as exc:
            text = _call_failed(declaration, str(exc))
    preemption.checkpoint()
    return label, text


def _run_turn(
    client: ModelClient,
    messages: list[ModelMessage],
    declaration: ActionDeclaration,
    turn: _ProductTurn,
    *,
    native: bool,
    model: str | None,
    layout: ProjectLayout,
    activity_action: str,
    target: str,
    decided: Callable[[_ProductTurn], bool],
) -> str | None:
    """Run the model turns until the agent states its final answer.

    Returns the final answer text, or ``None`` when a declared action already
    recorded the agent's outcome. On a service that supports native tool
    calling the declared actions are offered as tools and the calls returned
    are carried out in order; otherwise the same declaration accepts the
    action objects present in the free-text answer. No turn, call or repeated
    action is capped or counted.
    """

    while True:
        if native:
            with activity.action(
                layout,
                actor="product agent",
                stage="product",
                action=activity_action,
                target=target,
            ):
                reply = client.complete_with_tools(
                    messages, declaration.tool_specs(), model=model
                )
            raw = str(getattr(reply, "text", "") or "")
            calls = tuple(getattr(reply, "tool_calls", ()) or ())
            if calls:
                messages.append(
                    ModelMessage("assistant", raw, tool_calls=calls)
                )
                for call in calls:
                    call_id = str(getattr(call, "id", "") or "")
                    messages.append(
                        ModelMessage(
                            "tool",
                            _native_action(call, declaration, turn),
                            tool_call_id=call_id,
                        )
                    )
                if decided(turn):
                    return None
                continue
            if looks_like_tool_markup(raw):
                messages.append(ModelMessage("assistant", raw))
                messages.append(
                    ModelMessage("user", TOOL_MARKUP_INSTRUCTION)
                )
                continue
            return raw
        with activity.action(
            layout,
            actor="product agent",
            stage="product",
            action=activity_action,
            target=target,
        ):
            raw = str(client.complete(messages, model=model) or "")
        actions = declaration.parse_text(raw) if declaration else []
        if not actions:
            return raw
        messages.append(ModelMessage("assistant", raw))
        for parsed in actions:
            label, text = _text_action(parsed, declaration, turn)
            messages.append(
                ModelMessage("user", f"Result of {label}:\n{text}")
            )
        if decided(turn):
            return None


def _saved_product(
    layout: ProjectLayout,
    ledger: Ledger,
    project: Mapping[str, Any],
    proposed: Mapping[str, Any],
    goal: str,
    conversation: str,
    answered: Sequence[question_store.Question],
    log: Log,
) -> dict[str, Any]:
    """Save the product description the agent recorded and report it."""

    data = dict(proposed)
    data["request_digest"] = _digest(goal, conversation)
    question_store.deliver(layout, answered)
    saved = save(layout, data)
    _commit(layout, "Product description")
    try:
        ledger.append_event(
            str(project["id"]),
            "product_update",
            status="completed",
            payload={
                "decisions": [item["id"] for item in saved["decisions"]],
                "goal": saved["goal"],
            },
            generation=ledger.current_generation(str(project["id"])),
        )
    except Exception:  # noqa: BLE001 - the artifact is the record
        pass
    log(
        "[product] updated: "
        f"{len(saved['decisions'])} decision(s), goal set"
    )
    return saved


def refresh(
    settings: Settings,
    ledger: Ledger,
    project: Mapping[str, Any],
    goal: str,
    client: ModelClient,
    log: Log = lambda _message: None,
    allow_correction: bool = False,
    research: Any = None,
) -> dict[str, Any]:
    """Ask the product agent to record the owner's latest decisions.

    Returns the normalized product or a question when the agent found a
    contradiction. Existing decisions are protected by the runtime: the model
    may append, but any change to an existing decision is rejected.
    """

    layout = ProjectLayout.detect(str(project["workspace"]))
    current = load(layout)
    conversation = _conversation(layout)
    waiting = question_store.pending(layout, question_store.PRODUCT)
    if waiting:
        # The agent's own turn stays suspended: it neither continues nor
        # assumes a decision while its question has no answer or decline.
        item = waiting[0]
        log("[product] the decision is still open; not continuing")
        return {
            "question": item.prompt,
            "options": [option.label for option in item.options],
            "multi_select": item.multi_select,
            "id": item.id,
            "product": current,
        }
    delivered = question_store.deliveries(layout, question_store.PRODUCT)
    declined = [
        item for item in delivered if item.status == question_store.DECLINED
    ]
    if declined:
        question_store.deliver(layout, delivered)
        log("[product] the owner declined the decision; stopping")
        return {"declined": declined[0].prompt, "product": current}
    answered = [
        item for item in delivered if item.status == question_store.ANSWERED
    ]
    recorded_answers = [
        item
        for item in question_store.all_questions(layout)
        if item.agent == question_store.PRODUCT
        and item.status == question_store.ANSWERED
    ]
    asked_before = {
        question_store.normalized_prompt(item.prompt): item
        for item in recorded_answers
    }
    decision_note = ""
    if answered:
        decision_note = (
            "\n\nOwner decisions on your questions (binding; record each as "
            "a decision and do not ask again):\n"
            + "\n\n".join(
                question_store.decision_json(item) for item in answered
            )
        )
    native = question_store.native_supported(client)
    declaration = product_declaration()
    model_name = project_model_name(layout.control)
    turn = _ProductTurn(
        layout,
        current,
        repos=entries(layout),
        provider=lambda: (
            research
            if research is not None
            else provider_for(settings, model_name, client)
        ),
        sizing_digest=request_digest(goal),
        goal=goal,
        conversation=conversation,
        allow_correction=allow_correction,
    )
    question_instruction = (
        PRODUCT_NATIVE_INSTRUCTION if native else PRODUCT_TEXT_INSTRUCTION
    )
    messages = [
        ModelMessage("system", PRODUCT_SYSTEM),
        ModelMessage(
            "user",
            f"Current product description:\n"
            f"{json.dumps(current, ensure_ascii=False, indent=2)}\n\n"
            f"Latest owner request:\n{goal}\n\n"
            f"Real conversation history:\n{conversation or '(none)'}\n"
            f"{decision_note}\n\n{question_instruction}",
        ),
    ]
    if native:
        messages.append(ModelMessage("user", NATIVE_TOOL_INSTRUCTION))
    while True:
        try:
            raw = _run_turn(
                client,
                messages,
                declaration,
                turn,
                native=native,
                model=model_name,
                layout=layout,
                activity_action="update the product description",
                target=goal,
                decided=lambda state: bool(
                    state.questions
                    or state.product is not None
                    or state.sizing is not None
                ),
            )
        except ModelError as exc:
            raise ValueError(f"the product agent is unavailable: {exc}") from exc
        if turn.questions:
            log(
                "[product] a decision contradicts an earlier decision; "
                "asking the owner"
            )
            question_store.deliver(layout, answered)
            return _question_answer(current, turn.questions)
        if turn.product is not None or turn.sizing is not None:
            proposed = dict(turn.product or current)
            if turn.sizing is not None:
                proposed = _record_releases(proposed, turn.sizing)
                proposed["sizing"] = turn.sizing
            return _saved_product(
                layout,
                ledger,
                project,
                proposed,
                goal,
                conversation,
                answered,
                log,
            )
        assert raw is not None
        page_before = conversation_store.page_request(raw)
        if page_before is not None:
            messages.extend(
                [
                    ModelMessage("assistant", raw.strip()),
                    ModelMessage(
                        "user",
                        "Earlier conversation:\n"
                        + conversation_store.page_reply(
                            layout, page_before
                        )
                        + "\n\nReply with another page request or the "
                        "complete product JSON now.",
                    ),
                ]
            )
            continue
        data: Mapping[str, Any] | None = None
        for item in reversed(json_objects(raw)):
            if "decisions" in item or "goal" in item:
                data = item
                break
        if data is None:
            for item in reversed(json_objects(raw)):
                if question_store.has_question_request(item):
                    data = item
                    break
        if data is None:
            correction = (
                "No product description was recorded. Call the declared "
                "product action to record the update, or the declared "
                "owner-question action when the owner must decide."
                if native
                else "Return exactly one complete product JSON object."
            )
            messages.extend(
                [
                    ModelMessage("assistant", raw.strip()),
                    ModelMessage("user", correction),
                ]
            )
            continue
        if question_store.has_question_request(data):
            if native:
                messages.extend(
                    [
                        ModelMessage("assistant", raw.strip()),
                        ModelMessage(
                            "user",
                            "That reply carried a question as text, but the "
                            "owner-question action is declared natively. "
                            "Call that action now instead of writing the "
                            "question as text.",
                        ),
                    ]
                )
                continue
            try:
                requests = question_store.requests_from_answer(data)
            except question_store.QuestionError as exc:
                messages.extend(
                    [
                        ModelMessage("assistant", raw.strip()),
                        ModelMessage(
                            "user",
                            f"The question to the owner is invalid: {exc}. "
                            "Every question needs at least one ready-made "
                            "option. Ask it again.",
                        ),
                    ]
                )
                continue
            repeated = question_store.repeated_request(requests, asked_before)
            if repeated is not None:
                messages.extend(
                    [
                        ModelMessage("assistant", raw.strip()),
                        ModelMessage(
                            "user",
                            "That question is already answered by the owner; "
                            "the recorded answer is binding. Do not ask it "
                            "again.\n"
                            + question_store.decision_json(repeated),
                        ),
                    ]
                )
                continue
            try:
                records = question_store.record(
                    layout, question_store.PRODUCT, requests
                )
            except question_store.QuestionError as exc:
                messages.extend(
                    [
                        ModelMessage("assistant", raw.strip()),
                        ModelMessage(
                            "user",
                            f"The question to the owner is invalid: {exc}. "
                            "Ask it again with at least one ready-made option "
                            "for every question.",
                        ),
                    ]
                )
                continue
            log(
                "[product] a decision contradicts an earlier decision; "
                "asking the owner"
            )
            question_store.deliver(layout, answered)
            return _question_answer(current, records)
        proposed = _normalize(data)
        if not (proposed.get("sizing") or {}).get("kind"):
            # The decision refresh does not size the request; the recorded
            # sizing stays until the owner explicitly asks for another.
            proposed["sizing"] = current.get("sizing") or _empty()["sizing"]
        problem = _decision_change(
            current, proposed, allow_correction=allow_correction
        )
        if problem:
            messages.extend(
                [
                    ModelMessage("assistant", raw.strip()),
                    ModelMessage(
                        "user",
                        "The proposal changes binding history: "
                        + problem
                        + ". Keep every existing decision exactly; append "
                        "new ones only. Return the complete product JSON.",
                    ),
                ]
            )
            continue
        roadmap_problem = _roadmap_change(current, proposed)
        if roadmap_problem:
            messages.extend(
                [
                    ModelMessage("assistant", raw.strip()),
                    ModelMessage(
                        "user",
                        "The proposal changes binding history: "
                        + roadmap_problem
                        + ". Keep every roadmap item exactly as it is, in its "
                        "order, with its title, status, release and "
                        "functionality; never add, rename, reorder, move or "
                        "remove one. Return the complete product JSON.",
                    ),
                ]
            )
            continue
        return _saved_product(
            layout,
            ledger,
            project,
            proposed,
            goal,
            conversation,
            answered,
            log,
        )


SIZING_SYSTEM = """You are the product agent sizing one new product request
before any plan for it exists. Size by the volume of work the request carries,
never by how the request is written or how many items it lists.

First estimate the total volume of work: what code, behaviour, tests and
documentation must change. Base the estimate on the request and on the project
and code you inspect, not on the number of bullets, paragraphs, requirements,
features or work streams in the request.

Then decide from that total volume whether the work fits one release or needs
several: one release whenever the total volume can be delivered as one
iteration, several only when the total volume genuinely exceeds one release.
When several releases are needed, choose their number from the volume and
partition the change set by volume, not by the structure of the request: do
not copy its bullet or requirement grouping, and do not make one release per
item, feature, role group or work stream. Each release must carry roughly the
same volume of work.

Working on a release has a fixed cost of several hours of continuous
planning, implementation, verification, review and audit. A release's useful
volume must justify that cost: never create a release for a small fix or a
quick change. Small work belongs inside a release with substantial work.

Research the facts the estimate needs yourself before deciding. You may inspect
the project and the public web. Read the project's own material and the public
sources the estimate needs; never ask the owner for a fact you can establish
yourself. Stop reading once you can decide.
"""

SIZING_TEXT_INSTRUCTION = """Reply with exactly one JSON action per turn:
{"action": "list_files", "path": ".", "repo_id": "main"}
{"action": "read_file", "path": "README.md", "repo_id": "main"}
{"action": "search_files", "pattern": "text", "repo_id": "main"}
{"action": "web_search", "query": "reference product capabilities"}
{"action": "web_fetch", "url": "https://official-docs.example/page"}
Paths are relative to the repository and may not leave it.

When you can decide, reply with exactly one JSON object:
{"sizing": {"kind": "one_release" or "several_releases",
            "releases": [{"title": "what the release is",
                          "functionality": "what it covers"}]},
 "reason": "one sentence stating the estimated total volume and why this number of roughly equal releases"}
A one_release sizing gives exactly one entry. A several_releases sizing gives
every release in order, each with the functionality it covers; the first entry
is the release planned now. Return JSON only; do not use tool-call markup, XML
or provider-specific function calls.

Decide the request above on its own volume and return the sizing JSON now, or
a research action first."""

SIZING_NATIVE_INSTRUCTION = """The product actions are declared natively:
inspecting the attached repositories and researching the public web, recording
the product description, sizing the request and asking the owner a question are
done only by calling the declared actions; never write an action, a question or
a fixed answer shape as text. Decide the request above on its own volume: call
a declared research action while a fact the estimate needs is not yet known,
and call the declared sizing action once the volume is known. Repeat while
actions are needed, then state your final answer as plain text."""


def _normalize_sizing(
    data: Mapping[str, Any], digest: str
) -> dict[str, Any]:
    kind = str(data.get("kind") or "").strip().lower()
    if kind not in {"one_release", "several_releases"}:
        kind = ""
    releases: list[dict[str, str]] = []
    for item in data.get("releases") or []:
        if not isinstance(item, dict):
            continue
        title = str(item.get("title") or "").strip()
        if not title:
            continue
        releases.append(
            {
                "title": title,
                "functionality": str(
                    item.get("functionality") or ""
                ).strip(),
            }
        )
    return {
        "kind": kind,
        "request_digest": digest,
        "releases": releases,
    }


def _sizing_problem(sizing: Mapping[str, Any]) -> str:
    kind = str(sizing.get("kind") or "")
    releases = list(sizing.get("releases") or [])
    if not kind:
        return "kind must be one_release or several_releases"
    if kind == "one_release":
        if len(releases) > 1:
            return "a one-release sizing cannot name a later release"
        return ""
    if len(releases) < 2:
        return "a several-release sizing needs at least two releases"
    for index, item in enumerate(releases, 1):
        if not str(item.get("functionality") or "").strip():
            return f"release {index} has no functionality"
    return ""


def _saved_sizing(
    layout: ProjectLayout,
    ledger: Ledger,
    project: Mapping[str, Any],
    current: Mapping[str, Any],
    sizing: Mapping[str, Any],
    log: Log,
) -> dict[str, Any]:
    """Record the sizing, put the later releases on the roadmap and report it."""

    updated = _record_releases(current, sizing)
    updated["sizing"] = dict(sizing)
    saved = save(layout, updated)
    _commit(layout, "Product sizing")
    try:
        ledger.append_event(
            str(project["id"]),
            "product_sizing",
            status="completed",
            payload={
                "kind": saved["sizing"]["kind"],
                "releases": [
                    item["title"] for item in saved["sizing"]["releases"]
                ],
            },
            generation=ledger.current_generation(str(project["id"])),
        )
    except Exception:  # noqa: BLE001 - the artifact is the record
        pass
    log(
        "[product] sized the request as "
        + (
            "one release"
            if saved["sizing"]["kind"] == "one_release"
            else f"{len(saved['sizing']['releases'])} releases"
        )
    )
    return saved["sizing"]


def size(
    settings: Settings,
    ledger: Ledger,
    project: Mapping[str, Any],
    request: str,
    client: ModelClient,
    log: Log = lambda _message: None,
    research: Any = None,
    force: bool = False,
) -> dict[str, Any]:
    """Estimate the volume of one new product request and record the sizing.

    The same request keeps its recorded sizing; a different request, or an
    explicit owner request for another sizing, is sized afresh. The estimate
    reads the project and the public web when the request itself is not
    enough; the owner is never asked for a fact the research can establish.
    """

    layout = ProjectLayout.detect(str(project["workspace"]))
    request = str(request or "").strip()
    if not request:
        raise ValueError("a product request is required for sizing")
    current = load(layout)
    digest = request_digest(request)
    stored = current.get("sizing") or {}
    if (
        not force
        and stored.get("kind")
        and stored.get("request_digest") == digest
    ):
        # A sizing already recorded for this request keeps its record; the
        # roadmap gains its later releases when none are recorded for it yet.
        recorded = any(
            item["request_digest"] == stored["request_digest"]
            for item in _recorded(current)
        )
        if stored["kind"] == "several_releases" and not recorded:
            save(layout, _record_releases(current, stored))
            _commit(layout, "Product sizing")
        return stored
    repos = entries(layout)
    repo_lines = "\n".join(
        f"- {entry['id']} ({entry.get('role', 'application')})"
        for entry in repos
    ) or "- none"
    conversation = _conversation(layout)
    native = question_store.native_supported(client)
    declaration = product_declaration()
    model_name = project_model_name(layout.control)
    turn = _ProductTurn(
        layout,
        current,
        repos=repos,
        provider=lambda: (
            research
            if research is not None
            else provider_for(settings, model_name, client)
        ),
        sizing_digest=digest,
        goal=request,
        conversation=conversation,
    )
    sizing_instruction = (
        SIZING_NATIVE_INSTRUCTION if native else SIZING_TEXT_INSTRUCTION
    )
    messages = [
        ModelMessage("system", SIZING_SYSTEM),
        ModelMessage(
            "user",
            f"Product description:\n{context(layout)}\n\n"
            f"Project repositories:\n{repo_lines}\n\n"
            f"New product request:\n{request}\n\n"
            f"Real conversation history:\n{conversation or '(none)'}"
            "\n\nAny sizing already recorded belongs to an earlier decision. "
            + sizing_instruction,
        ),
    ]
    if native:
        messages.append(ModelMessage("user", NATIVE_TOOL_INSTRUCTION))
    while True:
        try:
            raw = _run_turn(
                client,
                messages,
                declaration,
                turn,
                native=native,
                model=model_name,
                layout=layout,
                activity_action="size the product request",
                target=request,
                decided=lambda state: bool(
                    state.questions or state.sizing is not None
                ),
            )
        except ModelError as exc:
            raise ValueError(
                f"the product agent is unavailable: {exc}"
            ) from exc
        if turn.questions:
            log(
                "[product] a decision contradicts an earlier decision; "
                "asking the owner"
            )
            return _question_answer(current, turn.questions)
        if turn.sizing is not None:
            return _saved_sizing(
                layout,
                ledger,
                project,
                dict(turn.product or current),
                turn.sizing,
                log,
            )
        assert raw is not None
        page_before = conversation_store.page_request(raw)
        if page_before is not None:
            messages.extend(
                [
                    ModelMessage("assistant", raw.strip()),
                    ModelMessage(
                        "user",
                        "Earlier conversation:\n"
                        + conversation_store.page_reply(
                            layout, page_before
                        )
                        + "\n\nReply with another page request or the "
                        "sizing JSON now.",
                    ),
                ]
            )
            continue
        objects = json_objects(raw)
        data: Mapping[str, Any] | None = None
        for item in reversed(objects):
            raw_sizing = item.get("sizing")
            if isinstance(raw_sizing, dict):
                data = raw_sizing
                break
        if data is None:
            correction = (
                "No sizing was recorded. Call the declared sizing action "
                "with the volume sizing, or a declared research action while "
                "a fact the estimate needs is unknown."
                if native
                else "Return exactly one JSON object with a sizing "
                "object and its kind and releases."
            )
            messages.extend(
                [
                    ModelMessage("assistant", raw.strip()),
                    ModelMessage("user", correction),
                ]
            )
            continue
        sizing = _normalize_sizing(data, digest)
        problem = _sizing_problem(sizing)
        if problem:
            correction = (
                f"The sizing is invalid: {problem}. Call the declared "
                "sizing action with a complete and valid volume sizing."
                if native
                else f"The sizing is invalid: {problem}. Return a "
                "complete sizing JSON object now."
            )
            messages.extend(
                [
                    ModelMessage("assistant", raw.strip()),
                    ModelMessage("user", correction),
                ]
            )
            continue
        return _saved_sizing(
            layout,
            ledger,
            project,
            dict(turn.product or current),
            sizing,
            log,
        )


def _decision_change(
    current: Mapping[str, Any],
    proposed: Mapping[str, Any],
    *,
    allow_correction: bool = False,
) -> str:
    old = {
        item["id"]: item["decision"]
        for item in current.get("decisions") or []
    }
    new: dict[str, str] = {}
    for item in proposed.get("decisions") or []:
        decision_id = item["id"]
        if not _DECISION.fullmatch(decision_id):
            return f"decision id {decision_id!r} is not D-xxx"
        if decision_id in new:
            return f"decision {decision_id} appears twice"
        if not item.get("source"):
            return f"decision {decision_id} has no owner source"
        supersedes = str(item.get("supersedes") or "").strip()
        if supersedes:
            if supersedes not in old:
                return (
                    f"decision {decision_id} replaces unknown "
                    f"decision {supersedes}"
                )
            if supersedes == decision_id:
                return f"decision {decision_id} cannot replace itself"
        new[decision_id] = item["decision"]
    for decision_id, decision in old.items():
        if decision_id not in new:
            return f"decision {decision_id} disappeared"
        if not allow_correction and new[decision_id] != decision:
            return f"decision {decision_id} was rewritten"
    return ""
