# Agent Run: Give the chat agent live state about the running work

- Task: `20261213105736_give-the-chat-agent-live-state-about-the`
- Status: `done`
- Repository: `main`
- Steps: 120
- Finished: 2026-12-13T13:38:02+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- A task is named as current only while it is being implemented or judged (running or review); a queued, failed, paused or blocked task is not named, so a no-task answer names neither a task nor a task stage as the acceptance requires.
- The release stage is derived from the release's recorded status and the live tasks of that release, using the process stage names planning, execution, verification and release.
- The roadmap is the product record's milestones in their recorded order; when no product record exists the answer says the roadmap is not recorded and the information is not available.
- The live state is included in the shared context builder, so both direct chat answers and narrated status answers are built from it; the initialization boundary of the project is respected so pre-initialization records are not reported as current work.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 120
- Estimated input tokens (all calls): 15586386
- Provider input/output tokens: 19117647 / 61125
- Provider cache hit/miss tokens: 18964480 / 153167
- Estimated prompt at the end: 161220 tokens
- State: not needed

## Specification (`docs/program/specs/20261213105736_give-the-chat-agent-live-state-about-the.md`)

# Task Spec: Give the chat agent live state about the running work

## Document Information

| Field | Value |
|-------|-------|
| Feature | Give the chat agent live state about the running work |
| Project | — |
| Task | `20261213105736_give-the-chat-agent-live-state-about-the` |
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

The chat agent can talk about the running work only from what it remembers of the conversation, so an owner who asks where the work stands gets an assumed answer instead of the roadmap, the stage of the current release, the stage of the current task and the order in which control passes between agents. Without that live view the chat channel cannot become the operative channel the owner asked for, and every later request the owner makes would be decided blind.

**Outcome:** When this change is done, every answer the chat agent gives about the running work is built from the work state of that moment: the roadmap of later releases with the functionality each covers, the current release and the stage it is actually at, the current task and the stage it is actually at (or the plain statement that no task is running), and the order in which control passes between agents as the project currently records it. A change in any of these appears in the next answer, and asking where the work stands changes nothing in the running work.

## Product Intent

In parallel with sizing requests into a living roadmap, the chat agent must become an operative channel over the running work: the owner asks where the work stands and gets a true answer about the roadmap, the release, the task and the control flow. This task delivers that true answer; the requests the owner may make and the non-interrupting delivery of an owner message while work runs are delivered by their own tasks of the same roadmap.

## User Experience

While the release runs the owner types: where are we. The reply names the current release and the stage it is at, the task in progress and the stage it is at, and the releases that follow with the functionality each covers; when nothing is running it says so. The owner asks what happens after the current stage and who owns it and gets the answer the project's own process describes. The owner asks again after something moved and the answer reflects the new state; the running work was never disturbed by the question.

## Roadmap

—

## Goals

- Every answer about running work is built from the work state of the moment: the roadmap, the current release and its stage, the current task and its stage, and the flow of control.
- The roadmap of later releases and the functionality each covers is visible in answers and follows the owner's edits.
- Questions about how work moves between stages and who owns each are answered from the process the project currently records.
- Asking where the work stands is free: it changes nothing and interrupts nothing.

## Non-Goals

- Acting on the owner's requests while work runs — cancelling a task, changing a task's requirements, replanning a release, stopping a release, changing the roadmap — is delivered by its own task of the same roadmap, not here.
- Delivering an owner message on the next iteration of the main loop without interrupting the running iteration is delivered by its own task of the same roadmap, not here.
- The volume estimate that decides one release or a split, the recording of later releases on the roadmap, and making the planner and the auditor account for the bounded volume of one release are delivered by their own tasks of the same roadmap, not here.
- The proof of the whole roadmap behaviour in one real interactive session against the real engine is delivered by its own task and is not claimed here.
- The agent question mechanism, the client's project modes, the command surface and the terminal behaviour already recorded stay as they are and are neither narrowed nor replaced.
- Release versions and tags are unchanged and are never assigned by this change.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-056: Only the first release of a split request is handed to the planner; every later release is recorded on the roadmap with its own set of functionality. | Owner message, item 1 — recorded in the project's decision log and product description |
| — | D-058: The roadmap is living: the owner can later add to it, remove from it, change items and move them from one release to another. | Owner message, item 1 — recorded in the project's decision log and product description |
| — | D-059: The chat agent has access to the roadmap as an operative working tool. | Owner message, item 1 — recorded in the project's decision log and product description |
| — | D-060: At any moment during a release the owner can ask for the current status and request any changes. | Owner message, item 2 — recorded in the project's decision log and product description |
| — | D-062: The chat agent has access to the roadmap, the current release and its current stage, the current task and its stage, and the runtime's control flow, and answers any question about them. | Owner message, item 2 — recorded in the project's decision log and product description |
| — | D-119: The project keeps one binding product description that holds the product decisions and an optional roadmap; it reaches the working agents and no agent may rewrite, narrow or remove an existing decision. | Project instruction file, product decision D-119 |

## Functional Requirements

- **FR-1**: Live work state: whenever the chat agent answers about running work, the roadmap of that line of work is available to it, with every later release and the functionality each covers.
- **FR-2**: Live work state: the current release and the stage that release is actually at are available to the chat agent.
- **FR-3**: Live work state: the current task of that release and the stage that task is actually at are available to the chat agent, and it is told when no task is running.
- **FR-4**: Live work state: the order in which control passes between agents is available to the chat agent, taken from the process the project currently records, and questions about the current stage, the next stage and the owner of each are answered from it.
- **FR-5**: Live work state: the state an answer is built from is the state of the work at the moment of the answer, so a change of the release stage, the task stage, the current task or the roadmap appears in the next answer without the running work being restarted or interrupted.
- **FR-6**: Live work state: reading the work state to answer changes nothing in the work — the current release, the current task and their stages remain as they were.
- **FR-7**: Roadmap answers: an answer about where the work stands names the later releases of the roadmap in their order, each with the functionality it covers.
- **FR-8**: Roadmap answers: an answer reports the roadmap as it is at the moment of the answer, including functionality the owner has added, removed, changed or moved between releases.
- **FR-9**: Roadmap answers: when the current line of work has no later release, the answer says that the work is a single release and names no later release.
- **FR-10**: Truthful answers: an answer never reports a release, a stage, a task or a roadmap item that the work does not have at the moment of the answer.
- **FR-11**: Truthful answers: when the recorded work state cannot answer a question, the answer states that this information is not available instead of presenting an assumed value.

## User Stories

- As the owner, I want to ask where the work stands at any moment and be told the actual release stage, task stage and roadmap so that I never have to guess.
- As the owner, I want answers that name the later releases and the functionality each covers so that I can see what comes after the current release without reading the documents myself.
- As the owner, I want to ask how work moves between stages and who owns each so that I understand what happens next and whom a request will reach.
- As the owner, I want my question to cost the running work nothing so that asking never wastes the step in progress.

## Acceptance Criteria

- **AC-1**: Live work state: while a release is in progress, a question about where the work stands is answered with the current release and its actual stage, the current task and its actual stage, and the roadmap of the later releases — judged by the project's own behaviour verification.
- **AC-2**: Live work state: when no task is running, the answer states that no task is in progress and names neither a task nor a task stage — judged by the project's own behaviour verification.
- **AC-3**: Live work state: after the release stage, the task stage or the current task changes, the next answer reports the new state and not the earlier one — judged by the project's own behaviour verification.
- **AC-4**: Live work state: a question about how work moves between stages is answered with the current stage, the next stage and the owner of each, matching the process the project currently records — judged by the project's own behaviour verification.
- **AC-5**: Roadmap answers: an answer about where the work stands names the later releases in their order, each with the functionality it covers — judged by the project's own behaviour verification.
- **AC-6**: Roadmap answers: after functionality is added to the roadmap, removed from it, changed on it or moved between later releases, the next answer reports the changed roadmap — judged by the project's own behaviour verification.
- **AC-7**: Roadmap answers: for a line of work with no later release, the answer states that there are no later releases and names none — judged by the project's own behaviour verification.
- **AC-8**: Truthful answers: an answer contains no release, stage, task or roadmap item that the work does not have at the moment of the answer — judged by review.
- **AC-9**: Truthful answers: when the work state cannot answer a question, the answer says the information is not available rather than an assumed value — judged by review.
- **AC-10**: Truthful answers: asking where the work stands leaves the current release, the current task and their stages unchanged — judged by the project's own behaviour verification.

## Work Packages

### 1. Live state of the running work
- Live work state: whenever the chat agent answers about running work, the roadmap of that line of work is available to it, with every later release and the functionality each covers.
- Live work state: the current release and the stage that release is actually at are available to the chat agent.
- Live work state: the current task of that release and the stage that task is actually at are available to the chat agent, and it is told when no task is running.
- Live work state: the order in which control passes between agents is available to the chat agent, taken from the process the project currently records, and questions about the current stage, the next stage and the owner of each are answered from it.
- Live work state: the state an answer is built from is the state of the work at the moment of the answer, so a change of the release stage, the task stage, the current task or the roadmap appears in the next answer without the running work being restarted or interrupted.
- Live work state: while a release is in progress, a question about where the work stands is answered with the current release and its actual stage, the current task and its actual stage, and the roadmap of the later releases — judged by the project's own behaviour verification.
- Live work state: when no task is running, the answer states that no task is in progress and names neither a task nor a task stage — judged by the project's own behaviour verification.
- Live work state: after the release stage, the task stage or the current task changes, the next answer reports the new state and not the earlier one — judged by the project's own behaviour verification.
- Live work state: a question about how work moves between stages is answered with the current stage, the next stage and the owner of each, matching the process the project currently records — judged by the project's own behaviour verification.

### 2. The roadmap as answers report it
- Roadmap answers: an answer about where the work stands names the later releases of the roadmap in their order, each with the functionality it covers.
- Roadmap answers: an answer reports the roadmap as it is at the moment of the answer, including functionality the owner has added, removed, changed or moved between releases.
- Roadmap answers: when the current line of work has no later release, the answer says that the work is a single release and names no later release.
- Roadmap answers: an answer about where the work stands names the later releases in their order, each with the functionality it covers — judged by the project's own behaviour verification.
- Roadmap answers: after functionality is added to the roadmap, removed from it, changed on it or moved between later releases, the next answer reports the changed roadmap — judged by the project's own behaviour verification.
- Roadmap answers: for a line of work with no later release, the answer states that there are no later releases and names none — judged by the project's own behaviour verification.

### 3. Answers that stay true and cost the work nothing
- Live work state: reading the work state to answer changes nothing in the work — the current release, the current task and their stages remain as they were.
- Truthful answers: an answer never reports a release, a stage, a task or a roadmap item that the work does not have at the moment of the answer.
- Truthful answers: when the recorded work state cannot answer a question, the answer states that this information is not available instead of presenting an assumed value.
- Truthful answers: an answer contains no release, stage, task or roadmap item that the work does not have at the moment of the answer — judged by review.
- Truthful answers: when the work state cannot answer a question, the answer says the information is not available rather than an assumed value — judged by review.
- Truthful answers: asking where the work stands leaves the current release, the current task and their stages unchanged — judged by the project's own behaviour verification.

## End-to-end Scope

—

## Scope Boundaries

- The roadmap of the current line of work, with every later release and the functionality each covers, is available to the chat agent whenever it answers about running work.
- The current release and the stage it is actually at are available to the chat agent.
- The current task and the stage it is actually at are available to the chat agent, including the plain fact that no task is running.
- The order in which control passes between agents is available to the chat agent from the process the project currently records, so questions about the current stage, the next stage and the owner of each can be answered.
- An answer reflects the work state at the moment it is given, including changes to the release stage, the task stage, the current task and the roadmap.
- An answer states plainly when the work has no later release, when no task is running, or when the recorded state cannot answer the question.
- Acting on the owner's requests while work runs — cancelling a task, changing a task's requirements, replanning a release, stopping a release, changing the roadmap — is delivered by its own task of the same roadmap, not here.
- Delivering an owner message on the next iteration of the main loop without interrupting the running iteration is delivered by its own task of the same roadmap, not here.
- The volume estimate that decides one release or a split, the recording of later releases on the roadmap, and making the planner and the auditor account for the bounded volume of one release are delivered by their own tasks of the same roadmap, not here.
- The proof of the whole roadmap behaviour in one real interactive session against the real engine is delivered by its own task and is not claimed here.
- The agent question mechanism, the client's project modes, the command surface and the terminal behaviour already recorded stay as they are and are neither narrowed nor replaced.
- Release versions and tags are unchanged and are never assigned by this change.

## Risks

- An answer built from state captured when the session started lags reality, which is precisely the defect this change removes.
- The roadmap the chat agent answers from drifting away from the roadmap in the binding product description would make answers untrue.
- Answers about the flow of control produced from memory of the process rather than from the recorded process become wrong as soon as a stage, an owner or a gate changes.
- Declaring no end-to-end verification here is honest only while the dedicated real interactive proof task of this roadmap stays in the plan; if that task is dropped, these answers are never proven on the product surface.
- The work state is shared with the work in progress, so a poorly bounded change can disturb the running iteration and contradict the rule that an owner message never cuts an iteration short.
- A truthful answer is only as good as the recorded state; an inconsistently recorded roadmap or stage will be reported faithfully as an inconsistency the owner cannot act on.

## Open Questions

- None.

## Assumptions

- What the owner means by where the work stands is the roadmap, the current release and its stage, the current task and its stage, and the flow of control; other questions belong to other surfaces.
- When no release and no task are in progress, the answer says that no work is in progress rather than showing the last known state.
- The chat agent answers with the stage names the project's process description uses, so the owner and the agent talk about the same stages.
- An absent piece of state — no later release, no running task, no recorded roadmap — is reported plainly and without refusing to answer the rest of the question.
- A line of work that was never split simply has no later releases, and that is what the answer must say.
- The only genuinely external call in this behaviour is the language model call the chat agent composes its answers through; that call may be substituted while the behaviour is verified, and everything else runs as in production.
- The proof that these answers are correct in a real interactive session against the real engine is the dedicated proof task of the same roadmap, so this change is judged on the state an answer is built from and not on the product surface.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — 2026-12-13 — Initial specification for giving the chat agent live state about the running work.
- 1.0.1 — 2026-12-13 — Grouped requirements and acceptance into three cohesive work packages and removed implementation detail from the behavioural sections.
- 1.0.2 — 2026-12-13 — Titled each work package and kept requirements and acceptance consistent with the recorded decisions.


## Summary

Added a live work-state layer for the chat agent. A new module reads the project's own records at the moment an answer is built and renders: the current release and the process stage it is actually at, the current task and its stage (or a plain statement that no task is in progress), the roadmap of later releases in recorded order with the functionality each covers, and the control-flow order with the current and next stage and their owners taken from the runtime process model. The block is appended to the chat context builder, and the chat answer and narrated-status prompts now state that this block is the source of truth for where the work stands and that missing or absent values must be reported plainly instead of assumed. Reads respect the same project-initialization boundary as the rest of the context and never write to the release, task or roadmap records.

Tests cover a running release/task/roadmap answer, no-task and no-work statements, a queued task not being named as running, a released release not being reported as current, fresh release/task/roadmap changes in the next answer, single-release and missing-roadmap cases, control flow matched against the recorded process with owners, read-only behavior, and both the direct chat prompt and the narrated status prompt receiving the live state.

## Files Changed

- `src/forgel/agent.py`
- `src/forgel/work_state.py`
- `tests/test_work_state.py`

## Commands

- `["grep", "-n", "status", "src/forgel/release_train.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_work_state.py", "-v"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_agent.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_telegram.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_control_flow.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_runtime_model.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_documents.py"]` → exit 1
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_documents.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_work_state.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_agent.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_console.py"]` → exit 0
- `["python3", "-m", "compileall", "-q", "src/forgel/work_state.py", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "^## \\|^### ", "docs/engine-behaviour.md"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_work_state.py", "-v"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_work_state.py"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_work_state.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_work_state.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_documents.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_agent.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_work_state.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_work_state.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_product.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_control_flow.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_work_state.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_work_state.py"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_work_state.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_work_state.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_agent.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_telegram.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_documents.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_work_state.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_work_state.py"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_work_state.py"]` → exit 0

## Final Test Output

```
...................
----------------------------------------------------------------------
Ran 19 tests in 0.322s

OK

```

## Actions

- list_files — Understand the engine layout before locating the chat prompt and work state.
- search_files: runtime_model|current_stage|work state|work_state|roadmap @ src/forgel — Find where the runtime process model and work state are assembled.
- read_files: 2 file(s) — Read the runtime process model and the chat module to see current state exposure.
- search_files: def build_context|def answer|def _message|def handle_message|def respond|def chat @ src/forgel/agent.py — Locate the main chat prompt builder and message handler.
- search_files: current_release|current_task|release_stage|task_stage|control_flow|render_control_state @ src/forgel — Find existing live work state helpers.
- read_files: 2 file(s) — Read the context builder and control flow state helper.
- read_files: 3 file(s) — Read recorded state and the stage helpers for tasks and releases.
- search_files: build_context\(|context =|def _context|def context|process_model\( @ src/forgel/agent.py — Find all prompt assembly points.
- search_files: build_context @ src/forgel — Find callers of the context builder.
- read_files: 2 file(s) — Read the main chat prompt assembly and chat context call site.
- search_files: later release|release_scope|bounded_scope|roadmap @ src/forgel/release_train.py — Find existing later-release/roadmap rendering.
- read_files: 2 file(s) — Read product context and roadmap helpers.
- search_files: where the work stands|work state|live state|current stage|release stage|task stage @ src — Check for existing work-state vocabulary in code.
- search_files: later release|roadmap|current stage|work state @ docs/engine-behaviour.md — Read documented behaviour about roadmap and status.
- read_files: 2 file(s) — Understand documented roadmap behavior and release scope helper.
- search_files: TERMINAL_RELEASE_STATUSES|def list_releases|def release_status|status.*=.*\"(planned|running|audit|published) @ src/forgel/release_train.py — Determine release stages/statuses.
- search_files: def release_scope|def later_releases|def roadmap|def current_ @ src/forgel/product.py — Find release scope and roadmap helper functions.
- read_files: 3 file(s) — Read release listing, terminal statuses, and release scope helper.
- read_files: 1 file(s) — Read current_task definition and related statuses.
- bash: grep -rn 'status.*=.*"\(planned\|running\|audit\|tagged\|released\|finalizing\|finalize\)"' src/forgel/release_train.py | head -50 — List release status assignments.
- search_files: render_control_state|control_state\(|task_stage\(|current_task\( @ tests — Find existing tests for control state and task stage.
- run: ['grep', '-n', 'status', 'src/forgel/release_train.py'] — List status assignments in release train.
- read_files: 2 file(s) — Read release record shape and helpers.
- search_files: def release_tasks|def release_path|def load_release @ src/forgel/release_train.py — Find helpers to list tasks of a release.
- read_files: 2 file(s) — Read release_tasks and task status/stage fields.
- read_files: 2 file(s) — Learn test fixtures for projects, releases, product.
- search_files: build_context|Current work:|Releases:|process_model @ tests — Find existing tests of prompt context.
- search_files: class ProjectAgent|def __init__ @ src/forgel/agent.py — Understand agent construction for integration tests.
- read_files: 3 file(s) — Read agent tests and fixtures to design integration tests.
- read_files: 2 file(s) — Understand release status transitions for stage reporting.
- search_files: Current work|no tasks planned yet|Current task|No task is running|Work state @ tests — Check tests that depend on the current work wording.
- search_files: Current work|no tasks planned yet @ src — Find other uses of the current work section wording.
- read_files: 1 file(s) — See the prompt expectation in the chat channel test.
- search_files: def save\(|def _decision_fallback|def release_scope @ src/forgel/product.py — Read product save and fallback behavior for tests.
- read_files: 2 file(s) — Read product load fallback and save function.
- read_files: 1 file(s) — Read product.save signature and behavior.
- read_files: 2 file(s) — Read agent imports and system prompt rules on truthfulness.
- search_files: def narrate|NARRATE|def explain_failure @ src/forgel/agent.py — Find narrate prompt used for status answers.
- read_files: 1 file(s) — Read narrate and outcome explainer prompts.
- read_files: 2 file(s) — Read narrate start and prompt constants.
- read_files: 1 file(s) — See how the console uses build_context and narrate.
- read_files: 1 file(s) — Understand layout paths for read-only test fixtures.
- write_file: src/forgel/work_state.py — Add the live work-state reader and renderer for chat answers.
- edit_file: src/forgel/work_state.py — Remove the duplicated task-stage label.
- edit_file: src/forgel/agent.py — Import the live work-state renderer.
- edit_file: src/forgel/agent.py — Include the live work state in the chat agent's context.
- edit_file: src/forgel/agent.py — Tell the chat agent that the live block is the source of truth for status.
- edit_file: src/forgel/agent.py — Make the narrated status answer use the live work state.
- search_files: def update_task @ src/forgel/tasks.py — Check update_task signature for tests.
- read_files: 1 file(s) — Read task update and state history behavior.
- read_files: 1 file(s) — Find a simple ProjectAgent.handle test pattern.
- search_files: class ScriptedModelClient @ src/forgel/model.py — Check how scripted responses are consumed.
- read_files: 1 file(s) — Read ScriptedModelClient behavior.
- write_file: tests/test_work_state.py — Add tests for live work state, freshness, read-only behavior and prompt integration.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_work_state.py', '-v'] — Run the new work-state tests.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_agent.py'] — Check that the context change does not break existing agent tests.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_telegram.py'] — Check that chat prompt expectations still pass.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_control_flow.py'] — Check control flow tests.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_runtime_model.py'] — Check runtime model tests.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_documents.py'] — Check context/document tests.
- read_files: 1 file(s) — Read created_after/initialized_at helpers for filtering.
- read_files: 2 file(s) — Read the failing context filter test.
- edit_file: src/forgel/work_state.py — Use the same initialization boundary as the rest of the context.
- edit_file: src/forgel/work_state.py — Use the same initialization boundary as the rest of the context.
- edit_file: src/forgel/work_state.py — Filter releases and tasks to the current project initialization.
- edit_file: src/forgel/work_state.py — Apply the initialization boundary to the current task candidates.
- edit_file: src/forgel/work_state.py — Thread the initialization boundary through rendering.
- edit_file: src/forgel/agent.py — Pass the project initialization boundary to the live state.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_documents.py'] — Verify the initialization filter now holds.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_work_state.py'] — Re-run the new tests after the filter change.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_agent.py'] — Re-run agent tests after the context filter change.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_console.py'] — Check console behavior with the new context block.
- read_file: src/forgel/work_state.py — Review the new module for correctness and readability.
- edit_file: src/forgel/work_state.py — Remove an unused constant.
- search_files: ^lint:|ruff|flake8|black @ Makefile — See the repository lint tooling.
- run: ['python3', '-m', 'compileall', '-q', 'src/forgel/work_state.py', 'src/forgel/agent.py'] — Check the changed modules compile.
- read_files: 1 file(s) — Read lint and test targets.
- search_files: chat agent|project agent|answers the owner|status @ docs/engine-behaviour.md — Find the documentation area for the chat agent's answers.
- search_files: intake|control plane|Where are we|project agent @ docs — Locate documentation describing the chat agent's answers.
- run: ['grep', '-n', '^## \\|^### ', 'docs/engine-behaviour.md'] — List document sections to find where live chat state belongs.
- edit_file: src/forgel/work_state.py — Name only a task that is actually being worked on.
- edit_file: src/forgel/work_state.py — Name only a task that is actually being worked on.
- edit_file: src/forgel/work_state.py — Let a queued task drive the release stage without naming it as running.
- edit_file: src/forgel/work_state.py — Derive the process stage from queued or stopped work when no task runs.
- edit_file: src/forgel/work_state.py — Derive the process stage from queued or stopped work when no task runs.
- edit_file: tests/test_work_state.py — Cover the queued-task case against the acceptance wording.
- edit_file: tests/test_work_state.py — Cover the queued-task case against the acceptance wording.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_work_state.py', '-v'] — Verify the pending-task and stage behavior.
- edit_file: tests/test_work_state.py — Assert that the chat answer leaves the release and task unchanged.
- edit_file: tests/test_work_state.py — Assert that the chat answer leaves the release and task unchanged.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_work_state.py'] — Re-run the new tests with the chat-path read-only assertion.
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Run the repository lint command.
- edit_file: tests/test_work_state.py — Prove the rendered control flow comes from the recorded process.
- edit_file: tests/test_work_state.py — Keep the test readable.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_work_state.py'] — Verify the process-derived control-flow assertion.
- read_files: 1 file(s) — Check that task listing tolerates a partially written file.
- edit_file: src/forgel/work_state.py — Report the stage a stopped release holds its work at.
- edit_file: src/forgel/work_state.py — Report the stage a stopped release holds its work at.
- search_files: from .agent|import agent @ src/forgel — Confirm work_state has no import cycle through the agent.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_work_state.py'] — Run the new tests after the final stage logic change.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_documents.py'] — Re-check the initialization boundary.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_agent.py'] — Re-check the chat agent prompt tests.
- edit_file: src/forgel/work_state.py — Expose the process stage name for the current task.
- edit_file: src/forgel/work_state.py — Expose the process stage name for the current task.
- edit_file: src/forgel/work_state.py — No-op placeholder before the stage line change.
- edit_file: src/forgel/work_state.py — Report the task stage with the process stage name.
- search_files: Task stage: @ tests/test_work_state.py — Find task-stage assertions to update.
- edit_file: tests/test_work_state.py — Match the process stage name in the task stage.
- edit_file: tests/test_work_state.py — Update the freshness test to the new stage rendering.
- read_files: 1 file(s) — Read the exact freshness test block.
- edit_file: tests/test_work_state.py — Update the freshness test to the new stage rendering.
- edit_file: tests/test_work_state.py — Match the process stage name in the chat prompt test.
- edit_file: tests/test_work_state.py — Update the fresh-context test to the new stage rendering.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_work_state.py'] — Run the updated stage assertions.
- read_files: 3 file(s) — Verify the three agent changes read correctly.
- read_files: 1 file(s) — Verify the live state is appended to the context.
- edit_file: tests/test_work_state.py — No-op anchor before adding a roadmap move test.
- edit_file: tests/test_work_state.py — Cover functionality moved between later releases.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_work_state.py'] — Run the full new test file after adding the move case.
- search_files: MAX_CONTEXT_CHARS @ src/forgel/agent.py — Check whether the context can be truncated before reaching the model.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_product.py'] — Confirm the product layer is unaffected.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_control_flow.py'] — Confirm control flow is unaffected.
- edit_file: tests/test_work_state.py — Cover the planning stage of a release.
- edit_file: tests/test_work_state.py — Cover the planning stage of a release.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_work_state.py'] — Run the new test file after adding the planning case.
- edit_file: tests/test_work_state.py — Cover the narrated status answer path used by the chat router.
- edit_file: tests/test_work_state.py — Cover the narrated status answer path used by the chat router.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_work_state.py'] — Run the new narrated-answer test.
- read_files: 1 file(s) — Review the final state and render code.
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Run the repository lint command after final edits.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_work_state.py'] — Final run of the task's tests.
- edit_file: src/forgel/work_state.py — State plainly when no work is in progress.
- edit_file: src/forgel/work_state.py — State plainly when no work is in progress.
- edit_file: tests/test_work_state.py — Cover the plain no-work statement.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_work_state.py'] — Run the tests with the no-work statement.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_agent.py'] — Re-run the chat agent tests with the final context block.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_telegram.py'] — Re-run the chat router tests with the final context block.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_documents.py'] — Re-check the time filter with the final context block.
- edit_file: tests/test_work_state.py — Cover the terminal release so no last known state is reported.
- edit_file: tests/test_work_state.py — Cover the terminal release so no last known state is reported.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_work_state.py'] — Run the tests with the terminal-release case.
- read_files: 2 file(s) — Review the final test file for correctness and duplicates.
- read_files: 1 file(s) — Review the end of the test file.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_work_state.py'] — Final verification of the task's tests.
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Final repository lint check.
- read_files: 1 file(s) — Check the sandbox context test does not depend on exact content.
