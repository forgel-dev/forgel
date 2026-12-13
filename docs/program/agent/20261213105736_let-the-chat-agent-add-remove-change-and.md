# Agent Run: Let the chat agent add, remove, change and move roadmap items

- Task: `20261213105736_let-the-chat-agent-add-remove-change-and`
- Status: `done`
- Repository: `main`
- Steps: 100
- Finished: 2026-12-13T14:28:33+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- A roadmap target is matched by exact title after case and whitespace normalization, then by unique substring; several matches count as ambiguous and nothing is applied.
- A later release counts as already started when a release record in the release train carries the same title; such an entry is left untouched and the answer says so.
- A piece of functionality is wording inside a later release's functionality text; a move removes that wording from the source and appends it to the destination, and the source keeps the rest.
- The chat action carries structured arguments chosen by the chat agent (operation, title/release, functionality, source, destination, position); the product layer applies them deterministically and answers with what changed.
- The edit is recorded in the existing product description and committed as a control artifact, exactly like the product agent's updates, so the chat agent, planner and auditor read it from that one description.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 100
- Estimated input tokens (all calls): 16593186
- Provider input/output tokens: 19481811 / 59358
- Provider cache hit/miss tokens: 19268992 / 212819
- Estimated prompt at the end: 224467 tokens
- State: not needed

## Specification (`docs/program/specs/20261213105736_let-the-chat-agent-add-remove-change-and.md`)

# Task Spec: Let the chat agent add, remove, change and move roadmap items

## Document Information

| Field | Value |
|-------|-------|
| Feature | Let the chat agent add, remove, change and move roadmap items |
| Project | — |
| Task | `20261213105736_let-the-chat-agent-add-remove-change-and` |
| Plan | `20261213103833_size-a-large-product-request-by-volume-i` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-13T10:57:36+00:00 |
| Source | Plan `20261213103833_size-a-large-product-request-by-volume-i` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The roadmap of later releases only becomes a working tool if the owner can change it while work continues. A later release and the functionality it covers are recorded once and afterwards only read: from chat the owner cannot add functionality to a later release, drop it, correct it, or move it to a different later release, so the roadmap goes stale and later releases are eventually planned from an out-of-date record.

**Outcome:** The chat agent carries out the owner's roadmap instructions — adding a later release with its functionality, removing one, changing the functionality of one, and moving functionality between later releases — on the roadmap that the chat agent, the planner and the auditor read. Every roadmap edit touches only releases that have not started; a release already in progress keeps its plan, its tasks and its stage. The answer states what changed, or asks the owner when the instruction does not say which item is meant.

## Product Intent

The owner wants Forgel to stop treating every request as one release. A request that genuinely needs several large iterations must be cut into a sequence of releases held on a roadmap, with only the first planned now, and that roadmap must stay a working tool the owner edits and the chat agent reads. In parallel, the chat agent must become an operative channel over the running work: the owner asks where the work stands and gets a true answer about the roadmap, the release, the task and the control flow, and any change the owner asks for is identified and performed or handed to the agent that owns it, on the next iteration of the main loop.

## User Experience

While a release runs, the owner types at any time: move that item to the next release, add this functionality to the release after this one, drop that later release, correct what that later release must do. Each of these is carried out on the roadmap, or, when it concerns work already underway, handed to the agent that owns it, and the answer states which. Afterwards, whenever the owner or the chat agent speaks about the roadmap or about what a later release contains, it speaks about the roadmap as it stands after the change.

## Roadmap

—

## Goals

- The owner can add, remove, change and move roadmap items from chat while work continues.
- Every roadmap edit leaves releases that have already started untouched.
- The roadmap the chat agent, the planner and the auditor read reflects each edit immediately.
- The chat agent states what it changed, or asks the owner when the instruction does not say which item is meant.
- The roadmap changes only on the owner's decision.

## Non-Goals

- Starting, planning, resuming or publishing a later release once the current one is released.
- Letting any agent add, remove, change or move a roadmap item without an owner instruction.
- Deciding whether a new request is one release or several; that sizing already exists and is untouched here.
- Recording the later releases of a freshly split request; that recording already exists and is untouched here.
- Replanning the running release with new requirements; that is a separate action with its own task and is only handed over, never folded into a roadmap edit.
- Cancelling a task or changing a task's requirements; those are separate actions with their own task.
- Replacing the agent question mechanism, the project modes, the way commands are entered, or any behaviour of the interactive client.
- Changing the policy for release versions and publication.
- Any change in the interactive client repository.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-056: Only the first release of a split request is handed to the planner; every later release is recorded on the roadmap with its own set of functionality. | docs/program/decisions.md — Owner message, item 1 |
| — | D-058: The roadmap is living: the owner can later add to it, remove from it, change items and move them from one release to another. | docs/program/decisions.md — Owner message, item 1 |
| — | D-059: The chat agent has access to the roadmap as an operative working tool. | docs/program/decisions.md — Owner message, item 1 |
| — | D-060: At any moment during a release the owner can ask for the current status and request any changes. | docs/program/decisions.md — Owner message, item 2 |
| — | D-061: An owner message is handled in the main loop on the nearest iteration, and the iteration in progress is not interrupted. | docs/program/decisions.md — Owner message, item 2 |
| — | D-063: The chat agent determines the action a request needs and can call it directly or hand control to another agent. | docs/program/decisions.md — Owner message, item 2 |
| — | D-064: The owner may ask, while work runs, for actions related or unrelated to the current release: add or remove functionality, cancel or change a specific task, add to or correct their own requirements, stop the work on a release, and add to or change the plans for later releases. | docs/program/decisions.md — Owner message, item 2 |
| — | D-065: The chat agent needs the ability to cancel a task, to change a task's requirements, to replan a release with the new requirements, to stop the work on a release and to update the roadmap; some of this already works and the rest must be added. | docs/program/decisions.md — Owner message, item 2 |
| — | D-119: The product is one binding description — goal, stacks, repository responsibilities, the product decisions the owner explicitly made or accepted, and an optional roadmap — and it reaches the planner, coder, reviewer and auditor. | FORGEL.md — Native Rules |
| — | D-106: Documentation is text and is verified by review; never add, require or accept a test, guard or automated check that reads a documentation file. | FORGEL.md — Native Rules |

## Functional Requirements

- **FR-1**: On the owner's instruction, the chat agent adds a later release to the roadmap together with the functionality that release must cover, placed where the owner named it or, when no position was named, after the last later release.
- **FR-2**: On the owner's instruction, the chat agent removes a named later release, or a named piece of functionality, from the roadmap, leaving every other later release with its content and its order.
- **FR-3**: On the owner's instruction, the chat agent changes the functionality recorded for a named later release, so the roadmap afterwards shows the corrected functionality and no longer shows the wording it replaced.
- **FR-4**: On the owner's instruction, the chat agent moves a named piece of functionality from one later release to another, so it appears only under the destination release and the source release keeps the rest of its functionality.
- **FR-5**: Roadmap content the owner did not name in the instruction is preserved exactly through the edit: the same wording, the same order and the same assigned release.
- **FR-6**: A roadmap edit changes only releases that have not started; the plan, the tasks and the stage of a release already in progress are never changed by it.
- **FR-7**: A roadmap edit never plans, starts, resumes or publishes a release and never creates a task; bringing a later release forward stays a separate decision of the owner.
- **FR-8**: When one instruction both edits the roadmap and asks for a change to work already running, the chat agent performs the roadmap part and hands the running-work part to the agent that owns it within the same answer.
- **FR-9**: The answer to a roadmap instruction names what changed — which later release and which functionality — and, when the instruction could not be applied, says so and why.
- **FR-10**: When an instruction does not identify its target unambiguously — it matches no roadmap entry or it matches several — the chat agent applies nothing and asks the owner to name or choose the item.
- **FR-11**: The chat agent answers about the roadmap from the roadmap as it stands at the moment of the answer, so a roadmap it described before an edit is never repeated as current afterwards.
- **FR-12**: The roadmap is changed only by an explicit instruction from the owner; no agent adds, removes, changes or moves a roadmap item on its own initiative, including while smoothing out a problem in planning or in the running work.
- **FR-13**: The roadmap stays inside the project's single binding product description, which the chat agent, the planner and the auditor read, so an edit made from chat is visible to all of them from that one description.

## User Stories

- As the owner, I want to add functionality to a later release from chat so that the roadmap follows what I now want instead of what I wanted when the request was first split.
- As the owner, I want to remove a later release or a piece of functionality from the roadmap so that work I no longer want does not stay queued ahead of work I do want.
- As the owner, I want to correct what a later release must do so that the plan made for it later starts from the right scope.
- As the owner, I want to move an item to a different later release so that the priorities between releases are mine to set.
- As the owner, I want the chat agent to tell me what it changed, or to ask me when my instruction is unclear, so that I never have to guess what the roadmap now says.
- As the owner, I want roadmap edits never to disturb the release already running so that changing the future never costs me the work in progress.

## Acceptance Criteria

- **AC-1**: After an add instruction, a reading of the roadmap returns the new later release with exactly the functionality the instruction named, and every later release that existed before keeps its content and its order.
- **AC-2**: After a remove instruction, a reading of the roadmap no longer contains the named release or functionality, and every remaining later release keeps its content and its order.
- **AC-3**: After a change instruction, a reading of the roadmap shows the new functionality for that later release and no longer shows the wording it replaced.
- **AC-4**: After a move instruction, a reading of the roadmap shows the functionality only under the destination later release, and the source release keeps its remaining functionality.
- **AC-5**: A roadmap edit made while a release is in progress leaves that release's plan, tasks and stage exactly as they were before the edit.
- **AC-6**: After any roadmap edit, no release has been planned, started, resumed or published and no task has been created as a consequence of the edit.
- **AC-7**: An instruction that both edits the roadmap and asks for a change to work in progress yields either the requested change to the running work or a handover of it to the owning agent, together with the roadmap edit, and the answer states which of the two happened.
- **AC-8**: The answer to an applied roadmap instruction names the later release and the functionality that changed.
- **AC-9**: An instruction whose target matches no roadmap entry, or matches several, leaves the roadmap unchanged and produces an answer that asks the owner to name or choose the item.
- **AC-10**: After a roadmap edit, a question about the roadmap returns the changed content rather than the content from before the edit.
- **AC-11**: A run that plans, works through and reviews a release without any roadmap instruction leaves the roadmap unchanged.
- **AC-12**: After a series of roadmap edits, every entry the owner never named keeps its wording, its order and its assigned later release.

## Work Packages

### 1. Roadmap content edits
- On the owner's instruction, the chat agent adds a later release to the roadmap together with the functionality that release must cover, placed where the owner named it or, when no position was named, after the last later release.
- On the owner's instruction, the chat agent removes a named later release, or a named piece of functionality, from the roadmap, leaving every other later release with its content and its order.
- On the owner's instruction, the chat agent changes the functionality recorded for a named later release, so the roadmap afterwards shows the corrected functionality and no longer shows the wording it replaced.
- On the owner's instruction, the chat agent moves a named piece of functionality from one later release to another, so it appears only under the destination release and the source release keeps the rest of its functionality.
- Roadmap content the owner did not name in the instruction is preserved exactly through the edit: the same wording, the same order and the same assigned release.
- After an add instruction, a reading of the roadmap returns the new later release with exactly the functionality the instruction named, and every later release that existed before keeps its content and its order.
- After a remove instruction, a reading of the roadmap no longer contains the named release or functionality, and every remaining later release keeps its content and its order.
- After a change instruction, a reading of the roadmap shows the new functionality for that later release and no longer shows the wording it replaced.
- After a move instruction, a reading of the roadmap shows the functionality only under the destination later release, and the source release keeps its remaining functionality.

### 2. Edits leave the running work untouched
- A roadmap edit changes only releases that have not started; the plan, the tasks and the stage of a release already in progress are never changed by it.
- A roadmap edit never plans, starts, resumes or publishes a release and never creates a task; bringing a later release forward stays a separate decision of the owner.
- When one instruction both edits the roadmap and asks for a change to work already running, the chat agent performs the roadmap part and hands the running-work part to the agent that owns it within the same answer.
- A roadmap edit made while a release is in progress leaves that release's plan, tasks and stage exactly as they were before the edit.
- After any roadmap edit, no release has been planned, started, resumed or published and no task has been created as a consequence of the edit.
- An instruction that both edits the roadmap and asks for a change to work in progress yields either the requested change to the running work or a handover of it to the owning agent, together with the roadmap edit, and the answer states which of the two happened.

### 3. The answer states what changed
- The answer to a roadmap instruction names what changed — which later release and which functionality — and, when the instruction could not be applied, says so and why.
- When an instruction does not identify its target unambiguously — it matches no roadmap entry or it matches several — the chat agent applies nothing and asks the owner to name or choose the item.
- The chat agent answers about the roadmap from the roadmap as it stands at the moment of the answer, so a roadmap it described before an edit is never repeated as current afterwards.
- The answer to an applied roadmap instruction names the later release and the functionality that changed.
- An instruction whose target matches no roadmap entry, or matches several, leaves the roadmap unchanged and produces an answer that asks the owner to name or choose the item.
- After a roadmap edit, a question about the roadmap returns the changed content rather than the content from before the edit.

### 4. Only the owner changes the roadmap
- The roadmap is changed only by an explicit instruction from the owner; no agent adds, removes, changes or moves a roadmap item on its own initiative, including while smoothing out a problem in planning or in the running work.
- The roadmap stays inside the project's single binding product description, which the chat agent, the planner and the auditor read, so an edit made from chat is visible to all of them from that one description.
- A run that plans, works through and reviews a release without any roadmap instruction leaves the roadmap unchanged.
- After a series of roadmap edits, every entry the owner never named keeps its wording, its order and its assigned later release.

## End-to-end Scope

—

## Scope Boundaries

- Adding a later release with the functionality it must cover, at the owner's instruction.
- Removing a named later release, or a named piece of functionality, at the owner's instruction.
- Changing the functionality recorded for a named later release at the owner's instruction.
- Moving a named piece of functionality from one later release to another at the owner's instruction.
- Answering the owner with what was changed, or with a request to name the item when the instruction is ambiguous.
- Keeping the roadmap inside the project's single binding product description, which already reaches the chat agent, the planner and the auditor.
- Leaving a release that is already in progress untouched by any roadmap edit.
- Applying a roadmap edit inside the same exchange in which the owner asked for it, without waiting for the running iteration to end.
- Starting, planning, resuming or publishing a later release once the current one is released.
- Letting any agent add, remove, change or move a roadmap item without an owner instruction.
- Deciding whether a new request is one release or several; that sizing already exists and is untouched here.
- Recording the later releases of a freshly split request; that recording already exists and is untouched here.
- Replanning the running release with new requirements; that is a separate action with its own task and is only handed over, never folded into a roadmap edit.
- Cancelling a task or changing a task's requirements; those are separate actions with their own task.
- Replacing the agent question mechanism, the project modes, the way commands are entered, or any behaviour of the interactive client.
- Changing the policy for release versions and publication.
- Any change in the interactive client repository.

## Risks

- An instruction the model misreads could add, remove or move the wrong roadmap entry; the rule of applying nothing on ambiguity limits the damage but does not remove it.
- A roadmap edit could reach a release that has already started and silently rewrite the scope of work in flight; that is the most damaging failure mode of this task.
- The chat agent could report a roadmap it read before the edit, telling the owner something untrue about what a later release now contains.
- An instruction that mixes a roadmap change with a change to running work could be answered with one half done and no statement of which half; the acceptance on stating the outcome is the guard.
- The roadmap edit and the running-work replan are close neighbours, and the boundary could blur into a roadmap edit that quietly acts as a replan.
- Because this task is proven by the project's own checks rather than by a live conversation, a defect that only appears in a live conversation may surface first in the closing task of this line of work rather than here.

## Open Questions

- None.

## Assumptions

- Because the roadmap is recorded inside the project's binding product description, recording an edit there is what makes it visible to the chat agent, the planner and the auditor at once.
- Only releases that have not started may be edited through the roadmap; a request that would change a running release is answered by handing that part to the owning agent instead of editing the roadmap around it.
- An instruction that both moves an item into the running release and changes a later release is treated as two actions performed in that order: the running-release part is handed over and the later-release part is applied to the roadmap.
- When the owner names a position for a new later release it is placed there; when the owner names none it goes after the existing later releases, because that keeps the order the owner last saw.
- Ambiguity is resolved by asking rather than by guessing: an instruction that matches several later releases or several pieces of functionality changes nothing until the owner chooses.
- The real interactive proof of this behaviour against the running product belongs to the closing task of this line of work, so this task is proven by the project's own checks plus review.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification of this task: roadmap items added, removed, changed and moved on the owner's instruction, with running work left untouched.
- 1.1.0 — grouped the requirements and acceptance criteria into four work packages, and removed implementation detail from the behavioural sections.
- 1.2.0 — gave every work package an explicit title and kept each package within the acceptance-criteria limit.
- 1.3.0 — removed implementation detail from the constraints (artifact recording and command surface) and restated them as product behaviour.


## Summary

The chat agent can now add, remove, change and move roadmap items on an owner instruction, and the roadmap it reads (the project's single product description) reflects each edit at once.

What changed:
- `src/forgel/product.py`: a deterministic `edit_roadmap` applies the four owner operations to the product description's roadmap and saves/commits that control artifact like the product agent does. Add appends or takes a named/1-based place; remove drops a release or a named piece of its functionality; change replaces the functionality wording; move takes a piece from a source release and appends it to the destination only. Every unnamed entry keeps its wording, order and release. A target matching nothing or several entries changes nothing and returns an answer asking the owner to name or choose it. An applied answer names the later release and functionality and states that no release was planned, started or published and no task was created. A roadmap entry whose title matches a release already in the release train is refused as started, so the running release's plan, tasks and stage are never touched. The product-agent guard now protects every roadmap item (not only sizing-recorded ones), so no agent changes the roadmap on its own. The product prompt and response schema state the owner-only rule and require every roadmap field to be echoed.
- `src/forgel/agent.py`: the `roadmap` action is in the whitelist, described for the model (operations, arguments, placement, ambiguity asking, no planning/starting/task creation, and the rule to return the roadmap edit plus the running-work action in order when one instruction does both), with the owner-only rule stated and the classifier treating a roadmap instruction as a control instruction.
- `src/forgel/chat.py`: the router executes the `roadmap` action by calling the product-layer edit and returns its answer.
- `docs/engine-behaviour.md`: documents the owner-editable roadmap behavior and its review acceptance, in behavior terms only.
- `tests/test_roadmap_edits.py`: 21 new tests covering add/placement, remove (release and functionality), change, move, preservation of unnamed entries, ambiguity and no-match (roadmap unchanged), unknown operation, started-release protection, no task/release change, read-back via the live work state, the product agent being refused, the action being offered and parsed, the full chat path applying an edit, and one instruction both editing the roadmap and acting on running work with the answer material naming both.

Tested with `python3 -m unittest tests.test_roadmap_edits` (21 tests) and targeted regression runs of `tests.test_product`, `tests.test_questions`, `tests.test_agent`, `tests.test_telegram`, `tests.test_work_state`, `tests.test_chat_runtime`, `tests.test_planner` and `tests.test_release_train` (all passing), plus `compileall` on `src` and `tests`. No end-to-end scope is declared for this task; the specification defers the real interactive proof to the closing task of the line.

## Files Changed

- `docs/engine-behaviour.md`
- `src/forgel/agent.py`
- `src/forgel/chat.py`
- `src/forgel/product.py`
- `tests/test_roadmap_edits.py`

## Commands

- `["ls", "tests"]` → exit 0
- `["grep", "-rn", "milestone", "src/forgel"]` → exit 0
- `["grep", "-rn", "release_scope", "src/forgel"]` → exit 0
- `["grep", "-n", "product\\.", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "def build_context", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "product", "src/forgel/agent.py"]` → exit 0
- `["grep", "-rn", "product.context\\|product_layer.context\\|from . import product", "src/forgel"]` → exit 0
- `["grep", "-rn", "CommandRouter(", "tests"]` → exit 0
- `["grep", "-rn", "run_operation\\|def run_operation", "src/forgel/runtime_ops.py"]` → exit 0
- `["grep", "-n", "def list_releases", "-A", "30", "src/forgel/release_train.py"]` → exit 0
- `["grep", "-n", "def commit_control", "-A", "40", "src/forgel/tasks.py"]` → exit 0
- `["grep", "-rn", "milestones", "tests/test_questions.py", "tests/test_product.py", "tests/test_agent.py"]` → exit 0
- `["grep", "-rn", "_roadmap_change", "src", "tests"]` → exit 0
- `["grep", "-n", "def _plan_gaps", "-A", "60", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "_wants_runtime", "-A", "40", "src/forgel/chat.py"]` → exit 0
- `["grep", "-n", "class ScriptedModelClient", "-A", "60", "src/forgel/model.py"]` → exit 0
- `["grep", "-n", "task_handover", "-A", "60", "src/forgel/runtime_ops.py"]` → exit 0
- `["grep", "-n", "name == \"task_pause\"", "-A", "30", "src/forgel/runtime_ops.py"]` → exit 0
- `["grep", "-n", "OPERATIONS =", "-A", "30", "src/forgel/runtime_ops.py"]` → exit 0
- `["grep", "-n", "def runtime_capabilities", "-A", "80", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "roadmap\\|release_replan\\|task_handover\\|action", "docs/engine-behaviour.md"]` → exit 0
- `["grep", "-rn", "roadmap", "README.md", "docs"]` → exit 0
- `["grep", "-n", "def pause_task", "-A", "30", "src/forgel/tasks.py"]` → exit 0
- `["grep", "-n", "DRAIN_ACTIONS\\|DRAIN_RUNTIME_OPERATIONS", "-A", "15", "src/forgel/chat.py"]` → exit 0
- `["grep", "-n", "def save_release", "-A", "20", "src/forgel/release_train.py"]` → exit 0
- `["grep", "-n", "def create_task", "-A", "45", "src/forgel/tasks.py"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_roadmap_edits", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_roadmap_edits", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_work_state", "tests.test_chat_runtime", "tests.test_questions", "tests.test_agent", "tests.test_telegram"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_product", "tests.test_roadmap_edits"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_questions", "tests.test_agent", "tests.test_telegram", "tests.test_work_state", "tests.test_chat_runtime", "tests.test_planner", "tests.test_release_train"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_roadmap_edits", "tests.test_product"]` → exit 0
- `["grep", "-rn", "release_replan", "src/forgel", "--include=*.py"]` → exit 0
- `["grep", "-n", "_norm\\|_matches\\|_place_of\\|_take\\|_append\\|_untouched\\|_name_the_target\\|edit_roadmap", "src/forgel/product.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_roadmap_edits", "tests.test_product", "tests.test_questions"]` → exit 0
- `["grep", "-n", "actions\\|release_resume\\|task_handover", "docs/agent-context.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_roadmap_edits", "tests.test_agent"]` → exit 0
- `["grep", "-n", "planned", "src/forgel/product.py"]` → exit 0
- `["awk", "NR==1125 || NR==1126", "src/forgel/product.py"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_roadmap_edits", "tests.test_product", "tests.test_questions"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_roadmap_edits", "tests.test_work_state", "tests.test_chat_runtime", "tests.test_product"]` → exit 0
- `["grep", "-n", "SimpleNamespace\\|TODO\\|FIXME", "tests/test_roadmap_edits.py", "src/forgel/product.py", "src/forgel/chat.py", "src/forgel/agent.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_roadmap_edits"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_roadmap_edits"]` → exit 0

## Final Test Output

```
.....................
----------------------------------------------------------------------
Ran 21 tests in 3.397s

OK

```

## Actions

- search_files: roadmap @ src — Locate roadmap code before reading it
- search_files: roadmap @ tests — Find existing roadmap tests
- read_file: src/forgel/product.py
- read_file: src/forgel/work_state.py
- read_file: src/forgel/chat.py
- search_files: def |^class  @ src/forgel/chat.py — List functions in chat.py
- read_file: src/forgel/chat.py
- read_file: src/forgel/chat.py
- read_file: src/forgel/agent.py
- search_files: AGENT_ACTIONS|action_args|class AgentResult|def handle\( @ src/forgel/agent.py — Find action parsing and result construction
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- search_files: RECORDED_RELEASE|milestones @ src — Understand roadmap milestone statuses and usage
- read_file: src/forgel/release_train.py
- read_file: docs/program/product.json
- read_file: src/forgel/planner.py
- search_files: _execute_action|roadmap|release_replan|AGENT_ACTIONS @ tests tests/test_chat.py — Find chat action test conventions
- read_file: tests/test_product.py
- read_file: tests/test_product.py
- read_file: tests/test_product.py
- list_files — See test layout
- read_file: tests/test_work_state.py
- bash: ls tests — List test modules
- run: ['ls', 'tests'] — List test modules
- search_files: def test_|CommandRouter|_execute_action|reply @ tests/test_chat_runtime.py — Understand chat action test setup
- search_files: release_replan|action_args|kind.*actions|def test_.*action @ tests/test_agent.py — Find agent action tests
- read_file: tests/test_agent.py
- read_file: tests/test_chat_runtime.py
- search_files: roadmap|milestone @ src/forgel src/forgel/release_train.py — See roadmap use in release train
- bash: grep -rn "milestone" src/forgel | head -50 — Find milestone handling outside product.py
- run: ['grep', '-rn', 'milestone', 'src/forgel'] — Find milestone handling outside product.py
- run: ['grep', '-rn', 'release_scope', 'src/forgel'] — See who reads bounded scope
- read_file: src/forgel/planner.py
- read_file: src/forgel/release_train.py
- run: ['grep', '-n', 'product\\.', 'src/forgel/agent.py'] — Confirm the agent context includes the product layer
- run: ['grep', '-n', 'def build_context', 'src/forgel/agent.py'] — Locate build_context
- read_file: src/forgel/agent.py
- run: ['grep', '-n', 'product', 'src/forgel/agent.py'] — Find product layer inclusion in agent context
- read_file: src/forgel/agent.py
- run: ['grep', '-rn', 'product.context\\|product_layer.context\\|from . import product', 'src/forgel'] — Find who delivers the product block
- read_file: src/forgel/runtime_model.py
- run: ['grep', '-rn', 'CommandRouter(', 'tests'] — Find CommandRouter test setup
- run: ['grep', '-rn', 'run_operation\\|def run_operation', 'src/forgel/runtime_ops.py'] — Check runtime operation entry point
- read_file: tests/test_telegram.py
- read_file: src/forgel/runtime_ops.py
- read_file: tests/test_telegram.py
- run: ['grep', '-n', 'def list_releases', '-A', '30', 'src/forgel/release_train.py'] — Check list_releases behavior on missing directory
- run: ['grep', '-n', 'def commit_control', '-A', '40', 'src/forgel/tasks.py'] — Check control commit behavior
- run: ['grep', '-rn', 'milestones', 'tests/test_questions.py', 'tests/test_product.py', 'tests/test_agent.py'] — Check milestone expectations in product refresh tests
- run: ['grep', '-rn', '_roadmap_change', 'src', 'tests'] — Find roadmap guard usage
- run: ['grep', '-n', 'def _plan_gaps', '-A', '60', 'src/forgel/agent.py'] — Check plan gap validation for non-plan actions
- run: ['grep', '-n', '_wants_runtime', '-A', '40', 'src/forgel/chat.py'] — Check runtime drain logic for new action
- run: ['grep', '-n', 'class ScriptedModelClient', '-A', '60', 'src/forgel/model.py'] — Understand scripted model client behavior
- run: ['grep', '-n', 'task_handover', '-A', '60', 'src/forgel/runtime_ops.py'] — Check handover operation requirements
- run: ['grep', '-n', 'name == "task_pause"', '-A', '30', 'src/forgel/runtime_ops.py'] — Check task_pause requirements
- run: ['grep', '-n', 'OPERATIONS =', '-A', '30', 'src/forgel/runtime_ops.py'] — List runtime operations
- run: ['grep', '-n', 'def runtime_capabilities', '-A', '80', 'src/forgel/agent.py'] — Check capabilities block for action list
- run: ['grep', '-n', 'roadmap\\|release_replan\\|task_handover\\|action', 'docs/engine-behaviour.md'] — Check whether chat actions are documented
- run: ['grep', '-rn', 'roadmap', 'README.md', 'docs'] — Find user documentation about the roadmap
- read_file: src/forgel/chat.py
- run: ['grep', '-n', 'def pause_task', '-A', '30', 'src/forgel/tasks.py'] — Check pause_task preconditions
- run: ['grep', '-n', 'DRAIN_ACTIONS\\|DRAIN_RUNTIME_OPERATIONS', '-A', '15', 'src/forgel/chat.py'] — Check drain action sets
- run: ['grep', '-n', 'def save_release', '-A', '20', 'src/forgel/release_train.py'] — Check save_release helper
- read_file: docs/engine-behaviour.md
- read_file: docs/engine-behaviour.md
- edit_file: src/forgel/product.py — Introduce the roadmap operations
- edit_file: src/forgel/product.py — Implement deterministic roadmap edits and protect every roadmap item
- read_file: Makefile
- edit_file: None — Add identity-based position lookup
- edit_file: src/forgel/product.py — Add identity-based position lookup
- edit_file: src/forgel/product.py — Use identity to place after a named release
- edit_file: src/forgel/product.py — Use identity to remove the matched release
- search_files: Roadmap items that record|Keep every recorded later release @ src/forgel/product.py — Locate prompt text to update
- read_file: src/forgel/product.py
- read_file: src/forgel/product.py
- edit_file: src/forgel/product.py — State that every roadmap item is owner-controlled
- edit_file: src/forgel/product.py — Match the correction to the roadmap guard
- edit_file: src/forgel/agent.py — Offer the roadmap action to the chat agent
- edit_file: src/forgel/agent.py — Classify a roadmap instruction as a control instruction
- edit_file: src/forgel/agent.py — Describe the roadmap action to the chat agent
- edit_file: src/forgel/agent.py — State the owner-only roadmap rule in the prompt
- edit_file: src/forgel/chat.py — Import the product layer for roadmap edits
- read_file: src/forgel/chat.py
- edit_file: src/forgel/chat.py — Execute the roadmap action from the chat agent
- edit_file: docs/engine-behaviour.md — Anchor the roadmap documentation insertion
- edit_file: docs/engine-behaviour.md — Document the owner-editable roadmap behavior
- edit_file: docs/engine-behaviour.md — Add the acceptance statement for roadmap edits
- read_file: src/forgel/agent.py
- run: ['grep', '-n', 'def create_task', '-A', '45', 'src/forgel/tasks.py'] — Check task creation arguments
- write_file: tests/test_roadmap_edits.py
- read_file: src/forgel/agent.py
- edit_file: tests/test_roadmap_edits.py — Drop the unused import
- edit_file: tests/test_roadmap_edits.py — Make the no-match assertion precise
- edit_file: tests/test_roadmap_edits.py — Assert the old roadmap line is gone from the next reading
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Check the changed modules compile
- run: ['python3', '-m', 'unittest', 'tests.test_roadmap_edits', '-v'] — Run the new roadmap edit tests
- edit_file: tests/test_roadmap_edits.py — Move into a started release from a different source
- edit_file: tests/test_roadmap_edits.py — Use a piece the source release actually contains
- run: ['python3', '-m', 'unittest', 'tests.test_roadmap_edits', '-v'] — Re-run the roadmap edit tests
- run: ['python3', '-m', 'unittest', 'tests.test_product', 'tests.test_work_state', 'tests.test_chat_runtime', 'tests.test_questions', 'tests.test_agent', 'tests.test_telegram'] — Run the suites the shared guard and prompt changes touch
- edit_file: src/forgel/product.py — Keep the correction naming the recorded later releases
- run: ['python3', '-m', 'unittest', 'tests.test_product', 'tests.test_roadmap_edits'] — Verify the guard message and new tests together
- run: ['python3', '-m', 'unittest', 'tests.test_questions', 'tests.test_agent', 'tests.test_telegram', 'tests.test_work_state', 'tests.test_chat_runtime', 'tests.test_planner', 'tests.test_release_train'] — Regression-check the remaining touched suites
- read_file: src/forgel/product.py
- edit_file: src/forgel/product.py — Keep the helper signature readable
- edit_file: src/forgel/product.py — Keep the helper signature readable
- edit_file: src/forgel/product.py — Keep the condition readable
- read_file: src/forgel/product.py
- edit_file: src/forgel/product.py — Handle a piece the record does not literally contain
- edit_file: src/forgel/product.py — Handle a piece the record does not literally contain
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Compile the changed modules
- run: ['python3', '-m', 'unittest', 'tests.test_roadmap_edits', 'tests.test_product'] — Re-run the roadmap and product tests
- run: ['grep', '-rn', 'release_replan', 'src/forgel', '--include=*.py'] — Find every list of chat actions that may need the roadmap action
- read_file: src/forgel/control_flow.py
- run: ['grep', '-n', '_norm\\|_matches\\|_place_of\\|_take\\|_append\\|_untouched\\|_name_the_target\\|edit_roadmap', 'src/forgel/product.py'] — Check new helper names for collisions
- edit_file: src/forgel/product.py — Keep the product prompt consistent with the owner-only roadmap rule
- run: ['python3', '-m', 'unittest', 'tests.test_roadmap_edits', 'tests.test_product', 'tests.test_questions'] — Verify after the final prompt adjustment
- read_file: docs/engine-behaviour.md
- edit_file: docs/engine-behaviour.md — Match the documented outcome to the acceptance wording
- run: ['grep', '-n', 'actions\\|release_resume\\|task_handover', 'docs/agent-context.md'] — Check whether the agent context doc lists actions
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- edit_file: src/forgel/agent.py — Distinguish the product roadmap from a plan's deliverable list
- run: ['python3', '-m', 'unittest', 'tests.test_roadmap_edits', 'tests.test_agent'] — Final check of the agent action and prompt contract
- edit_file: src/forgel/product.py — Show every roadmap field the product agent must echo
- read_file: src/forgel/product.py
- edit_file: src/forgel/product.py — Show every roadmap field the product agent must echo
- run: ['grep', '-n', 'planned', 'src/forgel/product.py'] — Locate the schema line exactly
- run: ['awk', 'NR==1125 || NR==1126', 'src/forgel/product.py'] — See the exact schema lines without display prefix
- edit_file: src/forgel/product.py — Show every roadmap field the product agent must echo
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Compile the final sources
- run: ['python3', '-m', 'unittest', 'tests.test_roadmap_edits', 'tests.test_product', 'tests.test_questions'] — Final verification of the changed behavior
- read_file: docs/engine-behaviour.md
- read_file: docs/engine-behaviour.md
- edit_file: docs/engine-behaviour.md — Reflow the documentation paragraph
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Compile final sources
- run: ['python3', '-m', 'unittest', 'tests.test_roadmap_edits', 'tests.test_work_state', 'tests.test_chat_runtime', 'tests.test_product'] — Final targeted regression check
- read_file: tests/test_roadmap_edits.py
- run: ['grep', '-n', 'SimpleNamespace\\|TODO\\|FIXME', 'tests/test_roadmap_edits.py', 'src/forgel/product.py', 'src/forgel/chat.py', 'src/forgel/agent.py'] — Check for leftover debug or unused imports
- run: ['python3', '-m', 'unittest', 'tests.test_roadmap_edits'] — Final run of the tests added for this task
