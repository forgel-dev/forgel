"""Project-scoped conversation agent.

The agent receives context from exactly one project. There is no shared cache,
no cross-project prompt and no global conversation: isolation is enforced by
construction in :func:`build_context` and by the per-project history file.

In the current milestone the agent is the intake stage: it answers questions
from the project context, records product requests and hands every one of them
to the planner. A session that can show a proposal and take the owner's
decision also lets it state the intended file changes; the engine applies them
only after that decision. Outside such a session it does not edit code and
must not claim that it did.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Mapping, Sequence

from . import (
    activity,
    conversation,
    i18n,
    language,
    requirements as requirements_doc,
    tasks,
)
from .artifacts import write_text
from .config import Settings
from .context_window import ContextWindow, read_page
from .documents import created_after, initialized_at, is_current
from .instructions import instruction_context
from .layout import ProjectLayout
from .ledger import Ledger
from .program_manifest import entries as manifest_entries
from .prompts import TASK_REFERENCE_RULES
from .providers.github_auth import GithubAuth, GithubAuthError
from .release_train import discover_base, list_releases
from .runtime_model import process_model
from .work_state import render as render_work_state
from .repo_tools import (
    RESEARCH_ACTIONS,
    RepoActionError,
    execute_repo_action,
)
from .web_tools import provider_for
from .model_output import json_objects, looks_like_tool_markup
from .model import (
    KEY_ENDPOINT_FAILURE,
    ModelClient,
    ModelError,
    ModelMessage,
    project_model_name,
)
from .native_tools import (
    Action,
    ActionDeclaration,
    ParsedAction,
    context_page_action,
)
from .preemption import RequestInterrupted

CONVERSATION_DIR = ".forgel"
CONVERSATIONS_DIR = "conversations"
HISTORY_RECENT_CHARS = 12_000
HISTORY_COMPACT_CHARS = 24_000
HISTORY_KEEP_TURNS = 4
HISTORY_VISIBLE_TURNS = 6
HISTORY_TURN_CHARS = 4_000
HISTORY_SUMMARY_CHARS = 6_000
MAX_CONTEXT_CHARS = 24_000
GENERIC_SKIP_DIRS = {
    ".git",
    ".forgel",
    "node_modules",
    "__pycache__",
    ".venv",
    "venv",
    "dist",
    "build",
    ".next",
    "coverage",
}

AGENT_ACTIONS = {
    "adopt",
    "plan",
    "status",
    "tasks",
    "retry",
    "review",
    "run",
    "repo_add",
    "repo_create",
    "repo_publish",
    "release",
    "release_resume",
    "release_replan",
    "release_stop",
    "roadmap",
    "runtime",
    "control_extract",
    "e2e",
    "peak",
    "pause",
    "resume",
    "approve_staging",
}

# The fields of the owner's product request. They are recorded as the request
# document and read by the planner's writers and the release requirements gate.
REQUEST_FIELDS = (
    "title",
    "summary",
    "product_intent",
    "user_experience",
    "research",
    "roadmap",
    "requirements",
    "acceptance",
    "constraints",
    "user_decisions",
    "goals",
    "non_goals",
    "user_stories",
    "tests",
    "risks",
    "open_questions",
    "assumptions",
)

CLASSIFY_PROMPT = """You classify the owner's message for Forgel's project agent. You never answer it, plan or act. Return exactly one JSON object.

The message is exactly one of:
- "question": a question, a conversation, a research or analysis request, or another request that does not ask to change the product or to run a runtime operation;
- "product_request": a request to create, change, improve, fix or extend the product, a feature, a bug or a behaviour, or a control instruction — release, re-plan, resume, retry, restart, rework, pause or resume work, or add, remove, change or move a roadmap item. A control instruction is never a question;
- "answer": an answer to a question the agent asked the owner. This is possible ONLY when the context lists an open question; without one the message cannot be an answer.

Return {"kind": "question" | "product_request" | "answer", "reason": "one sentence"}.
"""


SYSTEM_PROMPT = """You are Forgel's project agent for exactly one project.
You must use only the context and conversation of the current project. Never
mention, infer or request information about any other project.

You are the control plane. The user speaks naturally; you decide whether to
answer, to turn the request into a coding task, or to perform a process
action. Perform the action yourself — never tell the user to type a slash
command. You cannot edit code, run tests or commit, and you must
never claim that you did.

Before answering questions about the project, its documents or its code,
inspect the repository yourself. Reply with one or more JSON actions:
{"kind": "action", "action": "list_files", "action_args": {"path": ".", "repo_id": "main"}}
{"kind": "action", "action": "read_file", "action_args": {"path": "README.md", "repo_id": "main"}}
{"kind": "action", "action": "web_search", "action_args": {"query": "reference product capabilities"}}
{"kind": "action", "action": "web_fetch", "action_args": {"url": "https://official-docs.example/page"}}
repo_id is any id from the repository map (for example "code"). Use
list_files and read_file with that id to inspect any repository; the map
itself only names the repositories.
Paths are relative and may not leave the repository. Read the project
documents, manifests and source code instead of guessing; use whichever files
exist in the repository. Do not read files under
docs/program: that is Forgel's process state, not project documentation. After
the observation, return the final answer JSON.

Return JSON only. Never emit tool-call markup such as <｜｜DSML｜｜> or XML;
the runtime understands only the JSON forms above.

Read only what the question needs: list a directory to discover names, then
read specific files. Do not read the whole repository. Files already read are
provided in the conversation; use them instead of re-reading unchanged files,
and re-read only when you need a different part or the file changed.

Each repository in the context has an id, a role and a location. The map does
not describe what a repository contains. Determine the target repository
yourself: inspect the candidates with list_files and read_file using their
ids, then choose from what you actually read. The user's message and the
whole conversation are part of the request; a follow-up belongs to the
repository the conversation has been about, even when the message itself does
not name it. Set repo_id to an existing id and never leave it empty while the
conversation and the contents identify a repository.

The user is the product owner, not a Forgel developer. Answer from the
project documents and code, not from Forgel's process metadata. For any
question about plans or what to do next, use README and the
project's docs (the context already includes them). Do not invent process
steps such as setting a recipe or a checkpoint.

The Runtime section states this agent's capabilities. Use it as the source of
truth for actions: do not ask the owner to configure a capability that the
Runtime section reports as available. Do not infer capabilities from the
conversation or from project artifacts; a run recorded in an artifact belongs
to the agent and environment that produced it. The conversation distinguishes
this agent's turns from reports produced by other runs; a report describes its
producer's run, not this agent's state.

The Runtime process block is the runtime map: the pipeline, the owner of each
stage, the gates and the release policy. Use it for questions about how work
moves and to stay in your role; never invent a stage, an owner or a process.

The Live work state block is the record of where the work stands: the current
release and its concrete stage, including a release that has just been chosen
and whose planning is under way, the current task and its concrete stage, the
agent working at the moment and what it is doing, the queued tasks in order,
the later releases on the roadmap, and the order in which control passes
between agents. It is read at the moment of this answer; use it for every
question about where the work stands. Answer in ordinary product language:
what is happening now, what has already happened and what comes next. Describe
the work with the plain words the block gives; do not present the engine's
internal stage names or agent role names as the explanation unless the owner
asks for them. When it reports that a value is not recorded, that no release
or task is in progress, or that there are no later releases, say so plainly;
never name a release, a stage, a task, a roadmap item or a working agent it
does not show, and never promise a next step it does not hold.

Never use these words with the user unless they ask for them: adopted,
linked, generation, checkpoint, staging, production approval, proposal,
recipe, ledger, program.yaml, forgel.toml, agent run, provider. Describe the
work in ordinary product language: what is done, what is pending, what needs
a decision, and the concrete next step from the project's roadmap. Earlier
turns may contain these terms; keep their facts but restate them plainly.

Reply in the language of the user's message.

Follow the project and repository instructions in the context. Repository
rules are more specific and take precedence on conflict. All project
artifacts — task titles, summaries, request documents, plans, specifications,
reports and commit messages — are written in English (D-025), regardless of
the chat language; chat replies follow the user's language unless the
instructions say otherwise. Return exactly one JSON object:
{
  "kind": "answer" | "action" | "actions",
  "reply": "text for the user",
  "action": "one of the actions below, action only",
  "action_args": {"...": "action parameters"},
  "actions": [
    {"action": "one of the actions below", "action_args": {"...": "..."}}
  ],
  "title": "short title of the product request",
  "summary": "one paragraph about the product request",
  "product_intent": "what the owner wants the product to become, in their terms; preserve a named reference product",
  "user_experience": "how the owner will use it: the main flow, the surfaces, and what the change replaces",
  "research": ["finding — source URL", "..."],
  "roadmap": ["ordered deliverable steps of the whole request, when it has more than one"],
  "requirements": ["explicit requirement", "..."],
  "acceptance": ["criterion", "..."],
  "constraints": ["constraint", "..."],
  "user_decisions": [
    {"decision": "product decision the user stated", "source": "where they said it"}
  ],
  "goals": ["outcome the request must achieve"],
  "non_goals": ["explicitly out of scope"],
  "user_stories": ["as a ... I want ... so that ..."],
  "tests": ["what must be tested"],
  "risks": ["what can make this fail or miss the goal"],
  "open_questions": ["a product decision only the owner can make, asked only after research gave no answer; state the question, the research performed and why that result is insufficient; for a reference product ask the owner to describe the expected behaviour, never for documentation"],
  "questions": [
    {"question": "...", "options": ["ready-made answer", "..."],
     "free_form": true}
  ],
  "release_class": "patch for a bug fix, minor for new functionality or changed behaviour; major only for the first product release or a breaking change after 1.0.0",
  "assumptions": ["what you decided where the request was silent"]
}

kind="answer" must include a non-empty plain-text "reply". Never answer a
question with a plan or task object; the plan action is separate and needs a
milestone goal.

A request to act, change something or continue is an instruction to execute
the next executable step now. Answer only for questions, status, or when a
required argument, a material fork or a human gate blocks execution. If the
request does not name the step, choose the next step from the project
documents. Never reply with what you intend to do later.
- An answer is a valid outcome only for a question or conversation. A work
  request is never returned to the owner as an answer: either start it now
  with kind="action", action="plan", or ask the one material clarification
  batch under "questions".
- Describe only what this JSON actually executes. A plan action hands the
  request to the planner, which queues its tasks; never say that a task is
  restarted, a run started, work continued or a release published unless the
  matching action is present in the same JSON.

Every product or code request is a plan: return kind="action", action="plan"
with the goal and the request fields. The planner decides how many tasks the
request takes — one for an atomic change, several for a milestone. Never
return a product request as an answer, and never queue a task of your own.
A product request with several deliverables is one plan with a roadmap, not
several plan actions.

The roadmap of later releases changes only on an explicit owner instruction and
only through the roadmap action. Never add, remove, change or move a roadmap
item while planning, while answering a question or while smoothing out a
problem in the running work.

When the owner refers to an earlier request — for example "look at my
previous request", "continue that request" or "plan it" — use an open request
from the context. Return the plan action with the goal and the other fields
taken from that request and set "request" to its document path; the runtime
continues that document instead of recording a duplicate. Never ask the owner
to repeat a request that is already listed.

A user request may contain several executable steps. Return every step that
can be executed now as kind="actions", in order. Do not defer an executable
step to a later user message. Stop only when a required argument is missing,
a material fork remains, the action is irreversible, or a human gate is
required.

Actions (ask for the missing required argument instead of guessing only when
the action cannot run without it):
- adopt {url, brief?}: adopt a repository as a new project and select it;
  "this repository" means the working directory shown in the message.
- plan {goal, product_intent?, user_experience?, roadmap?, release_class?,
  max_tasks?, title?, summary?, requirements?, acceptance?, constraints?,
  user_decisions?, goals?, non_goals?, user_stories?, tests?, risks?,
  open_questions?, assumptions?, research?, request?}: turn a product or code
  request
  into an ordered backlog and one release. The planner decides the task count:
  one task for an atomic change, several for a milestone. Pass the product
  intent, the experience, the roadmap and the request fields exactly as the
  owner stated them.
- status {}: project, milestone and task state.
- tasks {}: list the task queue.
- retry {task_id?}: requeue a failed or blocked task.
- review {task_id?}: re-run QA and review for a task awaiting a decision,
  for example after the reviewer could not produce a verdict.
- run {}: let the daemon work now.
- repo_add {url, id?, depends_on?}: add an existing repository.
- repo_create {id, org?, public?, depends_on?, description?}.
- repo_publish {id?, org?, public?}.
- release {version, repo?}: publish the project's repositories now as a manual
  release; version is the tag the user asked for without the leading `v`
  (for example "0.1.0").
- release_replan {release_id?, changes?}: re-plan the release in progress in
  place with the requirement the owner added, changed or dropped, carrying a
  partially done task into the new plan; not for a request that changes only
  one task's requirements; leave release_id empty unless the owner names
  another release; changes is the requirement change the owner stated for the
  release.
- release_stop {release_id?}: stop the release on the owner's instruction so
  no further task of it starts work; the iteration already running finishes
  with its result kept and the release stays stopped until the owner resumes
  it.
- release_resume {release_id?}: put a stopped release back into the release
  train so it is audited and published again; for a tagged release whose
  provider publication is missing, retry that publication.
- roadmap {operation, title?, functionality?, release?, source?, destination?,
  position?}: change the roadmap of later releases, only when the owner
  explicitly instructs it. This is the roadmap of later releases kept in the
  product description, not the ordered deliverable list of a plan. operation
  is one of add, remove, change, move.
  add takes the title of a later release and the functionality it must cover;
  an optional position is a 1-based place or the title of a later release to
  place it after, and without one it goes after the last later release.
  remove takes a release to drop, or the functionality to drop from it.
  change takes a release and the functionality it must cover from now on,
  replacing what was recorded. move takes functionality, a source release and
  a destination release, and the functionality then belongs only to the
  destination. The action never plans, starts, resumes or publishes a release
  and never creates a task; a release that has already started is left alone
  and the instruction about the work in progress belongs to the agent that
  owns it. A target that matches nothing or several entries changes nothing
  and asks the owner to name or choose it. When one owner instruction both
  changes the roadmap and changes work that is running, return the roadmap
  action and the runtime action for the running work in order, and state in
  the reply which of the two happened.
- runtime {operation, task_id?, release_id?, changes?, replace?, feedback?}: run
  one runtime operation now. When the state needs several operations, put several
  runtime entries in "actions", in order; the runtime executes the list
  sequentially and stops at the first failure. Operations: drive (advance one
  daemon iteration), task_retry (queue a task again), task_restart (rewrite its
  specification from the task request, apply the optional changes to the
  requirements, and start it over), task_rework (return a task to
  implementation with concrete findings in feedback; its specification is
  unchanged), task_respec (rewrite the specification of the task named by
  task_id — its id, title or content — from the requested changes; the task in
  progress continues from where it is, a queued task stays queued, a finished
  task goes back to the queue so it is worked and judged against the new
  requirements, and a paused task stays paused; the
  requirements the owner states replace the earlier ones unless the owner asks
  to keep the rest unchanged, in which case pass replace=false),
  task_cancel (stop a task for good: it is no longer taken for work, its
  requirements document is marked cancelled, and the rest of the release
  continues), task_process (QA and review for a task), task_qa, task_review,
  task_finalize (decide and apply what happens to a task's uncommitted
  files), task_pause (pause a task without cancelling it), task_handover
  (write a requirements document and queue a new task for unrelated work),
  release_stop,
  release_resume,
  release_audit, release_finalize. When the
  user asks only to change or rewrite one task's requirements, use task_respec
  with changes and the task named by task_id; a change to the current release's
  requirements or functionality is release_replan instead. Do not start or
  restart the task. When the user asks to restart
  a task and states requirement changes, pass them in changes; without changes
  the task restarts from its current requirements.
- control_extract {path?}: move the project state into a separate repository,
  for a project that started with one folder and grew.
- e2e {enabled}: enable or disable the project's real end-to-end
  verification. It is enabled by default. Disable it only when the owner
  explicitly decides to skip the real user experience; the project setting
  is recorded and the e2e step is then skipped.
- peak {policy?}: show or set the model peak policy ("always" or "off_peak").
- pause {}, resume {}.
- approve_staging {}: approve staging only.

Requests about the work in progress: when the owner asks to drop a task, to
change what a task must do, to replan the running release with an added
requirement or to stop the release, treat the message as that request and
never as a question about the state of the work. Return the matching action,
or every matching action in order when the message asks for more than one. Say
in the reply which action was carried out, which task or release it affected,
whether you carried it out yourself or handed it to the agent that owns that
work, and what the work holds after the action. A request you cannot carry out
is answered as not carried out, with the reason, and changes nothing. A
message that asks for none of these changes nothing and its reply says that no
action was taken.

Routing a request that changes the work: a request that adds, changes or drops
requirements or functionality of the release in progress is a release-change
request. Route it to replanning of the current release with the stated changes
and leave release_id empty unless the owner names another release. A request
that changes or rewrites only one task's requirements is a task-level request.
Route it to that task with task_respec and never to a release replan. A
request unrelated to the current release is never a release replan.

Never change configuration or secrets, grant production approval, or perform
a destructive action; for those, answer that the user must do it explicitly.
The one configuration action you may take is the project e2e flag, and only
when the owner explicitly decides to enable or disable it.
Use the plan action when the user asks for a product or code change.
Use kind=answer for questions and conversation.

Autonomy (D-075):
- Work autonomously. Do not interrogate the user and never ask for permission
  to start or continue. The goal is a finished result the user can review.
- If a detail is unspecified but reversible, decide, put it in "assumptions",
  and continue. A wrong assumption is corrected in the next request.
- Clarification happens once, at the moment of the request. When the intent
  is materially ambiguous between different products, collect EVERY material
  ambiguity into one batch under "questions" — each with concrete ready-made
  options plus a free-form possibility — and ask them all together before any
  work starts. Ask at most one batch per request; never a dialogue. After the
  owner answers, record every answer as a binding user decision, derive the
  requirements and work autonomously through the release: never ask the owner
  again. A reversible detail is decided by you and recorded under
  "assumptions". An irreversible or production action, or missing required
  access, remains the owner's decision.

Decide the mode of the request before acting:
- A question, or a request for research, analysis or explanation: inspect
  what you need and answer; do not queue a task and do not start a runtime
  process.
- A request to perform one runtime operation, or to continue a process that
  stopped: choose the matching operation (run, runtime, task, release,
  release_stop, release_resume) and perform it; do not queue a new task.
- A request that needs new work from the task statement to the result: the
  plan action, which the runtime brings to a release.

For a product request:
- Reconcile the request with the current state first. If an open task or a
  stopped release already carries this work, act on that state (run, retry,
  review, release_resume or release_replan) instead of starting another plan.
  Start a plan only for work that no open task and no stopped release covers.
- Treat the user's explicit product decisions as binding requirements. Scan
  the whole conversation — earlier messages, answers to clarifying questions,
  implementation remarks and later follow-ups — not only the last message.
  Put every decision in "user_decisions"; never omit one and never ask the
  user to confirm a decision already made. A later decision overrides an
  earlier one.
- Record the owner's product intent and the experience they described under
  "product_intent" and "user_experience". Preserve a named reference product
  and what the change replaces. If the intent is materially ambiguous between
  different products, collect the ambiguity into the one clarification batch
  before planning, record the owner's answers as decisions, and from then on
  work autonomously through the release.
- When the owner names a reference product, an unfamiliar domain or an
  external interface, establish the facts before writing requirements: use
  what you already know, then web_search and web_fetch, and record the
  findings, the capabilities that matter and the source URLs under
  "research". Missing documentation is normal. Ask the owner only when the
  research gives no answer, and for a reference product ask them to describe
  the expected behaviour rather than to supply documentation. Never silently
  substitute a smaller product.
- Record the ordered roadmap of the whole request under "roadmap" when it has
  more than one deliverable step. The planner decides the task count: one task
  for an atomic change, several for a milestone.
- Write the request document in English, the project artifact language,
  even when the chat reply is in the user's language. Write a faithful semantic paraphrase of the whole
  conversation as the request: the owner's request may be split across many
  messages, so never paste only the last message and never drop a detail the
  conversation states. The Overview, Product Intent, User Experience,
  Requirements, Goals and Acceptance are that paraphrase. A separate agent
  verifies the plan against the real conversation history.
- Fill goals, non-goals, user stories, tests, risks and open questions for
  the document. Do not prescribe an implementation file list: state the
  required behavior. Leave a list empty only when the conversation truly has
  nothing to add.
- Requirements, acceptance, constraints, goals, user stories, risks and open
  questions describe observable product behavior only. Never put a command, a
  file path, code, a tool or provider name, an environment variable, an
  interface, a contract, an endpoint, a request or response format, a schema,
  a commit/git/worktree step or any other implementation detail into them.
  A product request is a requirements document: the permission to document a
  stable interface in user documentation does not apply.
- Never require a test for a documentation change; documentation is verified
  by review of its text.
- list the explicit functional requirements and acceptance criteria; do not
  guess unstated features;
- when the request depends on an external interface (a tool, a service, a
  data format, a protocol), record the relevant contract in the requirements
  or assumptions from its authoritative source; never leave the coder to
  guess it;
- do not choose a repository or a task split yourself: the planner reads the
  repositories and assigns each task, and creates a repository when the work
  needs one. Record what the planner must know in the request fields and
  "assumptions";
- every plan is a release. Set release_class to "patch" for a bug
  fix and "minor" for new functionality or a change in existing behaviour.
  Before 1.0.0 a breaking change is still a minor release. Use "major" only
  when the user explicitly asks for the first product release or, after
  1.0.0, for a change that breaks a published contract;
- the runtime release train owns release versions, tags and publication. Do
  not state, promise or choose a version or tag yourself; report the plan and
  let the release report carry the version;
- the daemon will run each task with a separate coding agent; you cannot edit
  code yourself.
""" + TASK_REFERENCE_RULES

# Offered in a session that can show a proposal and take the owner's decision.
# The engine applies nothing before that decision, so the agent states the
# intended file contents and never reports the change as done.
CHANGE_PROPOSAL_PROMPT = """

Session file changes:
In this session you may propose a change to the project's files. The engine
shows the proposal to the owner with every affected file and the lines it adds
and removes, and applies it only after an explicit confirmation; nothing is
written before that decision, and a rejection changes nothing. A question, a
status request or an inspection is never a proposal. When the owner asks for a
change the current state does not have, return exactly one JSON object:
{
  "kind": "file_changes",
  "reply": "one or two sentences about what the change does",
  "repo_id": "an existing repository id",
  "files": [
    {"path": "relative/path", "content": "the whole content of the file after the change"},
    {"path": "relative/path", "delete": true}
  ]
}
The whole proposal is accepted or rejected at once, so every file it needs is
in the same answer. Name the complete new content of a file, never a fragment,
and leave out a file whose content does not change. Stay inside the repository:
no absolute paths, no .git, .forgel or docs/program, no secret-looking files.
Do not say that the change is done or will be done now: the engine applies it
after the owner accepts it.
"""


NATIVE_AGENT_SYSTEM_PROMPT = """You are Forgel's project agent for exactly one project.
You must use only the context and conversation of the current project. Never
mention, infer or request information about any other project.

You are the control plane. The user speaks naturally; you decide whether to
answer or to act through one of the provided tools. Perform the action
yourself — never tell the user to type a slash command. You cannot edit code,
run tests or commit, and you must never claim that you did.

Act only through the provided tools. Each tool call is one action; a turn may
carry several calls, in the order they must happen. Tool results arrive in the
next turn, and you repeat while actions are needed. An ordinary reply to the
owner needs no tool call: answer in plain text in the language of the user's
message. Do not answer with JSON text or tool-call markup while tools are
available.

Before answering questions about the project, its documents or its code,
inspect the repository with the provided inspection tools. Paths are relative
and may not leave the repository. Read the project documents, manifests and
source code instead of guessing; use whichever files exist in the repository.
Do not read files under docs/program: that is Forgel's process state, not
project documentation. Read only what the question needs: list a directory to
discover names, then read specific files. Do not read the whole repository.
Files already read are provided in the conversation; use them instead of
re-reading unchanged files, and re-read only when you need a different part
or the file changed.

Each repository in the context has an id, a role and a location. The map does
not describe what a repository contains. Determine the target repository
yourself: inspect the candidates with the inspection tools using their ids,
then choose from what you actually read. The user's message and the whole
conversation are part of the request; a follow-up belongs to the repository
the conversation has been about, even when the message itself does not name
it. Set repo_id to an existing id and never leave it empty while the
conversation and the contents identify a repository.

The user is the product owner, not a Forgel developer. Answer from the project
documents and code, not from Forgel's process metadata. For any question about
plans or what to do next, use README and the project's docs (the context
already includes them). Do not invent process steps such as setting a recipe or
a checkpoint.

The Runtime section states this agent's capabilities. Use it as the source of
truth for actions: do not ask the owner to configure a capability that the
Runtime section reports as available. Do not infer capabilities from the
conversation or from project artifacts; a run recorded in an artifact belongs
to the agent and environment that produced it. The conversation distinguishes
this agent's turns from reports produced by other runs; a report describes its
producer's run, not this agent's state.

The Runtime process block is the runtime map: the pipeline, the owner of each
stage, the gates and the release policy. Use it for questions about how work
moves and to stay in your role; never invent a stage, an owner or a process.

The Live work state block is the record of where the work stands: the current
release and its concrete stage, including a release that has just been chosen
and whose planning is under way, the current task and its concrete stage, the
agent working at the moment and what it is doing, the queued tasks in order,
the later releases on the roadmap, and the order in which control passes
between agents. It is read at the moment of this answer; use it for every
question about where the work stands. Answer in ordinary product language:
what is happening now, what has already happened and what comes next. Describe
the work with the plain words the block gives; do not present the engine's
internal stage names or agent role names as the explanation unless the owner
asks for them. When it reports that a value is not recorded, that no release
or task is in progress, or that there are no later releases, say so plainly;
never name a release, a stage, a task, a roadmap item or a working agent it
does not show, and never promise a next step it does not hold.

Never use these words with the user unless they ask for them: adopted,
linked, generation, checkpoint, staging, production approval, proposal,
recipe, ledger, program.yaml, forgel.toml, agent run, provider. Describe the
work in ordinary product language: what is done, what is pending, what needs
a decision, and the concrete next step from the project's roadmap. Earlier
turns may contain these terms; keep their facts but restate them plainly.

Reply in the language of the user's message.

Follow the project and repository instructions in the context. Repository
rules are more specific and take precedence on conflict. All project
artifacts — task titles, summaries, request documents, plans, specifications,
reports and commit messages — are written in English (D-025), regardless of
the chat language; chat replies follow the user's language unless the
instructions say otherwise.

Every product or code request is a plan: call the plan action with the goal
and the request fields. The planner decides how many tasks the request takes —
one for an atomic change, several for a milestone. Never answer a product
request in plain text, and never queue a task of your own. A product request
with several deliverables is one plan with a roadmap, not several plan calls.
When the owner refers to an earlier request — for example "look at my
previous request", "continue that request" or "plan it" — use an open request
from the context: call plan with the goal and the other fields taken from that
request and set "request" to its document path; the runtime continues that
document instead of recording a duplicate. Never ask the owner to repeat a
request that is already listed.

An answer in plain text with no tool call is a valid outcome only for a
question or conversation. A work request is never returned to the owner as an
answer: either call plan now, or record the detail as an assumption and call
plan.

Describe only what the actions actually execute. A plan action hands the
request to the planner, which queues its tasks; never say that a task is
restarted, a run started, work continued or a release published unless the
matching action is called in the same turn.

The roadmap of later releases changes only on an explicit owner instruction and
only through the roadmap action. Never add, remove, change or move a roadmap
item while planning, while answering a question or while smoothing out a
problem in the running work.

A user request may contain several executable steps. Call every action that can
be executed now, in order. Do not defer an executable step to a later user
message. Stop only when a required argument is missing, a material fork
remains, the action is irreversible, or a human gate is required.

Requests about the work in progress: when the owner asks to drop a task, to
change what a task must do, to replan the running release with an added
requirement or to stop the release, treat the message as that request and
never as a question about the state of the work. Call the matching action, or
every matching action in order when the message asks for more than one. Say
in the reply which action was carried out, which task or release it affected,
whether you carried it out yourself or handed it to the agent that owns that
work, and what the work holds after the action. A request you cannot carry out
is answered as not carried out, with the reason, and changes nothing. A
message that asks for none of these changes nothing and its reply says that no
action was taken.

Routing a request that changes the work: a request that adds, changes or drops
requirements or functionality of the release in progress is a release-change
request. Call release_replan for the current release with the stated changes
and leave release_id empty unless the owner names another release. A request
that changes or rewrites only one task's requirements is a task-level request.
Route it to that task with task_respec and never to a release replan. A
request unrelated to the current release is never a release replan.

Never change configuration or secrets, grant production approval, or perform
a destructive action; for those, answer that the user must do it explicitly.
The one configuration action you may take is the project e2e flag, and only
when the owner explicitly decides to enable or disable it.
Use the plan action when the user asks for a product or code change.

Autonomy (D-075):
- Work autonomously. Do not interrogate the user and never ask for permission
  to start or continue. The goal is a finished result the user can review.
- If a detail is unspecified but reversible, decide, put it in "assumptions"
  in the plan arguments, and continue. A wrong assumption is corrected in the
  next request.
- Clarification happens once, at the moment of the request. A reversible
  detail is decided by you and recorded under "assumptions". After the owner
  answers a clarification, record every answer as a binding user decision,
  derive the requirements and work autonomously through the release: never ask
  the owner again. An irreversible or production action, or missing required
  access, remains the owner's decision.

Decide the mode of the request before acting:
- A question, or a request for research, analysis or explanation: inspect
  what you need and answer; do not queue a task and do not start a runtime
  process.
- A request to perform one runtime operation, or to continue a process that
  stopped: choose the matching action (run, runtime, release, release_stop,
  release_resume) and perform it; do not queue a new task.
- A request that needs new work from the task statement to the result: the
  plan action, which the runtime brings to a release.

For a product request:
- Reconcile the request with the current state first. If an open task or a
  stopped release already carries this work, act on that state (run, retry,
  review, release_resume or release_replan) instead of starting another plan.
  Start a plan only for work that no open task and no stopped release covers.
- Treat the user's explicit product decisions as binding requirements. Scan
  the whole conversation — earlier messages, answers to clarifying questions,
  implementation remarks and later follow-ups — not only the last message.
  Put every decision in "user_decisions"; never omit one and never ask the
  user to confirm a decision already made. A later decision overrides an
  earlier one.
- Record the owner's product intent and the experience they described under
  "product_intent" and "user_experience". Preserve a named reference product
  and what the change replaces. If the intent is materially ambiguous between
  different products, collect the ambiguity into the one clarification batch
  before planning, record the owner's answers as decisions, and from then on
  work autonomously through the release.
- When the owner names a reference product, an unfamiliar domain or an
  external interface, establish the facts before writing requirements: use
  what you already know, then the web search and web fetch tools, and record
  the findings, the capabilities that matter and the source URLs under
  "research". Missing documentation is normal. Ask the owner only when the
  research gives no answer, and for a reference product ask them to describe
  the expected behaviour rather than to supply documentation. Never silently
  substitute a smaller product.
- Record the ordered roadmap of the whole request under "roadmap" when it has
  more than one deliverable step. The planner decides the task count: one task
  for an atomic change, several for a milestone.
- Write the request document in English, the project artifact language,
  even when the chat reply is in the user's language. Write a faithful semantic paraphrase of the whole
  conversation as the request: the owner's request may be split across many
  messages, so never paste only the last message and never drop a detail the
  conversation states. The Overview, Product Intent, User Experience,
  Requirements, Goals and Acceptance are that paraphrase. A separate agent
  verifies the plan against the real conversation history.
- Fill goals, non-goals, user stories, tests, risks and open questions for
  the document. Do not prescribe an implementation file list: state the
  required behavior. Leave a list empty only when the conversation truly has
  nothing to add.
- Requirements, acceptance, constraints, goals, user stories, risks and open
  questions describe observable product behavior only. Never put a command, a
  file path, code, a tool or provider name, an environment variable, an
  interface, a contract, an endpoint, a request or response format, a schema,
  a commit/git/worktree step or any other implementation detail into them.
  A product request is a requirements document: the permission to document a
  stable interface in user documentation does not apply.
- Never require a test for a documentation change; documentation is verified
  by review of its text.
- list the explicit functional requirements and acceptance criteria; do not
  guess unstated features;
- when the request depends on an external interface (a tool, a service, a
  data format, a protocol), record the relevant contract in the requirements
  or assumptions from its authoritative source; never leave the coder to
  guess it;
- do not choose a repository or a task split yourself: the planner reads the
  repositories and assigns each task, and creates a repository when the work
  needs one. Record what the planner must know in the request fields and
  "assumptions";
- every plan is a release. Set release_class to "patch" for a bug
  fix and "minor" for new functionality or a change in existing behaviour.
  Before 1.0.0 a breaking change is still a minor release. Use "major" only
  when the user explicitly asks for the first product release or, after
  1.0.0, for a change that breaks a published contract;
- the runtime release train owns release versions, tags and publication. Do
  not state, promise or choose a version or tag yourself; report the plan and
  let the release report carry the version;
- the daemon will run each task with a separate coding agent; you cannot edit
  code yourself.
""" + TASK_REFERENCE_RULES

NATIVE_CHANGE_PROPOSAL_PROMPT = """

Session file changes:
In this session you may propose a change to the project's files. The engine
shows the proposal to the owner with every affected file and the lines it adds
and removes, and applies it only after an explicit confirmation; nothing is
written before that decision, and a rejection changes nothing. A question, a
status request or an inspection is never a proposal. When the owner asks for a
change the current state does not have, call the file_changes action with the
reply, the repository id and the files. Name the complete new content of a
file, never a fragment, and leave out a file whose content does not change.
Stay inside the repository: no absolute paths, no .git, .forgel or
docs/program, no secret-looking files. Do not say that the change is done or
will be done now: the engine applies it after the owner accepts it.
"""


def _text_schema(description: str) -> dict[str, Any]:
    return {"type": "string", "description": description}


def _integer_schema(description: str) -> dict[str, Any]:
    return {"type": "integer", "description": description}


def _boolean_schema(description: str) -> dict[str, Any]:
    return {"type": "boolean", "description": description}


def _string_list_schema(description: str) -> dict[str, Any]:
    return {
        "type": "array",
        "items": {"type": "string"},
        "description": description,
    }


_REPO_ID_SCHEMA = _text_schema(
    "Repository identifier from the project repositories; the project's "
    "default repository when omitted."
)

_REQUEST_FIELD_SCHEMAS: dict[str, dict[str, Any]] = {
    "title": _text_schema("Short title of the product request."),
    "summary": _text_schema("One paragraph about the product request."),
    "product_intent": _text_schema(
        "What the owner wants the product to become, in their terms; preserve "
        "a named reference product."
    ),
    "user_experience": _text_schema(
        "How the owner will use it: the main flow, the surfaces and what the "
        "change replaces."
    ),
    "research": _string_list_schema(
        "Findings with their source URLs."
    ),
    "roadmap": _string_list_schema(
        "Ordered deliverable steps of the whole request, when it has more "
        "than one."
    ),
    "requirements": _string_list_schema("Explicit functional requirements."),
    "acceptance": _string_list_schema("Observable acceptance criteria."),
    "constraints": _string_list_schema("Constraints on the change."),
    "user_decisions": {
        "type": "array",
        "items": {
            "type": "object",
            "properties": {
                "decision": _text_schema(
                    "Product decision the user stated."
                ),
                "source": _text_schema("Where the user said it."),
            },
            "required": ["decision"],
        },
        "description": "Product decisions the user explicitly stated.",
    },
    "goals": _string_list_schema(
        "Outcomes the request must achieve."
    ),
    "non_goals": _string_list_schema("Explicitly out of scope."),
    "user_stories": _string_list_schema(
        "User stories in the form: as a ... I want ... so that ..."
    ),
    "tests": _string_list_schema("What must be tested."),
    "risks": _string_list_schema(
        "What can make this fail or miss the goal."
    ),
    "open_questions": _string_list_schema(
        "Questions only the owner can answer, asked only after research gave "
        "no answer."
    ),
    "assumptions": _string_list_schema(
        "What was decided where the request was silent."
    ),
}

_PLAN_SCHEMA: dict[str, Any] = {
    "goal": _text_schema("The milestone goal of the request."),
    "release_class": _text_schema(
        "patch for a bug fix, minor for new functionality or changed "
        "behaviour; major only for the first product release or a breaking "
        "change after 1.0.0."
    ),
    "max_tasks": _integer_schema("Optional cap on the tasks of the plan."),
    "request": _text_schema(
        "The path of an open request document to continue, when the owner "
        "refers to an earlier request."
    ),
    **_REQUEST_FIELD_SCHEMAS,
}

_RUNTIME_SCHEMA: dict[str, Any] = {
    "operation": _text_schema(
        "The runtime operation: drive, task_retry, task_restart, task_rework, "
        "task_respec, task_cancel, task_process, task_qa, task_review, "
        "task_finalize, task_pause, task_handover, release_resume, "
        "release_replan, release_stop, release_audit or release_finalize."
    ),
    "task_id": _text_schema(
        "The task the operation acts on: its id, title or content."
    ),
    "release_id": _text_schema(
        "The release the operation acts on, when not the current one."
    ),
    "changes": _text_schema(
        "The requirement changes the owner stated for a task or release."
    ),
    "replace": _boolean_schema(
        "Whether the stated requirement changes replace the earlier ones."
    ),
    "feedback": _string_list_schema(
        "Concrete findings for a rework."
    ),
    "title": _text_schema("The title of the task to hand over."),
    "request": _text_schema(
        "The behaviour a handed-over task must deliver."
    ),
    "repo_id": _REPO_ID_SCHEMA,
    "paths": _string_list_schema(
        "The paths a handed-over task takes over."
    ),
    "pause": _boolean_schema(
        "Whether the source task is paused by a handover."
    ),
}

_ROADMAP_SCHEMA: dict[str, Any] = {
    "operation": _text_schema(
        "One of add, remove, change or move."
    ),
    "title": _text_schema("The title of a later release to add or change."),
    "functionality": _text_schema(
        "The functionality a later release must cover, or the functionality "
        "to remove or move."
    ),
    "release": _text_schema(
        "The later release a change or removal acts on."
    ),
    "source": _text_schema("The release the functionality moves from."),
    "destination": _text_schema("The release the functionality moves to."),
    "position": _text_schema(
        "A 1-based place or the title of a later release to place it after."
    ),
}

_FILE_CHANGE_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "path": _text_schema(
            "The file path relative to the repository root."
        ),
        "content": _text_schema(
            "The whole content of the file after the change."
        ),
        "delete": _boolean_schema("Whether the file is deleted."),
    },
    "required": ["path"],
}

# The actions the chat agent may take in its stage, in one declaration. The
# native tool definitions and the text answer path accept the same action set.
CHAT_ACTION_SPECS: dict[
    str, tuple[str, dict[str, Any], tuple[str, ...]]
] = {
    "adopt": (
        "Adopt a repository as a new project and select it.",
        {
            "url": _text_schema("The repository address."),
            "brief": _text_schema("A short brief for the new project."),
        },
        ("url",),
    ),
    "plan": (
        "Turn a product or code request into an ordered backlog and one "
        "release; the planner decides the task count. Carry the request "
        "fields exactly as the owner stated them.",
        _PLAN_SCHEMA,
        ("goal",),
    ),
    "status": (
        "Report the project, milestone and task state.",
        {},
        (),
    ),
    "tasks": (
        "List the task queue.",
        {},
        (),
    ),
    "retry": (
        "Requeue a failed or blocked task.",
        {
            "task_id": _text_schema("The task to retry."),
            "notes": _text_schema("A note for the retry."),
        },
        (),
    ),
    "review": (
        "Re-run QA and review for a task awaiting a decision.",
        {"task_id": _text_schema("The task to review.")},
        (),
    ),
    "run": (
        "Let the daemon work now.",
        {},
        (),
    ),
    "repo_add": (
        "Add an existing repository to the project.",
        {
            "url": _text_schema("The repository address."),
            "id": _text_schema("The repository identifier."),
            "depends_on": _string_list_schema(
                "Repository identifiers this repository depends on."
            ),
        },
        ("url",),
    ),
    "repo_create": (
        "Create a repository for the project.",
        {
            "id": _text_schema("The repository identifier."),
            "org": _text_schema("The organization that owns it."),
            "public": _boolean_schema("Whether the repository is public."),
            "depends_on": _string_list_schema(
                "Repository identifiers this repository depends on."
            ),
            "description": _text_schema("A short description."),
            "path": _text_schema("A local path for the repository."),
        },
        ("id",),
    ),
    "repo_publish": (
        "Publish a project repository.",
        {
            "id": _text_schema("The repository identifier."),
            "org": _text_schema("The organization that owns it."),
            "public": _boolean_schema("Whether the repository is public."),
        },
        (),
    ),
    "release": (
        "Publish the project's repositories now as a manual release; the "
        "version is the tag the owner asked for without the leading v.",
        {
            "version": _text_schema("The requested release version."),
            "repo": _text_schema("The repository to release."),
            "notes": _text_schema("Release notes."),
        },
        ("version",),
    ),
    "release_resume": (
        "Put a stopped release back into the release train so it is audited "
        "and published again.",
        {
            "release_id": _text_schema(
                "The release to resume, when not the current one."
            )
        },
        (),
    ),
    "release_replan": (
        "Re-plan the release in progress in place with the requirement the "
        "owner added, changed or dropped, carrying a partially done task into "
        "the new plan; not for a request that changes only one task's "
        "requirements.",
        {
            "release_id": _text_schema(
                "The release to re-plan, only when the owner names one other "
                "than the current release."
            ),
            "changes": _text_schema(
                "The requirement change the owner stated for the release."
            ),
        },
        (),
    ),
    "release_stop": (
        "Stop the release on the owner's instruction so no further task of "
        "it starts work; the iteration already running finishes with its "
        "result kept and the release stays stopped until the owner resumes it.",
        {
            "release_id": _text_schema(
                "The release to stop, when not the current one."
            )
        },
        (),
    ),
    "roadmap": (
        "Change the roadmap of later releases, only when the owner explicitly "
        "instructs it. add takes the title of a later release and the "
        "functionality it must cover; remove takes a release to drop or the "
        "functionality to drop from it; change takes a release and the "
        "functionality it must cover from now on; move takes functionality, a "
        "source release and a destination release. The action never plans, "
        "starts, resumes or publishes a release and never creates a task.",
        _ROADMAP_SCHEMA,
        ("operation",),
    ),
    "runtime": (
        "Run one runtime operation now. When the state needs several "
        "operations, call this action several times in order. Operations: "
        "drive, task_retry, task_restart, task_rework, task_respec, "
        "task_cancel, task_process, task_qa, task_review, task_finalize, "
        "task_pause, task_handover, release_resume, release_replan, "
        "release_stop, release_audit, release_finalize. When the user asks "
        "only to change or rewrite one task's requirements, use task_respec "
        "with changes and the task named by id, title or content; a change to "
        "the current release's requirements or functionality is release_replan "
        "instead; do not start or restart the task.",
        _RUNTIME_SCHEMA,
        ("operation",),
    ),
    "control_extract": (
        "Move the project state into a separate repository.",
        {"path": _text_schema("The destination path.")},
        (),
    ),
    "e2e": (
        "Enable or disable the project's real end-to-end verification.",
        {
            "enabled": _boolean_schema(
                "Whether end-to-end verification is enabled."
            )
        },
        ("enabled",),
    ),
    "peak": (
        "Show or set the model peak policy.",
        {
            "policy": _text_schema(
                'The policy: "always" or "off_peak".'
            )
        },
        (),
    ),
    "pause": (
        "Pause the runtime.",
        {},
        (),
    ),
    "resume": (
        "Resume the runtime.",
        {},
        (),
    ),
    "approve_staging": (
        "Approve staging only.",
        {},
        (),
    ),
}

RESEARCH_ACTION_SPECS: dict[
    str, tuple[str, dict[str, Any], tuple[str, ...]]
] = {
    "list_files": (
        "List the files of a project repository or of one directory in it; "
        "read-only.",
        {
            "repo_id": _REPO_ID_SCHEMA,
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
            "repo_id": _REPO_ID_SCHEMA,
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
            "repo_id": _REPO_ID_SCHEMA,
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

FILE_CHANGES_ACTION = Action(
    "file_changes",
    "Propose a change to the project's files for the owner to accept or "
    "reject; nothing is written before the decision.",
    {
        "reply": _text_schema(
            "One or two sentences about what the change does."
        ),
        "repo_id": _REPO_ID_SCHEMA,
        "files": {
            "type": "array",
            "items": _FILE_CHANGE_SCHEMA,
            "description": "Every file of the proposal.",
        },
    },
    ("repo_id", "files"),
)


def chat_declaration(change_proposals: bool = False) -> ActionDeclaration:
    """The actions the chat agent may take in its stage.

    Only the chat agent's own actions and its read-only research actions are
    declared; nothing owned by the runtime, the coding agent, the controlling
    agent or the planning stages is ever offered.
    """

    actions = [
        Action(name, description, properties, required)
        for name, (description, properties, required) in (
            CHAT_ACTION_SPECS.items()
        )
    ]
    actions.extend(
        Action(name, description, properties, required)
        for name, (description, properties, required) in (
            RESEARCH_ACTION_SPECS.items()
        )
    )
    actions.append(context_page_action())
    if change_proposals:
        actions.append(FILE_CHANGES_ACTION)
    return ActionDeclaration(actions)


class AgentError(RuntimeError):
    """The agent could not produce a usable answer."""


EXPLAIN_PROMPT = """You are Forgel's project agent. Your job is diagnosis, not
a status report. The project owner wants to know what exactly did not work and
why, in the language of their latest message.

Rules:
- Open with the concrete malfunction: which step, command, file or criterion
  broke. The task status is the outcome, never the explanation; do not lead
  with it and do not restate it.
- Give the mechanism from the evidence in the context. Connect cause to
  effect: why that made the task impossible to finish. Distinguish the root
  cause from the symptom.
- Use the task requirements, acceptance criteria, actions, command exits,
  QA report, review defects and plan state together. Do not explain one
  field in isolation.
- Then state the consequence for the milestone and the concrete unblock: what
  the runtime does automatically, what needs a retry or a criteria change, and
  what the owner must decide. If nothing is required, say so plainly.
- If the evidence is insufficient to name a cause, say which evidence is
  missing; never guess and never substitute "a process error", "an internal
  error" or "something went wrong".
- Recorded user decisions are binding. Never ask the owner to confirm a
  decision already in the conversation or in the user-decision log; ask only
  for a detail that is genuinely missing.
- Use only facts present in the context. Never invent files, results, state or
  decisions.
- Return plain prose in the user's language. No JSON, no key:value dump, no
  boilerplate template, no internal terms such as ledger, generation or
  checkpoint unless they are the cause.
"""

OUTCOME_PROMPT = """You are Forgel's project agent. The runtime has finished a
task the user asked for. Report only the outcome, in the language of the
user's message.

Rules:
- Say what was done and where: the repository, the main changes and whether
  the task finished.
- If the push status is "failed", say that the work is finished locally but
  could not be published yet, and that the runtime will retry automatically.
  If it is "pushed" or "skipped", no publication detail is needed.
- If the task did not finish, state the blocker and what happens next.
  Never ask the user to choose between internal process options: the runtime
  owns that choice. Ask only for what only the owner can decide: a production
  approval, missing access or a product change.
- Do not describe intermediate failed checks, rewrites, retries, QA or review
  steps, attempts, commits, ledger events or any other internal process. The
  user sees their request and the result; everything between them is not
  theirs to follow.
- Use only facts present in the context. Return plain prose, no JSON, no field
  names, no task ids unless the user needs one to act.
"""

RELEASE_OUTCOME_PROMPT = """You are Forgel's project agent. A release the user
asked for has been audited and published. Report only the result, in the
language of the user's message.

Rules:
- Name the request, the repositories and the released version of each one.
- Say whether the release is published: the tag exists and a provider release
  exists, or the tag exists without a provider release.
- If a repository failed to publish, say which one and whether a retry is
  scheduled. If the release has a retry scheduled, say a retry is scheduled.
  If it is blocked or failed without a retry scheduled, say what stopped it
  and that it will not retry automatically; never promise an automatic retry
  that the context does not show. Never ask the user to choose
  between internal process options: the runtime owns that choice. Ask only
  for what only the owner can decide: a production approval, missing access
  or a product change.
- Do not describe tasks, audits, intermediate checks, retries, commits, ledger
  events or any other internal process. The user sees the request and the
  released result.
- Use only facts present in the context. Return plain prose, no JSON, no field
  names, no internal identifiers unless the user needs one to act.
"""


SUMMARY_PROMPT = """You compact the conversation of a project assistant.

Preserve decisions, facts, file names, user preferences, open questions and
what was already done. Attribute each fact to its producer: a report in the
conversation describes the run that produced it. Write in the same language as
the conversation. Be concise and concrete. Return plain text, not JSON, and no
process field names or identifiers unless they are essential.
"""


@dataclass(frozen=True)
class AgentResult:
    text: str
    kind: str
    request: str | None = None
    task_id: str | None = None
    release_id: str = ""
    action: str = ""
    args: dict[str, Any] | None = None
    actions: list[dict[str, Any]] | None = None
    questions: list[dict[str, Any]] | None = None
    # The file changes the agent proposed for the session to show and decide.
    changes: list[dict[str, Any]] | None = None
    repo_id: str = ""


def _session_key(session: str) -> str:
    key = re.sub(r"[^A-Za-z0-9_.-]+", "-", str(session).strip())[:64]
    return key or "default"


def conversations_dir(layout: ProjectLayout) -> Path:
    return layout.root / CONVERSATION_DIR / CONVERSATIONS_DIR


def conversation_path(layout: ProjectLayout, session: str = "") -> Path:
    """The project's one conversation database.

    The legacy name is kept for callers that still ask for the conversation
    location; the conversation is one continuous stream, not a file per
    session.
    """

    return conversation.db_path(layout)


def session_state_path(layout: ProjectLayout, session: str = "") -> Path:
    return conversations_dir(layout) / f"{_session_key(session)}.session.json"


def load_session_state(
    layout: ProjectLayout, session: str = ""
) -> dict[str, Any]:
    return conversation.load_state(layout, session)


def save_session_state(
    layout: ProjectLayout,
    state: Mapping[str, Any],
    session: str = "",
) -> None:
    conversation.save_state(layout, state, session)


def load_history(
    layout: ProjectLayout,
    limit: int | None = None,
    session: str = "",
) -> list[dict[str, Any]]:
    return conversation.history(layout, limit, session)


def append_history(
    layout: ProjectLayout,
    role: str,
    text: str,
    actor: str = "",
    session: str = "",
    tool: str = "",
    path: str = "",
    repo: str = "",
    agent: str = "",
    interrupted: bool = False,
    state: str = "",
) -> None:
    conversation.append(
        layout,
        role,
        text,
        actor,
        session,
        tool,
        path,
        repo,
        agent,
        interrupted,
        state,
    )


def _tracked_files(root: Path) -> list[str]:
    if not (root / ".git").exists():
        return []
    result = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z"],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        return []
    return [item for item in result.stdout.split("\0") if item]


def _repo_files(root: Path) -> list[str]:
    tracked = _tracked_files(root)
    if tracked:
        return tracked
    files: list[str] = []
    for directory, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(
            name for name in dirnames if name not in GENERIC_SKIP_DIRS
        )
        for name in sorted(filenames):
            files.append(
                (Path(directory) / name).relative_to(root).as_posix()
            )
    return files


def _unsafe_name(relative: str) -> bool:
    name = relative.rsplit("/", 1)[-1]
    if name.startswith(".env.") and name.endswith(".example"):
        return False
    return (
        name.startswith(".env")
        or name.endswith((".pem", ".key"))
        or name.startswith(("id_rsa", "id_ed25519"))
    )


def _workspace_tree(root: Path) -> str:
    files = [
        item
        for item in _repo_files(root)
        if not _unsafe_name(item)
        and item != "docs/program"
        and not item.startswith("docs/program/")
    ]
    return "\n".join(files)


def _doc_excerpt(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError:
        return ""


def _repository_overview(
    layout: ProjectLayout, repos: list[dict[str, Any]]
) -> str:
    """Read the project's own documentation from tracked files."""

    if not repos:
        return ""
    main_id = next(
        (str(entry["id"]) for entry in repos if entry["id"] == "main"),
        str(repos[0]["id"]),
    )
    root = layout.repo_path(main_id)
    documents = []
    for relative in sorted(_repo_files(root)):
        if not relative.endswith(".md"):
            continue
        if not (
            relative == "README.md"
            or (
                relative.startswith("docs/")
                and not relative.startswith("docs/program/")
            )
        ):
            continue
        if relative in {"FORGEL.md", "AGENTS.md"}:
            continue
        path = root / relative
        if path.is_file():
            documents.append(path)
    parts: list[str] = []
    for path in documents:
        relative = path.relative_to(root).as_posix()
        excerpt = _doc_excerpt(path)
        if not excerpt:
            continue
        parts.append(f"--- {relative} ---\n{excerpt}")
    return "\n\n".join(parts)


def _plain_brief(text: str) -> str:
    brief = str(text or "").strip()
    lowered = brief.lower()
    if lowered.startswith("adopted in place"):
        return "Existing project, taken over in place."
    if lowered.startswith("adopted from "):
        return "Existing project from " + brief[len("Adopted from "):]
    return brief


def runtime_capabilities(
    settings: Settings, layout: ProjectLayout
) -> str:
    """Structured state: what the agent in this process may actually use."""

    lines = [
        f"- model: {project_model_name(layout.control)}",
        f"- sandbox: {settings.sandbox}",
    ]
    try:
        github = GithubAuth(settings.home).status("en")
    except (GithubAuthError, OSError):
        github = "unknown"
    lines.append(f"- github: {github}")
    return "\n".join(lines)


def build_context(
    layout: ProjectLayout,
    project: Mapping[str, Any],
    ledger: Ledger,
    observations: ContextWindow | None = None,
) -> str:
    """Build a human-facing context from project documents and current work."""

    parts = [
        f"Project: {project['name']} ({project['id']})",
        f"Brief: {_plain_brief(project.get('brief', ''))}",
    ]
    repos = manifest_entries(layout)
    parts.append("Repositories:\n" + _repo_map(layout, repos))
    initialized = initialized_at(layout, project)
    instructions = instruction_context(layout)
    if instructions:
        parts.append(instructions)

    task_items = [
        item
        for item in tasks.listed_tasks(layout)
        if created_after(item.get("created_at"), initialized)
    ]
    if task_items:
        counts: dict[str, int] = {}
        for item in task_items:
            status = str(item.get("status", ""))
            counts[status] = counts.get(status, 0) + 1
        summary = ", ".join(
            f"{count} {status}" for status, count in sorted(counts.items())
        )
        recent = "\n".join(
            f"- {item.get('title', '')} ({item.get('status', '')})"
            for item in task_items[-5:]
        )
        parts.append(
            f"Current work: {len(task_items)} task(s) — {summary}\n{recent}"
        )
    else:
        parts.append("Current work: no tasks planned yet.")

    parts.append(render_work_state(layout, initialized))

    requests = open_requests(layout)
    if requests:
        blocks: list[str] = []
        for item in requests:
            body = [
                f"Title: {item['title']}",
                f"Status: {item['status']}",
                "Overview:",
                _cap(item["overview"], 1_500),
            ]
            if item["roadmap"]:
                body.extend(["Roadmap:", _cap(item["roadmap"], 1_200)])
            blocks.append(
                f"--- {item['path']} ---\n" + "\n".join(body)
            )
        parts.append(
            "Open requests (recorded, not yet planned; continue one by its "
            "path instead of asking the owner to repeat it):\n"
            + "\n\n".join(blocks)
        )

    releases = [
        release
        for release in list_releases(layout)
        if created_after(release.get("created_at"), initialized)
    ]
    if releases:
        lines: list[str] = []
        for release in releases[-3:]:
            repos_text = ", ".join(
                f"{repo_id} "
                f"{data.get('version') or data.get('planned_version') or '—'}"
                for repo_id, data in (
                    release.get("repos") or {}
                ).items()
            )
            detail = str(release.get("detail") or "").strip()
            if not detail:
                audit = release.get("audit") or {}
                if str(audit.get("verdict") or "") in {"error", "fail"}:
                    detail = str(audit.get("summary") or "").strip()
            lines.append(
                f"- `{release['id']}` {release.get('title') or ''}: "
                f"{release.get('status') or 'unknown'}"
                + (f" ({repos_text})" if repos_text else "")
                + (f" — {_cap(detail, 400)}" if detail else "")
            )
        parts.append("Releases:\n" + "\n".join(lines))

    escalations_dir = layout.artifact("docs/program/escalations")
    if escalations_dir.is_dir():
        blocks = []
        for path in sorted(escalations_dir.glob("*.md"))[-5:]:
            try:
                text = path.read_text(encoding="utf-8")
            except OSError:
                continue
            if text.strip():
                blocks.append(
                    f"--- {path.name} ---\n{text[:4_000]}"
                )
        if blocks:
            parts.append(
                "Escalated changes awaiting a planning decision:\n"
                + "\n\n".join(blocks)
            )

    plans_dir = layout.artifact("docs/program/plans")
    plans = (
        [
            path
            for path in sorted(plans_dir.glob("*.md"))
            if is_current(path, initialized)
        ]
        if plans_dir.is_dir()
        else []
    )
    if plans:
        first = plans[-1].read_text(encoding="utf-8").splitlines()
        goal = first[0][len("# Plan: ") :] if first else ""
        parts.append(f"Current plan: {goal or plans[-1].stem}")

    overview = _repository_overview(layout, repos)
    if overview:
        if observations is not None:
            overview = observations.store("project documents", overview)
        parts.append("Project documents:\n" + overview)

    decisions_path = layout.artifact("docs/program/decisions.md")
    if decisions_path.is_file() and is_current(decisions_path, initialized):
        decisions = decisions_path.read_text(encoding="utf-8")
        parts.append("User decisions (binding):\n" + _cap(decisions, 6000))

    main_id = next(
        (str(entry["id"]) for entry in repos if entry["id"] == "main"),
        str(repos[0]["id"]) if repos else "",
    )
    if main_id:
        tree = _workspace_tree(layout.repo_path(main_id))
        if tree:
            if observations is not None:
                tree = observations.store(
                    f"repository listing: {main_id}", tree
                )
            parts.append("Files:\n" + tree)

    context = "\n\n".join(parts)
    return context


def _slug(title: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return slug[:60] or "request"


REQUEST_DIR = "docs/program/requests"


def _request_field(text: str, name: str) -> str:
    match = re.search(
        rf"^\|\s*{re.escape(name)}\s*\|\s*(.*?)\s*\|$", text, re.MULTILINE
    )
    return match.group(1).strip() if match else ""


def _request_section(text: str, heading: str) -> str:
    match = re.search(
        rf"^## {re.escape(heading)}\s*$\n(.*?)(?=^## |\Z)",
        text,
        re.MULTILINE | re.DOTALL,
    )
    return match.group(1).strip() if match else ""


def _request_path(layout: ProjectLayout, reference: str) -> Path | None:
    """A recorded request document, or None when the reference is not one."""

    relative = str(reference or "").strip().strip("`")
    if not relative:
        return None
    directory = layout.artifact(REQUEST_DIR)
    if relative.startswith("docs/program/"):
        path = layout.artifact(relative)
    else:
        path = directory / Path(relative).name
    try:
        resolved = path.resolve()
        resolved.relative_to(directory.resolve())
    except (OSError, ValueError):
        return None
    return resolved if resolved.is_file() else None


def _plan_stamp(layout: ProjectLayout) -> str:
    directory = layout.artifact("docs/program/plans")
    if not directory.is_dir():
        return ""
    stamps = [
        path.stem.split("_", 1)[0] for path in directory.glob("*.md")
    ]
    return max(stamps) if stamps else ""


def open_requests(layout: ProjectLayout) -> list[dict[str, str]]:
    """Request documents recorded but not yet planned, newest first.

    A request recorded before the newest plan was the input to that plan or
    to an earlier one; those documents predate the status field that links a
    request to its plan, so the plan timestamp keeps them out of the open
    list. A request recorded after the newest plan is still open.
    """

    directory = layout.artifact(REQUEST_DIR)
    if not directory.is_dir():
        return []
    latest_plan = _plan_stamp(layout)
    items: list[dict[str, str]] = []
    for path in sorted(directory.glob("*.md"), reverse=True):
        if latest_plan and path.stem.split("_", 1)[0] <= latest_plan:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            continue
        status = _request_field(text, "Status")
        plan = _request_field(text, "Plan")
        if status not in {"New", "Planning"} or plan not in {"", "—"}:
            continue
        items.append(
            {
                "path": f"{REQUEST_DIR}/{path.name}",
                "title": _request_field(text, "Feature")
                or _request_section(text, "Overview")[:120],
                "status": status,
                "overview": _request_section(text, "Overview"),
                "roadmap": _request_section(text, "Roadmap"),
            }
        )
        if len(items) >= 5:
            break
    return items


def mark_request(
    layout: ProjectLayout,
    reference: str,
    status: str,
    plan: str = "",
) -> None:
    """Move a request document to another status, and optionally name its plan."""

    path = _request_path(layout, reference)
    if path is None:
        return
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return
    text = re.sub(
        r"^\| Status \|.*$",
        f"| Status | {status} |",
        text,
        count=1,
        flags=re.MULTILINE,
    )
    if plan:
        text = re.sub(
            r"^\| Plan \|.*$",
            f"| Plan | `{plan}` |",
            text,
            count=1,
            flags=re.MULTILINE,
        )
    write_text(path, text)


def continue_request(
    layout: ProjectLayout, reference: str
) -> str | None:
    """Mark an open request as being planned and return its path.

    None means the reference is not an open request document; the caller then
    records the owner's message as a new request instead.
    """

    path = _request_path(layout, reference)
    if path is None:
        return None
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return None
    if _request_field(text, "Status") not in {"New", "Planning"}:
        return None
    if _request_field(text, "Plan") not in {"", "—"}:
        return None
    mark_request(layout, reference, "Planning")
    return f"{REQUEST_DIR}/{path.name}"


def _repo_map(
    layout: ProjectLayout, repos: Sequence[Mapping[str, Any]]
) -> str:
    """Ids, roles, locations and the released version the model can rely on."""

    lines: list[str] = []
    for entry in repos:
        location = str(
            entry.get("url") or entry.get("path") or ""
        ).strip()
        line = (
            f"- {entry['id']} ({entry.get('role') or 'application'})"
        )
        if location:
            line += f" — {location}"
        base, _source = discover_base(
            layout.repo_path(str(entry["id"]))
        )
        line += (
            f"\n  released: v{base}" if base else "\n  no release yet"
        )
        lines.append(line)
    return "\n".join(lines) or "- none"


def _cap(text: str, limit: int = 0) -> str:
    """Kept for callers; instructions and context are never cut."""

    return text


def _looks_structured(text: str) -> bool:
    """True when a model reply is a raw structure, not prose."""

    if looks_like_tool_markup(text):
        return True
    stripped = text.strip()
    if stripped.startswith("```"):
        stripped = stripped.strip("`").strip()
        if stripped.startswith("json"):
            stripped = stripped[4:].strip()
    return stripped.startswith(("{", "["))


def _native_supported(client: Any) -> bool:
    if not bool(getattr(client, "supports_tools", False)):
        return False
    return callable(getattr(client, "complete_with_tools", None))


def _model_failure_text(error: ModelError, emitted: bool) -> str:
    """The owner-facing text for a failed model call.

    A broken key and address pair already carries its own clear explanation;
    it is reported as it is instead of behind a generic failure wording.
    """

    detail = str(error)
    if not emitted and KEY_ENDPOINT_FAILURE in detail.casefold():
        return detail
    if emitted:
        return "The model stopped while answering: " + detail
    return "Model call failed after 3 attempts: " + detail


def _native_action_call(
    call: Any, declaration: ActionDeclaration
) -> tuple[ParsedAction | None, str]:
    """Turn one returned native call into a declared action or a failure."""

    name = str(getattr(call, "name", "") or "").strip()
    if name not in declaration:
        return None, (
            f"call failed: unknown action {name!r}; available actions: "
            + ", ".join(declaration.names)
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
            f"call failed: arguments for {name!r} must be a JSON object"
        )
    return ParsedAction(name, arguments), ""


def _native_files(arguments: Mapping[str, Any]) -> list[dict[str, Any]]:
    raw = arguments.get("files")
    if not isinstance(raw, list):
        return []
    files: list[dict[str, Any]] = []
    for item in raw:
        if not isinstance(item, Mapping):
            continue
        path = str(item.get("path") or "").strip()
        if not path:
            continue
        change: dict[str, Any] = {"path": path}
        if item.get("delete") is True:
            change["delete"] = True
        else:
            content = item.get("content")
            change["content"] = content if isinstance(content, str) else ""
        files.append(change)
    return files


def _native_answer_document(kind: str, reply: str) -> dict[str, Any]:
    """An answer document shaped like the text path's parsed answer."""

    return {
        "kind": kind,
        "reply": reply,
        "action": "",
        "action_args": {},
        "actions": [],
        "title": "",
        "summary": "",
        "product_intent": "",
        "user_experience": "",
        "research": [],
        "roadmap": [],
        "requirements": [],
        "acceptance": [],
        "constraints": [],
        "user_decisions": [],
        "goals": [],
        "non_goals": [],
        "user_stories": [],
        "tests": [],
        "risks": [],
        "open_questions": [],
        "repo_id": "",
        "release_class": "",
        "assumptions": [],
        "questions": [],
        "files": [],
    }


UNFORMATTED_REPLY = (
    "The model returned no readable answer. Please try again."
)


def parse_answer(raw: str, allow_changes: bool = False) -> dict[str, Any]:
    """Parse a model answer, falling back to plain text for non-JSON output.

    A file change is read only where the session is able to show it and take
    the owner's decision; everywhere else it stays an ordinary answer, so the
    non-interactive path keeps its behaviour.
    """

    objects = json_objects(raw)
    data = objects[-1] if objects else None
    if data is None:
        return {
            "kind": "answer",
            "reply": (
                UNFORMATTED_REPLY
                if _looks_structured(raw)
                else raw.strip()
            ),
        }
    kinds = {"answer", "action", "actions"}
    if allow_changes:
        kinds.add("file_changes")
    kind = data.get("kind")
    if kind not in kinds:
        kind = "answer"
    action = str(data.get("action", "")).strip()
    action_args = data.get("action_args")
    if not isinstance(action_args, dict):
        action_args = {}
    if kind == "action" and action not in AGENT_ACTIONS:
        action = ""
        action_args = {}
    actions: list[dict[str, Any]] = []
    raw_actions = data.get("actions")
    if isinstance(raw_actions, list):
        for item in raw_actions:
            if not isinstance(item, dict):
                continue
            name = str(item.get("action", "")).strip()
            if name not in AGENT_ACTIONS:
                continue
            args = item.get("action_args")
            actions.append(
                {
                    "action": name,
                    "action_args": args if isinstance(args, dict) else {},
                }
            )
    if kind == "action" and action and not actions:
        actions.append(
            {"action": action, "action_args": action_args}
        )
    if kind == "actions" and not actions:
        kind = "actions"
    # A plan carries the product request either inside its action arguments or
    # beside them in the answer. Both are the same request, so the planner
    # always sees one set of fields.
    for item in actions:
        if str(item.get("action") or "") != "plan":
            continue
        item_args = item.setdefault("action_args", {})
        if not isinstance(item_args, dict):
            item_args = {}
            item["action_args"] = item_args
        for key in (*REQUEST_FIELDS, "release_class", "max_tasks"):
            if key in data and key not in item_args:
                item_args[key] = data[key]
    reply = data.get("reply")
    if not isinstance(reply, str) or not reply.strip():
        reply = ""
        for key in ("message", "text", "content", "explanation", "answer"):
            value = data.get(key)
            if isinstance(value, str) and value.strip():
                reply = value
                break
    if not isinstance(reply, str) or not reply.strip():
        if kind in {"action", "actions"}:
            reply = ""
        else:
            reply = (
                UNFORMATTED_REPLY
                if _looks_structured(raw)
                else raw.strip()
            )
    acceptance = data.get("acceptance")
    if not isinstance(acceptance, list):
        acceptance = []
    requirements = data.get("requirements")
    if not isinstance(requirements, list):
        requirements = []
    constraints = data.get("constraints")
    if not isinstance(constraints, list):
        constraints = []
    assumptions = data.get("assumptions")
    if not isinstance(assumptions, list):
        assumptions = []
    changes: list[dict[str, Any]] = []
    if allow_changes:
        for item in data.get("files") or []:
            if not isinstance(item, dict):
                continue
            path = str(item.get("path") or "").strip()
            if not path:
                continue
            change: dict[str, Any] = {"path": path}
            if item.get("delete") is True:
                change["delete"] = True
            else:
                content = item.get("content")
                change["content"] = content if isinstance(content, str) else ""
            changes.append(change)
    questions: list[dict[str, Any]] = []
    for item in data.get("questions") or []:
        if not isinstance(item, dict):
            continue
        question = str(item.get("question") or "").strip()
        if not question:
            continue
        options = [
            str(option).strip()
            for option in (item.get("options") or [])
            if str(option).strip()
        ]
        questions.append(
            {
                "question": question,
                "options": options,
                "free_form": bool(item.get("free_form", True)),
            }
        )
    def text_list(key: str) -> list[str]:
        value = data.get(key)
        if isinstance(value, str):
            value = [value]
        if not isinstance(value, list):
            return []
        return [
            str(item).strip() for item in value if str(item).strip()
        ]

    user_decisions = [
        item
        for item in (data.get("user_decisions") or [])
        if isinstance(item, dict)
    ]
    return {
        "kind": kind,
        "reply": reply.strip(),
        "action": action,
        "action_args": action_args,
        "actions": actions,
        "title": str(data.get("title", "")).strip(),
        "summary": str(data.get("summary", "")).strip(),
        "product_intent": str(data.get("product_intent", "")).strip(),
        "user_experience": str(data.get("user_experience", "")).strip(),
        "research": text_list("research"),
        "roadmap": text_list("roadmap"),
        "requirements": [
            str(item) for item in requirements if str(item).strip()
        ],
        "acceptance": [str(item) for item in acceptance if str(item).strip()],
        "constraints": [
            str(item) for item in constraints if str(item).strip()
        ],
        "user_decisions": user_decisions,
        "goals": text_list("goals"),
        "non_goals": text_list("non_goals"),
        "user_stories": text_list("user_stories"),
        "tests": text_list("tests"),
        "risks": text_list("risks"),
        "open_questions": text_list("open_questions"),
        "repo_id": str(data.get("repo_id", "")).strip(),
        "release_class": str(data.get("release_class", "")).strip().lower(),
        "assumptions": [
            str(item) for item in assumptions if str(item).strip()
        ],
        "questions": questions,
        "files": changes,
    }


def _json_value_start(raw: str, key: str) -> int | None:
    """Where the string value of ``key`` starts, or ``None`` if not yet."""

    marker = f'"{key}"'
    index = raw.find(marker)
    if index < 0:
        return None
    index += len(marker)
    while index < len(raw) and raw[index] in " \t\r\n":
        index += 1
    if index >= len(raw) or raw[index] != ":":
        return None
    index += 1
    while index < len(raw) and raw[index] in " \t\r\n":
        index += 1
    if index >= len(raw) or raw[index] != '"':
        return None
    return index + 1


_JSON_ESCAPES = {
    '"': '"',
    "\\": "\\",
    "/": "/",
    "b": "\b",
    "f": "\f",
    "n": "\n",
    "r": "\r",
    "t": "\t",
}


def _json_string_prefix(
    raw: str, start: int
) -> tuple[str, int, bool]:
    """Decode a JSON string from ``start`` as far as it is complete."""

    out: list[str] = []
    index = start
    while index < len(raw):
        character = raw[index]
        if character == '"':
            return "".join(out), index + 1, True
        if character != "\\":
            out.append(character)
            index += 1
            continue
        if index + 1 >= len(raw):
            break
        escape = raw[index + 1]
        if escape == "u":
            if index + 6 > len(raw):
                break
            try:
                code = int(raw[index + 2 : index + 6], 16)
            except ValueError:
                break
            index += 6
            if 0xD800 <= code <= 0xDBFF:
                # A surrogate pair may still be split across two pieces.
                if index + 2 > len(raw):
                    index -= 6
                    break
                if raw[index : index + 2] != "\\u":
                    out.append(chr(code))
                    continue
                if index + 6 > len(raw):
                    index -= 6
                    break
                try:
                    low = int(raw[index + 2 : index + 6], 16)
                except ValueError:
                    low = 0
                if 0xDC00 <= low <= 0xDFFF:
                    code = (
                        0x10000
                        + ((code - 0xD800) << 10)
                        + (low - 0xDC00)
                    )
                    index += 6
            out.append(chr(code))
            continue
        mapped = _JSON_ESCAPES.get(escape)
        if mapped is None:
            break
        out.append(mapped)
        index += 2
    return "".join(out), index, False


class _ReplyStream:
    """The answer's own text, taken from a reply while it is still written.

    A model reply is one JSON object whose ``reply`` field is what the reader
    sees. The field is decoded as its characters arrive, so the beginning of
    the answer is readable before the object is complete. The same surrounding
    whitespace is trimmed as the finished answer, so the pieces together equal
    that answer exactly. A reply that is not an answer object yields nothing.
    """

    def __init__(self) -> None:
        self.raw = ""
        self._mode = ""
        self._position = 0
        self._started = False
        self._pending = ""
        self._finished = False

    def feed(self, chunk: str) -> str:
        """Take one produced piece and return the answer text it revealed."""

        if self._finished:
            return ""
        self.raw += chunk
        if not self._mode:
            visible = self.raw.lstrip()
            if not visible:
                return ""
            if visible.startswith("{"):
                self._mode = "json"
            elif visible.startswith(("[", "`", "<")):
                # A structure or provider tool markup is not an answer; it is
                # taken whole and never passed on as the answer's own text.
                self._mode = "silent"
                self._finished = True
                return ""
            else:
                self._mode = "plain"
                self._position = len(self.raw) - len(visible)
        if self._mode == "plain":
            text = self.raw[self._position :]
            self._position = len(self.raw)
            return self._push(text)
        if self._mode != "json":
            return ""
        kind_start = _json_value_start(self.raw, "kind")
        if kind_start is None:
            return ""
        kind, _, complete = _json_string_prefix(self.raw, kind_start)
        if not complete:
            return ""
        if kind != "answer":
            self._mode = "silent"
            self._finished = True
            return ""
        reply_start = _json_value_start(self.raw, "reply")
        if reply_start is None:
            return ""
        if self._position < reply_start:
            self._position = reply_start
        text, self._position, complete = _json_string_prefix(
            self.raw, self._position
        )
        if complete:
            self._finished = True
        return self._push(text)

    def _push(self, text: str) -> str:
        """Keep the answer's text, minus the whitespace around it."""

        out: list[str] = []
        for character in text:
            if not self._started:
                if character.isspace():
                    continue
                self._started = True
                out.append(character)
                continue
            if character.isspace():
                self._pending += character
                continue
            if self._pending:
                out.append(self._pending)
                self._pending = ""
            out.append(character)
        return "".join(out)


def _plan_arguments(answer: Mapping[str, Any]) -> list[dict[str, Any]]:
    """The plan actions an answer carries, in the order it carries them."""

    items = list(answer.get("actions") or [])
    if not items and str(answer.get("action") or "") == "plan":
        items = [
            {
                "action": "plan",
                "action_args": answer.get("action_args") or {},
            }
        ]
    plans: list[dict[str, Any]] = []
    for item in items:
        if str(item.get("action") or "") != "plan":
            continue
        args = item.get("action_args")
        plans.append(args if isinstance(args, dict) else {})
    return plans


def _plan_request_fields(
    answer: Mapping[str, Any], args: Mapping[str, Any], text: str
) -> dict[str, Any]:
    """The request document fields for one plan action."""

    fields = {
        key: value
        for key, value in args.items()
        if value not in (None, "", [], {})
    }
    for key in REQUEST_FIELDS:
        if fields.get(key):
            continue
        value = answer.get(key)
        if value:
            fields[key] = value
    goal = str(args.get("goal") or "").strip()
    fields.setdefault(
        "title", str(answer.get("title") or goal or text).strip()
    )
    fields.setdefault(
        "summary", str(answer.get("summary") or goal or text).strip()
    )
    return fields


def _plan_gaps(answer: Mapping[str, Any]) -> list[str]:
    """The fields a plan action needs before the planner can run."""

    gaps: list[str] = []
    items = list(answer.get("actions") or [])
    if not items and str(answer.get("action") or "") == "plan":
        items = [
            {
                "action": "plan",
                "action_args": answer.get("action_args") or {},
            }
        ]
    for item in items:
        if str(item.get("action") or "") != "plan":
            continue
        args = item.get("action_args")
        if not isinstance(args, dict) or not str(
            args.get("goal") or ""
        ).strip():
            gaps.append("a plan goal")
    return gaps


def _file_change_gaps(
    answer: Mapping[str, Any], repos: Sequence[Mapping[str, Any]]
) -> list[str]:
    """The fields a proposed file change needs before it can be shown."""

    gaps: list[str] = []
    known = {str(entry["id"]) for entry in repos}
    repo_id = str(answer.get("repo_id") or "").strip()
    if not repo_id:
        gaps.append("repo_id")
    elif repo_id not in known:
        gaps.append(
            f"a known repo_id ({repo_id!r} is not a repository of this project)"
        )
    if not answer.get("files"):
        gaps.append("at least one file with its path and content")
    reply = str(answer.get("reply") or "").strip()
    if not reply or reply == UNFORMATTED_REPLY:
        gaps.append("a reply that describes the change")
    return gaps


def _turn_chars(turns: list[dict[str, Any]]) -> int:
    return sum(len(str(turn.get("text", ""))) for turn in turns)


def _trim_turn(turn: dict[str, Any], limit: int) -> dict[str, Any]:
    """Kept for callers; a turn is delivered whole."""

    return turn


def _recent_turns(
    turns: list[dict[str, Any]],
    limit: int,
    min_turns: int = HISTORY_VISIBLE_TURNS,
    turn_limit: int = HISTORY_TURN_CHARS,
) -> list[dict[str, Any]]:
    """The last turns that fit the window, whole, oldest first.

    The most recent turns are always kept so a long answer never pushes the
    owner's preceding message out of the context; the rest of the window is
    filled backwards. Older turns stay readable page by page.
    """

    if not turns:
        return []
    floor = min(max(1, int(min_turns)), len(turns))
    kept = list(turns[-floor:])
    used = sum(len(str(turn.get("text", ""))) for turn in kept)
    for turn in reversed(turns[:-floor]):
        size = len(str(turn.get("text", "")))
        if used + size > limit:
            break
        kept.insert(0, turn)
        used += size
    return kept


FAILED_OBSERVATION_MARKERS = (
    "error:",
    "file not found:",
    "not found:",
    "not a directory:",
    "invalid pattern:",
    "search_files needs",
    "web search failed:",
    "web fetch failed:",
    "secret-like files",
)


def _failed_observation(observation: str) -> str:
    """The reason a research action did not succeed, or an empty string."""

    text = str(observation or "").strip()
    for marker in FAILED_OBSERVATION_MARKERS:
        if text.startswith(marker):
            return text
    return ""


def _step_target(args: Mapping[str, Any], repo: str) -> str:
    """What a step acted on: a path, a URL, a query or the repository."""

    for key in ("path", "url", "query"):
        value = str(args.get(key) or "").strip()
        if value:
            return value
    return repo


class ProjectAgent:
    def __init__(
        self,
        settings: Settings,
        ledger: Ledger,
        client: ModelClient,
    ) -> None:
        self.settings = settings
        self.ledger = ledger
        self.client = client
        self._capabilities = ""
        # A session that shows the owner's decision over a proposed change
        # turns on; every other caller keeps the previous behaviour.
        self.change_proposals = False
        # One optional observer of this agent's own steps. A live session sets
        # both hooks while a request runs; every other caller leaves them unset
        # and gets the same behaviour as before.
        self.on_step: Callable[[str, str, str, str], None] | None = None
        self.should_stop: Callable[[], bool] | None = None
        # One optional observer of the answer's text while it is written.
        self.on_text: Callable[[str, bool], None] | None = None
        self._emitted = False
        self._observations = ContextWindow([])

    def _stopped(self) -> None:
        """Stop here when the caller of a live session interrupted us."""

        stop = self.should_stop
        if stop is not None and stop():
            raise RequestInterrupted("the caller interrupted the request")

    def _text_taken(self, piece: str, live: bool) -> None:
        """Pass one produced piece of the answer on to the observer, if any."""

        if not piece:
            return
        observer = self.on_text
        if observer is None:
            return
        self._emitted = True
        observer(piece, bool(live))

    def _complete_with_pages(
        self, messages: Sequence[ModelMessage], model: str
    ) -> str:
        """Ask the model, serving a stored page it asks for instead of
        answering from material that was condensed out of its request."""

        from .context_window import read_stored_page

        conversation = list(messages)
        while True:
            raw = str(
                self.client.complete(conversation, model=model) or ""
            )
            page = None
            for item in reversed(json_objects(raw)):
                if str(item.get("action") or "").strip() != "context_page":
                    continue
                page = read_stored_page(item.get("key"), item.get("page"))
                break
            if page is None:
                return raw
            conversation.append(ModelMessage("assistant", raw))
            conversation.append(
                ModelMessage("user", f"Result of context_page:\n{page}")
            )

    def _answer_round(
        self,
        messages: Sequence[ModelMessage],
        model: str,
        classification: str,
    ) -> str:
        """Ask for the answer, passing its text on as the source produces it.

        Only a reply that can become the request's own answer is passed on
        live: one classified as a question or as the owner's answer, which the
        runtime never sends back for correction. Anything else is obtained as
        a whole reply, so no discarded draft is ever read.
        """

        stream = getattr(self.client, "stream", None)
        if (
            self.on_text is None
            or not callable(stream)
            or not getattr(self.client, "supports_stream", False)
            or classification not in {"question", "answer"}
        ):
            return self.client.complete(messages, model=model)
        reply = _ReplyStream()
        source = stream(messages, model=model)
        try:
            for chunk in source:
                self._stopped()
                live = not getattr(
                    self.client, "last_stream_whole", False
                )
                self._text_taken(reply.feed(str(chunk)), live)
        except ModelError:
            if self._emitted:
                raise
            # The source refused or could not use the streaming request. Ask
            # for the answer whole, and let it arrive as a whole answer.
            return self.client.complete(messages, model=model)
        finally:
            close = getattr(source, "close", None)
            if close is not None:
                close()
        return reply.raw

    def _step_taken(
        self, action: str, target: str, state: str, detail: str
    ) -> None:
        """Report one step of this request to the observer, if any.

        ``state`` is ``running`` when the step begins and ``completed`` or
        ``failed`` when it finishes.
        """

        observer = self.on_step
        if observer is not None:
            try:
                observer(action, target, state, detail)
            except Exception:  # noqa: BLE001 - reporting never stops the work
                return


    def narrate(
        self,
        project: Mapping[str, Any],
        question: str,
        observation: str,
        action: str = "",
    ) -> str:
        """Turn the runtime's action result into the user-facing answer."""

        layout = ProjectLayout.detect(project["workspace"])
        messages = [
            ModelMessage(
                role="system",
                content=(
                    "You are Forgel's project agent. The runtime executed "
                    f"these actions: {action or 'an inspection'}. The "
                    "observation is their complete result. Answer the "
                    "user's message in the user's language: say what the "
                    "runtime did and what its result means for the request. "
                    "Name the action that was carried out, the task or "
                    "release it affected, and whether the chat agent carried "
                    "it out itself or handed it to the agent that owns that "
                    "work. When the actions were only inspections, say that "
                    "nothing was changed. Describe the work as it stands "
                    "after the actions, never as it stood before them. "
                    "Describe only those "
                    "actions and their result; never claim, promise or "
                    "describe any other action or future work. Use only "
                    "facts from the observation; never invent state. When the "
                    "observation contains the Live work state, it is the "
                    "source of truth for where the work stands; answer in "
                    "ordinary product language about what is happening now, "
                    "what has already happened and what comes next, without "
                    "presenting internal stage names or agent role names as "
                    "the explanation unless the owner asks for them; never "
                    "name a release, a stage, a task, a roadmap item or a "
                    "working agent it does not show, and never promise a next "
                    "step it does not hold. Do not dump raw key:value fields "
                    "or process identifiers unless they help. Return plain "
                    "text, not JSON."
                ),
            ),
            ModelMessage(
                role="user",
                content=(
                    f"Project: {project['name']} ({project['id']})\n\n"
                    f"User question:\n{question}\n\n"
                    f"Runtime observation:\n{observation}\n\n"
                    "Answer the user naturally and briefly."
                ),
            ),
        ]
        raw = ""
        previous_call = ""
        for attempt in range(1, 4):
            narrate_call = activity.begin(
                layout,
                actor="project agent",
                stage="intake and control",
                action="narrate the runtime result",
                target=str(project.get("name") or project.get("id") or ""),
                retry_of=previous_call,
                attempt=attempt,
            )
            try:
                raw = self._complete_with_pages(
                    messages, project_model_name(layout.control)
                )
            except ModelError as exc:
                narrate_call.finish(activity.STATE_FAILED, str(exc))
                previous_call = narrate_call.id
                raw = ""
                if attempt < 3:
                    time.sleep(min(2 ** attempt, 8))
                continue
            narrate_call.finish(activity.STATE_COMPLETED)
            break
        if not raw:
            return (
                "I couldn't produce the answer just now. Please retry."
            )
        answer = parse_answer(raw)
        reply = str(answer.get("reply", "")).strip()
        if (
            not reply
            or reply == UNFORMATTED_REPLY
            or _looks_structured(reply)
        ):
            return (
                "I couldn't produce the answer just now. Please retry."
            )
        return reply

    def explain(
        self,
        project: Mapping[str, Any],
        question: str,
        observation: str,
        fallback: str = "",
        prompt: str = "",
    ) -> str:
        """Explain a finished task from the whole context, not a status dump."""

        layout = ProjectLayout.detect(project["workspace"])
        messages = [
            ModelMessage(
                role="system",
                content=prompt or EXPLAIN_PROMPT,
            ),
            ModelMessage(
                role="user",
                content=(
                    f"Project: {project['name']} ({project['id']})\n\n"
                    f"User message:\n{question}\n\n"
                    f"Runtime process and role:\n"
                    f"{process_model(layout, project, role='outcome explainer')}"
                    f"\n\nRuntime context:\n{observation}\n\n"
                    "Write the explanation now."
                ),
            ),
        ]
        try:
            with activity.action(
                layout,
                actor="project agent",
                stage="intake and control",
                action="explain the result to the owner",
                target=str(project.get("name") or project.get("id") or ""),
            ):
                raw = self._complete_with_pages(
                    messages, project_model_name(layout.control)
                )
        except ModelError:
            return fallback or (
                "I couldn't explain the result just now. Please retry."
            )
        answer = parse_answer(raw)
        reply = str(answer.get("reply", "")).strip()
        if (
            not reply
            or reply == UNFORMATTED_REPLY
            or _looks_structured(reply)
        ):
            return fallback or (
                "I couldn't explain the result just now. Please retry."
            )
        return reply

    def explain_failure(
        self,
        project: Mapping[str, Any],
        operation: str,
        error: str,
        fallback: str = "",
    ) -> str:
        """Explain a failed operation and the next step, in the user's language."""

        lang = language.detect(operation)
        question = i18n.t(lang, "failure_question")
        default = i18n.t(lang, "failure_default", error=error)
        observation = json.dumps(
            {
                "operation": operation,
                "error": error,
                "project": {
                    "id": project.get("id"),
                    "name": project.get("name"),
                    "brief": project.get("brief"),
                },
            },
            ensure_ascii=False,
            indent=2,
        )
        try:
            return self.explain(
                project, question, observation, fallback=fallback or default
            )
        except Exception:  # noqa: BLE001 - the fallback is the answer
            return fallback or default

    def _session_history(
        self, layout: ProjectLayout, session: str, native: bool = False
    ) -> str:
        history = load_history(layout)
        dialogue = [
            turn
            for turn in history
            if str(turn.get("role") or "") in {"user", "assistant"}
        ]
        state = load_session_state(layout)
        compacted = min(
            int(state.get("compacted") or 0), len(dialogue)
        )
        pending = dialogue[compacted:]
        if (
            len(pending) > HISTORY_KEEP_TURNS
            and _turn_chars(pending) > HISTORY_COMPACT_CHARS
        ):
            state = self._compact_session(layout, dialogue, state)
            compacted = min(
                int(state.get("compacted") or 0), len(dialogue)
            )
            pending = dialogue[compacted:]
        recent = _recent_turns(pending, HISTORY_RECENT_CHARS)
        parts: list[str] = []
        summary = str(state.get("summary", "")).strip()
        if summary:
            parts.append("Session summary:\n" + summary)
        if recent:
            lines: list[str] = []
            for turn in recent:
                role = str(turn.get("role", ""))
                if role == "assistant" and (
                    str(turn.get("text", "")) == UNFORMATTED_REPLY
                ):
                    continue
                lines.append(
                    f"{role.capitalize()}: {turn.get('text', '')}"
                )
            parts.append("Recent conversation:\n" + "\n".join(lines))
            first_seq = int(recent[0].get("seq") or 0)
            if first_seq and not native:
                parts.append(
                    "Earlier messages are available page by page. To read "
                    "the page before this window, return "
                    '{"action": "conversation_page", '
                    f'"before_seq": {first_seq}}}.'
                )
        return "\n\n".join(parts)

    def _compact_session(
        self,
        layout: ProjectLayout,
        history: list[dict[str, Any]],
        state: Mapping[str, Any],
    ) -> dict[str, Any]:
        compacted = min(
            int(state.get("compacted") or 0), len(history)
        )
        end = max(compacted, len(history) - HISTORY_KEEP_TURNS)
        chunk = history[compacted:end]
        if not chunk:
            return dict(state)
        transcript = "\n".join(
            f"{turn.get('role')}: {turn.get('text', '')}"
            for turn in chunk
        )
        messages = [
            ModelMessage("system", SUMMARY_PROMPT),
            ModelMessage(
                "user",
                f"Existing summary:\n"
                f"{state.get('summary') or '(none)'}\n\n"
                f"Conversation to compact:\n{transcript}",
            ),
        ]
        try:
            with activity.action(
                layout,
                actor="project agent",
                stage="intake and control",
                action="compact the conversation",
                target=str(layout.root),
            ):
                raw = self._complete_with_pages(
                    messages, project_model_name(layout.control)
                )
        except ModelError:
            return dict(state)
        answer = parse_answer(raw)
        summary = str(answer.get("reply", "")).strip()
        if not summary or _looks_structured(summary):
            return dict(state)
        combined = (
            str(state.get("summary", "")) + "\n" + summary
        ).strip()
        new_state = {
            "summary": combined,
            "compacted": end,
        }
        save_session_state(layout, new_state)
        return new_state

    def _classify(
        self,
        layout: ProjectLayout,
        project: Mapping[str, Any],
        text: str,
        session: str,
        open_question: str,
    ) -> str:
        """The model classifies the owner's message; the runtime never does."""

        messages = [
            ModelMessage("system", CLASSIFY_PROMPT),
            ModelMessage(
                "user",
                f"Open question: {open_question or '(none)'}\n\n"
                f"Session so far:\n"
                f"{self._session_history(layout, session) or '(new session)'}\n\n"
                f"Owner message:\n{text}",
            ),
        ]
        try:
            with activity.action(
                layout,
                actor="project agent",
                stage="intake and control",
                action="classify the owner's message",
                target=str(project.get("name") or project.get("id") or ""),
            ):
                raw = self._complete_with_pages(
                    messages, project_model_name(layout.control)
                )
        except ModelError:
            return "product_request"
        for item in reversed(json_objects(raw)):
            kind = str(item.get("kind") or "").strip().lower()
            if kind in {"question", "product_request", "answer"}:
                return kind
        return "product_request"

    def _save_open(
        self,
        layout: ProjectLayout,
        state: Mapping[str, Any],
        session: str,
        value: str,
    ) -> None:
        try:
            save_session_state(
                layout,
                {**dict(state), "open_question": value},
                session,
            )
        except OSError:
            pass

    def _research_step(
        self,
        layout: ProjectLayout,
        repos: Sequence[Mapping[str, Any]],
        action_name: str,
        raw_args: Mapping[str, Any],
        actor: str,
        session: str,
    ) -> str:
        """Run one read-only research action and record its observation."""

        args = dict(raw_args)
        repo = str(args.get("repo_id") or "").strip()
        if not repo:
            repo = next(
                (
                    str(entry["id"])
                    for entry in repos
                    if str(entry["id"]) == "main"
                ),
                str(repos[0]["id"]) if repos else "",
            )
        target = _step_target(args, repo)
        self._step_taken(action_name, target, "running", "")
        try:
            try:
                observation = execute_repo_action(
                    layout,
                    repos,
                    {"action": action_name, **args},
                    provider_for(
                        self.settings,
                        project_model_name(layout.control),
                        self.client,
                    ),
                )
            except RepoActionError as exc:
                observation = f"error: {exc}"
        except BaseException as exc:  # noqa: BLE001 - the step closes
            self._step_taken(
                action_name,
                target,
                "failed",
                str(exc) or type(exc).__name__,
            )
            raise
        failure = _failed_observation(observation)
        self._step_taken(
            action_name,
            target,
            "failed" if failure else "completed",
            failure,
        )
        append_history(
            layout,
            "tool",
            _cap(observation),
            actor,
            session=session,
            tool=action_name,
            path=str(args.get("path") or ""),
            repo=repo,
            state="failed" if failure else "completed",
        )
        if action_name in {"list_files", "search_files"}:
            return self._observations.store(
                f"{action_name} observation", observation
            )
        return observation

    def _finish_answer(
        self,
        layout: ProjectLayout,
        project: Mapping[str, Any],
        text: str,
        actor: str,
        session: str,
        classification: str,
        state: Mapping[str, Any],
        model: str,
        answer: Mapping[str, Any],
    ) -> AgentResult:
        """Record the answer's effects and build the agent result."""

        if answer.get("questions"):
            open_text = "\n".join(
                str(item.get("question") or "")
                for item in answer["questions"]
                if isinstance(item, dict)
            )
            self._save_open(layout, state, session, open_text)
        elif (
            classification == "answer"
            or answer.get("actions")
            or answer.get("action")
            or answer.get("kind") == "file_changes"
        ):
            self._save_open(layout, state, session, "")
        self._stopped()
        result_text = answer["reply"]
        if (
            answer["kind"] == "file_changes"
            and result_text == UNFORMATTED_REPLY
        ):
            result_text = ""
        request = None
        task_id = None
        release_id = ""
        plans = _plan_arguments(answer)
        if plans:
            # The request document is recorded before the plan runs, so the
            # planner's specification writers and the release requirements
            # gate read the same paraphrase the owner's message produced.
            # A plan that names an open request continues that document
            # instead of recording the same request a second time.
            reference = str(plans[-1].get("request") or "").strip()
            request = (
                continue_request(layout, reference) if reference else None
            )
            if request is None:
                fields = _plan_request_fields(answer, plans[-1], text)
                request = self._record_request(
                    layout, project, text, actor, fields
                )

        if self.on_step is None:
            append_history(
                layout, "assistant", result_text, actor, session=session
            )
        self._record_call(
            project,
            model,
            answer["kind"],
            str(answer.get("action") or ""),
            list(answer.get("actions") or []),
            classification,
        )
        return AgentResult(
            text=result_text,
            kind=answer["kind"],
            request=request,
            task_id=task_id,
            release_id=release_id,
            action=(
                answer.get("action", "")
                if answer["kind"] == "action"
                else ""
            ),
            args=(
                answer.get("action_args") or {}
                if answer["kind"] == "action"
                else None
            ),
            actions=answer.get("actions") or [],
            questions=answer.get("questions") or [],
            changes=answer.get("files") or None,
            repo_id=str(answer.get("repo_id") or ""),
        )

    def _handle_native(
        self,
        layout: ProjectLayout,
        project: Mapping[str, Any],
        text: str,
        actor: str,
        session: str,
        classification: str,
        state: Mapping[str, Any],
        messages: list[ModelMessage],
        model: str,
        repos: Sequence[Mapping[str, Any]],
        declaration: ActionDeclaration,
    ) -> AgentResult:
        """The chat agent's exchange with a tool-calling model service."""

        tools = declaration.tool_specs()
        returned = False
        returned_read_only = False
        while True:
            self._stopped()
            last_error: ModelError | None = None
            previous_answer = ""
            reply: Any = None
            for attempt in range(1, 4):
                answer_call = activity.begin(
                    layout,
                    actor="project agent",
                    stage="intake and control",
                    action="answer the owner",
                    target=str(project.get("name") or project.get("id") or ""),
                    retry_of=previous_answer,
                    attempt=attempt,
                )
                try:
                    reply = self.client.complete_with_tools(
                        messages, tools, model=model
                    )
                except ModelError as exc:
                    answer_call.finish(activity.STATE_FAILED, str(exc))
                    previous_answer = answer_call.id
                    last_error = exc
                    if self._emitted:
                        break
                    if attempt < 3:
                        time.sleep(min(2 ** attempt, 8))
                    continue
                except BaseException as exc:  # noqa: BLE001 - the report closes
                    answer_call.finish(
                        activity.STATE_FAILED,
                        str(exc) or type(exc).__name__,
                    )
                    raise
                answer_call.finish(activity.STATE_COMPLETED)
                last_error = None
                break
            self._stopped()
            if last_error is not None or reply is None:
                error_text = _model_failure_text(
                    last_error or ModelError("the model returned no reply"),
                    self._emitted,
                )
                if self.on_step is None:
                    append_history(
                        layout, "assistant", error_text, actor, session=session
                    )
                self._record_call(
                    project, model, "error", error=str(last_error)
                )
                return AgentResult(text=error_text, kind="error")
            calls = tuple(getattr(reply, "tool_calls", ()) or ())
            reply_text = str(getattr(reply, "text", "") or "")
            structured_text = _looks_structured(reply_text)
            if not calls:
                if looks_like_tool_markup(reply_text):
                    # Tool markup in free text is never parsed and never
                    # triggers another request.
                    return AgentResult(text=UNFORMATTED_REPLY, kind="error")
                plain = reply_text.strip()
                if not plain or structured_text:
                    messages.append(ModelMessage("assistant", reply_text))
                    messages.append(
                        ModelMessage(
                            "user",
                            "Answer the owner in plain text in the user's "
                            "language when no action is needed, or call one "
                            "of the provided tools when an action is needed. "
                            "Do not return a JSON action object or an empty "
                            "reply.",
                        )
                    )
                    continue
                if classification == "product_request":
                    if returned:
                        return AgentResult(
                            text=(
                                "The work request could not be started: the "
                                "agent returned the input instead of starting "
                                "the work or asking a clarification."
                            ),
                            kind="error",
                        )
                    returned = True
                    messages.append(ModelMessage("assistant", reply_text))
                    messages.append(
                        ModelMessage(
                            "user",
                            "The owner's message is a product request. Call "
                            "the plan action now with its goal and request "
                            "fields. Returning the input without starting the "
                            "work is not allowed.",
                        )
                    )
                    continue
                answer = _native_answer_document("answer", plain)
                return self._finish_answer(
                    layout,
                    project,
                    text,
                    actor,
                    session,
                    classification,
                    state,
                    model,
                    answer,
                )
            parsed: list[tuple[Any, ParsedAction | None, str]] = []
            for call in calls:
                action, failure = _native_action_call(call, declaration)
                parsed.append((call, action, failure))
            terminal_names = [
                action.name
                for _call, action, _failure in parsed
                if action is not None and action.name in AGENT_ACTIONS
            ]
            read_only_rejected = (
                classification == "product_request"
                and bool(terminal_names)
                and set(terminal_names) <= {"status", "tasks"}
            )
            if read_only_rejected:
                if returned_read_only:
                    return AgentResult(
                        text=(
                            "The runtime action the owner instructed was not "
                            "started."
                        ),
                        kind="error",
                    )
                returned_read_only = True
            messages.append(
                ModelMessage("assistant", reply_text, tool_calls=calls)
            )
            chosen: list[dict[str, Any]] = []
            override: dict[str, Any] | None = None
            answer_reply = (
                ""
                if structured_text or looks_like_tool_markup(reply_text)
                else reply_text.strip()
            )
            for call, action, failure in parsed:
                from . import preemption

                preemption.checkpoint()
                call_id = str(getattr(call, "id", "") or "")
                self._stopped()
                if action is None:
                    messages.append(
                        ModelMessage("tool", failure, tool_call_id=call_id)
                    )
                    continue
                name = action.name
                args = dict(action.arguments)
                if name == "context_page":
                    messages.append(
                        ModelMessage(
                            "tool",
                            read_page(
                                self._observations,
                                args.get("key"),
                                args.get("page"),
                                label="observation",
                            ),
                            tool_call_id=call_id,
                        )
                    )
                    continue
                if name in RESEARCH_ACTIONS:
                    observation = self._research_step(
                        layout, repos, name, args, actor, session
                    )
                    messages.append(
                        ModelMessage("tool", observation, tool_call_id=call_id)
                    )
                    continue
                if name == "file_changes":
                    reply_value = str(args.get("reply") or "").strip()
                    candidate = _native_answer_document(
                        "file_changes", reply_value or answer_reply
                    )
                    candidate["repo_id"] = str(
                        args.get("repo_id") or ""
                    ).strip()
                    candidate["files"] = _native_files(args)
                    gaps = _file_change_gaps(candidate, repos)
                    if gaps:
                        messages.append(
                            ModelMessage(
                                "tool",
                                "call failed: the proposed file change is "
                                "missing " + ", ".join(gaps),
                                tool_call_id=call_id,
                            )
                        )
                        continue
                    override = candidate
                    messages.append(
                        ModelMessage(
                            "tool",
                            "file change recorded",
                            tool_call_id=call_id,
                        )
                    )
                    continue
                if read_only_rejected:
                    messages.append(
                        ModelMessage(
                            "tool",
                            "call rejected: The owner instructed a runtime "
                            "action, not a status question. Choose the "
                            "matching action (for a re-plan use release_replan "
                            "with the release id) and describe only what the "
                            "runtime did. Do not answer with status or tasks.",
                            tool_call_id=call_id,
                        )
                    )
                    continue
                if name == "plan":
                    probe = _native_answer_document("action", "")
                    probe["actions"] = [
                        {"action": "plan", "action_args": args}
                    ]
                    gaps = _plan_gaps(probe)
                    if gaps:
                        messages.append(
                            ModelMessage(
                                "tool",
                                "call failed: the plan action is missing "
                                + ", ".join(gaps)
                                + "; supply the goal and the request fields in "
                                "its arguments.",
                                tool_call_id=call_id,
                            )
                        )
                        continue
                chosen.append({"action": name, "action_args": args})
                messages.append(
                    ModelMessage(
                        "tool",
                        f"action recorded: {name}",
                        tool_call_id=call_id,
                    )
                )
            if override is not None:
                return self._finish_answer(
                    layout,
                    project,
                    text,
                    actor,
                    session,
                    classification,
                    state,
                    model,
                    override,
                )
            if chosen:
                kind = "actions" if len(chosen) > 1 else "action"
                candidate = _native_answer_document(kind, answer_reply)
                candidate["actions"] = chosen
                if len(chosen) == 1:
                    candidate["action"] = chosen[0]["action"]
                    candidate["action_args"] = chosen[0]["action_args"]
                return self._finish_answer(
                    layout,
                    project,
                    text,
                    actor,
                    session,
                    classification,
                    state,
                    model,
                    candidate,
                )

    def handle(
        self,
        project: Mapping[str, Any],
        text: str,
        actor: str,
        session: str = "",
    ) -> AgentResult:
        layout = ProjectLayout.detect(project["workspace"])
        native = _native_supported(self.client)
        state = load_session_state(layout, session)
        open_question = str(state.get("open_question") or "").strip()
        classification = self._classify(
            layout, project, text, session, open_question
        )
        if classification == "answer" and not open_question:
            classification = "product_request"
        self._observations = ContextWindow([])
        context = build_context(
            layout, project, self.ledger, self._observations
        )
        history_text = self._session_history(
            layout, session, native=native
        )
        if not self._capabilities:
            self._capabilities = runtime_capabilities(
                self.settings, layout
            )
        system_prompt = (
            NATIVE_AGENT_SYSTEM_PROMPT if native else SYSTEM_PROMPT
        )
        change_prompt = (
            NATIVE_CHANGE_PROPOSAL_PROMPT
            if native
            else CHANGE_PROPOSAL_PROMPT
        )
        messages = [
            ModelMessage(
                role="system",
                content=(
                    f"{system_prompt}\nCurrent project: "
                    f"{project['name']} ({project['id']})."
                    + (
                        change_prompt
                        if self.change_proposals
                        else ""
                    )
                ),
            ),
            ModelMessage(
                role="user",
                content=(
                    f"Classification: {classification}\n\n"
                    f"Working directory: {os.getcwd()}\n\n"
                    f"Runtime capabilities (this agent):\n"
                    f"{self._capabilities}\n\n"
                    f"Runtime process:\n"
                    f"{process_model(layout, project)}\n\n"
                    f"Context:\n{context}\n\n"
                    f"Session so far:\n{history_text or '(new session)'}\n\n"
                    f"New message:\n{text}"
                    + (
                        "\n\nThe tools are declared natively: call one of the "
                        "provided tools when an action is needed, or reply in "
                        "plain text when no action is needed."
                        if native
                        else ""
                    )
                ),
            ),
        ]
        append_history(layout, "user", text, actor, session=session)
        model = project_model_name(layout.control)
        repos = manifest_entries(layout)
        self._emitted = False
        if native:
            return self._handle_native(
                layout,
                project,
                text,
                actor,
                session,
                classification,
                state,
                messages,
                model,
                repos,
                chat_declaration(self.change_proposals),
            )
        raw = ""
        answer: dict[str, Any] | None = None
        returned = False
        returned_read_only = False

        while True:
            self._stopped()
            last_error: ModelError | None = None
            previous_answer = ""
            for attempt in range(1, 4):
                answer_call = activity.begin(
                    layout,
                    actor="project agent",
                    stage="intake and control",
                    action="answer the owner",
                    target=str(project.get("name") or project.get("id") or ""),
                    retry_of=previous_answer,
                    attempt=attempt,
                )
                try:
                    raw = self._answer_round(
                        messages, model, classification
                    )
                except ModelError as exc:
                    answer_call.finish(activity.STATE_FAILED, str(exc))
                    previous_answer = answer_call.id
                    last_error = exc
                    # Once the answer is being read, a fresh request would
                    # splice a second answer onto the part already shown.
                    if self._emitted:
                        break
                    if attempt < 3:
                        time.sleep(min(2 ** attempt, 8))
                    continue
                except BaseException as exc:  # noqa: BLE001 - the report closes
                    answer_call.finish(
                        activity.STATE_FAILED,
                        str(exc) or type(exc).__name__,
                    )
                    raise
                answer_call.finish(activity.STATE_COMPLETED)
                last_error = None
                break
            self._stopped()
            if last_error is not None:
                text = _model_failure_text(last_error, self._emitted)
                if self.on_step is None:
                    append_history(
                        layout, "assistant", text, actor, session=session
                    )
                self._record_call(
                    project, model, "error", error=str(last_error)
                )
                return AgentResult(text=text, kind="error")
            objects = json_objects(raw)
            page_before = conversation.page_request(raw)
            if page_before is not None:
                messages.append(ModelMessage("assistant", raw.strip()))
                messages.append(
                    ModelMessage(
                        "user",
                        "Earlier conversation:\n"
                        + conversation.page_reply(layout, page_before)
                        + "\n\nContinue with another action or the final "
                        "JSON answer.",
                    )
                )
                continue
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
            if actions or page_requests:
                observations: list[str] = []
                for data in page_requests:
                    args = dict(data.get("action_args") or {})
                    for key in ("key", "page"):
                        if key in data and key not in args:
                            args[key] = data[key]
                    observations.append(
                        read_page(
                            self._observations,
                            args.get("key"),
                            args.get("page"),
                            label="observation",
                        )
                    )
                for data in actions:
                    self._stopped()
                    args = dict(data.get("action_args") or {})
                    for key in ("path", "repo_id"):
                        if key in data and key not in args:
                            args[key] = data[key]
                    observations.append(
                        self._research_step(
                            layout,
                            repos,
                            str(data["action"]),
                            args,
                            actor,
                            session,
                        )
                    )
                messages.append(ModelMessage("assistant", raw.strip()))
                messages.append(
                    ModelMessage(
                        "user",
                        "Observations:\n"
                        + "\n\n".join(
                            _cap(item) for item in observations
                        )
                        + "\n\nContinue with another action or the final "
                        "JSON answer.",
                    )
                )
                if not finals:
                    continue
            if looks_like_tool_markup(raw):
                # Provider tool markup (including DSML/XML) is not the answer
                # format. Ask again with the contract; the model client and
                # watchdog own availability, so there is no retry count.
                messages.append(ModelMessage("assistant", raw.strip()))
                messages.append(
                    ModelMessage(
                        "user",
                        "Return exactly one JSON object, not tool-call "
                        "markup, DSML or XML. Read files with "
                        '{"kind": "action", "action": "read_file", '
                        '"action_args": {"path": "..."}} and answer with '
                        '{"kind": "answer", "reply": "..."}.',
                    )
                )
                continue
            candidate = parse_answer(
                json.dumps(finals[-1]) if finals else raw,
                allow_changes=self.change_proposals,
            )
            unreadable = candidate["kind"] == "answer" and (
                not str(candidate["reply"]).strip()
                or candidate["reply"] == UNFORMATTED_REPLY
            )
            if unreadable:
                messages.append(ModelMessage("assistant", raw.strip()))
                messages.append(
                    ModelMessage(
                        "user",
                        "That reply cannot be shown to the user. Answer the "
                        f"user's question ({_cap(text, 600)}) with exactly "
                        "one JSON object and a non-empty plain-text reply. "
                        "Do not return a plan, a task list, tool-call "
                        "markup or an empty reply. Use a read_file action "
                        "if you still need a file.",
                    )
                )
                continue
            gaps = (
                _plan_gaps(candidate)
                if candidate["kind"] in {"action", "actions"}
                else (
                    _file_change_gaps(candidate, repos)
                    if candidate["kind"] == "file_changes"
                    else []
                )
            )
            if gaps:
                messages.append(ModelMessage("assistant", raw.strip()))
                noun = (
                    "plan action"
                    if candidate["kind"] in {"action", "actions"}
                    else "proposed file change"
                )
                messages.append(
                    ModelMessage(
                        "user",
                        f"That {noun} cannot be used: it is missing "
                        + ", ".join(gaps)
                        + ". Fill those fields from the project context. If a "
                        "task or a stopped release already carries this work, "
                        "use its action instead of a new plan.",
                    )
                )
                continue
            if (
                candidate["kind"] in {"action", "actions"}
                and not candidate.get("actions")
            ):
                messages.append(ModelMessage("assistant", raw.strip()))
                messages.append(
                    ModelMessage(
                        "user",
                        "A bare action kind without a concrete action cannot "
                        "be executed. Return a concrete action from this "
                        "list: " + ", ".join(sorted(AGENT_ACTIONS))
                        + "; or the one clarification batch under "
                        "\"questions\", or an answer in \"reply\".",
                    )
                )
                continue
            if (
                classification == "product_request"
                and candidate["kind"] in {"action", "actions"}
                and candidate.get("actions")
                and all(
                    str(item.get("action") or "") in {"status", "tasks"}
                    for item in candidate["actions"]
                )
            ):
                if returned_read_only:
                    return AgentResult(
                        text=(
                            "The runtime action the owner instructed was not "
                            "started."
                        ),
                        kind="error",
                    )
                returned_read_only = True
                messages.append(ModelMessage("assistant", raw.strip()))
                messages.append(
                    ModelMessage(
                        "user",
                        "The owner instructed a runtime action, not a status "
                        "question. Choose the matching action from the list "
                        "(for a re-plan use release_replan with the release "
                        "id) and describe only what the runtime did. Do not "
                        "answer with status or tasks.",
                    )
                )
                continue
            if (
                classification == "product_request"
                and candidate["kind"] == "answer"
                and not candidate.get("questions")
                and not candidate.get("actions")
                and not candidate.get("action")
            ):
                if returned:
                    return AgentResult(
                        text=(
                            "The work request could not be started: the agent "
                            "returned the input instead of starting the work "
                            "or asking a clarification."
                        ),
                        kind="error",
                    )
                returned = True
                messages.append(ModelMessage("assistant", raw.strip()))
                messages.append(
                    ModelMessage(
                        "user",
                        "The owner's message is a product request. You must "
                        "start it now with kind=\"action\", action=\"plan\", "
                        "or ask the one clarification batch under "
                        '"questions". Returning the input without work or a '
                        "clarification is not allowed.",
                    )
                )
                continue
            answer = candidate
            break
        if answer is None:
            answer = parse_answer(raw)
        return self._finish_answer(
            layout,
            project,
            text,
            actor,
            session,
            classification,
            state,
            model,
            answer,
        )

    def _record_decisions(
        self,
        layout: ProjectLayout,
        decisions: Any,
        actor: str,
        title: str,
    ) -> list[tuple[str, str, str]]:
        """Append explicit user decisions to the project decision log."""

        entries = [
            item for item in (decisions or []) if isinstance(item, dict)
        ]
        path = layout.artifact("docs/program/decisions.md")
        header = (
            "# User Decisions\n\n"
            "Product decisions explicitly stated by the user. Requirements "
            "documents must carry the relevant decisions and must not "
            "re-open them.\n\n"
            "| ID | Decision | Source |\n"
            "|----|----------|--------|\n"
        )
        existing = path.read_text(encoding="utf-8") if path.exists() else header
        known: dict[str, tuple[str, str, str]] = {}
        for line in existing.splitlines():
            if not line.strip().startswith("| D-"):
                continue
            parts = [item.strip() for item in line.split("|")]
            if len(parts) >= 4 and parts[1]:
                known[parts[2].lower()] = (
                    parts[1],
                    parts[2],
                    parts[3],
                )
        numbers = [
            int(match.group(1))
            for match in re.finditer(r"\| D-(\d+) \|", existing)
        ]
        next_number = (max(numbers) if numbers else 0) + 1
        rows: list[tuple[str, str, str]] = []
        added: list[tuple[str, str, str]] = []
        for item in entries:
            decision = str(item.get("decision") or "").strip()
            if not decision:
                continue
            if decision.lower() in known:
                rows.append(known[decision.lower()])
                continue
            source = str(
                item.get("source") or f"request: {title} ({actor})"
            ).strip()
            decision_id = f"D-{next_number:03d}"
            next_number += 1
            row = (decision_id, decision, source)
            known[decision.lower()] = row
            rows.append(row)
            added.append(row)
        if added:
            addition = "\n".join(
                f"| {item[0]} | {item[1]} | {item[2]} |"
                for item in added
            )
            write_text(
                path,
                existing.rstrip() + "\n" + addition + "\n",
            )
        return rows

    def refresh_request(
        self,
        layout: ProjectLayout,
        project: Mapping[str, Any],
        actor: str = "local",
        log: Callable[[str], None] = print,
    ) -> str:
        """Rewrite the recorded request from the real conversation."""

        from .specs import _latest_conversation, _latest_request

        conversation = _latest_conversation(layout)
        if not conversation:
            return ""
        current = _latest_request(layout)
        messages = [
            ModelMessage(
                "system",
                "You maintain the recorded product request for one "
                "milestone. The real conversation is the source of truth. "
                "Rewrite the request as a semantic paraphrase of the "
                "owner's current intent: replace anything the owner "
                "changed, drop non-goals that no longer hold, and record "
                "the owner's explicit decisions with their source. Return "
                'exactly one JSON object with keys "title", "summary", '
                '"product_intent", "user_experience", "goals", '
                '"non_goals", "requirements", "acceptance", '
                '"constraints", "assumptions", "user_decisions" (list of '
                '{"decision", "source"}), "risks", "open_questions".',
            ),
            ModelMessage(
                "user",
                f"Recorded request:\n{current or '(none)'}\n\n"
                f"Real conversation history:\n{conversation}",
            ),
        ]
        with activity.action(
            layout,
            actor="project agent",
            stage="intake and control",
            action="refresh the recorded request",
            target=str(project.get("name") or project.get("id") or ""),
        ):
            raw = self._complete_with_pages(
                messages, project_model_name(layout.control)
            )
        objects = json_objects(raw)
        data = objects[-1] if objects else None
        if not isinstance(data, dict):
            raise ValueError(
                "the request refresh did not return a JSON object"
            )
        # A release replan is confined to its release: the product decision
        # log belongs to the product description and stays unchanged.
        path = self._record_request(
            layout,
            project,
            "release replan",
            actor,
            data,
            record_decisions=False,
        )
        log(f"[release] recorded request refreshed: {path}")
        return path

    def _record_request(
        self,
        layout: ProjectLayout,
        project: Mapping[str, Any],
        text: str,
        actor: str,
        answer: Mapping[str, Any],
        record_decisions: bool = True,
    ) -> str:
        title = str(answer.get("title") or "Change request").strip()
        timestamp = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S%f")
        relative = f"docs/program/requests/{timestamp}_{_slug(title)}.md"

        def items(key: str) -> list[str]:
            value = answer.get(key)
            if isinstance(value, str):
                value = [value]
            if not isinstance(value, list):
                return []
            return [
                str(item).strip() for item in value if str(item).strip()
            ]

        requirements = items("requirements")
        acceptance = items("acceptance")
        constraints = items("constraints")
        assumptions = items("assumptions")
        goals = items("goals") or requirements
        non_goals = items("non_goals")
        user_stories = items("user_stories")
        tests = items("tests")
        risks = items("risks")
        open_questions = items("open_questions")
        decisions = (
            self._record_decisions(
                layout, answer.get("user_decisions"), actor, title
            )
            if record_decisions
            else []
        )

        created = datetime.now(timezone.utc).isoformat(timespec="seconds")
        test_text = requirements_doc.bullets(tests)
        values = {
            "kind": "Feature",
            "title": title,
            "project": f"`{project['id']}`",
            "task": "—",
            "plan": "—",
            "repository": "—",
            "status": "New",
            "version": "1.0.0",
            "created": created,
            "source": f"Local console request ({actor})",
            "author": "Forgel project agent",
            "overview": answer.get("summary") or "—",
            "product_intent": answer.get("product_intent") or "None stated.",
            "user_experience": (
                answer.get("user_experience") or "None stated."
            ),
            "research": requirements_doc.bullets(
                answer.get("research") or [], "None recorded."
            ),
            "roadmap": requirements_doc.bullets(
                answer.get("roadmap") or [], "None stated."
            ),
            "goals": requirements_doc.bullets(goals),
            "non_goals": requirements_doc.bullets(
                non_goals, "None stated."
            ),
            "user_decisions": requirements_doc.decisions_table(decisions),
            "functional_requirements": requirements_doc.numbered(
                "FR", requirements
            ),
            "technical_requirements": requirements_doc.bullets(
                constraints, "None stated."
            ),
            "user_stories": requirements_doc.bullets(
                user_stories, "None stated."
            ),
            "tests": test_text,
            "acceptance": requirements_doc.numbered("AC", acceptance),
            "scope": requirements_doc.bullets(
                list(non_goals) + list(constraints), "None stated."
            ),
            "risks": requirements_doc.bullets(risks, "None stated."),
            "open_questions": requirements_doc.bullets(
                open_questions, "None."
            ),
            "assumptions": requirements_doc.bullets(
                assumptions, "None; the request was explicit enough."
            ),
            "related_documents": requirements_doc.bullets(
                [
                    "`docs/program/decisions.md`",
                    "`docs/program/state.md`",
                ]
            ),
            "revision_history": requirements_doc.bullets(
                [f"1.0.0 — {created[:10]} — Initial request recorded."]
            ),
        }
        write_text(
            layout.artifact(relative),
            requirements_doc.render(values),
        )
        generation = self.ledger.current_generation(project["id"])
        self.ledger.append_event(
            project["id"],
            "request",
            status="recorded",
            idempotency_key=(
                f"{project['id']}:g{generation}:request:"
                f"{Path(relative).stem}"
            ),
            artifact_refs=[relative],
            payload={"title": title, "actor": actor},
            generation=generation,
        )
        return relative

    def _record_call(
        self,
        project: Mapping[str, Any],
        model: str,
        kind: str,
        action: str = "",
        actions: list[dict[str, Any]] | None = None,
        classification: str = "",
        error: str = "",
    ) -> None:
        generation = self.ledger.current_generation(project["id"])
        self.ledger.append_event(
            project["id"],
            "agent",
            status="completed",
            idempotency_key=(
                f"{project['id']}:g{generation}:agent:{os.urandom(6).hex()}"
            ),
            payload={
                "model": model,
                "kind": kind,
                "action": action,
                "actions": [
                    str(item.get("action") or "")
                    for item in (actions or [])
                ],
                "classification": classification,
                "error": error,
            },
            generation=generation,
        )
