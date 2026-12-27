"""Formal task specifications and the release requirements gate.

The planner decomposes a milestone into task intents. A separate requirements
writer turns each intent into a formal specification document; a release gate
then judges the complete set against the original problem, the recorded user
decisions and each other. The specification is the artifact the coding agent,
QA and the independent reviewer work from; the task record is an index.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Callable, Mapping, Sequence

from . import (
    activity,
    questions as question_store,
    requirements as requirements_doc,
)
from .artifacts import write_text
from .context_window import (
    CONTEXT_ACTION,
    ContextWindow,
    Item,
    read_page,
)
from .instructions import instruction_context
from .layout import ProjectLayout
from .model_output import json_objects, looks_like_tool_markup
from .model import (
    ModelClient,
    ModelError,
    ModelMessage,
    project_model_name,
)
from .native_tools import (
    Action,
    ActionDeclaration,
    DecisionRule,
    NATIVE_TOOL_INSTRUCTION,
    TOOL_MARKUP_INSTRUCTION,
    context_page_action,
    run_decision,
)
from .program_manifest import entries as manifest_entries
from .repo_tools import RESEARCH_ACTIONS, RepoActionError, execute_repo_action
from .web_tools import provider_for
from .runtime_model import (
    IMPLEMENTATION_FIELDS,
    IMPLEMENTATION_PATTERNS,
    process_model,
    requirement_problems as implementation_problems,
)

MAX_WORK_PACKAGE_ACCEPTANCE = 4
SPEC_KEYS = {
    "problem",
    "outcome",
    "scope",
    "non_goals",
    "requirements",
    "acceptance",
    "constraints",
    "external_dependencies",
    "e2e",
}
SPEC_DIR = "docs/program/specs"
RELEASE_REVIEW_CAPABILITY = "submit_release_review"
CANCEL_MARKER = "<!-- forgel:cancelled -->"
CANCEL_NOTE = (
    f"{CANCEL_MARKER}\n"
    "\n"
    "> **Cancelled.** This task was cancelled. The runtime does not accept "
    "this requirements document for work.\n"
)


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


def requirements_writer_declaration() -> ActionDeclaration:
    """The actions the requirements writer may take in its stage.

    Inspecting the project repositories, researching the public web and
    asking the owner a decision question; the final specification is the
    model's plain final answer and no action of another role's stage is
    offered.
    """

    actions = [
        Action(name, description, properties, required)
        for name, (description, properties, required) in (
            _RESEARCH_ACTION_SPECS.items()
        )
    ]
    actions.append(context_page_action())
    return question_store.declaration(
        question_store.REQUIREMENTS_WRITER, actions
    )


def release_review_declaration() -> ActionDeclaration:
    """The actions the release requirements gate may take in its stage.

    Reading a page of the paged context and submitting the final review;
    no action of another role's stage is offered.
    """

    return ActionDeclaration(
        [
            Action(
                "context_page",
                "Read one page of a paged context item when the first page "
                "is not enough.",
                {
                    "key": _text_schema(
                        "Context item key from the manifest."
                    ),
                    "page": _integer_schema("1-based page number."),
                },
                ["key", "page"],
            ),
            Action(
                RELEASE_REVIEW_CAPABILITY,
                "Submit the final release requirements review: whether the "
                "set is sufficient, the concrete findings and the coverage "
                "rows.",
                {
                    "sufficient": {
                        "type": "boolean",
                        "description": (
                            "True only when the set is sound to start and "
                            "no finding exists."
                        ),
                    },
                    "findings": {
                        "type": "array",
                        "description": "Concrete defects in the set.",
                        "items": {
                            "type": "object",
                            "properties": {
                                "task": {
                                    "type": "integer",
                                    "description": (
                                        "Task index, or -1 for a set-level "
                                        "finding."
                                    ),
                                },
                                "kind": _text_schema(
                                    "contradiction | coverage | completeness "
                                    "| defect | language | open_question"
                                ),
                                "issue": _text_schema(
                                    "The concrete conflicting statements or "
                                    "missing outcome."
                                ),
                            },
                            "required": ["task", "kind", "issue"],
                        },
                    },
                    "coverage": {
                        "type": "array",
                        "description": (
                            "One row per material owner requirement or named "
                            "capability."
                        ),
                        "items": {
                            "type": "object",
                            "properties": {
                                "requirement": _text_schema(
                                    "Owner requirement or named capability."
                                ),
                                "tasks": {
                                    "type": "array",
                                    "items": {"type": "integer"},
                                },
                                "acceptance": {
                                    "type": "array",
                                    "items": {"type": "string"},
                                },
                                "evidence": _text_schema(
                                    "Concrete evidence that verifies the "
                                    "requirement."
                                ),
                            },
                            "required": ["requirement"],
                        },
                    },
                },
                ["sufficient"],
                decision=True,
            ),
        ]
    )


class SpecError(RuntimeError):
    """The requirements writer could not produce a usable specification."""


class SpecQuestion(SpecError):
    """The requirements writer suspended on a recorded owner question."""

    def __init__(self, records: Sequence[question_store.Question]) -> None:
        self.questions = list(records)
        prompt = records[0].prompt if records else "an owner decision"
        super().__init__(
            "the requirements writer waits for the owner's decision: "
            + prompt
        )


@dataclass
class ReleaseReview:
    sufficient: bool
    findings: list[dict[str, Any]] = field(default_factory=list)
    coverage: list[dict[str, Any]] = field(default_factory=list)

    def to_markdown(self) -> str:
        if self.sufficient:
            return (
                "The release review found the set sufficient. "
                f"Covered requirements: {len(self.coverage)}."
            )
        lines = ["The release review found defects in the set:"]
        lines.extend(
            f"- task {item.get('task')} [{item.get('kind')}]: "
            f"{item.get('issue')}"
            for item in self.findings
        )
        return "\n".join(lines)


_SPEC_TEXT_HEADER = """You are Forgel's requirements writer for exactly one
task. The planner has split a milestone into tasks; your job is the formal
specification for one of them.

You may inspect the repository before writing:
{"action": "list_files", "path": ".", "repo_id": "main"}
{"action": "read_file", "path": "relative/path", "repo_id": "main"}
{"action": "web_search", "query": "reference product capabilities"}
{"action": "web_fetch", "url": "https://official-docs.example/page"}
Paths are relative to the repository and may not leave it. Read the code you
depend on instead of assuming it exists; stop once you know enough. A fact
about this repository, the recorded interface or the engine contract is
answered by reading it with list_files/read_file/search_files; it is never
an open question.

Return exactly one JSON object:
"""

_SPEC_NATIVE_HEADER = """You are Forgel's requirements writer for exactly one
task. The planner has split a milestone into tasks; your job is the formal
specification for one of them.

The actions allowed at this stage are declared natively: inspecting the
repository, researching the public web and asking the owner a decision
question are done only by calling the provided tools; never write an action
or a question as text and never emit tool-call markup. Paths are relative to
the repository and may not leave it. Read the code you depend on instead of
assuming it exists; stop once you know enough. A fact about this repository,
the recorded interface or the engine contract is answered by reading it with
the declared research actions; it is never an open question.

When the research is done, state the final specification as your plain final
answer. The specification carries these fields:
"""

_SPEC_FIELDS_AND_RULES = """{
  "problem": "what problem this task solves",
  "outcome": "what is true when the task is done",
  "product_intent": "the product intent this task serves, when stated",
  "user_experience": "how the user experiences this task's result, when stated",
  "scope": ["in scope"],
  "non_goals": ["explicitly out of scope"],
  "requirements": ["explicit, testable requirement"],
  "acceptance": ["observable acceptance criterion"],
  "constraints": ["constraint"],
  "e2e": [
    {"command": "exact program e2e command from the contract",
     "scenarios": ["only the named scenarios this task affects"]}
  ],
  "assumptions": ["what you assumed where the intent was silent"],
  "external_dependencies": [
    {"name": "service, tool or format",
     "interface": "how the task uses it",
     "docs": "path, URL or excerpt source, or empty"}
  ],
  "risks": ["what could make this task fail or miss the goal"],
  "goals": ["outcome this task must achieve"],
  "user_decisions": [
    {"decision": "binding product decision", "source": "where it was recorded"}
  ],
  "user_stories": ["as a ... I want ... so that ..."],
  "open_questions": ["a product decision only the owner can make, asked only after research gave no answer; each entry states the question, the research performed (which actions, sources or queries and what they returned) and why that result is insufficient; for a reference product ask the owner to describe the expected behaviour, never for documentation; a research gap, a dependency or engine fact, an interface detail, or a behaviour this specification can decide is never an open question"],
  "related_documents": ["path"],
  "revision_history": ["version and what changed"]
}

Rules:
- Requirements must be explicit and testable; acceptance must say how the
  result is judged. Do not add features beyond the intent, and do not
  prescribe an implementation file list: state the required behavior, the
  developer chooses the files.
- The real conversation history and the recorded request are in the prompt.
  The recorded request is a semantic paraphrase of the conversation. Every
  material requirement and named capability the conversation states must
  appear in requirements or acceptance, or be explicitly excluded by the
  owner in the request's non-goals. Never drop one because the task intent
  does not mention it.
- A reference product is not an external dependency. Reference means copying
  behaviour, not calling a public interface; its documentation may not exist
  and that is normal. Never list a reference product under
  external_dependencies, and never treat missing documentation as a blocker.
- Research before you decide or ask. Use what you already know, the
  repository actions and web_search/web_fetch; record what you relied on in
  assumptions. Ask the owner only when the research gives no answer.
- When the owner names a reference product, the same research order applies.
  The question asks the owner to describe the expected behaviour, never to
  supply documentation: the owner does not own the external product and may
  have none. Never silently substitute a smaller product.
- Research an unfamiliar domain or an external interface before writing
  requirements: use web_search and web_fetch; record the source URLs and the
  capabilities that matter. If the sources cannot be reached, record the gap
  in risks and decide the behaviour.
- Requirements, acceptance, constraints, goals, user stories, risks and open
  questions describe observable product behavior and outcomes only. Never put
  a command (shell, git, package manager), a file path, code, an identifier, a
  tool or provider name, an environment variable, an interface, a contract, an
  endpoint, a request or response format, a schema, a commit/PR/worktree step
  or any other implementation detail into them. Runtime mechanics (git,
  commit, worktree, done report) are never requirements. This is a
  requirements document: the permission to document a stable interface in
  user documentation does not apply. If the intent or the respec issue names
  a command, a file or a runtime step, restate the behavior it must produce.
- Documentation is text and is verified by review. Never require or add a
  test, guard, assertion or automated check that reads a documentation file.
- Acceptance criteria describe observable outcomes. The repository test gate
  and the reviewer judge them; the specification does not carry a test
  command or an automated check.
- Group every requirement and acceptance criterion into cohesive work
  packages. Each package is one related behavior set; every index appears in
  exactly one requirement or acceptance list; a package covers at most four
  acceptance criteria. Do not define a package by file name, path or
  implementation step.
- A respec issue is a binding decision: the rewritten requirements and
  acceptance must remove the option the issue rejected and must not leave a
  product choice open when the acceptance depends on it. Requirements and
  acceptance must be mutually consistent; a requirement that permits an
  option the acceptance forbids is invalid. Decide the remaining details from
  the issue, the task intent and the recorded decisions and write the
  requirement; never use an open question to avoid the decision, and never
  leave the specification waiting for an answer.
- A task created from a release audit gap must deliver the missing behaviour
  and prove it with the evidence the project's own checks produce. A record
  that the behaviour was not observed is never acceptance; never write a
  fallback that lets the task pass without the behaviour.
- Do not default to open questions. Decide every reversible detail yourself,
  record it as an assumption, and write the requirement. An open question is
  reserved for a product decision only the owner can make, and it is asked
  only after research gave no answer. Phrase it plainly with concrete
  options when they exist, and attach the justification: what you did to
  research it, what each action or source returned, and why that result is
  not enough to answer. If the research already answers the question, close
  it with that result and do not ask. A technical gap goes to risks and is
  never asked of the owner.
- Give every acceptance criterion a check. Use a command when the criterion
  can be verified by one; use review only for a subjective criterion. Never
  use a vacuous check.
- The task is one repository change that a coding agent can finish and test
  on its own; the runtime commits it. A requirement must be satisfiable in
  that one repository with that one agent: never require the agent to change,
  run, install or test another repository, to commit, push, tag, publish,
  deploy, or to use an artifact that does not exist yet. State the behavior
  that must hold inside the task repository instead.
- The coding agent changes only this repository. A sibling repository that is
  an integral part of the product may be mounted and launched by the
  environment's end-to-end command; the agent does not modify it. It is not
  an external dependency and never belongs in external_dependencies. Record
  the behavior this task's side of the contract must guarantee.
- Declare "e2e" with only the exact program e2e commands whose behavior this
  task changes or whose scenario it adds, and inside each entry only the named
  scenarios the task touches. A command that declares scenarios must be
  narrowed to them; a command with no declared scenarios is the whole unit.
  A task that does not touch that surface declares an empty list and is proven
  by unit tests only; the release audit runs the full program e2e once. Never
  add an e2e run to this task's own tests and never claim the full program
  e2e here.
- Product decisions recorded in the project's user-decision log are binding.
  Include the decisions relevant to this task under "user_decisions" with
  their IDs and sources; do not re-open them. If the task contradicts a
  recorded decision, say so in risks.
- A recorded user decision that names a scenario is binding. Do not restate
  it as a weaker client-side observable, a manual check by the owner or an
  assumption. If this task cannot exercise the scenario, record the gap
  honestly and state the real verification the owner requires; never drop or
  narrow the decision without an explicit owner decision to change the
  product scope.
- If the intent is ambiguous or cannot achieve the milestone problem, record
  the gap in risks and keep the scope honest; do not invent a solution.
- If the task depends on a genuinely external interface (an external API or
  service outside the product), record the contract the implementation needs,
  derived from its authoritative source. A hand-written stub is not proof of
  the contract.
- End-to-end verification is the real user experience on the full product
  stack. A product with a UI is verified through the real UI: a web product
  in a real browser, a mobile product on an emulator, simulator or real
  device, a desktop product as the real application with its full UI, and an
  interactive console product as a real interactive session.
- User behavior is never replaced by a stub, a fake screen, a recorded
  transcript, simulated input or any path that bypasses the product's own
  UI. Such a test is not end-to-end and never satisfies an acceptance
  criterion.
- Stubs are allowed only for genuinely external calls. A database, cache,
  broker or other service used in the production version is not external, and
  neither is an integral part of the same product from a sibling repository:
  they run locally as part of the end-to-end stack. A fake, mock or stub is
  not proof for them.
- If the product has several independent user surfaces, each surface is
  verified separately with the environment configuration that applies to it:
  its own running services, its own real UI path and its own way of
  exercising the user behavior. One surface's check never stands in for
  another.
- Only a product with no UI at all may omit user-behavior end-to-end
  verification, and even then the real executable is launched with real
  inputs and its real result is checked. A missing real end-to-end check is a
  blocker, never an acceptance criterion.
- A specification is rewritten only for the concrete defect the planner
  reported; keep unrelated scope stable and never treat a preference, a
  simpler path or a wording change as a defect.
- List every external dependency the task touches — a service, tool, binary,
  API, schema or data format from outside this project that the code or its
  tests actually call or consume. A reference product the code only imitates
  is behaviour, not an external dependency, and never belongs in this list.
  The standard library or a package already provided by the project
  environment is not external; use it directly. A sibling repository of the
  same project, a database, cache, broker or other service used in the
  production version is not external and never belongs in this list; it is
  part of the local end-to-end stack. Give the documentation source when one
  exists; leave it empty when none is known. Do not invent the interface; the
  dependency scout investigates it.
- Follow the project and repository instructions in the prompt. Repository
  rules are more specific and take precedence on conflict. Write the
  specification in English, the project artifact language.
"""

SPEC_SYSTEM_PROMPT = (
    _SPEC_TEXT_HEADER
    + _SPEC_FIELDS_AND_RULES
    + "- Return JSON only; no tool-call markup, XML or prose.\n"
)

SPEC_NATIVE_SYSTEM_PROMPT = (
    _SPEC_NATIVE_HEADER
    + _SPEC_FIELDS_AND_RULES
    + "State the final specification as your plain final answer once no "
    "action is needed; never write an action or a question object as text "
    "and never emit tool-call markup.\n"
)


RELEASE_REVIEW_PROMPT = """You are Forgel's release requirements gate. The
planner has split one milestone into tasks, and writers have produced every
task specification. You review the complete set before coding starts.

This is a safety gate, not an improvement pass. Report only a concrete defect
that makes the set unsound to start. Do not report a preference, a wording or
style change, a simpler alternative, missing polish, or an opportunity to make
an already valid plan better.

Follow the project and repository instructions in the prompt. Repository rules
are more specific and take precedence on conflict. Write findings in English,
the project artifact language.

Check the set as a whole:
1. Cross-task contradiction: requirements, acceptance criteria, constraints,
   non-goals or user decisions of different tasks that cannot all hold; two
   tasks owning the same behavior in conflicting ways.
2. Intent alignment: every outcome in the milestone goal, product intent, user
   experience and recorded decisions is covered; every material requirement
   and named capability in the real conversation history is covered by a
   task; no task conflicts with a recorded decision or adds a product choice
   the owner did not ask for. A requirement that a task specification dropped
   because the task intent omitted it is a coverage finding, even when the
   remaining specifications are internally consistent.
   - A recorded user decision that names a scenario is binding on the
     verification. A specification may not replace that scenario with a
     weaker client-side observable, a manual check by the owner or an
     assumption. If the verification cannot exercise it, the only valid
     corrections are the real environment that exercises the scenario or an
     explicit owner decision to narrow the scope; never propose "restate the
     acceptance" or "drop the criterion" as a correction for a conflict with
     a recorded decision.
3. Completeness and integrity: a required behavior no task delivers; an
   assumption or promise no task delivers; a gap between tasks; a task that
   can pass while the goal remains unmet; duplicate or overlapping tasks; an
   impossible task order or repository split.
4. A specification's internal defect: a logical contradiction, an unachievable
   requirement, a security or architectural problem.
5. Process incompatibility: a requirement or acceptance criterion that needs
   another repository, another role's stage, a commit, push, tag, publish or
   deploy, an artifact that does not exist yet, or any implementation detail
   the requirement rules forbid. Such a criterion cannot be satisfied by the
   process; report it as a defect.
6. Decomposition: judge the number of tasks by the volume and cohesion of
   the work, not by the number of files, layers or functions a change
   touches. One fix or one cohesive behaviour is one task even when it spans
   the planner, a runtime operation, a release record, documentation and
   tests; splitting one change into separate planner, record, runtime and
   test tasks is a finding. A complex request — several genuinely independent
   behaviours, surfaces or deliverables, or a milestone — must be split into
   cohesive tasks. A plan that puts a multi-part request into one task is a
   finding: the planner must decompose it.
7. Language: every task title, description, specification, decision,
   assumption and user decision is in English (D-025), the project artifact
   language. A document written in another language is a concrete language
   defect for that task; name the language and quote the first affected text
   so the writer can rewrite it.
8. End-to-end scope: the program e2e commands and their named scenarios are
   declared by the environment contract. A task that changes behaviour covered
   by one of them, or adds a scenario one of them covers, must name exactly
   those commands in its e2e list and, inside each, only the scenarios it
   affects — never the whole command when it declares scenarios, and never a
   command it does not touch. A task that does not touch that surface must
   declare an empty list and is proven by unit tests only. The release audit
   runs the full declared set once, and a task specification never claims to
   replace that run. A declared command must exercise the real product (real
   UI, real terminal, real services); a stub, fake screen, recorded transcript
   or simulated input is not end-to-end. A missing real end-to-end
   verification for the behaviour a declared scenario covers, or one accepted
   as a skip without an explicit owner decision, is a finding.

The owner's whole request history. The context carries every recorded owner
request and the owner's complete conversation as paged items. Compare the plan
with every requirement in them, not only with the latest milestone request: a
requirement the latest request does not repeat is still binding when the owner
recorded it earlier. Read the pages you need before deciding; a plan that drops
such a requirement is a coverage finding.

Ambiguity. When the owner's request has more than one plausible reading, the
plan must resolve it with the owner through a recorded question and the owner's
recorded answer. The context lists every recorded owner question of the project
with the owner's recorded answer, or marks it unanswered or declined. Check
every ambiguity you find in the owner's request against those recorded
questions and answers and against the recorded requests, the decisions and the
conversation, all of them rather than only the first:
- A plan that resolves an ambiguity without a recorded question and a recorded
  owner answer is a defect: reject it with one finding (kind "defect") naming
  the unresolved ambiguity. A planner assumption, a plan note or a summary is
  never the owner's answer.
- A recorded question that shows an ambiguity still unanswered or declined is
  reported as unresolved, with one finding naming the ambiguity; never ignore
  it.
- A plan whose notes resolve an ambiguity by the planner's own assumption is a
  defect and must be rejected; a plan where the ambiguity is still unresolved
  is a defect too.
- A plan every ambiguity of which is backed by a recorded owner answer passes
  the gate on this point.
The planner's choice is never the owner's answer.

Open questions and external dependencies: check both lists in every task.
- An open_question is valid only for a product decision the owner alone can
  make, and only when the specification shows research that tried every
  available means and still gave no answer. The question must carry the
  justification: which actions, sources or queries were used, what each
  returned, and why that result cannot answer it. If the research already
  answers the question, the specification must close it with that result
  instead of asking (kind "open_question"). If not every available research
  action was used, the finding must send it back for the missing research
  first, not to the owner. A missing document alone, a dependency or engine
  fact, an interface detail or an implementation choice is never an open
  question. For a reference product the question asks the owner to describe
  the expected behaviour and never to supply documentation.
- external_dependencies must contain only services, tools, binaries, APIs,
  schemas or data formats the task's code or tests actually call or consume.
  A reference product whose behaviour is copied is not an external
  dependency; a dependency no requirement or check touches is also a
  finding. Missing documentation alone is not a defect.
- For an open-question or dependency finding the issue must state the
  concrete correction: which research to run or which result closes the
  question, which dependency entry to remove, what the question must ask
  instead, or how to restate the affected requirement. The writer must know
  exactly what to redo; a finding without that instruction is not usable.

Every finding must name the task index (use -1 for a set-level finding), the
kind, and the concrete conflicting statements or missing outcome. Do not
rewrite specifications. Do not report a defect you cannot point to in the
provided text.

The context is paged. To read any page, answer only with
{"action": "context_page", "key": "<item key>", "page": <number>}; the runtime
returns that page and asks again.

Coverage: one row per material requirement and per named capability stated in
the real conversation history. List every task index that delivers it, the
acceptance criteria that verify it, and the concrete evidence (a test
command, a QA or review verdict, an artifact). A requirement with no
delivering task, no acceptance or no evidence is a coverage finding;
sufficient=true only when every owner requirement has such a row. Evidence
must be a task, an acceptance check or a review of an automated observation.
"The owner's own use", an assumption, a rationale or a manual confirmation is
not evidence that an automated verification requirement is covered; a row
that relies on one is a coverage finding.

Return exactly one JSON object:
{"sufficient": true | false,
 "findings": [{"task": 0,
               "kind": "contradiction | coverage | completeness | defect | language | open_question",
               "issue": "concrete conflicting statements or missing outcome"}],
 "coverage": [
   {"requirement": "owner requirement or capability",
    "tasks": [0, 2],
    "acceptance": ["the acceptance criterion that verifies it"],
    "evidence": "test command, QA or review verdict, or artifact"}]}

Use sufficient=true only when no finding above exists. Return JSON only.
"""


RELEASE_REVIEW_NATIVE_PROMPT = (
    RELEASE_REVIEW_PROMPT.replace(
        'The context is paged. To read any page, answer only with\n'
        '{"action": "context_page", "key": "<item key>", "page": <number>}; '
        "the runtime\nreturns that page and asks again.",
        "The context is paged. The allowed actions are declared natively: "
        "call the context_page tool to read any page; the runtime returns "
        "that page and asks again. Never write an action as text and never "
        "emit tool-call markup.",
    )
    .replace(
        "Return exactly one JSON object:\n",
        "State the final review by calling the "
        + RELEASE_REVIEW_CAPABILITY
        + " tool with sufficient, findings and coverage. The review carries "
        "these fields:\n",
    )
    .replace(
        "Use sufficient=true only when no finding above exists. Return JSON "
        "only.\n",
        "Use sufficient=true only when no finding above exists. Never write "
        "the review as JSON text and never emit tool-call markup.\n",
    )
)


def _strings(value: Any) -> list[str]:
    if isinstance(value, str):
        value = [value]
    if not isinstance(value, list):
        return []
    return [str(item).strip() for item in value if str(item).strip()]


def _package_indices(
    value: Any, limit: int, label: str
) -> list[int]:
    if value is None:
        return []
    if not isinstance(value, list):
        raise SpecError(f"a work package {label} list must be a list")
    result: list[int] = []
    for item in value:
        if isinstance(item, bool):
            raise SpecError(
                f"a work package {label} index must be an integer"
            )
        if isinstance(item, str):
            text = item.strip()
            if re.fullmatch(r"[0-9]+", text):
                item = int(text)
        elif isinstance(item, float) and item.is_integer():
            item = int(item)
        if not isinstance(item, int):
            raise SpecError(
                f"a work package {label} index must be an integer"
            )
        if item < 0 or item >= limit:
            raise SpecError(
                f"work package {label} index {item} is out of range"
            )
        if item in result:
            raise SpecError(
                f"work package {label} index {item} is repeated"
            )
        result.append(item)
    return result


def _normalize_work_packages(
    raw: Any,
    requirements: Sequence[str],
    acceptance: Sequence[str],
) -> list[dict[str, Any]]:
    items = raw if isinstance(raw, list) and raw else [
        {
            "title": "All requirements",
            "requirements": list(range(len(requirements))),
            "acceptance": list(range(len(acceptance))),
        }
    ]
    packages: list[dict[str, Any]] = []
    seen_requirements: set[int] = set()
    seen_acceptance: set[int] = set()
    for index, item in enumerate(items):
        if not isinstance(item, dict):
            raise SpecError(f"work package {index} must be an object")
        title = str(item.get("title") or "").strip()
        if not title:
            raise SpecError(f"work package {index} has no title")
        package_requirements = _package_indices(
            item.get("requirements"), len(requirements), "requirement"
        )
        package_acceptance = _package_indices(
            item.get("acceptance"), len(acceptance), "acceptance"
        )
        if not package_requirements and not package_acceptance:
            raise SpecError(f"work package {title!r} is empty")
        if len(package_acceptance) > MAX_WORK_PACKAGE_ACCEPTANCE:
            raise SpecError(
                f"work package {title!r} covers "
                f"{len(package_acceptance)} acceptance criteria; the limit "
                f"is {MAX_WORK_PACKAGE_ACCEPTANCE}; split it into cohesive "
                "packages"
            )
        for position in package_requirements:
            if position in seen_requirements:
                raise SpecError(
                    f"requirement {position} appears in more than one "
                    "work package"
                )
            seen_requirements.add(position)
        for position in package_acceptance:
            if position in seen_acceptance:
                raise SpecError(
                    f"acceptance criterion {position} appears in more than "
                    "one work package"
                )
            seen_acceptance.add(position)
        packages.append(
            {
                "title": title,
                "requirements": package_requirements,
                "acceptance": package_acceptance,
            }
        )
    missing_requirements = [
        position
        for position in range(len(requirements))
        if position not in seen_requirements
    ]
    missing_acceptance = [
        position
        for position in range(len(acceptance))
        if position not in seen_acceptance
    ]
    if missing_requirements:
        raise SpecError(
            "work packages omit requirements "
            + ", ".join(str(item) for item in missing_requirements)
        )
    if missing_acceptance:
        raise SpecError(
            "work packages omit acceptance criteria "
            + ", ".join(str(item) for item in missing_acceptance)
        )
    return packages


def _e2e_scope(data: Mapping[str, Any]) -> list[dict[str, Any]]:
    raw = data.get("e2e") or []
    if isinstance(raw, str):
        raw = [raw]
    if not isinstance(raw, list):
        return []
    entries: list[dict[str, Any]] = []
    for item in raw:
        if isinstance(item, str):
            command = item.strip()
            scenarios: list[str] = []
        elif isinstance(item, dict):
            command = str(item.get("command") or "").strip()
            scenarios = _strings(item.get("scenarios"))
        else:
            continue
        if command:
            entries.append(
                {"command": command, "scenarios": scenarios}
            )
    return entries


def _normalize_spec(
    data: Mapping[str, Any],
    intent: Mapping[str, Any],
) -> dict[str, Any]:
    requirements = _strings(data.get("requirements"))
    acceptance = _strings(data.get("acceptance"))
    if not requirements:
        raise SpecError("the specification has no requirements")
    if not acceptance:
        raise SpecError("the specification has no acceptance criteria")
    work_packages = _normalize_work_packages(
        data.get("work_packages"), requirements, acceptance
    )
    external_dependencies = [
        {
            "name": str(item.get("name") or "").strip(),
            "interface": str(item.get("interface") or "").strip(),
            "docs": str(item.get("docs") or "").strip(),
            "mode": str(item.get("mode") or "").strip(),
            "evidence": str(item.get("evidence") or "").strip(),
            "stub": str(item.get("stub") or "").strip(),
        }
        for item in (data.get("external_dependencies") or [])
        if isinstance(item, dict)
        and str(item.get("name") or "").strip()
    ]
    return {
        "title": str(intent.get("title") or "").strip(),
        "summary": str(intent.get("summary") or "").strip(),
        "repo_id": str(intent.get("repo_id") or "").strip(),
        "problem": str(data.get("problem") or "").strip(),
        "outcome": str(data.get("outcome") or "").strip(),
        "product_intent": str(
            data.get("product_intent") or ""
        ).strip(),
        "user_experience": str(
            data.get("user_experience") or ""
        ).strip(),
        "scope": _strings(data.get("scope")),
        "non_goals": _strings(data.get("non_goals")),
        "requirements": requirements,
        "acceptance": acceptance,
        "work_packages": work_packages,
        "constraints": _strings(data.get("constraints")),
        "e2e": _e2e_scope(data),
        "assumptions": _strings(data.get("assumptions")),
        "external_dependencies": external_dependencies,
        "risks": _strings(data.get("risks")),
        "goals": _strings(data.get("goals"))
        or ([str(data.get("outcome") or "").strip()]
            if str(data.get("outcome") or "").strip()
            else []),
        "user_decisions": [
            {
                "decision": str(item.get("decision") or "").strip(),
                "source": str(item.get("source") or "").strip(),
            }
            for item in (data.get("user_decisions") or [])
            if isinstance(item, dict)
            and str(item.get("decision") or "").strip()
        ],
        "user_stories": _strings(data.get("user_stories")),
        "open_questions": _strings(data.get("open_questions")),
        "related_documents": _strings(data.get("related_documents")),
        "revision_history": _strings(data.get("revision_history")),
    }


def _latest_request(layout: ProjectLayout) -> str:
    """The owner's most recent recorded statement and request."""

    directory = layout.artifact("docs/program/requests")
    try:
        files = sorted(
            directory.glob("*.md"),
            key=lambda path: path.stat().st_mtime,
        )
    except OSError:
        return ""
    if not files:
        return ""
    try:
        return files[-1].read_text(encoding="utf-8")
    except OSError:
        return ""


def _latest_conversation(layout: ProjectLayout) -> str:
    """The owner's complete dialogue: every user and assistant message.

    The gates, the planner and the request layer compare against the real
    history, not a summary and not a single message. The whole history is
    returned; a caller that needs pages reads them from the conversation
    database.
    """

    from . import conversation

    return conversation.history_text(layout)


def _context(
    layout: ProjectLayout, repo_id: str
) -> str:
    try:
        tree = execute_repo_action(
            layout,
            manifest_entries(layout),
            {"action": "list_files", "path": ".", "repo_id": repo_id},
        )
    except RepoActionError as exc:
        tree = f"(file tree unavailable: {exc})"
    return tree


def _looks_like_tool_markup(text: str) -> bool:
    lowered = text.lower()
    return any(
        marker in lowered
        for marker in (
            "<｜｜dsml｜｜",
            "<|",
            "<tool_call",
            "<tool_result",
            "<function_call",
            "<parameter",
            "</invoke>",
            "<system_warning",
        )
    )


DOCUMENTATION_WORDS = re.compile(
    r"\b(?:readme|documentation|documents?|docs?|manual|guide|changelog)\b",
    re.IGNORECASE,
)
TEST_WORDS = re.compile(
    r"\b(?:tests?|guard|assertions?|assert)\b", re.IGNORECASE
)


def documentation_task(
    intent: Mapping[str, Any], spec: Mapping[str, Any]
) -> bool:
    """True when the task is a documentation change."""

    text = " ".join(
        str(item or "")
        for item in (
            intent.get("title"),
            intent.get("summary"),
            spec.get("problem"),
            spec.get("outcome"),
        )
    )
    return bool(DOCUMENTATION_WORDS.search(text))


def documentation_problems(
    intent: Mapping[str, Any], spec: Mapping[str, Any]
) -> list[str]:
    """Documentation is text: it is reviewed, never tested."""

    if not documentation_task(intent, spec):
        return []
    problems: list[str] = []
    for field in (
        "requirements",
        "acceptance",
        "constraints",
        "goals",
        "user_stories",
    ):
        value = spec.get(field)
        values = [value] if isinstance(value, str) else value or []
        for item in values:
            text = str(item).strip()
            if (
                text
                and DOCUMENTATION_WORDS.search(text)
                and TEST_WORDS.search(text)
            ):
                problems.append(
                    f"{field}: documentation is verified by review, not "
                    f"by a test: {text[:120]}"
                )
    return problems


def _looks_like_spec(data: Mapping[str, Any]) -> bool:
    """A candidate final answer must carry spec fields, not tool results."""

    if str(data.get("kind") or "").strip().lower() == "spec":
        return True
    return bool(SPEC_KEYS & set(data))


def _native_tool_arguments(
    call: Any, declaration: ActionDeclaration
) -> tuple[dict[str, Any] | None, str]:
    """The arguments of one native call, or a failure result reason."""

    name = str(getattr(call, "name", "") or "").strip()
    raw_arguments = getattr(call, "arguments", "{}")
    if isinstance(raw_arguments, Mapping):
        arguments: Any = dict(raw_arguments)
    elif isinstance(raw_arguments, str) or raw_arguments is None:
        try:
            arguments = json.loads(raw_arguments or "{}")
        except (json.JSONDecodeError, TypeError) as exc:
            return None, f"arguments for {name!r} are not valid JSON: {exc}"
    else:
        return None, f"arguments for {name!r} cannot be interpreted"
    if not isinstance(arguments, dict):
        return None, f"arguments for {name!r} must be a JSON object"
    action = next(
        (item for item in declaration.actions if item.name == name), None
    )
    if action is not None:
        for required in action.required:
            value = arguments.get(required)
            if value is None or (
                isinstance(value, str) and not value.strip()
            ):
                return None, (
                    f"missing required input {required!r} for {name!r}"
                )
    return arguments, ""


def _diagnostics(
    intent: Mapping[str, Any],
    attempts: int,
    research_paths: Sequence[str],
    retries: int,
    markup_retries: int,
    raw: str,
    last_observation: str,
    reason: str,
) -> str:
    title = str(intent.get("title") or "the task")
    research = ", ".join(research_paths[-8:]) or "none"
    observation = " ".join(
        (last_observation or "").strip().split()
    )[:400]
    return (
        f"{reason}; task: {title}; model calls: {attempts}; "
        f"research: {research}; answer retries: {retries}; "
        f"markup retries: {markup_retries}; "
        f"last observation: {observation or '—'}; "
        f"last model output: {raw[:1200] or '(empty)'}"
    )


def write_task_spec(
    settings: Any,
    layout: ProjectLayout,
    goal: str,
    notes: str,
    intent: Mapping[str, Any],
    client: ModelClient,
    log: Callable[[str], None] = print,
    review_issue: str = "",
    requested_changes: str = "",
    current_spec: str = "",
    replace_requirements: bool = False,
) -> dict[str, Any]:
    """Turn one planner intent into a formal, structured specification."""

    waiting = question_store.pending(layout, question_store.REQUIREMENTS_WRITER)
    if waiting:
        raise SpecQuestion(waiting)
    delivered = question_store.deliveries(
        layout, question_store.REQUIREMENTS_WRITER
    )
    delivered_ids = {item.id for item in delivered}
    declined = [
        item
        for item in question_store.all_questions(layout)
        if item.agent == question_store.REQUIREMENTS_WRITER
        and item.status == question_store.DECLINED
        and (not item.session or item.session == goal)
    ]
    if declined:
        question_store.deliver(layout, delivered)
        raise SpecQuestion(declined)
    answered = [
        item for item in delivered if item.status == question_store.ANSWERED
    ]
    recorded_answers = [
        item
        for item in question_store.all_questions(layout)
        if item.agent == question_store.REQUIREMENTS_WRITER
        and item.status == question_store.ANSWERED
        and (
            not item.session
            or item.session == goal
            or item.id in delivered_ids
        )
    ]
    asked_before = {
        question_store.normalized_prompt(item.prompt): item
        for item in recorded_answers
    }
    decision_note = ""
    if recorded_answers:
        decision_note = (
            "Owner decisions on your questions (binding; use them and do not "
            "ask these questions again):\n"
            + "\n\n".join(
                question_store.decision_json(item)
                for item in recorded_answers
            )
            + "\n\n"
        )
    native = question_store.native_supported(client)
    declaration = requirements_writer_declaration()
    observation_window = ContextWindow([])
    if native:
        question_instruction = (
            "The allowed actions are declared natively: inspect the "
            "repository and research the public web by calling the declared "
            "research actions; when a product decision only the owner can "
            "make blocks this specification, call the owner-question action "
            "with the question, its ordered options and multi_select and ask "
            "one question or several at once. Never write an action or a "
            "question object as text. When no owner decision is needed, "
            "state the final specification as your plain final answer.\n\n"
        )
    else:
        question_instruction = (
            "When a product decision only the owner can make blocks this "
            "specification, return either a question object with question, "
            "its ordered options and multi_select, or a questions list of "
            "several such objects, and stop; the owner's answer returns in "
            "this context. Return the specification JSON when no owner "
            "decision is needed.\n\n"
        )
    repo_id = str(intent.get("repo_id") or "").strip()
    decisions_path = layout.artifact("docs/program/decisions.md")
    try:
        decisions_text = decisions_path.read_text(encoding="utf-8")
    except OSError:
        decisions_text = "(no user-decision log yet)"
    repo_lines = "\n".join(
        f"- {item['id']}: {item.get('role') or 'application'}"
        for item in manifest_entries(layout)
    ) or "- (sole)"
    instructions = instruction_context(
        layout, [repo_id] if repo_id else None
    )
    from .environment import load_e2e_environment

    environment = load_e2e_environment(layout)
    e2e_commands = list(environment.e2e) if environment is not None else []
    owner = _latest_request(layout)
    conversation = _latest_conversation(layout)
    tree_text = observation_window.store(
        f"repository file tree: {repo_id or 'main'}",
        _context(layout, repo_id),
    )
    messages = [
        ModelMessage(
            "system",
            SPEC_NATIVE_SYSTEM_PROMPT if native else SPEC_SYSTEM_PROMPT,
        ),
        ModelMessage(
            "user",
            "Product request:\n"
            f"{goal}\n\nPlan notes:\n{notes or '—'}\n\n"
            + (
                f"Real conversation history:\n{conversation}\n\n"
                if conversation
                else ""
            )
            + (
                f"Recorded request (semantic paraphrase):\n{owner}\n\n"
                if owner
                else ""
            )
            + decision_note
            + f"Task intent:\n{json.dumps(dict(intent), ensure_ascii=False)}\n\n"
            f"User decision log:\n{decisions_text}\n\n"
            f"Project repositories:\n{repo_lines}\n\n"
            "Program e2e commands declared by the environment contract "
            "(declare in \"e2e\" only the ones this task changes or adds; "
            "otherwise leave the list empty):\n"
            + (
                "\n".join(
                    f"- {item}"
                    + (
                        " (scenarios: "
                        + ", ".join(environment.scenarios(item))
                        + ")"
                        if environment is not None
                        and environment.scenarios(item)
                        else " (whole command)"
                    )
                    for item in e2e_commands
                )
                or "- none declared"
            )
            + "\n\n"
            "Runtime process and requirement rules:\n"
            f"{process_model(layout, {}, role='requirements writer')}\n\n"
            + (
                f"Project and repository instructions:\n{instructions}\n\n"
                if instructions
                else ""
            )
            + f"Repository file tree:\n{tree_text}\n\n"
            + (
                "The current specification is:\n"
                f"{current_spec}\n\n"
                if current_spec
                else ""
            )
            + (
                "The previous version was rejected for this concrete "
                f"defect:\n{review_issue}\n\n"
                if review_issue
                else ""
            )
            + (
                (
                    "The owner replaces the task's functional requirements "
                    "with:\n"
                    f"{requested_changes}\n\n"
                    "Rewrite the requirements, acceptance criteria, scope and "
                    "checks so that only these stated requirements govern the "
                    "task. A requirement of the current specification that "
                    "the owner did not restate must not remain. Keep the "
                    "task's nature and the context that still applies.\n\n"
                )
                if requested_changes and replace_requirements
                else (
                    "The owner requires these changes to the specification:\n"
                    f"{requested_changes}\n\n"
                    "Apply only these changes. Keep every other requirement, "
                    "acceptance criterion, constraint, check and test command "
                    "exactly as it is: do not reword, reformulate, remove or "
                    "add anything else, and do not change the task's nature "
                    "or scope.\n\n"
                )
                if requested_changes
                else ""
            )
            + question_instruction
            + "Write the formal specification now.",
        ),
    ]
    if native:
        messages.append(ModelMessage("user", NATIVE_TOOL_INSTRUCTION))
    model = project_model_name(layout.control)
    parsed: dict[str, Any] | None = None
    retries = 0
    attempts = 0
    markup_retries = 0
    research_paths: list[str] = []
    last_observation = ""
    while True:
        reply_calls: tuple[Any, ...] = ()
        attempts += 1
        try:
            with activity.action(
                layout,
                actor="requirements writer",
                stage="planning",
                action="write the task specification",
                target=str(intent.get("title") or ""),
                attempt=attempts,
            ):
                if native:
                    reply = client.complete_with_tools(
                        messages,
                        declaration.tool_specs(),
                        model=model,
                    )
                    raw = str(getattr(reply, "text", "") or "")
                    reply_calls = tuple(
                        getattr(reply, "tool_calls", ()) or ()
                    )
                else:
                    raw = client.complete(messages, model=model)
        except ModelError as exc:
            raise SpecError(
                f"the requirements writer failed on model call {attempts}: "
                f"{exc}; research: "
                f"{', '.join(research_paths[-8:]) or 'none'}"
            ) from exc
        if reply_calls:
            messages.append(
                ModelMessage("assistant", raw, tool_calls=reply_calls)
            )
            asked_records: list[question_store.Question] = []
            research = provider_for(settings, model, client)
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
                if name == question_store.QUESTION_CAPABILITY:
                    requests, error = question_store.read_call(call)
                    if error:
                        messages.append(
                            ModelMessage(
                                "tool", error, tool_call_id=call_id
                            )
                        )
                        continue
                    repeated = question_store.repeated_request(
                        requests, asked_before
                    )
                    if repeated is not None:
                        messages.append(
                            ModelMessage(
                                "tool",
                                "call failed: that question is already "
                                "answered by the owner; the recorded answer "
                                "is binding. Do not ask it again.\n"
                                + question_store.decision_json(repeated),
                                tool_call_id=call_id,
                            )
                        )
                        continue
                    try:
                        recorded = question_store.record(
                            layout,
                            question_store.REQUIREMENTS_WRITER,
                            requests,
                            session=goal,
                        )
                    except question_store.QuestionError as exc:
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
                            question_store.action_result(recorded),
                            tool_call_id=call_id,
                        )
                    )
                    continue
                arguments, error = _native_tool_arguments(
                    call, declaration
                )
                if error:
                    messages.append(
                        ModelMessage(
                            "tool", f"call failed: {error}",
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
                                observation_window,
                                arguments.get("key"),
                                arguments.get("page"),
                                label="observation",
                            ),
                            tool_call_id=call_id,
                        )
                    )
                    continue
                try:
                    observation = execute_repo_action(
                        layout,
                        manifest_entries(layout),
                        {"action": name, **arguments},
                        research,
                        actor="requirements writer",
                        stage="planning",
                        title=str(intent.get("title") or ""),
                    )
                except RepoActionError as exc:
                    observation = f"error: {exc}"
                research_paths.append(
                    f"{name}:{arguments.get('path') or ''}"
                )
                last_observation = observation
                delivered_observation = (
                    observation_window.store(
                        f"{name} observation", observation
                    )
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
            if asked_records:
                log(
                    f"[spec] {intent.get('title') or intent.get('repo_id')}: "
                    f"question asked: {asked_records[0].prompt}"
                )
                question_store.deliver(layout, delivered)
                raise SpecQuestion(asked_records)
            continue
        if looks_like_tool_markup(raw):
            messages.append(ModelMessage("assistant", raw.strip()))
            messages.append(
                ModelMessage(
                    "user",
                    TOOL_MARKUP_INSTRUCTION
                    if native
                    else (
                        "Return exactly one JSON object; do not use "
                        "tool-call markup, XML or provider-specific "
                        "function calls."
                    ),
                )
            )
            continue
        objects = json_objects(raw)
        question_objects = [
            item
            for item in objects
            if question_store.has_question_request(item)
        ]
        if question_objects:
            question_item = question_objects[-1]
            if native:
                messages.append(ModelMessage("assistant", raw.strip()))
                messages.append(
                    ModelMessage(
                        "user",
                        "That reply carried a question as text, but the "
                        "owner-question action is declared natively. Call "
                        "that action now instead of writing the question as "
                        "text.",
                    )
                )
                continue
            try:
                requests = question_store.requests_from_answer(question_item)
            except question_store.QuestionError as exc:
                messages.append(ModelMessage("assistant", raw.strip()))
                messages.append(
                    ModelMessage(
                        "user",
                        f"The question to the owner is invalid: {exc}. "
                        "Every question needs at least one ready-made option. "
                        "Ask it again.",
                    )
                )
                continue
            repeated = question_store.repeated_request(requests, asked_before)
            if repeated is not None:
                messages.append(ModelMessage("assistant", raw.strip()))
                messages.append(
                    ModelMessage(
                        "user",
                        "That question is already answered by the owner; the "
                        "recorded answer is binding. Do not ask it again.\n"
                        + question_store.decision_json(repeated),
                    )
                )
                continue
            try:
                records = question_store.record(
                    layout,
                    question_store.REQUIREMENTS_WRITER,
                    requests,
                    session=goal,
                )
            except question_store.QuestionError as exc:
                messages.append(ModelMessage("assistant", raw.strip()))
                messages.append(
                    ModelMessage(
                        "user",
                        f"The question to the owner is invalid: {exc}. Ask it "
                        "again with at least one ready-made option for every "
                        "question.",
                    )
                )
                continue
            log(
                f"[spec] {intent.get('title') or intent.get('repo_id')}: "
                f"question asked: {records[0].prompt}"
            )
            question_store.deliver(layout, delivered)
            raise SpecQuestion(records)
        research_names = [
            name for name in declaration.names if name in RESEARCH_ACTIONS
        ]
        declared_research = set(research_names)
        if native:
            text_actions = [
                item
                for item in objects
                if "action" in item and not _looks_like_spec(item)
            ]
            if text_actions:
                names = ", ".join(
                    sorted(
                        {
                            str(item.get("action") or "")
                            for item in text_actions
                        }
                    )
                )
                messages.append(ModelMessage("assistant", raw.strip()))
                messages.append(
                    ModelMessage(
                        "user",
                        "That reply carried an action as text"
                        + (f" ({names})" if names else "")
                        + ", but the allowed actions are declared natively. "
                        "Call the declared tools instead of writing an "
                        "action as text; otherwise state the final "
                        "specification as your plain final answer.",
                    )
                )
                continue
        page_requests = (
            []
            if native
            else [
                item
                for item in objects
                if str(item.get("action", "")) == "context_page"
            ]
        )
        actions = (
            []
            if native
            else [
                item
                for item in objects
                if str(item.get("action", "")) in declared_research
            ]
        )
        finals = [
            item
            for item in objects
            if str(item.get("action", "")) not in declared_research
            and str(item.get("action", "")) != "context_page"
            and _looks_like_spec(item)
        ]
        observation_texts: list[str] = []
        for request in page_requests:
            observation_texts.append(
                read_page(
                    observation_window,
                    request.get("key"),
                    request.get("page"),
                    label="observation",
                )
            )
        research = provider_for(settings, model, client)
        for data in actions:
            from . import preemption

            preemption.checkpoint()
            args = dict(data.get("action_args") or {})
            for key in ("path", "repo_id"):
                if key in data and key not in args:
                    args[key] = data[key]
            try:
                observation = execute_repo_action(
                    layout,
                    manifest_entries(layout),
                    {"action": str(data["action"]), **args},
                    research,
                    actor="requirements writer",
                    stage="planning",
                    title=str(intent.get("title") or ""),
                )
            except RepoActionError as exc:
                observation = f"error: {exc}"
            if str(data["action"]) in {"list_files", "search_files"}:
                observation_texts.append(
                    observation_window.store(
                        f"{data['action']} observation", observation
                    )
                )
            else:
                observation_texts.append(observation)
            research_paths.append(
                f"{data['action']}:{args.get('path') or ''}"
            )
        if observation_texts:
            last_observation = observation_texts[-1]
            messages.append(ModelMessage("assistant", raw.strip()))
            messages.append(
                ModelMessage(
                    "user",
                    "Observations:\n"
                    + "\n\n".join(observation_texts)
                    + "\n\nReturn another action or the final spec JSON.",
                )
            )
        unknown = [
            item
            for item in objects
            if str(item.get("action") or "").strip()
            and str(item.get("action")) not in declared_research
            and str(item.get("action")) != "context_page"
            and not _looks_like_spec(item)
        ]
        if unknown and not finals:
            names = ", ".join(
                sorted(
                    {
                        str(item.get("action") or "")
                        for item in unknown
                    }
                )
            )
            messages.append(ModelMessage("assistant", raw.strip()))
            messages.append(
                ModelMessage(
                    "user",
                    f"Unknown action(s): {names}. The available research "
                    "actions are " + ", ".join(research_names) + ". Return "
                    "one of them or the final specification JSON.",
                )
            )
            markup_retries += 1
            continue
        if finals:
            try:
                parsed = _normalize_spec(finals[-1], intent)
                implementation = implementation_problems(parsed)
                if implementation:
                    raise SpecError("; ".join(implementation[:5]))
                documentation = documentation_problems(intent, parsed)
                if documentation:
                    raise SpecError("; ".join(documentation[:5]))
                repeated_open = next(
                    (
                        asked_before[
                            question_store.normalized_prompt(question)
                        ]
                        for question in parsed.get("open_questions") or []
                        if question_store.normalized_prompt(question)
                        in asked_before
                    ),
                    None,
                )
                if repeated_open is not None:
                    if not observation_texts:
                        messages.append(
                            ModelMessage("assistant", raw.strip())
                        )
                    messages.append(
                        ModelMessage(
                            "user",
                            "That open question is already answered by the "
                            "owner; the recorded answer is binding. Do not "
                            "ask it again.\n"
                            + question_store.decision_json(repeated_open),
                        )
                    )
                    continue
                question_store.deliver(layout, delivered)
                break
            except SpecError as exc:
                if not observation_texts:
                    messages.append(ModelMessage("assistant", raw.strip()))
                messages.append(
                    ModelMessage(
                        "user",
                        f"The specification is invalid: {exc}. The document "
                        "describes functional requirements only: remove every "
                        "command, file path, code, tool or provider name, "
                        "environment variable, commit/git/worktree/done-report "
                        "step and other implementation detail from "
                        "requirements, acceptance, constraints, goals, user "
                        "stories, risks, open questions and assumptions. "
                        "A documentation task is text and is verified by "
                        "review; never require a test or guard that reads a "
                        "documentation file. Group every requirement and "
                        "acceptance criterion into cohesive work packages; "
                        "every index appears once and a package covers at "
                        "most four acceptance criteria. Work package indices "
                        "must be JSON integers, for example [0, 1]; never "
                        "strings, decimals or booleans. A respec issue is "
                        "binding: remove the option it rejected and keep "
                        "requirements and acceptance consistent. "
                        + (
                            "State a complete final specification without a "
                            "test command or an automated check."
                            if native
                            else "Return a complete JSON specification "
                            "without a test command or an automated check."
                        ),
                    )
                )
                retries += 1
                continue
        if _looks_like_tool_markup(raw):
            messages.append(ModelMessage("assistant", raw.strip()))
            messages.append(
                ModelMessage(
                    "user",
                    "Return exactly one JSON specification object, not "
                    "tool-call markup, tool results or XML. Do not emit "
                    "<｜｜DSML｜｜>, <tool_call>, <tool_result>, "
                    "<invoke>/<parameter> or provider-specific calls.",
                )
            )
            markup_retries += 1
            continue
        answer_request = (
            "State the final specification as your plain final answer with "
            "explicit requirements and acceptance criteria, or call a "
            "declared action when you need more context."
            if native
            else "Return a complete JSON specification with explicit "
            "requirements and acceptance criteria."
        )
        if not actions and not page_requests:
            messages.append(ModelMessage("assistant", raw.strip()))
            messages.append(ModelMessage("user", answer_request))
            retries += 1
            continue
        messages.append(ModelMessage("assistant", raw.strip()))
        messages.append(ModelMessage("user", answer_request))
        continue
    if parsed is None:
        raise SpecError(
            _diagnostics(
                intent,
                attempts,
                research_paths,
                retries,
                markup_retries,
                raw,
                last_observation,
                "the requirements writer did not return a spec",
            )
        )
    return parsed


def _e2e_text(spec: Mapping[str, Any]) -> str:
    entries = []
    for item in spec.get("e2e") or []:
        if not isinstance(item, Mapping):
            continue
        command = str(item.get("command") or "").strip()
        if not command:
            continue
        scenarios = _strings(item.get("scenarios"))
        entries.append(
            f"- {command}"
            + (
                " (scenarios: " + ", ".join(scenarios) + ")"
                if scenarios
                else " (whole command)"
            )
        )
    return "\n".join(entries) or "- none: proven by unit tests only."


def spec_text(spec: Mapping[str, Any]) -> str:
    """Every review-relevant field of one specification as plain text."""

    def values(key: str) -> list[str]:
        raw = spec.get(key) or []
        if isinstance(raw, str):
            raw = [raw]
        if not isinstance(raw, list):
            return []
        return [
            str(item).strip()
            for item in raw
            if str(item).strip()
        ]

    def bullets(key: str) -> str:
        items = values(key)
        return "\n".join(f"- {item}" for item in items) or "- none"

    def dependencies() -> str:
        items = []
        for item in spec.get("external_dependencies") or []:
            if not isinstance(item, Mapping):
                continue
            name = str(item.get("name") or "").strip()
            if not name:
                continue
            items.append(
                f"- {name}: interface={item.get('interface') or '—'}; "
                f"docs={item.get('docs') or '—'}; "
                f"mode={item.get('mode') or '—'}; "
                f"evidence={item.get('evidence') or '—'}; "
                f"stub={item.get('stub') or '—'}"
            )
        return "\n".join(items) or "- none"

    def decisions() -> str:
        items = []
        for item in spec.get("user_decisions") or []:
            if not isinstance(item, Mapping):
                continue
            decision = str(item.get("decision") or "").strip()
            if not decision:
                continue
            items.append(
                f"- {decision} "
                f"(source: {item.get('source') or '—'})"
            )
        return "\n".join(items) or "- none"

    def packages() -> str:
        items = []
        for item in spec.get("work_packages") or []:
            if not isinstance(item, Mapping):
                continue
            items.append(
                f"- {item.get('title') or '—'}: "
                f"requirements={item.get('requirements') or []}; "
                f"acceptance={item.get('acceptance') or []}"
            )
        return "\n".join(items) or "- none"

    return "\n".join(
        [
            f"Title: {spec.get('title') or '—'}",
            f"Repository: {spec.get('repo_id') or '(sole)'}",
            f"Summary: {spec.get('summary') or '—'}",
            f"Problem: {spec.get('problem') or '—'}",
            f"Outcome: {spec.get('outcome') or '—'}",
            f"Product intent: {spec.get('product_intent') or '—'}",
            f"User experience: {spec.get('user_experience') or '—'}",
            "Scope:\n" + bullets("scope"),
            "Non-goals:\n" + bullets("non_goals"),
            "Requirements:\n" + bullets("requirements"),
            "Acceptance:\n" + bullets("acceptance"),
            "Constraints:\n" + bullets("constraints"),
            "Assumptions:\n" + bullets("assumptions"),
            "Goals:\n" + bullets("goals"),
            "User decisions:\n" + decisions(),
            "User stories:\n" + bullets("user_stories"),
            "Open questions:\n" + bullets("open_questions"),
            "Work packages:\n" + packages(),
            "End-to-end scope:\n" + _e2e_text(spec),
            "External dependencies:\n" + dependencies(),
            "Risks:\n" + bullets("risks"),
            "Related documents:\n" + bullets("related_documents"),
            "Revision history:\n" + bullets("revision_history"),
        ]
    )


class _GateClient:
    """Wrap a model client to report each gate call as live activity."""

    def __init__(self, inner: Any, open_action: Callable[[], Any]) -> None:
        self.inner = inner
        self._open_action = open_action
        self.supports_tools = bool(
            getattr(inner, "supports_tools", False)
        ) and callable(getattr(inner, "complete_with_tools", None))
        self.calls = 0

    def complete(
        self, messages: Sequence[ModelMessage], model: str | None = None
    ) -> str:
        self.calls += 1
        with self._open_action():
            return self.inner.complete(messages, model=model)

    def complete_with_tools(
        self,
        messages: Sequence[ModelMessage],
        tools: Sequence[Mapping[str, Any]],
        model: str | None = None,
    ) -> Any:
        self.calls += 1
        with self._open_action():
            return self.inner.complete_with_tools(
                messages, tools, model=model
            )


def _release_review_decision(
    data: Mapping[str, Any]
) -> tuple[dict[str, Any] | None, str]:
    if not isinstance(data, Mapping):
        return None, "the release review must be an object"
    if not isinstance(data.get("sufficient"), bool):
        return None, "the release review must state sufficient as a boolean"
    return dict(data), ""


def _release_review_from_text(
    raw: str,
) -> tuple[dict[str, Any] | None, str]:
    objects = json_objects(raw)
    parsed = objects[-1] if objects else None
    if isinstance(parsed, Mapping) and "action" in parsed:
        return None, "the release review action must be called as a tool"
    if not isinstance(parsed, Mapping):
        return None, "the release review did not return a verdict"
    return _release_review_decision(parsed)


def _release_review_from_data(data: Mapping[str, Any]) -> ReleaseReview:
    findings = []
    for item in data.get("findings") or []:
        if not isinstance(item, dict):
            continue
        try:
            task = int(item.get("task", -1))
        except (TypeError, ValueError):
            task = -1
        issue = str(item.get("issue") or "").strip()
        if not issue:
            continue
        findings.append(
            {
                "task": task,
                "kind": str(item.get("kind") or "defect").strip()
                or "defect",
                "issue": issue,
            }
        )
    coverage: list[dict[str, Any]] = []
    for item in data.get("coverage") or []:
        if not isinstance(item, dict):
            continue
        requirement = str(item.get("requirement") or "").strip()
        if not requirement:
            continue
        tasks: list[int] = []
        for value in item.get("tasks") or []:
            try:
                tasks.append(int(value))
            except (TypeError, ValueError):
                continue
        acceptance = [
            str(value).strip()
            for value in (item.get("acceptance") or [])
            if str(value).strip()
        ]
        coverage.append(
            {
                "requirement": requirement,
                "tasks": tasks,
                "acceptance": acceptance,
                "evidence": str(item.get("evidence") or "").strip(),
            }
        )
    return ReleaseReview(bool(data["sufficient"]), findings, coverage)


def review_release(
    layout: ProjectLayout,
    goal: str,
    notes: str,
    specs: Sequence[Mapping[str, Any]],
    client: ModelClient,
    log: Callable[[str], None] = print,
) -> ReleaseReview:
    """Judge the complete set of task specifications before coding."""

    items = [
        Item("goal", "the product request", goal or "—"),
        Item("notes", "the plan notes", notes or "—"),
    ]
    decisions_path = layout.artifact("docs/program/decisions.md")
    try:
        decisions_text = decisions_path.read_text(encoding="utf-8")
    except OSError:
        decisions_text = "(no user-decision log yet)"
    items.append(
        Item("decisions", "recorded user decisions", decisions_text)
    )
    items.append(
        Item(
            "questions",
            "every recorded owner question and answer, unanswered or declined "
            "marked as such",
            question_store.history_text(layout),
        )
    )
    owner = _latest_request(layout)
    if owner:
        items.append(
            Item(
                "request",
                "the recorded request: a semantic paraphrase of the owner's messages",
                owner,
            )
        )
    from . import conversation as conversation_store

    requests_text = conversation_store.request_history(layout)
    if requests_text:
        items.append(
            Item(
                "requests",
                "every recorded owner request, oldest first",
                requests_text,
            )
        )
    conversation = _latest_conversation(layout)
    if conversation:
        items.append(
            Item(
                "conversation",
                "the owner's complete conversation history, every message",
                conversation,
            )
        )
    instructions = instruction_context(layout)
    if instructions:
        items.append(
            Item(
                "instructions",
                "project and repository instructions",
                instructions,
            )
        )
    repo_ids = sorted(
        {
            str(spec.get("repo_id") or "").strip()
            for spec in specs
            if str(spec.get("repo_id") or "").strip()
        }
    )
    for repo_id in repo_ids:
        items.append(
            Item(
                f"repository:{repo_id}",
                f"repository file tree: {repo_id}",
                _context(layout, repo_id),
            )
        )
    for index, spec in enumerate(specs):
        items.append(
            Item(
                f"spec:{index}",
                f"task {index}: {spec.get('title') or '—'}",
                spec_text(spec),
            )
        )
    window = ContextWindow(items)
    native = question_store.native_supported(client)
    rendered = window.render(
        tails=[f"repository:{repo_id}" for repo_id in repo_ids]
    )
    if native:
        rendered = re.sub(
            r'\{"action": "context_page", "key": "[^"]*", '
            r'"page": <number>\}',
            "the context_page tool with that key",
            rendered,
        )
        ending = (
            "The actions are declared natively. Call the "
            + RELEASE_REVIEW_CAPABILITY
            + " tool with the final review when the context is enough, or "
            "call the context_page tool to read a page; never write an "
            "action or the review as JSON text."
        )
    else:
        ending = (
            "Return the release review JSON now, or request a context page "
            "with " + CONTEXT_ACTION + "."
        )
    messages = [
        ModelMessage(
            "system",
            RELEASE_REVIEW_NATIVE_PROMPT if native else RELEASE_REVIEW_PROMPT,
        ),
        ModelMessage(
            "user",
            f"Product request:\n{goal or '—'}\n\n"
            f"Plan notes:\n{notes or '—'}\n\n"
            "Runtime process and requirement rules:\n"
            f"{process_model(layout, {}, role='release requirements gate')}\n\n"
            + rendered
            + "\n\n"
            + ending,
        ),
    ]

    def dispatch(name: str, arguments: Mapping[str, Any]) -> Any:
        key = str(arguments.get("key") or "").strip()
        try:
            page = int(arguments.get("page") or 1)
        except (TypeError, ValueError):
            page = 0
        try:
            text = window.read(key, page)
        except (KeyError, ValueError) as exc:
            text = f"cannot read that context: {exc}"
        log(f"[review] context {key} page {page}")
        return text

    rule = DecisionRule(
        from_call=lambda _name, arguments: _release_review_decision(
            arguments
        ),
        from_text=_release_review_from_text,
    )
    wrapped = _GateClient(
        client,
        lambda: activity.action(
            layout,
            actor="release requirements gate",
            stage="planning",
            action="review the release requirements",
            target=goal,
        ),
    )
    try:
        data = run_decision(
            wrapped,
            messages,
            release_review_declaration(),
            rule,
            dispatch,
            model=project_model_name(layout.control),
        )
    except ModelError as exc:
        raise SpecError(f"the release review failed: {exc}") from exc
    return _release_review_from_data(data)


def render_spec(
    spec: Mapping[str, Any],
    task_id: str,
    plan_id: str,
    repo_id: str,
) -> str:
    created = datetime.now(timezone.utc).isoformat(timespec="seconds")
    problem = str(spec.get("problem") or "").strip()
    outcome = str(spec.get("outcome") or "").strip()
    overview = problem
    if outcome:
        overview += ("\n\n" if overview else "") + f"**Outcome:** {outcome}"
    values = {
        "kind": "Task Spec",
        "title": spec.get("title") or "",
        "project": "—",
        "task": f"`{task_id}`",
        "plan": f"`{plan_id}`",
        "repository": f"`{repo_id or '(sole)'}`",
        "status": "Specification",
        "version": "1.0.0",
        "created": created,
        "source": f"Plan `{plan_id}`",
        "author": "Forgel requirements writer",
        "overview": overview or "—",
        "product_intent": spec.get("product_intent") or "—",
        "user_experience": spec.get("user_experience") or "—",
        "goals": requirements_doc.bullets(spec.get("goals") or []),
        "non_goals": requirements_doc.bullets(spec.get("non_goals") or []),
        "user_decisions": requirements_doc.decisions_table(
            spec.get("user_decisions") or []
        ),
        "functional_requirements": requirements_doc.numbered(
            "FR", spec.get("requirements") or []
        ),
        "user_stories": requirements_doc.bullets(
            spec.get("user_stories") or []
        ),
        "acceptance": requirements_doc.numbered(
            "AC", spec.get("acceptance") or []
        ),
        "work_packages": requirements_doc.work_packages_text(
            spec.get("work_packages") or [],
            spec.get("requirements") or [],
            spec.get("acceptance") or [],
        ),
        "scope": requirements_doc.bullets(
            list(spec.get("scope") or [])
            + list(spec.get("non_goals") or [])
        ),
        "risks": requirements_doc.bullets(spec.get("risks") or []),
        "open_questions": requirements_doc.bullets(
            spec.get("open_questions") or [], "None."
        ),
        "assumptions": requirements_doc.bullets(
            spec.get("assumptions") or []
        ),
        "related_documents": requirements_doc.bullets(
            spec.get("related_documents")
            or ["`docs/program/decisions.md`"]
        ),
        "revision_history": requirements_doc.bullets(
            spec.get("revision_history")
            or ["1.0.0 — Initial specification."]
        ),
    }
    return requirements_doc.render(values)


def spec_path(task_id: str) -> str:
    return f"{SPEC_DIR}/{task_id}.md"


def document_path(task: Mapping[str, Any]) -> str:
    """The requirements document of a task: its own spec, or the default."""

    return str(task.get("spec") or spec_path(str(task["id"])))


def cancelled(
    layout: ProjectLayout, task: Mapping[str, Any]
) -> bool:
    """True when the requirements document is marked cancelled."""

    try:
        text = layout.artifact(document_path(task)).read_text(
            encoding="utf-8"
        )
    except OSError:
        return False
    return text.lstrip().startswith(CANCEL_MARKER)


def mark_cancelled(
    layout: ProjectLayout, task: Mapping[str, Any]
) -> bool:
    """Put the cancellation note at the top of the requirements document.

    Returns False when the task has no requirements document yet.
    """

    path = layout.artifact(document_path(task))
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return False
    if text.lstrip().startswith(CANCEL_MARKER):
        return True
    write_text(path, CANCEL_NOTE + "\n" + text)
    return True
