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
from typing import Any, Callable, Iterable, Mapping, Sequence

from . import conversation as conversation_store
from . import questions as question_store
from . import tasks
from .artifacts import write_json, write_text
from .config import Settings
from .layout import ProjectLayout
from .ledger import Ledger
from .model import ModelClient, ModelError, ModelMessage, project_model_name
from .model_output import json_objects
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


def _roadmap_change(
    current: Mapping[str, Any], proposed: Mapping[str, Any]
) -> str:
    """Whether a proposal changes a release recorded for a split request."""

    before = [
        (item["title"], item["functionality"], item["request_digest"])
        for item in _recorded(current)
    ]
    after = [
        (item["title"], item["functionality"], item["request_digest"])
        for item in _recorded(proposed)
    ]
    if after == before:
        return ""
    return (
        "the later releases recorded for a split request changed; they are "
        "the runtime's record of the owner's sizing"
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
- Goal, stacks, repository responsibilities and roadmap may be completed or
  corrected only from the owner's messages and the project artifacts. Never
  invent a stack, a repository responsibility or a milestone.
- Roadmap items that record the later releases of a split request are the
  runtime's record of the owner's sizing: keep every one exactly as it is, in
  its order, with its functionality, and never add, rename, reorder or remove
  one.
- Return the complete product object, not a fragment.

Return exactly one JSON object:
{"goal": "one paragraph",
 "stacks": [{"name": "stack", "parts": ["where it is used"]}],
 "repositories": [{"id": "repo", "role": "role",
                   "function": "what it is responsible for"}],
 "decisions": [{"id": "D-001", "decision": "binding decision",
                "source": "owner message or accepted proposal",
                "supersedes": "the earlier decision id it replaces, or empty"}],
 "roadmap": {"milestones": [{"title": "...", "status": "planned",
                             "release": "..."}]},
 "question": null | {"question": "one question",
                     "options": [{"label": "option 1",
                                  "description": "short reason"}],
                     "multi_select": false},
 "reason": "one sentence"}
"""


def _digest(goal: str, conversation: str) -> str:
    import hashlib

    return hashlib.sha256(
        (goal + "\n" + conversation).encode("utf-8")
    ).hexdigest()


def _ask_owner(
    layout: ProjectLayout,
    prompt: str,
    options: Iterable[Any],
    multi_select: bool,
) -> question_store.Question | None:
    """Record the product decision as a structured question.

    A question the model sent without usable options is still reported to the
    planner, but it is not recorded as a decision the owner can answer.
    """

    try:
        items = question_store.option_items(options)
    except question_store.QuestionError:
        return None
    if not items:
        return None
    return question_store.ask(
        layout,
        question_store.PRODUCT,
        prompt,
        items,
        multi_select=multi_select,
    )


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


def refresh(
    settings: Settings,
    ledger: Ledger,
    project: Mapping[str, Any],
    goal: str,
    client: ModelClient,
    log: Log = lambda _message: None,
    allow_correction: bool = False,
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
    decision_note = ""
    if answered:
        decision_note = (
            "\n\nOwner decisions on your questions (binding; record each as "
            "a decision and do not ask again):\n"
            + "\n\n".join(
                question_store.decision_json(item) for item in answered
            )
        )
    messages = [
        ModelMessage("system", PRODUCT_SYSTEM),
        ModelMessage(
            "user",
            f"Current product description:\n"
            f"{json.dumps(current, ensure_ascii=False, indent=2)}\n\n"
            f"Latest owner request:\n{goal}\n\n"
            f"Real conversation history:\n{conversation or '(none)'}\n"
            f"{decision_note}\n\n"
            "Return the complete product JSON now.",
        ),
    ]
    while True:
        try:
            raw = client.complete(
                messages, model=project_model_name(layout.control)
            )
        except ModelError as exc:
            raise ValueError(f"the product agent is unavailable: {exc}") from exc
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
            messages.extend(
                [
                    ModelMessage("assistant", raw.strip()),
                    ModelMessage(
                        "user",
                        "Return exactly one complete product JSON object.",
                    ),
                ]
            )
            continue
        question = data.get("question")
        if isinstance(question, dict) and str(
            question.get("question") or ""
        ).strip():
            prompt = str(question.get("question")).strip()
            record = _ask_owner(
                layout, prompt, question.get("options") or [],
                bool(question.get("multi_select")),
            )
            log(
                "[product] a decision contradicts an earlier decision; "
                "asking the owner"
            )
            question_store.deliver(layout, answered)
            try:
                labels = [
                    item.label
                    for item in question_store.option_items(
                        question.get("options") or []
                    )
                ]
            except question_store.QuestionError:
                labels = []
            answer: dict[str, Any] = {
                "question": prompt,
                "options": labels,
                "multi_select": bool(question.get("multi_select")),
                "product": current,
            }
            if record is not None:
                answer["id"] = record.id
                answer["multi_select"] = record.multi_select
            return answer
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
                        + ". Keep every recorded later release exactly as it "
                        "is, in its order, with its functionality; never add, "
                        "rename, reorder or remove one. Return the complete "
                        "product JSON.",
                    ),
                ]
            )
            continue
        proposed["request_digest"] = _digest(goal, conversation)
        question_store.deliver(layout, answered)
        saved = save(layout, proposed)
        _commit(layout, "Product description")
        try:
            ledger.append_event(
                str(project["id"]),
                "product_update",
                status="completed",
                payload={
                    "decisions": [
                        item["id"] for item in saved["decisions"]
                    ],
                    "goal": saved["goal"],
                },
                generation=ledger.current_generation(
                    str(project["id"])
                ),
            )
        except Exception:  # noqa: BLE001 - the artifact is the record
            pass
        log(
            "[product] updated: "
            f"{len(saved['decisions'])} decision(s), goal set"
        )
        return saved


SIZING_SYSTEM = """You are the product agent sizing one new product request
before any plan for it exists. Decide whether the request is one release or
several by the volume of work it carries, never by the number of independent
features or work streams it names: a compact request that bundles several
unrelated features is one release, and a request that genuinely needs several
large iterations is several releases.

Research the facts the estimate needs yourself before deciding. You may inspect
the project and the public web. Reply with exactly one JSON action per turn:
{"action": "list_files", "path": ".", "repo_id": "main"}
{"action": "read_file", "path": "README.md", "repo_id": "main"}
{"action": "search_files", "pattern": "text", "repo_id": "main"}
{"action": "web_search", "query": "reference product capabilities"}
{"action": "web_fetch", "url": "https://official-docs.example/page"}
Paths are relative to the repository and may not leave it. Read the project's
own material and the public sources the estimate needs; never ask the owner for
a fact you can establish yourself. Stop reading once you can decide.

When you can decide, reply with exactly one JSON object:
{"sizing": {"kind": "one_release" or "several_releases",
            "releases": [{"title": "what the release is",
                          "functionality": "what it covers"}]},
 "reason": "one sentence"}
A one_release sizing gives exactly one entry. A several_releases sizing gives
every release in order, each with the functionality it covers; the first entry
is the release planned now. Return JSON only; do not use tool-call markup, XML
or provider-specific function calls.
"""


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
    messages = [
        ModelMessage("system", SIZING_SYSTEM),
        ModelMessage(
            "user",
            f"Product description:\n{context(layout)}\n\n"
            f"Project repositories:\n{repo_lines}\n\n"
            f"New product request:\n{request}\n\n"
            f"Real conversation history:\n{_conversation(layout) or '(none)'}"
            "\n\nAny sizing already recorded belongs to an earlier decision. "
            "Decide the request above on its own volume and return the "
            "sizing JSON now, or a research action first.",
        ),
    ]
    provider = research
    while True:
        try:
            raw = client.complete(
                messages, model=project_model_name(layout.control)
            )
        except ModelError as exc:
            raise ValueError(
                f"the product agent is unavailable: {exc}"
            ) from exc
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
        actions = [
            item
            for item in objects
            if str(item.get("action", "")) in RESEARCH_ACTIONS
        ]
        if actions:
            observations: list[str] = []
            for action in actions:
                try:
                    observation = execute_repo_action(
                        layout,
                        repos,
                        action,
                        provider
                        if provider is not None
                        else provider_for(
                            settings,
                            project_model_name(layout.control),
                            client,
                        ),
                    )
                except RepoActionError as exc:
                    observation = f"error: {exc}"
                observations.append(observation)
            messages.extend(
                [
                    ModelMessage("assistant", raw.strip()),
                    ModelMessage(
                        "user",
                        "Observations:\n"
                        + "\n\n".join(observations)
                        + "\n\nReply with another research action or the "
                        "sizing JSON now.",
                    ),
                ]
            )
            continue
        data: Mapping[str, Any] | None = None
        for item in reversed(objects):
            raw_sizing = item.get("sizing")
            if isinstance(raw_sizing, dict):
                data = raw_sizing
                break
        if data is None:
            messages.extend(
                [
                    ModelMessage("assistant", raw.strip()),
                    ModelMessage(
                        "user",
                        "Return exactly one JSON object with a sizing "
                        "object and its kind and releases.",
                    ),
                ]
            )
            continue
        sizing = _normalize_sizing(data, digest)
        problem = _sizing_problem(sizing)
        if problem:
            messages.extend(
                [
                    ModelMessage("assistant", raw.strip()),
                    ModelMessage(
                        "user",
                        f"The sizing is invalid: {problem}. Return a "
                        "complete sizing JSON object now.",
                    ),
                ]
            )
            continue
        current = _record_releases(current, sizing)
        current["sizing"] = sizing
        saved = save(layout, current)
        _commit(layout, "Product sizing")
        try:
            ledger.append_event(
                str(project["id"]),
                "product_sizing",
                status="completed",
                payload={
                    "kind": saved["sizing"]["kind"],
                    "releases": [
                        item["title"]
                        for item in saved["sizing"]["releases"]
                    ],
                },
                generation=ledger.current_generation(
                    str(project["id"])
                ),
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
