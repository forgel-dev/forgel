"""Turn a milestone goal into an ordered backlog of task intents.

The planner is one model call with clean context: the project brief, the
repository graph, the environment contract, recent tasks and the goal. It
returns a small, ordered list of task intents: a title, the outcome, the
repository and dependencies. A separate requirements writer expands each
intent into a formal specification, and a release requirements gate judges
the complete set against the original problem, the recorded decisions and
each other before any task is queued.

The plan is a project artifact: `docs/program/plans/<plan_id>.md`; each task
specification is `docs/program/specs/<task_id>.md`. `--dry-run` previews the
specifications without creating tasks.
"""

from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Mapping, Sequence

from . import activity, dependencies, model_adapters, product, questions, specs, tasks
from .adopt import AdoptError, add_repository, create_repository
from .agent import build_context
from .artifacts import write_text
from .config import Settings
from .environment import load_e2e_environment
from .integration import integration_problem, integration_warning
from .layout import ProjectLayout
from .ledger import Ledger
from .model_output import json_objects, looks_like_tool_markup
from .model_profiles import adapter_for
from .context_window import ContextWindow, read_page
from .native_tools import (
    Action,
    ActionDeclaration,
    DecisionRule,
    NATIVE_TOOL_INSTRUCTION,
    TOOL_MARKUP_INSTRUCTION,
    context_page_action,
    run_decision,
)
from .project_config import e2e_enabled
from .model import (
    ModelClient,
    ModelError,
    ModelMessage,
    UsageCounter,
    answers_supplied_locally,
    build_model_client,
    project_model_name,
)
from .program_manifest import entries as manifest_entries
from .program_manifest import slugify_repo_id
from .providers import ProviderError
from .providers.github_api import GithubAPIError
from .providers.github_auth import GithubAuthError
from .release_train import new_release_id, plan_release
from .runtime_model import process_model
from .repo_tools import (
    RESEARCH_ACTIONS,
    RepoActionError,
    execute_repo_action,
)
from .web_tools import provider_for

MAX_TASKS = 20
DEFAULT_TASKS = 8

PRODUCE_PLAN = "produce_plan"
CORRECTION_RESPEC = "respec"
CORRECTION_REVISE = "revise"
CORRECTION_ASK = "ask"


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

_PRODUCE_PLAN_ACTION = Action(
    PRODUCE_PLAN,
    (
        "Produce the complete ordered backlog of task intents for this "
        "release: notes with the assumptions and ordering rationale, any "
        "repositories to create or add, and the tasks in execution order."
    ),
    {
        "notes": _text_schema(
            "Assumptions and ordering rationale in a few sentences."
        ),
        "repositories": {
            "type": "array",
            "description": (
                "Repositories to create or add before the tasks run."
            ),
            "items": {
                "type": "object",
                "properties": {
                    "id": _text_schema("The repository identifier."),
                    "role": _text_schema("The repository role."),
                    "path": _text_schema(
                        "The local path for an existing repository."
                    ),
                    "create": {
                        "type": "boolean",
                        "description": (
                            "True to create a new repository, false to add "
                            "an existing local one."
                        ),
                    },
                    "private": {
                        "type": "boolean",
                        "description": "Whether a new repository is private.",
                    },
                    "org": _text_schema("The optional GitHub owner."),
                    "description": _text_schema(
                        "What the repository is for."
                    ),
                    "depends_on": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": (
                            "Existing or earlier planned repository ids."
                        ),
                    },
                },
                "required": ["id"],
            },
        },
        "tasks": {
            "type": "array",
            "description": "The task intents in execution order.",
            "items": {
                "type": "object",
                "properties": {
                    "title": _text_schema("A short imperative title."),
                    "summary": _text_schema(
                        "The outcome this task delivers and why it is "
                        "needed."
                    ),
                    "repo_id": _text_schema(
                        "One project repository id, or empty for the sole "
                        "one."
                    ),
                },
                "required": ["title"],
            },
        },
    },
    ("notes", "tasks"),
)


def planner_declaration() -> ActionDeclaration:
    """The actions the planner may take in its stage.

    Inspecting the project repositories and the public web, producing the
    ordered backlog of task intents for the release and asking the owner a
    clarifying question; no action of another role's stage is offered.
    """

    actions = [
        Action(name, description, properties, required)
        for name, (description, properties, required) in (
            _RESEARCH_ACTION_SPECS.items()
        )
    ]
    actions.append(_PRODUCE_PLAN_ACTION)
    actions.append(context_page_action())
    return questions.declaration(questions.PLANNER, actions)


def planner_correction_declaration() -> ActionDeclaration:
    """The actions the planner's correction decision may take.

    Choosing how to answer the release requirements review: respecifying
    the listed tasks, revising the task set or asking the owner a product
    question; no action of another role's stage is offered.
    """

    return ActionDeclaration(
        [
            Action(
                CORRECTION_RESPEC,
                "Rewrite only the listed task specifications for the "
                "concrete review defects.",
                {
                    "respec": {
                        "type": "array",
                        "description": (
                            "The task specifications to rewrite and the "
                            "concrete defect each one fixes."
                        ),
                        "items": {
                            "type": "object",
                            "properties": {
                                "task": {
                                    "type": "integer",
                                    "description": (
                                        "Task index in the plan, 0 or "
                                        "higher."
                                    ),
                                },
                                "issue": _text_schema(
                                    "The concrete defect the writer must "
                                    "fix."
                                ),
                            },
                            "required": ["task", "issue"],
                        },
                    }
                },
                ["respec"],
                decision=True,
            ),
            Action(
                CORRECTION_REVISE,
                "Change the task set itself: add, remove, merge or split "
                "tasks and return the complete revised plan.",
                dict(_PRODUCE_PLAN_ACTION.properties),
                ["notes", "tasks"],
                decision=True,
            ),
            Action(
                CORRECTION_ASK,
                "Ask the owner one product decision the review and research "
                "cannot answer, with concrete ready-made options.",
                {
                    "product_question": _text_schema(
                        "One short plain question for the owner."
                    ),
                    "product_options": {
                        "type": "array",
                        "description": (
                            "2-4 concrete ready-made answer options."
                        ),
                        "items": {
                            "type": "object",
                            "properties": {
                                "label": _text_schema("Option label."),
                                "description": _text_schema(
                                    "Short reason or description."
                                ),
                            },
                            "required": ["label", "description"],
                        },
                    },
                    "product_multi_select": {
                        "type": "boolean",
                        "description": (
                            "True only when more than one option may be "
                            "chosen at once."
                        ),
                    },
                    "product_justification": _text_schema(
                        "What was researched, what it returned and why that "
                        "is not enough to answer."
                    ),
                },
                ["product_question", "product_options"],
                decision=True,
            ),
            context_page_action(),
        ]
    )


def _correction_message(details: str, native: bool) -> str:
    header = (
        "The release requirements review found these defects:\n"
        + details
        + "\n\n"
    )
    if native:
        choices = (
            "Choose the smallest correction that fixes exactly these "
            "defects:\n"
            "- call the respec action to rewrite only the listed task "
            "specifications; every entry task index must be >= 0, and a "
            "set-level finding (task -1) requires calling the revise action "
            "with the complete plan. Do not change other tasks or add "
            "requirements beyond the defect;\n"
            "- call the revise action only when the task set itself must "
            "change (add, remove, merge or split tasks), with the complete "
            "plan: notes, repositories and tasks;\n"
            "- call the ask action only when a product decision the owner "
            "must make is required and research gave no answer; pass one "
            "short plain question in product_question, 2-4 concrete answer "
            "options in product_options as objects with \"label\" and "
            "\"description\", set product_multi_select to true only when "
            "more than one option may be chosen at once, and in "
            "product_justification what was researched, what it returned "
            "and why that is not enough to answer. Never turn a "
            "specification defect that can be reworked into a question.\n"
            "Use the declared tools; never write an action or the "
            "correction as JSON text or tool-call markup.\n"
        )
    else:
        choices = (
            "Choose the smallest correction that fixes exactly "
            "these defects:\n"
            "- \"respec\": rewrite only the listed task specifications; every entry task index must be >= 0, and a set-level finding (task -1) requires the complete plan JSON with \"plan_decision\": \"revise\"; "
            "return {\"plan_decision\": \"respec\", \"respec\": "
            "[{\"task\": 0, \"issue\": \"the concrete defect\"}]}. "
            "Do not change other tasks or add requirements beyond the "
            "defect;\n"
            "- \"revise\": only when the task set itself must change "
            "(add, remove, merge or split tasks); return the complete "
            "plan JSON with \"plan_decision\": \"revise\";\n"
            "- \"ask\": only when a product decision the owner must "
            "make is required and research gave no answer; put one "
            "short plain question in \"product_question\", 2-4 concrete "
            "answer options in \"product_options\" as objects with "
            "\"label\" and \"description\", set \"product_multi_select\" "
            "to true only when more than one option may be chosen at "
            "once, and in \"product_justification\" what was "
            "researched, what it returned and why that is not enough "
            "to answer. Never turn a specification defect that can be "
            "reworked into a question.\n"
        )
    return header + choices + (
        "Never ignore a finding. Never choose respec or revise for "
        "a preference, a wording change, a simpler alternative or "
        "an improvement to an already valid plan. Never choose a "
        "respec or revise that drops, weakens or replaces a recorded "
        "owner decision with a weaker observable, a manual owner "
        "check or an assumption: a finding that conflicts with a "
        "recorded decision is corrected by delivering the real "
        "scenario, or by \"ask\" for an explicit owner scope change."
    )


def _correction_payload(
    data: Mapping[str, Any],
    items: Sequence[Mapping[str, Any]],
    known: Sequence[str],
    applied: set[str],
    default_repo: str,
    max_tasks: int,
    asked_before: Mapping[str, questions.Question],
) -> tuple[dict[str, Any] | None, str]:
    normalized = dict(data)
    decision = str(normalized.get("plan_decision") or "").strip().lower()
    if not decision:
        decision = (
            CORRECTION_REVISE
            if isinstance(normalized.get("tasks"), list)
            else CORRECTION_RESPEC
        )
        normalized["plan_decision"] = decision
    product_question = str(
        normalized.get("product_question") or ""
    ).strip()
    if decision == CORRECTION_ASK or product_question:
        if not product_question:
            return None, (
                "a question to the owner needs a short product_question"
            )
        normalized["plan_decision"] = CORRECTION_ASK
        try:
            options = questions.option_items(
                normalized.get("product_options") or []
            )
        except questions.QuestionError:
            options = []
        if not options:
            return None, (
                "A question to the owner needs at least one concrete "
                "ready-made option in \"product_options\" as objects with "
                "\"label\" and \"description\". Return the question with "
                "those options."
            )
        normalized["product_question"] = product_question
        normalized["product_options"] = [
            {"label": item.label, "description": item.description}
            for item in options
        ]
        normalized["product_multi_select"] = bool(
            normalized.get("product_multi_select")
        )
        normalized["product_justification"] = str(
            normalized.get("product_justification") or ""
        ).strip()
        already = asked_before.get(
            questions.normalized_prompt(product_question)
        )
        if already is not None:
            return None, (
                "That question is already answered by the owner; the "
                "recorded answer is binding. Do not ask it again; return "
                "the correction using the owner's recorded answer.\n"
                + questions.decision_json(already)
            )
        return normalized, ""
    if decision == CORRECTION_RESPEC:
        entries = normalized.get("respec")
        if not isinstance(entries, list) or not entries:
            return None, (
                "the release review correction returned no respec changes"
            )
        changes: list[dict[str, Any]] = []
        try:
            for entry in entries:
                if not isinstance(entry, Mapping):
                    raise ValueError("a respec entry is not an object")
                index = int(entry.get("task"))
                issue = str(entry.get("issue") or "").strip()
                if index < 0 or index >= len(items):
                    raise ValueError(
                        f"task index {index} is outside the plan"
                    )
                if not issue:
                    raise ValueError("a respec entry has no issue")
                changes.append({"task": index, "issue": issue})
        except (TypeError, ValueError) as exc:
            return None, f"the respec correction is invalid: {exc}"
        normalized["respec"] = changes
        return normalized, ""
    if decision == CORRECTION_REVISE:
        try:
            _parse_plan(
                json.dumps(normalized, ensure_ascii=False),
                [*known, *sorted(applied - set(known))],
                default_repo,
                max_tasks,
                allow_existing=True,
            )
        except PlanningError as exc:
            return None, f"plan revision invalid: {exc}"
        return normalized, ""
    return None, (
        "the planner returned an unknown release review decision: "
        + repr(decision)
    )


class _GateClient:
    """Wrap a model client to report each correction call as activity."""

    def __init__(self, inner: Any, open_action: Callable[[], Any]) -> None:
        self.inner = inner
        self._open_action = open_action
        self.supports_tools = bool(
            getattr(inner, "supports_tools", False)
        ) and callable(getattr(inner, "complete_with_tools", None))

    def complete(
        self, messages: Sequence[ModelMessage], model: str | None = None
    ) -> str:
        with self._open_action():
            return self.inner.complete(messages, model=model)

    def complete_with_tools(
        self,
        messages: Sequence[ModelMessage],
        tools: Sequence[Mapping[str, Any]],
        model: str | None = None,
    ) -> Any:
        with self._open_action():
            return self.inner.complete_with_tools(
                messages, tools, model=model
            )


class PlanningError(RuntimeError):
    """The goal cannot be turned into a usable plan."""


@dataclass(frozen=True)
class PlanResult:
    plan_id: str
    goal: str
    notes: str
    tasks: list[dict[str, Any]] = field(default_factory=list)
    repositories: list[dict[str, Any]] = field(default_factory=list)
    artifact: str = ""
    release_id: str = ""
    dry_run: bool = False
    coverage: list[dict[str, Any]] = field(default_factory=list)
    coverage_artifact: str = ""
    blocked: bool = False
    blockers: list[str] = field(default_factory=list)
    questions: list[Any] = field(default_factory=list)
    paused: bool = False
    paused_reason: str = ""
    sizing: dict[str, Any] = field(default_factory=dict)
    sizing_statement: str = ""


def _question_entry(
    record: questions.Question, justification: str | None = None
) -> dict[str, Any]:
    """A recorded planner question as the plan result reports it."""

    entry: dict[str, Any] = {
        "question": record.prompt,
        "options": [item.label for item in record.options],
        "multi_select": record.multi_select,
        "id": record.id,
    }
    if justification is not None:
        entry["justification"] = justification
    return entry


def _paused_plan(
    goal: str,
    release_id: str,
    records: Sequence[questions.Question],
    reason: str,
    sizing: dict[str, Any] | None = None,
    sizing_statement: str = "",
    justification: str | None = None,
) -> PlanResult:
    """A planning attempt paused on a recorded owner question; no plan exists."""

    entries = [
        _question_entry(
            record, justification if index == 0 else None
        )
        for index, record in enumerate(records)
    ]
    for record, entry in zip(records, entries):
        answer = record.answer or {}
        entry["declined"] = bool(answer.get("declined"))
        entry["unanswered"] = record.pending
    return PlanResult(
        plan_id="",
        goal=goal,
        notes=reason,
        release_id=release_id,
        blocked=True,
        blockers=[reason],
        questions=entries,
        paused=True,
        paused_reason=reason,
        sizing=dict(sizing or {}),
        sizing_statement=sizing_statement,
    )


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def plan_tasks(
    layout: ProjectLayout, plan_id: str = ""
) -> tuple[str, list[dict[str, Any]]]:
    """Tasks of a plan, and the plan id (the latest when not given)."""

    items = [
        task for task in tasks.list_tasks(layout) if task.get("plan_id")
    ]
    if not plan_id and items:
        plan_id = max(str(task["plan_id"]) for task in items)
    return plan_id, [
        task for task in items if str(task.get("plan_id")) == plan_id
    ]


def plan_status(
    layout: ProjectLayout, plan_id: str = ""
) -> dict[str, Any]:
    """Derive the milestone state from its tasks.

    done     all tasks are done or cancelled;
    review   nothing runnable, at least one task is in review;
    stalled  a failure/blocked task and nothing runnable;
    running  there is still runnable work (or a review is under way).
    """

    plan_id, items = plan_tasks(layout, plan_id)
    if not items:
        return {
            "plan_id": "",
            "goal": "",
            "status": "none",
            "counts": {},
            "tasks": [],
        }
    statuses = {
        str(task["id"]): str(task.get("status")) for task in items
    }
    counts: dict[str, int] = {}
    for status in statuses.values():
        counts[status] = counts.get(status, 0) + 1
    runnable = any(
        task.get("status") == "pending" for task in items
    )
    failed = any(status == "failed" for status in statuses.values())
    blocked = any(status == "blocked" for status in statuses.values())
    reviewing = any(
        status == "review" for status in statuses.values()
    )
    paused = any(
        status == "paused" for status in statuses.values()
    )
    if all(
        status in {"done", "cancelled"} for status in statuses.values()
    ):
        state = "done"
    elif failed and not runnable:
        state = "stalled"
    elif blocked and not runnable and not reviewing:
        state = "stalled"
    elif reviewing and not runnable:
        state = "review"
    elif paused and not runnable and not failed and not blocked:
        state = "paused"
    else:
        state = "running"
    goal = next(
        (str(task.get("plan_goal") or "") for task in items), ""
    )
    return {
        "plan_id": plan_id,
        "goal": goal,
        "status": state,
        "counts": counts,
        "tasks": [
            {
                "id": task["id"],
                "title": task.get("title", ""),
                "status": task.get("status", ""),
                "blocked_by": (task.get("result") or {}).get(
                    "blocked_by", ""
                ),
            }
            for task in items
        ],
    }


def _slug(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug[:40] or "goal"


def _integration_intent(
    problem: str, repositories: Sequence[Mapping[str, Any]]
) -> dict[str, Any]:
    """The plan task that turns a missing program e2e into real work."""

    known = [
        str(entry.get("id") or "")
        for entry in repositories
        if str(entry.get("id") or "").strip()
    ]
    repo_id = "main" if "main" in known else (known[0] if known else "")
    return {
        "title": "Declare the program e2e for the interacting repositories",
        "summary": problem,
        "repo_id": repo_id,
    }


def _plan_id(goal: str) -> str:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S")
    return f"{stamp}_{_slug(goal)}"


def _system_prompt(max_tasks: int) -> str:
    return f"""You are Forgel's planner for exactly one project.

Turn the milestone goal into an ordered backlog of small coding tasks. The
daemon runs one task at a time; each task is one repository change that a
coding agent can implement, test and commit on its own.

You may inspect the repositories yourself before planning. Reply with exactly
one JSON action per turn:
{{"action": "list_files", "path": ".", "repo_id": "main"}}
{{"action": "read_file", "path": "README.md", "repo_id": "main"}}
{{"action": "web_search", "query": "reference product capabilities"}}
{{"action": "web_fetch", "url": "https://official-docs.example/page"}}
Paths are relative to the repository and may not leave it. Read the project's
own documents and code instead of guessing about the code. If the owner's
request itself has more than one plausible reading, do not choose one: ask the
owner and produce no plan until the owner answers. The context
below already includes the project documents and a file tree; read only what
is missing and stop reading once you can plan. When you have enough context,
reply with the plan object below. Never mix an action and the plan in one
reply. Return JSON only; do not use tool-call markup, XML or
provider-specific function calls.

Return exactly one JSON object:
{{
  "notes": "assumptions and ordering rationale in a few sentences",
  "repositories": [
    {{
      "id": "api",
      "role": "backend",
      "path": "optional local path",
      "create": true,
      "private": true,
      "org": "optional GitHub owner",
      "depends_on": ["existing-or-earlier-repo-id"]
    }}
  ],
  "tasks": [
    {{
      "title": "short imperative title",
      "summary": "the outcome this task delivers and why it is needed",
      "repo_id": "one of the project repositories, or empty for the sole one"
    }}
  ]
}}

Rules:
- If the owner's request has more than one plausible reading that the request
  itself, the recorded product decisions and the repository contents do not
  settle, ask the owner: return only {{"question": "one question",
  "options": [{{"label": "option", "description": "short reason"}}],
  "multi_select": false}} or {{"questions": [ ... ]}} for several questions,
  with concrete ready-made options, and produce no plan until the owner
  answers. Do not resolve an ambiguity by your own assumption; the release
  requirements gate rejects such a plan.
- Every recorded owner question and answer is in the context. When the owner
  has answered a recorded question, use that answer, never ask that same
  question again, and cite the recorded question and the owner's own answer in
  "notes" for every ambiguity it settled. A resolution not traced to a
  recorded owner answer is an assumption.
- Produce 1 to {max_tasks} tasks, in execution order.
- If the goal needs repositories that are not in the project graph, list them
  in "repositories" and use their ids in tasks. Do not silently narrow the
  goal to the existing repositories.
- create=true creates a new GitHub repository (path optional); create=false
  adds an existing local git repository at path. Repositories are created or
  added before the tasks run; depends_on may reference an existing repository
  or an earlier planned one.
- One repository per task; do not mix repositories in one task.
- A separate requirements writer turns each task intent into a formal
  specification. Your job is the decomposition: a clear outcome, the right
  repository and the right order. Do not write the detailed specification
  here; put uncertainty and ordering rationale in "notes".
- Every task must be a change in a single repository that a coding agent can
  implement, test and commit on its own; it may touch several files and
  layers of that repository.
- Judge the number of tasks by the volume and cohesion of the work, not by
  the number of files, layers or functions a change touches. One fix or one
  cohesive behaviour is one task even when it spans the planner, a runtime
  operation, a release record, documentation and tests; do not split one
  change into separate tasks for the planner, the record, the runtime call
  and its tests.
- Split into several tasks only when the plan has several genuinely
  independent deliverables or the volume of one cohesive change is too large
  for a single coding attempt. A task is a cohesive work package, not a
  bundle of independent features. The release requirements gate rejects a
  multi-part request packed into one task.
- A declared real-run end-to-end scenario that is separate work may be its
  own task; unit and integration tests of a change belong to the task that
  makes the change.
- When the context states the bounded scope of one release, the plan
  delivers that release only: its functionality together with the part of the
  request that belongs to it. A functionality the context records for a later
  release is context, never planned work, and it must not become a task.
- A task that only changes documentation is text: do not ask for a test or
  guard for it; the reviewer reads it.
- Do not create tasks for production deploys, payments, secrets, data
  destruction or legal decisions.
- The environment contract must declare a real end-to-end verification for
  every product with a UI. The UI is the real one: a real browser for a web
  product, an emulator, simulator or real device for a mobile product, the
  real application with its full UI for a desktop product, and a real
  interactive session for an interactive console product. Locally run
  services, databases and integral parts of the product from sibling
  repositories are part of the end-to-end stack; they are not external and
  are never stubbed. A stub is allowed only for a genuinely external call.
  User behavior is never replaced by a stub, fake screen, recorded transcript
  or simulated input. A missing real end-to-end verification is work in the
  plan, never a deferred skip, unless the owner has explicitly decided to
  change the product scope. A product with no UI at all still needs a real run
  of its executable with real input and a checked result. If the product has
  several independent user surfaces, plan a separate verification for each
  with the environment configuration that applies to it — its own services,
  its own real UI path and its own way of exercising the user behavior.
- Follow the project and repository instructions in the context. Repository
  rules are more specific and take precedence on conflict. Write task titles,
  summaries and notes in English, the project artifact language, regardless
  of the language of the conversation.
- When the request names a reference product, an unfamiliar domain or an
  external interface, establish the facts before planning: use what you
  already know, then web_search and web_fetch; record the sources and the
  capabilities that matter in the notes. Missing documentation is normal,
  and a reference product is behaviour to copy, not an external dependency.
  Never silently narrow the goal.
- Work autonomously: decide reversible details yourself and put assumptions
  in "notes". Never ask the owner for a fact you can research. A product
  decision that research cannot answer is asked only through the correction
  step below, with the research justification, and never as a way to avoid
  reworking a specification defect.
"""


def _context(
    layout: ProjectLayout,
    project: Mapping[str, Any],
    ledger: Ledger,
    observations: ContextWindow | None = None,
) -> str:
    repos = manifest_entries(layout)
    repo_lines = "\n".join(
        f"- {entry['id']} ({entry.get('role', 'application')}), "
        f"depends on: {', '.join(entry.get('depends_on') or []) or 'none'}"
        for entry in repos
    ) or "- none"
    try:
        environment = load_e2e_environment(layout)
    except Exception as exc:  # noqa: BLE001 - context is best effort
        environment_lines = f"- invalid environment: {exc}"
    else:
        if environment is None:
            environment_lines = "- no environment contract"
        else:
            environment_lines = (
                f"- image: {environment.image or environment.build}\n"
                f"- e2e: {list(environment.e2e) or 'none'}"
            )
    recent = tasks.list_tasks(layout)[-5:]
    recent_lines = "\n".join(
        f"- {item['title']} ({item.get('status')})" for item in recent
    ) or "- none"
    project_context = build_context(layout, project, ledger, observations)
    return f"""Project: {project['name']} ({project['id']})
Brief: {project.get('brief', '')}

Repositories:
{repo_lines}

Environment:
{environment_lines}

Recent tasks:
{recent_lines}

Recorded owner questions and answers (binding; unanswered questions are
unresolved ambiguities):
{questions.history_text(layout)}

Project context:
{project_context}

Runtime process and role:
{process_model(layout, project, role="planner")}
"""


def _parse_repositories(
    data: Mapping[str, Any],
    known: Sequence[str],
    allow_existing: bool = False,
) -> list[dict[str, Any]]:
    raw = data.get("repositories", [])
    if raw is None:
        return []
    if not isinstance(raw, list):
        raise PlanningError("repositories must be a list")
    seen = set(known)
    specs: list[dict[str, Any]] = []
    for index, item in enumerate(raw):
        if not isinstance(item, dict):
            raise PlanningError(
                f"repository {index} must be an object"
            )
        repo_id = slugify_repo_id(str(item.get("id", "")))
        if not repo_id:
            raise PlanningError(f"repository {index} has no id")
        if repo_id in seen:
            if allow_existing and repo_id in set(known):
                # A revised plan may restate a repository the first plan
                # already created; it is already part of the project.
                continue
            raise PlanningError(
                f"repository {index} duplicates or already exists: {repo_id}"
            )
        create = item.get("create", True)
        if not isinstance(create, bool):
            raise PlanningError(
                f"repository {repo_id}: create must be true or false"
            )
        path = str(item.get("path") or "").strip()
        if not create and not path:
            raise PlanningError(
                f"repository {repo_id}: an existing repository needs a path"
            )
        depends = item.get("depends_on", [])
        if not isinstance(depends, list) or not all(
            isinstance(value, str) and value.strip() for value in depends
        ):
            raise PlanningError(
                f"repository {repo_id}: depends_on must be a list of ids"
            )
        dependencies = list(dict.fromkeys(value.strip() for value in depends))
        for dependency in dependencies:
            if dependency not in seen:
                raise PlanningError(
                    f"repository {repo_id}: unknown dependency "
                    f"{dependency!r}; define it earlier or use an existing id"
                )
        specs.append(
            {
                "id": repo_id,
                "role": str(item.get("role") or "application").strip(),
                "create": create,
                "private": bool(item.get("private", True)),
                "org": str(item.get("org") or "").strip(),
                "description": str(item.get("description") or "").strip(),
                "path": path,
                "depends_on": dependencies,
            }
        )
        seen.add(repo_id)
    return specs


def _parse_plan(
    raw: str,
    known_repos: Sequence[str],
    default_repo: str,
    max_tasks: int,
    allow_existing: bool = False,
) -> tuple[str, list[dict[str, Any]], list[dict[str, Any]]]:
    text = raw.strip()
    if text.startswith("```"):
        text = text.strip("`")
        if text.startswith("json"):
            text = text[4:]
        text = text.strip()
    start = text.find("{")
    end = text.rfind("}")
    if start < 0 or end <= start:
        raise PlanningError("the planner did not return a JSON object")
    try:
        data = json.loads(text[start : end + 1])
    except json.JSONDecodeError as exc:
        raise PlanningError(f"invalid plan JSON: {exc}") from exc
    if not isinstance(data, dict):
        raise PlanningError("the plan must be a JSON object")
    repositories = _parse_repositories(
        data, known_repos, allow_existing
    )
    allowed_repos = list(known_repos) + [
        str(item["id"]) for item in repositories
    ]
    if len(allowed_repos) != 1:
        default_repo = ""
    raw_tasks = data.get("tasks")
    if not isinstance(raw_tasks, list) or not raw_tasks:
        raise PlanningError("the plan has no tasks")
    if len(raw_tasks) > max_tasks:
        raise PlanningError(
            f"the plan has {len(raw_tasks)} tasks; the limit is {max_tasks}"
        )
    notes = str(data.get("notes", "")).strip()
    items: list[dict[str, Any]] = []
    titles: set[str] = set()
    for index, item in enumerate(raw_tasks):
        if not isinstance(item, dict):
            raise PlanningError(f"task {index} must be an object")
        title = str(item.get("title", "")).strip()
        summary = str(item.get("summary", "")).strip()
        if not title:
            raise PlanningError(f"task {index} has no title")
        if title.lower() in titles:
            raise PlanningError(f"duplicate task title: {title!r}")
        titles.add(title.lower())
        repo_id = str(item.get("repo_id", "")).strip() or default_repo
        if allowed_repos and repo_id not in allowed_repos:
            raise PlanningError(
                f"task {index} targets unknown repository {repo_id!r}"
            )
        items.append(
            {
                "title": title,
                "summary": summary,
                "repo_id": repo_id,
            }
        )
    return notes, items, repositories


def _tool_arguments(call: Any) -> tuple[dict[str, Any] | None, str]:
    """The arguments of one native call, or a failure the action reports."""

    raw_arguments = getattr(call, "arguments", "{}")
    if isinstance(raw_arguments, Mapping):
        arguments: Any = dict(raw_arguments)
    elif isinstance(raw_arguments, str) or raw_arguments is None:
        try:
            arguments = json.loads(raw_arguments or "{}")
        except (json.JSONDecodeError, TypeError) as exc:
            return None, f"arguments are not valid JSON: {exc}"
    else:
        return None, "arguments cannot be interpreted"
    if not isinstance(arguments, dict):
        return None, "arguments must be a JSON object"
    return arguments, ""


def _apply_repositories(
    settings: Settings,
    ledger: Ledger,
    project: Mapping[str, Any],
    repositories: Sequence[Mapping[str, Any]],
    client: ModelClient | None = None,
) -> None:
    """Create or add repositories before the plan's coding tasks run."""

    for spec in repositories:
        repo_id = str(spec["id"])
        try:
            if bool(spec.get("create", True)):
                create_repository(
                    settings,
                    ledger,
                    dict(project),
                    repo_id,
                    org=str(spec.get("org") or ""),
                    private=bool(spec.get("private", True)),
                    depends_on=list(spec.get("depends_on") or []),
                    role=str(spec.get("role") or "application"),
                    description=str(spec.get("description") or ""),
                    path=str(spec.get("path") or ""),
                    model_client=client,
                )
            else:
                add_repository(
                    settings,
                    ledger,
                    dict(project),
                    str(spec.get("path") or ""),
                    repo_id=repo_id,
                    depends_on=list(spec.get("depends_on") or []),
                    role=str(spec.get("role") or "application"),
                    model_client=client,
                )
        except (
            AdoptError,
            ProviderError,
            GithubAPIError,
            GithubAuthError,
            OSError,
            ValueError,
        ) as exc:
            raise PlanningError(
                f"repository setup failed for {repo_id}: {exc}"
            ) from exc


def _spec_call(func, *args, **kwargs):
    try:
        return func(*args, **kwargs)
    except specs.SpecQuestion:
        raise
    except specs.SpecError as exc:
        raise PlanningError(str(exc)) from exc


def _blocked_spec(
    intent: Mapping[str, Any], error: Exception, question: str = ""
) -> dict[str, Any]:
    """A specification placeholder for a task the runtime could not write.

    Only a question the model itself formulated is carried to the owner; a
    runtime error is never turned into an owner question.
    """

    title = str(intent.get("title") or "Task")
    reason = str(error)
    summary = str(intent.get("summary") or "").strip()
    return {
        "title": title,
        "summary": summary,
        "repo_id": str(intent.get("repo_id") or ""),
        "problem": summary or title,
        "outcome": (
            "The owner decides this task's scope before it can be "
            "implemented."
        ),
        "product_intent": "",
        "user_experience": "",
        "scope": [],
        "non_goals": [],
        "requirements": [],
        "acceptance": [],
        "constraints": ["Blocked on a product decision"],
        "assumptions": [],
        "external_dependencies": [],
        "risks": [reason],
        "goals": [],
        "user_decisions": [],
        "user_stories": [],
        "open_questions": (
            [question.strip()] if question.strip() else []
        ),
        "related_documents": [],
        "revision_history": [
            "1.0.0 — blocked: the specification needs a decision"
        ],
    }


def _task_error(
    item: Mapping[str, Any], index: int, exc: PlanningError
) -> PlanningError:
    detail = str(exc)
    title = str(item.get("title") or index)
    if f"task: {title}" not in detail and f"task {title}" not in detail:
        detail = f"task {title}: {detail}"
    return PlanningError(detail)


def _dependency_call(
    layout: ProjectLayout,
    intent: Mapping[str, Any],
    spec: dict[str, Any],
    client: ModelClient,
    log: Callable[[str], None],
) -> dict[str, Any]:
    if not spec.get("external_dependencies"):
        return spec
    try:
        spec["external_dependencies"] = dependencies.investigate(
            layout, intent, spec, client, log
        )
    except dependencies.DependencyBlocked:
        raise
    except dependencies.DependencyError as exc:
        raise PlanningError(str(exc)) from exc
    return spec


def _dependency_decision(
    settings: Settings,
    ledger: Ledger,
    project: Mapping[str, Any],
    layout: ProjectLayout,
    item: Mapping[str, Any],
    spec: Mapping[str, Any],
    error: Exception,
    client: ModelClient,
    log: Callable[[str], None],
) -> tuple[Any, str]:
    """Ask the controlling agent what to do with a blocked dependency."""

    from . import controller

    try:
        decision = controller.decide(
            settings,
            ledger,
            project,
            layout,
            "dependency_blocked",
            {
                "task": item,
                "spec": {
                    "requirements": spec.get("requirements") or [],
                    "acceptance": spec.get("acceptance") or [],
                    "external_dependencies": (
                        spec.get("external_dependencies") or []
                    ),
                },
                "failure": str(error),
            },
            client,
            log,
        )
    except Exception as exc:  # noqa: BLE001 - the plan must not crash
        log(f"[controller] dependency decision failed: {exc}")
        return None, str(exc)
    return decision, ""


def _write_coverage(
    layout: ProjectLayout,
    release_id: str,
    goal: str,
    review: Any,
) -> str:
    """Write the owner-requirement coverage matrix for the release."""

    if not release_id:
        return ""
    path = layout.artifact(
        f"docs/program/releases/{release_id}/coverage.md"
    )
    rows = "\n".join(
        "| {requirement} | {tasks} | {acceptance} | {evidence} |".format(
            requirement=str(row.get("requirement") or "—").replace(
                "|", "\\|"
            ),
            tasks=", ".join(
                str(item) for item in (row.get("tasks") or [])
            )
            or "—",
            acceptance="; ".join(
                str(item) for item in (row.get("acceptance") or [])
            )
            or "—",
            evidence=str(row.get("evidence") or "—").replace("|", "\\|"),
        )
        for row in review.coverage
    ) or "| — | — | — | — |"
    findings = "\n".join(
        f"- task {item.get('task')} [{item.get('kind')}]: {item.get('issue')}"
        for item in review.findings
    ) or "- none"
    text = f"""# Requirement coverage {release_id}

- Goal: {goal}
- Verdict: {"pass" if review.sufficient else "fail"}

## Coverage

| Owner requirement | Tasks | Acceptance | Evidence |
|---|---|---|---|
{rows}

## Findings

{findings}
"""
    write_text(path, text)
    return layout.control_ref(path)


def _log_to_stderr(message: str) -> None:
    """Progress goes to stderr so a JSON client keeps stdout clean."""

    print(message, file=sys.stderr)


def plan_project(
    settings: Settings,
    ledger: Ledger,
    project: Mapping[str, Any],
    goal: str,
    max_tasks: int = DEFAULT_TASKS,
    dry_run: bool = False,
    client: ModelClient | None = None,
    log: Callable[[str], None] = _log_to_stderr,
    release_id: str = "",
    release_class: str = "minor",
    product_intent: str = "",
    user_experience: str = "",
    roadmap: Sequence[str] | None = None,
    announce: Callable[[str], None] | None = None,
    confined: bool = False,
) -> PlanResult:
    """Ask the model for an ordered backlog and queue it as tasks.

    A confined plan re-plans one existing release in place: it does not
    refresh the product description, size the request, record releases on the
    roadmap or touch any other release. It works from the release's own
    description and the requirements the owner added during the replan.
    """

    goal = goal.strip()
    if not goal:
        raise PlanningError("a milestone goal is required")
    product_intent = str(product_intent or "").strip()
    user_experience = str(user_experience or "").strip()
    steps = [
        str(item).strip()
        for item in (roadmap or [])
        if str(item).strip()
    ]
    intent_note = ""
    if product_intent:
        intent_note += f"Product intent:\n{product_intent}\n\n"
    if user_experience:
        intent_note += f"User experience:\n{user_experience}\n\n"
    if steps:
        intent_note += "Roadmap:\n" + "\n".join(
            f"- {step}" for step in steps
        ) + "\n\n"
    release_class = str(release_class or "minor").strip().lower()
    if release_class not in {"patch", "minor", "major"}:
        release_class = "minor"
    release_id = release_id.strip() or new_release_id(goal)
    max_tasks = max(1, min(int(max_tasks), MAX_TASKS))
    layout = ProjectLayout.detect(str(project["workspace"]))
    waiting = questions.pending(layout, questions.PLANNER)
    if waiting:
        # The planner's turn stays suspended until the owner decides; it
        # neither continues nor assumes a decision meanwhile.
        return _paused_plan(
            goal,
            release_id,
            waiting,
            "the plan waits for the owner's decision: " + waiting[0].prompt,
        )
    delivered = questions.deliveries(layout, questions.PLANNER)
    declined = [
        item for item in delivered if item.status == questions.DECLINED
    ]
    if declined:
        questions.deliver(layout, delivered)
        return _paused_plan(
            goal,
            release_id,
            declined,
            "no decision was given: " + declined[0].prompt,
        )
    recorded_declined = [
        question
        for question in questions.all_questions(layout)
        if question.agent == questions.PLANNER
        and question.status == questions.DECLINED
        and (not question.session or question.session == goal)
    ]
    if recorded_declined:
        if delivered:
            questions.deliver(layout, delivered)
        return _paused_plan(
            goal,
            release_id,
            recorded_declined,
            "no decision was given: " + recorded_declined[0].prompt,
        )
    answered_before = [
        question
        for question in questions.all_questions(layout)
        if question.status == questions.ANSWERED
    ]
    recorded_answers = [
        question
        for question in answered_before
        if not question.session
        or question.session == goal
        or any(item.id == question.id for item in delivered)
    ]
    asked_before = {
        " ".join(question.prompt.split()).casefold(): question
        for question in recorded_answers
    }
    if recorded_answers:
        intent_note += (
            "Owner decisions on your questions (binding):\n"
            + "\n\n".join(
                questions.decision_json(item)
                for item in recorded_answers
            )
            + "\n\nFor every ambiguity these answers settle, cite the "
            "recorded question and the owner's own recorded answer in the "
            "plan notes; never present such a resolution as your own "
            "assumption. Do not ask these questions again.\n\n"
        )
    try:
        environment = load_e2e_environment(layout)
    except Exception as exc:  # noqa: BLE001 - the contract is project data
        raise PlanningError(f"environment contract: {exc}") from exc
    problem = integration_problem(layout, environment)
    early_blockers: list[str] = []
    if problem:
        # A missing e2e declaration is work in this plan, not a question for
        # the owner. The plan carries a task for it below.
        log(f"[plan] {project['id']}: {problem}")
    deferred = integration_warning(layout, environment)
    early_deferred = deferred
    if deferred:
        log(f"[plan] {project['id']}: {deferred}")
    adapter = adapter_for(
        project_model_name(layout.control)
    )
    policy = model_adapters.project_policy(settings, layout.control)
    local_answers = answers_supplied_locally(client)
    if not local_answers and adapter.defer(policy, settings.peak_hours):
        raise PlanningError(
            adapter.defer_message(
                policy,
                settings.peak_hours,
                tz_name=settings.timezone,
            )
        )
    gate = (
        None
        if local_answers
        else adapter.step_gate(policy, settings.peak_hours, log=log)
    )
    if client is None:
        model_client = build_model_client(
            settings.home, log=log, gate=gate
        )
    else:
        model_client = client
        set_gate = getattr(model_client, "set_gate", None)
        if callable(set_gate):
            set_gate(gate)
    if model_client is None:
        raise PlanningError(
            "no model configured; set FORGEL_MODEL_API_KEY or a secret"
        )
    if (
        not confined
        and settings.product_agent
        and product.has_product(layout)
        and product.needs_refresh(layout, goal)
    ):
        try:
            update = product.refresh(
                settings,
                ledger,
                project,
                goal,
                model_client,
                log,
                allow_correction=True,
            )
        except ValueError as exc:
            raise PlanningError(str(exc)) from exc
        if update.get("declined"):
            raise PlanningError(
                "no decision was given: " + str(update["declined"])
            )
        if update.get("question"):
            options = " / ".join(update.get("options") or [])
            raise PlanningError(
                "the product decision needs the owner: "
                + str(update["question"])
                + (f" Options: {options}" if options else "")
            )
    # The volume of the request is sized before any plan for it exists. A
    # recorded sizing of the same request is the decision planning works from;
    # a sized request is sized again only when the owner sends another one.
    # A confined replan neither sizes nor records any sizing outcome.
    sizing: dict[str, Any] = {}
    sizing_statement = ""
    if not confined:
        sizing = product.current_sizing(layout, goal)
        if settings.product_agent:
            try:
                sizing = product.size(
                    settings,
                    ledger,
                    dict(project),
                    goal,
                    model_client,
                    log,
                )
            except ValueError as exc:
                raise PlanningError(str(exc)) from exc
        sizing_statement = product.sizing_statement(sizing)
        if sizing_statement and announce is not None:
            # The owner learns the sizing while no plan for the request exists;
            # the planning that follows works from the sizing just stated.
            announce(sizing_statement)
    plan_goal = goal
    scope: dict[str, Any] = {}
    scope_note = ""
    if confined:
        from .release_train import load_release

        existing = load_release(layout, release_id) or {}
        previous_title = str(existing.get("title") or "").strip()
        if previous_title:
            plan_goal = previous_title
        scope = dict(existing.get("scope") or {})
        if goal != plan_goal:
            intent_note += (
                "Release description (binding): this existing release is "
                "re-planned in place; it keeps its previous scope and covers "
                f"every requirement added during the replan:\n{goal}\n\n"
            )
        scope_note = (
            "Replanned release scope (binding): this plan is the new plan "
            "of one existing release, worked in place. The release keeps its "
            "previous scope together with every requirement the owner added "
            "during the replan; every added requirement must be delivered by "
            "this plan's tasks. No separate plan or release is created for "
            "the added requirements.\n"
            + (product.scope_statement(scope) + "\n" if scope else "")
            + "\n"
        )
    else:
        # The bounded scope of the release being planned comes from the
        # recorded split, so planning the same recorded release again works
        # from the same scope and never sizes, splits or records the request
        # anew.
        scope = product.release_scope(layout, goal)
        if scope:
            release_scope = scope["release"]
            plan_goal = release_scope["title"]
            covered = release_scope["functionality"]
            intent_note += (
                "Release sizing (binding): the request is several releases. "
                f"Plan only its first release: {release_scope['title']}"
                + (f" — {covered}" if covered else "")
                + ". The later releases are already sized and are out of "
                "scope for this plan; they must not become tasks.\n\n"
            )
            scope_note = (
                "Bounded release scope (binding): this plan delivers one "
                "release of a request the sizing split into several, never "
                "the owner's whole request. Plan that release's functionality "
                "together with the part of the owner's request that belongs "
                "to it; the request history below is context for that "
                "release.\n"
                + product.scope_statement(scope)
                + "\n\n"
            )
        elif sizing.get("kind") == "one_release":
            intent_note += (
                "Release sizing (binding): the request is one release.\n\n"
            )
    usage = UsageCounter(model_client)
    model_client = usage
    native = questions.native_supported(model_client)
    declaration = planner_declaration()
    observations = ContextWindow([])
    from . import conversation as conversation_store
    repos = manifest_entries(layout)
    known = [str(entry["id"]) for entry in repos]
    default_repo = known[0] if len(known) == 1 else ""
    if native:
        question_instruction = (
            "The planner actions are declared natively: call the declared "
            "research actions to inspect the repositories and the web, call "
            "the produce_plan action with the complete plan (notes, "
            "repositories and tasks) when you have enough context, and call "
            "the owner-question action when the owner must decide an "
            "ambiguity, with the question, its ordered options and "
            "multi_select; ask one or several questions at once. Never "
            "return a plan or a question object as JSON text."
        )
    else:
        question_instruction = (
            "When a question to the owner is needed return question, its "
            "ordered options and multi_select in a question object, or a "
            "questions list of several such objects, and no plan. Return the "
            "plan JSON object when no owner question is needed."
        )
    messages = [
        ModelMessage("system", _system_prompt(max_tasks)),
        ModelMessage(
            "user",
            f"Product request (a summary; the real conversation below is the "
            f"source of truth):\n{plan_goal}\n\n"
            f"Real conversation history:\n"
            f"{specs._latest_conversation(layout) or '(no conversation)'}\n\n"
            f"{intent_note}{scope_note}"
            + _context(layout, project, ledger, observations)
            + "\n\n" + question_instruction,
        ),
    ]
    if native:
        messages.append(ModelMessage("user", NATIVE_TOOL_INSTRUCTION))
    raw = ""
    parsed: (
        tuple[str, list[dict[str, Any]], list[dict[str, Any]]] | None
    ) = None
    while True:
        reply_calls: tuple[Any, ...] = ()
        try:
            with activity.action(
                layout,
                actor="planner",
                stage="planning",
                action="plan the release tasks",
                target=plan_goal,
                work="release",
                work_id=release_id,
                title=plan_goal,
            ):
                if native:
                    reply = model_client.complete_with_tools(
                        messages,
                        declaration.tool_specs(),
                        model=project_model_name(layout.control),
                    )
                    raw = str(getattr(reply, "text", "") or "")
                    reply_calls = tuple(
                        getattr(reply, "tool_calls", ()) or ()
                    )
                else:
                    raw = model_client.complete(
                        messages, model=project_model_name(layout.control)
                    )
        except ModelError as exc:
            raise PlanningError(
                f"planner model call failed: {exc}"
            ) from exc
        if reply_calls:
            messages.append(
                ModelMessage("assistant", raw, tool_calls=reply_calls)
            )
            asked_records: list[questions.Question] = []
            chosen_plan: (
                tuple[str, list[dict[str, Any]], list[dict[str, Any]]] | None
            ) = None
            for call in reply_calls:
                from . import preemption

                preemption.checkpoint()
                call_id = str(getattr(call, "id", "") or "")
                name = str(getattr(call, "name", "") or "").strip()
                if name not in declaration:
                    messages.append(
                        ModelMessage(
                            "tool",
                            "call failed: unknown action "
                            f"{name!r}; available actions: "
                            + ", ".join(declaration.names),
                            tool_call_id=call_id,
                        )
                    )
                    continue
                if name == questions.QUESTION_CAPABILITY:
                    requests, error = questions.read_call(call)
                    if error:
                        messages.append(
                            ModelMessage(
                                "tool", error, tool_call_id=call_id
                            )
                        )
                        continue
                    repeated = questions.repeated_request(
                        requests, asked_before
                    )
                    if repeated is not None:
                        messages.append(
                            ModelMessage(
                                "tool",
                                "call failed: that question is already "
                                "answered by the owner; the recorded answer "
                                "is binding. Do not ask it again.\n"
                                + questions.decision_json(repeated),
                                tool_call_id=call_id,
                            )
                        )
                        continue
                    try:
                        recorded = questions.record(
                            layout,
                            questions.PLANNER,
                            requests,
                            session=goal,
                        )
                    except questions.QuestionError as exc:
                        messages.append(
                            ModelMessage(
                                "tool", f"call failed: {exc}",
                                tool_call_id=call_id,
                            )
                        )
                        continue
                    asked_records.extend(recorded)
                    messages.append(
                        ModelMessage(
                            "tool",
                            questions.action_result(recorded),
                            tool_call_id=call_id,
                        )
                    )
                    continue
                arguments, argument_error = _tool_arguments(call)
                if argument_error:
                    messages.append(
                        ModelMessage(
                            "tool", f"call failed: {argument_error}",
                            tool_call_id=call_id,
                        )
                    )
                    continue
                assert arguments is not None
                if name == "context_page":
                    messages.append(
                        ModelMessage(
                            "tool",
                            read_page(
                                observations,
                                arguments.get("key"),
                                arguments.get("page"),
                                label="observation",
                            ),
                            tool_call_id=call_id,
                        )
                    )
                    continue
                if name in RESEARCH_ACTIONS:
                    research = provider_for(
                        settings,
                        project_model_name(layout.control),
                        model_client,
                    )
                    try:
                        observation = execute_repo_action(
                            layout,
                            repos,
                            {"action": name, **arguments},
                            research,
                            actor="planner",
                            stage="planning",
                            work="release",
                            work_id=release_id,
                            title=plan_goal,
                        )
                    except RepoActionError as exc:
                        observation = f"error: {exc}"
                    delivered_observation = (
                        observations.store(f"{name} observation", observation)
                        if name in {"list_files", "search_files"}
                        else observation
                    )
                    messages.append(
                        ModelMessage(
                            "tool",
                            delivered_observation,
                            tool_call_id=call_id,
                        )
                    )
                    continue
                try:
                    chosen_plan = _parse_plan(
                        json.dumps(arguments, ensure_ascii=False),
                        known,
                        default_repo,
                        max_tasks,
                    )
                except PlanningError as exc:
                    messages.append(
                        ModelMessage(
                            "tool",
                            "call failed: the plan is invalid: "
                            f"{exc}. Existing repositories are context: do "
                            "not list one in repositories; use its id in a "
                            "task.",
                            tool_call_id=call_id,
                        )
                    )
                    continue
                messages.append(
                    ModelMessage(
                        "tool",
                        "plan recorded",
                        tool_call_id=call_id,
                    )
                )
            if asked_records:
                questions.deliver(layout, delivered)
                log(
                    f"[plan] {project['id']}: question asked: "
                    f"{asked_records[0].prompt}"
                )
                return _paused_plan(
                    goal,
                    release_id,
                    asked_records,
                    "the plan waits for the owner's decision: "
                    + asked_records[0].prompt,
                    sizing,
                    sizing_statement,
                )
            if chosen_plan is not None:
                parsed = chosen_plan
                break
            continue
        page_before = conversation_store.page_request(raw)
        if page_before is not None:
            messages.append(ModelMessage("assistant", raw.strip()))
            messages.append(
                ModelMessage(
                    "user",
                    "Earlier conversation:\n"
                    + conversation_store.page_reply(layout, page_before)
                    + (
                        "\n\nReply with another page request or call the "
                        "declared produce_plan action."
                        if native
                        else "\n\nReply with another page request or the "
                        "final plan JSON object."
                    ),
                )
            )
            continue
        if native:
            objects = json_objects(raw)
            if looks_like_tool_markup(raw):
                correction = TOOL_MARKUP_INSTRUCTION
            elif any(
                questions.has_question_request(item) for item in objects
            ):
                correction = (
                    "That reply carried a question as text, but the "
                    "owner-question action is declared natively. Call that "
                    "action now instead of writing the question as text."
                )
            else:
                correction = (
                    "That reply carried no declared planner action. Call the "
                    "produce_plan action with the complete plan, a declared "
                    "research action, or the declared owner-question action "
                    "when the owner must decide an ambiguity."
                )
            messages.append(ModelMessage("assistant", raw.strip()))
            messages.append(ModelMessage("user", correction))
            continue
        objects = json_objects(raw)
        page_requests = [
            item
            for item in objects
            if str(item.get("action", "")) == "context_page"
        ]
        actions = [
            item
            for item in objects
            if str(item.get("action", "")) in RESEARCH_ACTIONS
        ]
        finals = [
            item
            for item in objects
            if str(item.get("action", "")) not in RESEARCH_ACTIONS
            and str(item.get("action", "")) != "context_page"
        ]
        observation_texts: list[str] = []
        for request in page_requests:
            observation_texts.append(
                read_page(
                    observations,
                    request.get("key"),
                    request.get("page"),
                    label="observation",
                )
            )
        research = provider_for(
            settings, project_model_name(layout.control), model_client
        )
        for action_data in actions:
            from . import preemption

            preemption.checkpoint()
            try:
                observation = execute_repo_action(
                    layout,
                    repos,
                    action_data,
                    research,
                    actor="planner",
                    stage="planning",
                    work="release",
                    work_id=release_id,
                    title=plan_goal,
                )
            except RepoActionError as exc:
                observation = f"error: {exc}"
            if str(action_data.get("action")) in {"list_files", "search_files"}:
                observation_texts.append(
                    observations.store(
                        f"{action_data.get('action')} observation", observation
                    )
                )
            else:
                observation_texts.append(observation)
        if observation_texts:
            messages.append(ModelMessage("assistant", raw.strip()))
            messages.append(
                ModelMessage(
                    "user",
                    "Observations:\n"
                    + "\n\n".join(observation_texts)
                    + "\n\nReply with another action or the final plan "
                    "JSON object.",
                )
            )
        if finals:
            final = finals[-1]
            if questions.has_question_request(final):
                if native:
                    messages.append(ModelMessage("assistant", raw.strip()))
                    messages.append(
                        ModelMessage(
                            "user",
                            "That reply carried a question as text, but the "
                            "owner-question action is declared natively. Call "
                            "that action now instead of writing the question "
                            "as text.",
                        )
                    )
                    continue
                try:
                    requests = questions.requests_from_answer(final)
                except questions.QuestionError as exc:
                    messages.append(ModelMessage("assistant", raw.strip()))
                    messages.append(
                        ModelMessage(
                            "user",
                            "A question to the owner needs at least one "
                            "concrete ready-made option. Return the question "
                            'with "options" as a list of at least two '
                            "ready-made answers, and no plan.\n"
                            + str(exc),
                        )
                    )
                    continue
                already = questions.repeated_request(requests, asked_before)
                if already is not None:
                    messages.append(ModelMessage("assistant", raw.strip()))
                    messages.append(
                        ModelMessage(
                            "user",
                            "That question is already answered by the owner; "
                            "the recorded answer is binding. Do not ask it "
                            "again; produce the plan JSON using the owner's "
                            "recorded answer.\n"
                            + questions.decision_json(already),
                        )
                    )
                    continue
                try:
                    records = questions.record(
                        layout,
                        questions.PLANNER,
                        requests,
                        session=goal,
                    )
                except questions.QuestionError as exc:
                    messages.append(ModelMessage("assistant", raw.strip()))
                    messages.append(
                        ModelMessage(
                            "user",
                            "A question to the owner needs at least one "
                            "concrete ready-made option. Return the question "
                            'with "options" as a list of at least two '
                            "ready-made answers, and no plan.\n"
                            + str(exc),
                        )
                    )
                    continue
                questions.deliver(layout, delivered)
                log(
                    f"[plan] {project['id']}: question asked: "
                    f"{records[0].prompt}"
                )
                return _paused_plan(
                    goal,
                    release_id,
                    records,
                    "the plan waits for the owner's decision: "
                    + records[0].prompt,
                    sizing,
                    sizing_statement,
                )
            try:
                parsed = _parse_plan(
                    json.dumps(final), known, default_repo, max_tasks
                )
                break
            except PlanningError as exc:
                if not observation_texts:
                    messages.append(
                        ModelMessage("assistant", raw.strip())
                    )
                messages.append(
                    ModelMessage(
                        "user",
                        f"The plan is invalid: {exc}. Return a "
                        "corrected, complete JSON plan object with notes "
                        "and tasks. Existing repositories are context: do "
                        "not list one in repositories; use its id in a "
                        "task. Do not use tool-call markup, XML, "
                        "provider-specific function calls or prose.",
                    )
                )
                continue
        if not actions and not page_requests:
            messages.append(ModelMessage("assistant", raw.strip()))
            messages.append(
                ModelMessage(
                    "user",
                    "Return exactly one JSON plan object with notes and "
                    "tasks. Do not use tool-call markup, XML, "
                    "provider-specific function calls or prose.",
                )
            )
            continue
    if parsed is None:
        raise PlanningError("the planner did not return a plan")
    questions.deliver(layout, delivered)
    notes, items, repositories = parsed
    if not e2e_enabled(layout.control):
        notes += (
            "\n\n## E2E disabled\n\nThe project setting disables real "
            "end-to-end verification; the e2e step is skipped and the "
            "process works without it."
        )
    if intent_note:
        notes = intent_note + notes
    blockers: list[str] = list(early_blockers)
    global_blocked = bool(early_blockers)
    if early_deferred:
        notes = notes + "\n\n## Integration deferred\n\n" + early_deferred
    for blocker in early_blockers:
        notes = notes + "\n\n## Blocked\n\n" + blocker
    deferred = integration_warning(layout, environment, repositories)
    if deferred and deferred != early_deferred:
        notes = notes + "\n\n## Integration deferred\n\n" + deferred
        log(f"[plan] {project['id']}: {deferred}")
    plan_id = _plan_id(plan_goal)
    task_language = "en"

    if dry_run:
        preview: list[dict[str, Any]] = []
        for index, item in enumerate(items):
            try:
                spec = _spec_call(specs.write_task_spec,
                    settings, layout, plan_goal, notes, item, model_client, log
                )
                spec = _dependency_call(
                    layout, item, spec, model_client, log
                )
            except specs.SpecQuestion as exc:
                questions.deliver(layout, delivered)
                return _paused_plan(
                    goal,
                    release_id,
                    exc.questions,
                    "the plan waits for the owner's decision: "
                    + exc.questions[0].prompt,
                    sizing,
                    sizing_statement,
                )
            except PlanningError as exc:
                blocked = _blocked_spec(item, exc)
                blocked["blocked"] = str(exc)
                preview.append(blocked)
                global_blocked = True
                blockers.append(f"task {item.get('title')}: {exc}")
                continue
            preview.append(dict(spec))
        if blockers or global_blocked:
            try:
                review = _spec_call(specs.review_release,
                    layout, plan_goal, notes, preview, model_client, log
                )
            except Exception as exc:  # noqa: BLE001 - the plan stays blocked
                review = None
                blockers.append(
                    f"the release requirements review failed: {exc}"
                )
            coverage_artifact = (
                _write_coverage(layout, release_id, plan_goal, review)
                if review is not None
                else ""
            )
            notes = notes + "\n\n## Release review\n\n" + (
                review.to_markdown() if review is not None
                else "The review could not run; the plan stays blocked."
            )
            if review is not None and not review.sufficient:
                details = "; ".join(
                    f"task {item.get('task')} [{item.get('kind')}]: "
                    f"{item.get('issue')}"
                    for item in review.findings
                ) or "no findings"
                blockers.append(
                    "the release requirements review found defects: " + details
                )
            return PlanResult(
                plan_id=plan_id,
                goal=goal,
                notes=notes,
                tasks=preview,
                repositories=repositories,
                release_id=release_id,
                dry_run=True,
                blocked=True,
                blockers=blockers,
                coverage=list(review.coverage) if review is not None else [],
                coverage_artifact=coverage_artifact,
                sizing=sizing,
                sizing_statement=sizing_statement,
            )
        review = _spec_call(specs.review_release,
            layout, plan_goal, notes, preview, model_client, log
        )
        coverage_artifact = _write_coverage(
            layout, release_id, plan_goal, review
        )
        notes = notes + "\n\n## Release review\n\n" + review.to_markdown()
        if not review.sufficient:
            details = "; ".join(
                f"task {item.get('task')} [{item.get('kind')}]: "
                f"{item.get('issue')}"
                for item in review.findings
            ) or "no findings"
            blockers.append(
                "the release requirements review found defects: " + details
            )
            global_blocked = True
        return PlanResult(
            plan_id=plan_id,
            goal=goal,
            notes=notes,
            tasks=preview,
            repositories=repositories,
            release_id=release_id,
            dry_run=True,
            coverage=list(review.coverage),
            coverage_artifact=coverage_artifact,
            blocked=bool(blockers) or global_blocked,
            blockers=blockers,
            sizing=sizing,
            sizing_statement=sizing_statement,
        )

    if not global_blocked:
        try:
            _apply_repositories(
                settings, ledger, project, repositories, client
            )
        except PlanningError as exc:
            global_blocked = True
            blockers.append(str(exc))
            notes = notes + "\n\n## Blocked\n\n" + str(exc)
            log(f"[plan] {project['id']}: {exc}")
    applied = {
        str(entry["id"]) for entry in manifest_entries(layout)
    }
    task_specs: list[dict[str, Any]] = []
    open_questions: list[Any] = []
    blocked_tasks: set[int] = set()
    review = None
    product_question = ""
    integrated = False
    rewrite_all = True
    while True:
        problem = integration_problem(layout, environment, repositories)
        if problem and not integrated:
            notes = notes + "\n\n## Integration work\n\n" + problem
            log(f"[plan] {project['id']}: {problem}")
            items = [
                _integration_intent(problem, [*repos, *repositories])
            ] + items
            integrated = True
        if rewrite_all:
            task_specs = []
            blocked_tasks = set()
        for index, item in enumerate(items if rewrite_all else []):
            log(f"[spec] task {index + 1}/{len(items)}: writing")
            try:
                spec = _spec_call(specs.write_task_spec,
                    settings, layout, plan_goal, notes, item, model_client, log
                )
                spec = _dependency_call(
                    layout, item, spec, model_client, log
                )
            except specs.SpecQuestion as exc:
                questions.deliver(layout, delivered)
                log(
                    f"[plan] {project['id']}: question asked: "
                    f"{exc.questions[0].prompt}"
                )
                return _paused_plan(
                    goal,
                    release_id,
                    exc.questions,
                    "the plan waits for the owner's decision: "
                    + exc.questions[0].prompt,
                    sizing,
                    sizing_statement,
                )
            except dependencies.DependencyBlocked as exc:
                decision, controller_error = _dependency_decision(
                    settings,
                    ledger,
                    project,
                    layout,
                    item,
                    spec,
                    exc,
                    model_client,
                    log,
                )
                if (
                    decision is not None
                    and decision.operation == "respec"
                ):
                    guidance = str(
                        decision.reason
                        or decision.summary
                        or decision.question
                        or ""
                    ).strip()
                    issue = (
                        f"{exc}\n\n{guidance}" if guidance else str(exc)
                    )
                    issue += (
                        "\n\nA reference product whose behaviour is copied "
                        "is not an external dependency: if the rejected item "
                        "is one, remove it from external_dependencies and "
                        "establish the behaviour from what you know or from "
                        "research, asking the owner only when neither gives "
                        "any information."
                    )
                    try:
                        revised = _spec_call(specs.write_task_spec,
                            settings,
                            layout,
                            plan_goal,
                            notes,
                            item,
                            model_client,
                            log,
                            review_issue=issue,
                            current_spec=specs.spec_text(spec),
                        )
                        spec = revised
                        revised = _dependency_call(
                            layout, item, revised, model_client, log
                        )
                    except specs.SpecQuestion as question_exc:
                        questions.deliver(layout, delivered)
                        return _paused_plan(
                            goal,
                            release_id,
                            question_exc.questions,
                            "the plan waits for the owner's decision: "
                            + question_exc.questions[0].prompt,
                            sizing,
                            sizing_statement,
                        )
                    except (
                        PlanningError,
                        dependencies.DependencyBlocked,
                    ) as retry_exc:
                        exc = retry_exc
                    else:
                        task_specs.append(revised)
                        continue
                question = ""
                if decision is not None and decision.operation == "ask_user":
                    question = str(
                        decision.question
                        or decision.reason
                        or exc
                    ).strip()
                    justification = str(decision.reason or "").strip()
                    if justification and justification not in question:
                        question = (
                            f"{question}\n\nResearch: {justification}"
                        )
                    detail = "needs the owner: " + question
                elif decision is not None:
                    detail = str(
                        decision.reason or decision.summary or exc
                    )
                else:
                    detail = (
                        "the controlling agent stopped: the model "
                        f"request failed ({controller_error}); "
                        "try again later"
                    )
                blockers.append(f"task {item.get('title')}: {detail}")
                blocked_tasks.add(index)
                blocked = _blocked_spec(item, exc, question=question)
                blocked["blocked"] = detail
                task_specs.append(blocked)
                notes = (
                    notes
                    + "\n\n## Blocked task\n\n"
                    + f"{item.get('title')}: {detail}"
                )
                log(f"[plan] {project['id']}: task blocked: {detail}")
                continue
            except PlanningError as exc:
                blockers.append(f"task {item.get('title')}: {exc}")
                blocked_tasks.add(index)
                blocked = _blocked_spec(item, exc)
                blocked["blocked"] = str(exc)
                task_specs.append(blocked)
                notes = (
                    notes
                    + "\n\n## Blocked task\n\n"
                    + f"{item.get('title')}: {exc}"
                )
                log(f"[plan] {project['id']}: task blocked: {exc}")
                continue
            task_specs.append(spec)
        try:
            review = _spec_call(
                specs.review_release,
                layout,
                plan_goal,
                notes,
                task_specs,
                model_client,
                log,
            )
        except Exception as exc:  # noqa: BLE001 - the plan stays blocked
            review = None
            blockers.append(
                f"the release requirements review failed: {exc}"
            )
            global_blocked = True
        coverage_artifact = (
            _write_coverage(layout, release_id, plan_goal, review)
            if review is not None
            else ""
        )
        open_questions = list(
            dict.fromkeys(
                str(item).strip()
                for spec in task_specs
                for item in (spec.get("open_questions") or [])
                if str(item).strip()
            )
        )
        if open_questions and not blockers:
            blockers.append(
                "needs the owner: "
                f"{len(open_questions)} open question(s)"
            )
            global_blocked = True
        if blockers or global_blocked or blocked_tasks:
            break
        if review is None or review.sufficient:
            break
        details = "; ".join(
            f"task {item.get('task')} [{item.get('kind')}]: "
            f"{item.get('issue')}"
            for item in review.findings
        ) or "no findings"
        notes = notes + "\n\n## Release review findings\n\n" + details
        messages.append(
            ModelMessage(
                "assistant",
                json.dumps(
                    {
                        "notes": notes,
                        "repositories": repositories,
                        "tasks": [
                            {
                                "title": item["title"],
                                "summary": item.get("summary") or "",
                                "repo_id": item["repo_id"],
                            }
                            for item in items
                        ],
                    },
                    ensure_ascii=False,
                ),
            )
        )
        messages.append(
            ModelMessage(
                "user",
                _correction_message(details, native),
            )
        )
        def correction_from_call(
            name: str, arguments: Mapping[str, Any]
        ) -> tuple[dict[str, Any] | None, str]:
            data = dict(arguments)
            if name == CORRECTION_REVISE:
                data.pop("plan_decision", None)
            data["plan_decision"] = name
            return _correction_payload(
                data,
                items,
                known,
                applied,
                default_repo,
                max_tasks,
                asked_before,
            )

        def correction_from_text(
            raw: str,
        ) -> tuple[dict[str, Any] | None, str]:
            objects = json_objects(raw)
            candidate = objects[-1] if objects else None
            if not isinstance(candidate, Mapping) or "action" in candidate:
                return None, "release review correction returned no decision"
            return _correction_payload(
                candidate,
                items,
                known,
                applied,
                default_repo,
                max_tasks,
                asked_before,
            )

        correction_client = _GateClient(
            model_client,
            lambda: activity.action(
                layout,
                actor="planner",
                stage="planning",
                action="correct the release plan after the requirements review",
                target=plan_goal,
                work="release",
                work_id=release_id,
                title=plan_goal,
            ),
        )
        def correction_dispatch(
            name: str, arguments: Mapping[str, Any]
        ) -> str:
            if name == "context_page":
                return read_page(
                    ContextWindow([]),
                    arguments.get("key"),
                    arguments.get("page"),
                )
            return "call failed: action is not executable in this stage"

        try:
            data = run_decision(
                correction_client,
                messages,
                planner_correction_declaration(),
                DecisionRule(
                    from_call=correction_from_call,
                    from_text=correction_from_text,
                ),
                correction_dispatch,
                model=project_model_name(layout.control),
            )
        except ModelError as exc:
            blockers.append(f"release review correction failed: {exc}")
            global_blocked = True
            break
        product_question = str(
            data.get("product_question") or ""
        ).strip()
        try:
            product_options = questions.option_items(
                data.get("product_options") or []
            )
        except questions.QuestionError:
            product_options = []
        product_multi_select = bool(data.get("product_multi_select"))
        product_justification = str(
            data.get("product_justification") or ""
        ).strip()
        decision = str(
            data.get("plan_decision") or ""
        ).strip().lower()
        if decision == CORRECTION_ASK or product_question:
            break
        if decision == "respec":
            entries = data.get("respec")
            if not isinstance(entries, list) or not entries:
                blockers.append(
                    "the release review correction returned no respec "
                    "changes"
                )
                global_blocked = True
                break
            changes: list[tuple[int, str]] = []
            try:
                for entry in entries:
                    if not isinstance(entry, Mapping):
                        raise ValueError("a respec entry is not an object")
                    index = int(entry.get("task"))
                    issue = str(entry.get("issue") or "").strip()
                    if index < 0 or index >= len(items):
                        raise ValueError(
                            f"task index {index} is outside the plan"
                        )
                    if not issue:
                        raise ValueError("a respec entry has no issue")
                    changes.append((index, issue))
            except (TypeError, ValueError) as exc:
                blockers.append(f"the respec correction is invalid: {exc}")
                global_blocked = True
                break
            try:
                for index, issue in changes:
                    log(f"[spec] task {index + 1}/{len(items)}: respec")
                    revised = _spec_call(
                        specs.write_task_spec,
                        settings,
                        layout,
                        plan_goal,
                        notes,
                        items[index],
                        model_client,
                        log,
                        review_issue=issue,
                        current_spec=specs.spec_text(
                            task_specs[index]
                        ),
                    )
                    revised = _dependency_call(
                        layout, items[index], revised, model_client, log
                    )
                    task_specs[index] = revised
            except specs.SpecQuestion as question_exc:
                questions.deliver(layout, delivered)
                return _paused_plan(
                    goal,
                    release_id,
                    question_exc.questions,
                    "the plan waits for the owner's decision: "
                    + question_exc.questions[0].prompt,
                    sizing,
                    sizing_statement,
                )
            except (
                PlanningError,
                dependencies.DependencyBlocked,
            ) as exc:
                blockers.append(f"the respec correction failed: {exc}")
                global_blocked = True
                break
            rewrite_all = False
            continue
        if decision != "revise":
            blockers.append(
                "the planner returned an unknown release review decision: "
                + repr(decision)
            )
            global_blocked = True
            break
        try:
            notes, items, repositories = _parse_plan(
                json.dumps(data, ensure_ascii=False),
                [*known, *sorted(applied - set(known))],
                default_repo,
                max_tasks,
                allow_existing=True,
            )
        except PlanningError as exc:
            blockers.append(f"plan revision invalid: {exc}")
            global_blocked = True
            break
        try:
            _apply_repositories(
                settings,
                ledger,
                project,
                [
                    entry
                    for entry in repositories
                    if str(entry["id"]) not in applied
                ],
                client=client,
            )
        except PlanningError as exc:
            global_blocked = True
            blockers.append(str(exc))
            notes = notes + "\n\n## Blocked\n\n" + str(exc)
            break
        applied.update(str(entry["id"]) for entry in repositories)
        rewrite_all = True
    if product_question:
        record = questions.ask(
            layout,
            questions.PLANNER,
            product_question,
            product_options,
            multi_select=product_multi_select,
            session=goal,
        )
        questions.deliver(layout, delivered)
        log("[plan] product decision required: " + product_question)
        return _paused_plan(
            goal,
            release_id,
            [record],
            "the plan needs a product decision: " + product_question,
            sizing,
            sizing_statement,
            product_justification,
        )
    if review is not None and not review.sufficient and not global_blocked:
        details = "; ".join(
            f"task {item.get('task')} [{item.get('kind')}]: "
            f"{item.get('issue')}"
            for item in review.findings
        ) or "no findings"
        blockers.append(
            "the release requirements review found defects: " + details
        )
        global_blocked = True
        notes = notes + "\n\n## Release review findings\n\n" + details
    if review is not None:
        notes = notes + "\n\n## Release review\n\n" + review.to_markdown()
    else:
        notes = (
            notes
            + "\n\n## Release review\n\n"
            + "Skipped: the plan has blocked tasks that need a decision."
        )

    used: set[str] = set()
    ids: list[str] = []
    for item in items:
        candidate = tasks.new_task_id(str(item["title"]))
        suffix = 2
        while candidate in used or tasks.task_path(
            layout, candidate
        ).exists():
            candidate = (
                f"{tasks.new_task_id(str(item['title']))}-{suffix}"
            )
            suffix += 1
        used.add(candidate)
        ids.append(candidate)

    created: list[dict[str, Any]] = []
    task_records: list[dict[str, Any]] = []
    for index, (item, spec) in enumerate(zip(items, task_specs)):
        spec_ref = specs.spec_path(ids[index])
        task = tasks.create_task(
            layout,
            str(item["title"]),
            [],
            [],
            work_packages=list(spec.get("work_packages") or []),
            repo_id=str(item["repo_id"]),
            plan_id=plan_id,
            plan_goal=plan_goal,
            order=index + 1,
            language=task_language,
            spec=spec_ref,
            external_dependencies=list(
                spec.get("external_dependencies") or []
            ),
            e2e=list(spec.get("e2e") or []),
            task_id=ids[index],
            release_id=release_id,
            release_class=release_class,
            summary=str(item.get("summary") or ""),
        )
        activity.step(
            layout,
            actor=activity.ACTOR_RUNTIME,
            stage="planning",
            action="queue the planned task",
            target=str(item["title"]),
            work="task",
            work_id=ids[index],
            title=str(item["title"]),
        )
        blocked_reason = str(spec.get("blocked") or "")
        if not blocked_reason and global_blocked:
            blocked_reason = (
                "; ".join(blockers) or "the plan needs a decision"
            )
        if blocked_reason:
            # A note about the plan is not a hold on the task. Work is not
            # parked behind an unresolved marker: the task runs and the
            # controlling agent decides from the real attempt.
            task = tasks.update_task(
                layout,
                ids[index],
                result={
                    "summary": "plan note: " + blocked_reason,
                    "plan_note": blocked_reason,
                },
            )
        write_text(
            layout.artifact(spec_ref),
            specs.render_spec(
                spec,
                ids[index],
                plan_id,
                str(item["repo_id"]),
            ),
        )
        created.append(
            {
                **item,
                **spec,
                "task_id": ids[index],
                "spec": spec_ref,
                "blocked": blocked_reason,
            }
        )
        task_records.append(task)
    path = layout.artifact(f"docs/program/plans/{plan_id}.md")
    task_lines = "\n".join(
        f"{index}. `{item['task_id']}` {item['title']}\n"
        f"   - repo: {item['repo_id'] or '(sole)'}\n"
        f"   - spec: `{item['spec']}`\n"
        f"   - summary: {item.get('summary') or '—'}\n"
        + (
            f"\n   - blocked: {item['blocked']}"
            if item.get("blocked")
            else ""
        )
        for index, item in enumerate(created, 1)
    )
    repo_lines = (
        "\n".join(
            f"- `{item['id']}` — "
            f"{'create' if item.get('create') else 'add'}, "
            f"{item.get('role', 'application')}, "
            f"depends on: {', '.join(item.get('depends_on') or []) or 'none'}"
            for item in repositories
        )
        or "- none"
    )
    scope_lines = ""
    if scope:
        release = scope["release"]
        scope_lines = (
            f"- Release: {release['position']} of {release['count']} — "
            f"{release['title']}\n"
            f"- Release scope: {release['functionality'] or '—'}\n"
        )
    write_text(
        path,
        f"""# Plan: {plan_goal}

- Plan: `{plan_id}`
- Project: `{project['id']}`
- Created: {_now()}
- Tasks: {len(created)}
{scope_lines}
## Notes

{notes or '—'}

## Repositories

{repo_lines}

## Backlog

{task_lines}
""",
    )
    tasks.commit_task(layout, ids[-1], f"Plan {plan_id}")
    plan_release(
        layout,
        project,
        release_id,
        title=plan_goal,
        request=goal,
        release_class=release_class,
        task_items=task_records,
        plan_id=plan_id,
        ledger=ledger,
        settings=settings,
        scope=scope,
    )
    activity.step(
        layout,
        actor=activity.ACTOR_RUNTIME,
        stage="planning",
        action="record the release plan",
        target=plan_goal,
        work="release",
        work_id=release_id,
        title=plan_goal,
    )
    ledger.append_event(
        str(project["id"]),
        "plan",
        status="completed",
        idempotency_key=f"{project['id']}:plan:{plan_id}",
        artifact_refs=[layout.control_ref(path)],
        payload={
            "goal": goal,
            "tasks": ids,
            "plan": plan_id,
            "usage": {
                "model_calls": usage.calls,
                "input_tokens": usage.input_tokens,
                "output_tokens": usage.output_tokens,
            },
        },
        generation=ledger.current_generation(str(project["id"])),
    )
    log(
        f"[plan] {project['id']}: {len(created)} task(s) recorded"
        + ("; plan blocked" if blockers else " and queued")
    )
    return PlanResult(
        plan_id=plan_id,
        goal=goal,
        notes=notes,
        tasks=created,
        repositories=repositories,
        artifact=layout.control_ref(path),
        release_id=release_id,
        blocked=bool(blockers),
        blockers=blockers,
        questions=open_questions,
        sizing=sizing,
        sizing_statement=sizing_statement,
    )
