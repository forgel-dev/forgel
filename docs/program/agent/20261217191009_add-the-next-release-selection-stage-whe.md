# Agent Run: Add the next-release selection stage when no release is active

- Task: `20261217191009_add-the-next-release-selection-stage-whe`
- Status: `done`
- Repository: `main`
- Steps: 68
- Finished: 2026-12-17T19:24:30+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Queue order for a mixed candidate set lists pending planned releases in their recorded order first, then never-planned roadmap entries in roadmap order.
- An active release is one being worked on, including paused/stopped releases and planned releases whose tasks have already started; a planned release with no started task is pending and therefore a candidate.
- Selection records live under docs/program/selections/<id>.json; a chosen roadmap entry is handed on through that record without removing it from the roadmap or creating a release.
- Recorded candidate information is passed to the selection agent as recorded, without adding new candidate attributes; an absent signal falls through to the remaining criteria.
- An unusable or non-offered model answer selects nothing, starts no pending work, and is retried on later cycles without any attempt counter.
- The selection agent uses the existing generic model completion path, leaving native tool-calling conversion of model-using roles to the other tasks of the release as a non-goal.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 68
- Estimated input tokens (all calls): 11993685
- Provider input/output tokens: 13736883 / 63081
- Provider cache hit/miss tokens: 13494784 / 242099
- Estimated prompt at the end: 258506 tokens
- State: not needed

## Specification (`docs/program/specs/20261217191009_add-the-next-release-selection-stage-whe.md`)

# Task Spec: Add the next-release selection stage when no release is active

## Document Information

| Field | Value |
|-------|-------|
| Feature | Add the next-release selection stage when no release is active |
| Project | — |
| Task | `20261217191009_add-the-next-release-selection-stage-whe` |
| Plan | `20261217190100_give-every-model-using-agent-native-tool` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-17T19:10:09+00:00 |
| Source | Plan `20261217190100_give-every-model-using-agent-native-tool` |
| Author | Forgel requirements writer |

## Research

—

## Overview

When no release is active, nothing in the runtime decides what work comes next: already planned pending releases and roadmap entries that have never been planned are never inspected, so the daemon can sit with work available and no stage that chooses which of it to take. The runtime process model presented to roles also does not describe such a stage, so every role reasons about a process that does not include it.

**Outcome:** On daemon start and after an active release finishes, when no release is active, the engine runs a next-release selection stage over already planned pending releases and never-planned roadmap entries: it selects nothing when there are none, selects the only candidate on its own, and for several candidates hands the choice to a model-backed selection agent that applies the owner's criteria in order. The chosen candidate and the criterion that decided the choice are recorded, the chosen candidate becomes the release the work continues on, and the runtime process model presented to roles states the new stage, when it runs and who owns it.

## Product Intent

The release process gains a next-release selection stage. When the daemon starts or the previous release finishes and no release is active, the system inspects pending planned releases and roadmap entries that have never been planned. It does nothing when there are none, selects the single candidate automatically when only one exists, and when several candidates exist (several pending releases, several roadmap entries, or a release together with a roadmap entry) asks a new model-backed selection agent to choose by: dependency-free first, direct continuation of the previous work second, importance of the affected functionality third, and otherwise the existing queue order, the order of entry. A chosen roadmap entry becomes the active release and leaves the roadmap, and the planned version is fixed when active work starts; those two behaviours are delivered by the tasks that follow this one within the same release, while this task delivers the selection stage itself together with the updated runtime process model.

## User Experience

The owner keeps using Forgel and Forgel Code as before. When nothing is being worked on, the owner sees the system look for what to do next: nothing at all when there is nothing pending or unplanned; the single remaining candidate taken up on its own when only one exists; and, when several candidates exist, one of them chosen by a model-backed selection agent according to the owner's stated priorities, with the chosen candidate and the reason for the choice visible afterwards. When the owner asks the chat agent about the process, the answer describes the new selection stage, when it runs and who owns it, because the process model the roles receive states all three. The choice the engine makes is auditable: the candidate and the criterion that decided it are recorded and can be reproduced from the candidates and their order.

## Roadmap

—

## Goals

- When nothing is being worked on, the engine looks for what to do next instead of sitting idle with available work.
- A single pending planned release or a single never-planned roadmap entry is taken up on its own, and nothing happens when there is no candidate.
- With several candidates, a model-backed selection agent chooses by the owner's criteria in the declared priority, with queue order as the final fallback.
- The chosen candidate and the criterion that decided it are recorded and the choice is reproducible.
- The chosen candidate becomes the work the runtime continues on, without re-planning a release that is already planned.
- The runtime process model presented to roles describes the new selection stage, when it runs and who owns it.
- No hard limit, no retry counter and no task-level ordering graph is introduced, and existing release behaviour stays intact.

## Non-Goals

- Removing a consumed roadmap entry from the roadmap and passing its description on as the planning basis; that is the behaviour of the following step within the same release and is not part of this change.
- Fixing the planned version at the start of active work instead of at planning time; that is a separate step within the same release.
- Converting model-using roles, including the selection agent, to a different way of asking the model; that work belongs to the other tasks of the same release and must not be duplicated or pre-empted here.
- Changing pipeline stages, stage owners, gates or the release acceptance policy other than adding the selection stage.
- Changing how the controlling agent orders tasks or introducing any task-level dependency or ordering graph.
- Introducing any hard limit or counter of repeated attempts that interrupts the development loop.
- Replacing, removing or rewriting the current release's existing tasks.
- Changing the client repository or the user-visible client.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-089: Add a next-release selection stage — when no release is active, inspect pending planned releases and unplanned roadmap entries; do nothing if none; auto-select a single candidate; for multiple candidates use a new model-backed agent and choose by dependency-free first, direct continuation of the previous work second, importance of the affected functionality third, otherwise existing queue order. | Owner message: «Новый этап работы над релизом - выбор следующего релиза...»; recorded in the project decision log |
| — | D-088: Keep all existing tasks of the current release unchanged and add the new requirements alongside them. | Owner message beginning: «Перепланируй текущий релиз ... Оставь все задачи которые уже есть - с ними всё ок ... Добавить: ...» |
| — | D-085 and D-100: No hard limit or counter of repeated attempts may be introduced that interrupts the development loop. | Owner message: «Никаких жёстких лимитов и счётчиков повторов, прерывающих цикл разработки, не вводить.» and the native-tool-calling request carried into D-100 |
| — | D-092 with D-123: Owner decisions D-120..D-127 are binding; among them, the controlling agent owns task order and the runtime has no task dependency or ordering graph. | Owner message: «The owner decisions D-120..D-127 in FORGEL.md are binding.» and the project instruction files |

## Functional Requirements

- **FR-1**: On daemon start, and after an active release reaches its end, when no release is active the engine runs a next-release selection stage that decides what is worked on next; the stage does not run while a release is active.
- **FR-2**: The candidates of the stage are exactly releases that are already planned and still pending, and roadmap entries for which planning has never been done. A release that is being worked on, is paused, has been released or has been cancelled is not a candidate, and a roadmap entry that already has a planned release is not a candidate.
- **FR-3**: When there are no candidates the stage selects nothing and no work starts.
- **FR-4**: When exactly one candidate exists the stage selects it on its own, without asking a model.
- **FR-5**: When several candidates exist — several pending planned releases, several never-planned roadmap entries, or a mixture of both — a model-backed selection agent makes the choice.
- **FR-6**: The selection agent is given the candidates together with the information the owner's criteria need: each candidate's kind, the queue order of the entries, and the candidate's recorded dependency, continuation and importance information where that information exists; the agent applies the criteria in the owner's priority — a candidate that depends on no other candidate before one that depends on another, a direct continuation of the preceding work next, the more important affected functionality next, and otherwise the existing queue order, which is the order in which the entries were added.
- **FR-7**: The choice the selection agent names is applied only when it is one of the offered candidates; the stage never produces a candidate that was not offered and never substitutes its own candidate for the model's choice.
- **FR-8**: The selection is recorded with the chosen candidate and the criterion that decided it, so that the choice can be audited and reproduced from the offered candidates and their order.
- **FR-9**: A chosen candidate that is an already planned pending release becomes the release the work continues on without being planned again; a chosen candidate that is a roadmap entry is handed on as the chosen next piece of work, and its consumption — leaving the roadmap and passing its description to the planner — is the behaviour of the following step and is not performed here.
- **FR-10**: The process model that the runtime presents to roles is updated in the same change so that it states the next-release selection stage, when it runs and who owns it, and matches the process that actually runs.
- **FR-11**: The stage introduces no hard limit and no counter of repeated attempts that interrupts the development loop, introduces no task-level dependency or ordering graph, and leaves the controlling agent as the owner of task order.
- **FR-12**: Existing release-train, task-ordering and release-acceptance behaviour is otherwise unchanged.

## User Stories

- As the owner I want the system to pick the next release on its own when nothing is active, so that work continues without me having to say which pending release or roadmap entry to take.
- As the owner I want several candidates to be weighed by my stated priorities rather than by accidental order, so that dependency-free work, a direct continuation and the more important functionality come first.
- As the owner I want to see which candidate was chosen and why, and to be told about the selection stage when I ask how the process works, so that the runtime's behaviour is predictable and auditable.

## Acceptance Criteria

- **AC-1**: With no active release and neither a pending planned release nor a never-planned roadmap entry, daemon start and release completion select nothing and start no work; judged by the project's own checks.
- **AC-2**: The selection stage does not run while a release is active, including the case of a paused release; judged by the project's own checks.
- **AC-3**: Only pending planned releases and never-planned roadmap entries are offered as candidates: a release already being worked on, paused, released or cancelled, and a roadmap entry that already has a planned release, are never offered; judged by the project's own checks.
- **AC-4**: With exactly one candidate and no active release the stage selects that candidate without asking a model; judged by the project's own checks.
- **AC-5**: With several candidates and no active release the model-backed selection agent makes the choice and the candidate it names is the one the stage selects; judged by the project's own checks.
- **AC-6**: The selection agent receives the candidates in queue order, the criteria in the declared priority, and the candidate information the criteria need; judged by review and by the project's own checks.
- **AC-7**: A candidate named by the selection agent that is not among those offered is never selected, and the stage never substitutes a candidate of its own; judged by the project's own checks.
- **AC-8**: The recorded selection names the chosen candidate and the criterion that decided it; judged by the project's own checks.
- **AC-9**: A chosen pending planned release becomes the release the work continues on without being planned again, and a chosen roadmap entry is handed on as the chosen next piece of work; judged by the project's own checks.
- **AC-10**: The process model presented to roles states the next-release selection stage, when it runs and its owner; judged by review, with the existing checks that already cover that model continuing to pass.
- **AC-11**: No hard limit or counter of repeated attempts has been added that ends work early, no task-level dependency or ordering graph has been introduced, and the controlling agent still decides which task runs; judged by review and by the project's own checks.
- **AC-12**: Existing release-train, task-ordering and release-acceptance behaviour, and the checks that already cover them, continue to pass unchanged; judged by the project's own checks.

## Work Packages

### 1. When the selection stage runs and what it may choose from
- On daemon start, and after an active release reaches its end, when no release is active the engine runs a next-release selection stage that decides what is worked on next; the stage does not run while a release is active.
- The candidates of the stage are exactly releases that are already planned and still pending, and roadmap entries for which planning has never been done. A release that is being worked on, is paused, has been released or has been cancelled is not a candidate, and a roadmap entry that already has a planned release is not a candidate.
- When there are no candidates the stage selects nothing and no work starts.
- When exactly one candidate exists the stage selects it on its own, without asking a model.
- With no active release and neither a pending planned release nor a never-planned roadmap entry, daemon start and release completion select nothing and start no work; judged by the project's own checks.
- The selection stage does not run while a release is active, including the case of a paused release; judged by the project's own checks.
- Only pending planned releases and never-planned roadmap entries are offered as candidates: a release already being worked on, paused, released or cancelled, and a roadmap entry that already has a planned release, are never offered; judged by the project's own checks.
- With exactly one candidate and no active release the stage selects that candidate without asking a model; judged by the project's own checks.

### 2. Model-backed choice among several candidates
- When several candidates exist — several pending planned releases, several never-planned roadmap entries, or a mixture of both — a model-backed selection agent makes the choice.
- The selection agent is given the candidates together with the information the owner's criteria need: each candidate's kind, the queue order of the entries, and the candidate's recorded dependency, continuation and importance information where that information exists; the agent applies the criteria in the owner's priority — a candidate that depends on no other candidate before one that depends on another, a direct continuation of the preceding work next, the more important affected functionality next, and otherwise the existing queue order, which is the order in which the entries were added.
- The choice the selection agent names is applied only when it is one of the offered candidates; the stage never produces a candidate that was not offered and never substitutes its own candidate for the model's choice.
- With several candidates and no active release the model-backed selection agent makes the choice and the candidate it names is the one the stage selects; judged by the project's own checks.
- The selection agent receives the candidates in queue order, the criteria in the declared priority, and the candidate information the criteria need; judged by review and by the project's own checks.
- A candidate named by the selection agent that is not among those offered is never selected, and the stage never substitutes a candidate of its own; judged by the project's own checks.

### 3. Recording and applying the chosen candidate
- The selection is recorded with the chosen candidate and the criterion that decided it, so that the choice can be audited and reproduced from the offered candidates and their order.
- A chosen candidate that is an already planned pending release becomes the release the work continues on without being planned again; a chosen candidate that is a roadmap entry is handed on as the chosen next piece of work, and its consumption — leaving the roadmap and passing its description to the planner — is the behaviour of the following step and is not performed here.
- The recorded selection names the chosen candidate and the criterion that decided it; judged by the project's own checks.
- A chosen pending planned release becomes the release the work continues on without being planned again, and a chosen roadmap entry is handed on as the chosen next piece of work; judged by the project's own checks.

### 4. The stated process matches the real one
- The process model that the runtime presents to roles is updated in the same change so that it states the next-release selection stage, when it runs and who owns it, and matches the process that actually runs.
- The process model presented to roles states the next-release selection stage, when it runs and its owner; judged by review, with the existing checks that already cover that model continuing to pass.

### 5. No new limits and no disturbance of existing release behaviour
- The stage introduces no hard limit and no counter of repeated attempts that interrupts the development loop, introduces no task-level dependency or ordering graph, and leaves the controlling agent as the owner of task order.
- Existing release-train, task-ordering and release-acceptance behaviour is otherwise unchanged.
- No hard limit or counter of repeated attempts has been added that ends work early, no task-level dependency or ordering graph has been introduced, and the controlling agent still decides which task runs; judged by review and by the project's own checks.
- Existing release-train, task-ordering and release-acceptance behaviour, and the checks that already cover them, continue to pass unchanged; judged by the project's own checks.

## End-to-end Scope

—

## Scope Boundaries

- Next-release selection candidates: inspection of already planned pending releases and roadmap entries that have never been planned, and the exclusion of everything else.
- Next-release selection outcomes: doing nothing when there are no candidates, automatic selection of a single candidate, and a model-backed selection agent when several candidates exist.
- The information the selection agent receives and the order in which it applies the owner's criteria, with queue order as the final fallback.
- Honouring the selection agent's choice only among the offered candidates, and recording the chosen candidate with the criterion that decided it.
- The effect of a selection on what the work continues on, for each kind of chosen candidate.
- The runtime process model presented to roles naming the new stage, when it runs and its owner.
- Preservation of existing release-train, task-ordering and release-acceptance behaviour.
- Removing a consumed roadmap entry from the roadmap and passing its description on as the planning basis; that is the behaviour of the following step within the same release and is not part of this change.
- Fixing the planned version at the start of active work instead of at planning time; that is a separate step within the same release.
- Converting model-using roles, including the selection agent, to a different way of asking the model; that work belongs to the other tasks of the same release and must not be duplicated or pre-empted here.
- Changing pipeline stages, stage owners, gates or the release acceptance policy other than adding the selection stage.
- Changing how the controlling agent orders tasks or introducing any task-level dependency or ordering graph.
- Introducing any hard limit or counter of repeated attempts that interrupts the development loop.
- Replacing, removing or rewriting the current release's existing tasks.
- Changing the client repository or the user-visible client.

## Risks

- Dependency, continuation and importance information may be absent or ambiguous on the recorded candidates, so the selection agent would fall back to queue order more often than the owner expects; the specification decides that an absent signal falls through to the next criterion.
- Implementing the whole owner paragraph at once would consume roadmap entries here and collide with the following step of the release, risking a lost or duplicated roadmap item; this task is bounded at selecting and handing on the chosen candidate.
- A selection on daemon start may race or interfere with existing release start, resume or retry behaviour, and a release that should simply be continued could be mistaken for no active release; the stage must only run when no release is active.
- The process model is owned and checked by the engine, so an incorrect or inflated update breaks existing checks or contradicts recorded decisions such as the controlling agent owning task order and the runtime having no task ordering graph.
- A model-backed selection may return nothing usable; the stage must not silently start work or pick an arbitrary candidate, and it must not be given a retry counter or hard limit to compensate.
- The way model-using roles obtain their answers changes in the same release, so the selection agent could end up with a convention the other roles no longer use; this is a consistency risk for the release audit, not a reason to duplicate that work here.
- Adding release-process behaviour to a release that already carries other work broadens its scope; the existing tasks must stay intact to avoid losing the original work.

## Open Questions

- None.

## Assumptions

- An active release means a release currently being worked on, including one that is paused; a release that is planned but not yet started is not active, and a pending planned release is therefore a candidate.
- When a criterion cannot be applied to the candidates because the corresponding recorded information is absent, that criterion does not decide and the next criterion in the declared order decides, with the queue order as the final fallback.
- Queue order is the order in which entries were added, and pending planned releases and never-planned roadmap entries are placed in one consistent order so that a mixed set of candidates has a defined fallback order.
- The candidate information needed by the criteria — dependencies, continuation of the preceding work and importance of the affected functionality — is whatever the recorded releases and roadmap entries already carry; this task does not invent new candidate attributes and does not require a separate ranking subsystem.
- Consuming a chosen roadmap entry — removing it from the roadmap and passing its description to the planner as the planning basis — belongs to the following step of the same release; this task ends at identifying and handing on the chosen candidate, so no roadmap entry is deleted by this change.
- The process model presented to roles is owned by the engine and already covered by its existing checks; updating it is judged by review while those existing checks keep passing.
- How the model-backed selection agent asks the model is settled by the other tasks of this release and does not change the behaviour required here.
- No declared end-to-end scenario is changed or added by this task; the real-run end-to-end proof of the three behaviours is the last task of the release, where the declared scenario set is extended deterministically with full state reset.
- The current release's existing tasks remain intact and are not modified by this change.

## Related Documents

- FORGEL.md
- AGENTS.md
- PLAN.md

## Revision History

- 1.0.0 — initial specification for the next-release selection stage task within the native tool calling release
- 1.1.0 — requirements and acceptance grouped into cohesive work packages of at most four acceptance criteria; implementation detail removed from requirements, acceptance, constraints, goals, stories, risks and assumptions
- 1.2.0 — work packages given explicit titles


## Summary

Implemented the next-release selection stage. When no release is active, the daemon now inspects pending planned releases and never-planned roadmap entries: it selects nothing when there are none, auto-selects a single candidate without a model, and for several candidates asks a model-backed selection agent that applies the owner's criteria in priority order (dependency-free, direct continuation, importance, queue order) and returns one offered candidate with the deciding criterion. The stage only applies an answer naming an offered candidate, records the chosen candidate, criterion, and all offered candidates in queue order under docs/program/selections/, activates a chosen planned release without re-planning it, and hands on a chosen roadmap entry without consuming it. The runtime process model now states the next-release selection stage, when it runs and its owner, and declares the selection agent role and handoffs. No hard limit, retry counter or task-level ordering graph was introduced. Tests cover candidate scoping, skip conditions, auto-selection, model selection, invalid answers, recording, daemon integration on start and after release completion, and the process model.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `src/forgel/daemon.py`
- `src/forgel/runtime_model.py`
- `src/forgel/selection.py`
- `tests/test_next_release_selection.py`

## Commands

- `["ls", "src/forgel"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["grep", "-n", "PROCESS\\|pipeline\\|stage", "tests/test_runtime_model.py"]` → exit 0
- `["grep", "-n", "^class \\|^    def test", "tests/test_release_train.py"]` → exit 0
- `["grep", "-n", "^class \\|^    def test", "tests/test_daemon.py"]` → exit 0
- `["grep", "-rn", "milestones\\|\"release\"\\|request_digest", "tests/test_roadmap_edits.py"]` → exit 0
- `["grep", "-rn", "roadmap", "src/forgel/release_train.py", "src/forgel/planner.py", "src/forgel/runtime_ops.py"]` → exit 0
- `["grep", "-rn", "depends_on\\|continuation\\|importance\\|priority", "src/forgel/product.py", "src/forgel/release_train.py", "src/forgel/planner.py", "src/forgel/tasks.py"]` → exit 0
- `["grep", "-n", "def model_output\\|def json_objects\\|def answers_supplied_locally\\|class .*Client", "src/forgel/model.py", "src/forgel/model_output.py"]` → exit 0
- `["grep", "-rn", "next stage\\|Next stage\\|pipeline\\|PROCESS\\|process_model\\|external changes", "tests/test_work_state.py", "tests/test_runtime_model.py", "tests/test_control_flow.py", "tests/test_chat_runtime.py"]` → exit 0
- `["grep", "-rn", "Next stage", "tests"]` → exit 0
- `["grep", "-rn", "def commit_control\\|release_control_paths\\|CONTROL_PATHS", "src/forgel/tasks.py"]` → exit 0
- `["grep", "-rn", "planned", "tests/test_release_train.py", "tests/test_daemon.py", "tests/test_runtime_ops.py"]` → exit 0
- `["grep", "-rn", "-e", "run_once", "-e", "save_release", "-e", "plan_release", "-e", "planned", "tests/test_daemon.py"]` → exit 0
- `["grep", "-rn", "-e", "run_once(", "tests/test_release_train.py"]` → exit 0
- `["grep", "-rn", "-e", "next-release", "-e", "next release", "-e", "D-089", "-e", "D-090", "-e", "D-091", "--exclude-dir=.git", "--exclude-dir=__pycache__", "."]` → exit 0
- `["grep", "-n", "-A", "4", "-B", "4", "Next stage", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["grep", "-n", "-A", "30", "def create_project", "src/forgel/projects.py"]` → exit 0
- `["grep", "-rn", "status\"\\] =", "src/forgel/release_train.py", "src/forgel/runtime_ops.py", "src/forgel/daemon.py", "src/forgel/planner.py"]` → exit 0
- `["grep", "-rn", "-e", "\"status\": \"planned\"", "-e", "status.*planned", "src/forgel"]` → exit 0
- `["grep", "-n", "-A", "12", "class ModelMessage", "src/forgel/model.py"]` → exit 0
- `["grep", "-n", "ModelMessage(", "src/forgel/controller.py", "src/forgel/product.py"]` → exit 0
- `["grep", "-rn", "eligible_pending_task", "tests"]` → exit 0
- `["grep", "-n", "-A", "25", "def schedule_key", "src/forgel/tasks.py"]` → exit 0
- `["grep", "-n", "-A", "30", "def append_event", "src/forgel/ledger.py"]` → exit 0
- `["grep", "-n", "-A", "4", "lint", "Makefile"]` → exit 0
- `["python3", "-c", "import forgel.selection"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_next_release_selection", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_runtime_model", "tests.test_work_state", "tests.test_daemon", "tests.test_control_flow", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_next_release_selection", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_next_release_selection", "tests.test_runtime_model", "tests.test_work_state", "-q"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["grep", "-rn", "-e", "intake and control", "-e", "next-release", "-e", "release train", "docs/engine-behaviour.md", "docs/engine-behaviour-audit.md", "README.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_next_release_selection", "tests.test_daemon", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_next_release_selection", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_next_release_selection", "tests.test_runtime_model", "tests.test_work_state", "tests.test_control_flow", "-q"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_next_release_selection"]` → exit 0

## Final Test Output

```
.................
----------------------------------------------------------------------
Ran 17 tests in 0.464s

OK

```

## Actions

- bash: ls src/forgel && ls tests | head -50 — Inspect repository structure
- search_files: roadmap @ src/forgel — Find roadmap handling code
- run: ['ls', 'src/forgel'] — List engine modules
- search_files: def .*release|active release|release_active @ src/forgel — Find release management code
- read_file: src/forgel/work_state.py
- read_file: src/forgel/runtime_model.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- search_files: plan_release\(|process_releases\( @ src/forgel — Find release planning and processing call sites
- read_file: src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- search_files: selection|candidate|next_release|next-release @ src/forgel — Check for any existing selection implementation
- read_file: src/forgel/daemon.py
- read_file: src/forgel/product.py
- read_file: src/forgel/product.py
- read_file: src/forgel/product.py
- read_file: src/forgel/product.py
- search_files: TERMINAL_RELEASE_STATUSES|STOPPED_RELEASE_STATUS|RELEASE_WORK_ACTIONS|def _due|def _now @ src/forgel/release_train.py — Find release status constants
- read_file: src/forgel/release_train.py
- search_files: def (decide|complete|build_model_client|complete_with_tools)|class ModelClient @ src/forgel — Find model client API
- read_file: src/forgel/release_train.py
- search_files: \["status"\] = "running"|status.*planned|status.*== .planned. @ src/forgel — Find release status transitions
- search_files: "planned" @ src/forgel — Find planned release handling
- read_file: src/forgel/planner.py
- search_files: release_id|release_class @ src/forgel/orchestrator.py — Find how a release becomes active
- search_files: release|plan @ src/forgel/orchestrator.py — Understand orchestrator roles for releases/planning
- read_file: src/forgel/runtime_ops.py
- search_files: planner\.|run_plan|plan_request|PlanResult @ src/forgel — Find how planning gets invoked
- search_files: release_id @ src/forgel/planner.py — Find release creation in planner
- search_files: import planner|from \.planner|planner import @ src/forgel — Find planning invocation sites
- read_file: src/forgel/planner.py
- search_files: plan_project\( @ src/forgel — Find planning entry points
- search_files: def .*request|Pending|pending requests|_plan_ @ src/forgel/daemon.py — Find daemon planning flow
- search_files: roadmap|milestone @ src/forgel/release_train.py — Check roadmap usage in release train
- run: ['ls', 'tests'] — List tests
- run: ['grep', '-n', 'PROCESS\\|pipeline\\|stage', 'tests/test_runtime_model.py'] — See process model test assertions
- run: ['grep', '-n', '^class \\|^    def test', 'tests/test_release_train.py'] — See release train test names
- run: ['grep', '-n', '^class \\|^    def test', 'tests/test_daemon.py'] — See daemon test names
- read_file: tests/test_runtime_model.py
- read_file: tests/test_daemon.py
- read_file: tests/test_release_train.py
- run: ['grep', '-rn', 'milestones\\|"release"\\|request_digest', 'tests/test_roadmap_edits.py'] — Inspect roadmap item test data shape
- run: ['grep', '-rn', 'roadmap', 'src/forgel/release_train.py', 'src/forgel/planner.py', 'src/forgel/runtime_ops.py'] — Find roadmap integration points
- read_file: src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- run: ['grep', '-rn', 'depends_on\\|continuation\\|importance\\|priority', 'src/forgel/product.py', 'src/forgel/release_train.py', 'src/forgel/planner.py', 'src/forgel/tasks.py'] — Find recorded dependency, continuation, importance fields
- run: ['python3', '-c', "import json;d=json.load(open('docs/program/releases/20261215193040356661_give-every-model-using-agent-native-tool-calling/release.json'));print(list(d.keys()))"] — Inspect real release record fields
- run: ["python3", "-c", "import json;d=json.load(open('docs/program/product.json'));print(json.dumps(d.get('roadmap'), indent=1)[:2000])"] — Inspect real roadmap entries
- read_file: docs/program/product.json
- read_file: src/forgel/daemon.py
- read_file: src/forgel/daemon.py
- read_file: src/forgel/model.py
- search_files: class ScriptedModelClient @ src/forgel/model.py — Find scripted model client
- run: ['grep', '-n', 'def model_output\\|def json_objects\\|def answers_supplied_locally\\|class .*Client', 'src/forgel/model.py', 'src/forgel/model_output.py'] — Inspect model helpers
- read_file: src/forgel/model.py
- read_file: src/forgel/model_output.py
- run: ['grep', '-rn', 'next stage\\|Next stage\\|pipeline\\|PROCESS\\|process_model\\|external changes', 'tests/test_work_state.py', 'tests/test_runtime_model.py', 'tests/test_control_flow.py', 'tests/test_chat_runtime.py'] — Check process model and pipeline assertions in tests
- run: ["grep", "-rn", "pipeline\\|PROCESS\\|process_model\\|intake and control", "tests"] — Find all tests tied to process model stages
- read_file: tests/test_work_state.py
- read_file: tests/test_control_flow.py
- run: ['grep', '-rn', 'Next stage', 'tests'] — Find expectations for next stage
- run: ["grep", "-rn", "release: runtime release train\\|next-release\\|- release: ", "tests/test_runtime_model.py", "tests/test_control_flow.py", "tests/test_agent.py", "tests/test_chat_runtime.py"] — Check for exact pipeline assertions
- read_file: src/forgel/layout.py
- run: ['grep', '-rn', 'def commit_control\\|release_control_paths\\|CONTROL_PATHS', 'src/forgel/tasks.py'] — Find control path definitions and commit helper
- run: ['grep', '-rn', 'planned', 'tests/test_release_train.py', 'tests/test_daemon.py', 'tests/test_runtime_ops.py'] — Find tests asserting planned release state
- read_file: tests/test_release_train.py
- read_file: tests/test_release_train.py
- read_file: tests/test_release_train.py
- read_file: tests/test_runtime_ops.py
- run: ["grep", "-rn", "run_once\\|save_release\\|plan_release\\|status.*planned", "tests/test_daemon.py", "tests/test_release_train.py"] — Find daemon run_once tests involving releases
- run: ['grep', '-rn', '-e', 'run_once', '-e', 'save_release', '-e', 'plan_release', '-e', 'planned', 'tests/test_daemon.py'] — Find daemon tests involving releases
- run: ['grep', '-rn', '-e', 'run_once(', 'tests/test_release_train.py'] — Find run_once usage in release train tests
- search_files: def _project_client @ src/forgel/daemon.py — Inspect helper for model client
- read_file: src/forgel/daemon.py
- read_file: src/forgel/daemon.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/artifacts.py
- run: ['grep', '-rn', '-e', 'next-release', '-e', 'next release', '-e', 'D-089', '-e', 'D-090', '-e', 'D-091', '--exclude-dir=.git', '--exclude-dir=__pycache__', '.'] — Look for existing mentions or design notes for selection
- run: ['grep', '-n', '-A', '4', '-B', '4', 'Next stage', 'tests/e2e/run_release_session_e2e.py'] — Check e2e expectations on next stage
- run: ['grep', '-n', '-A', '30', 'def create_project', 'src/forgel/projects.py'] — Inspect project creation helper for tests
- run: ['grep', '-rn', 'status"\\] =', 'src/forgel/release_train.py', 'src/forgel/runtime_ops.py', 'src/forgel/daemon.py', 'src/forgel/planner.py'] — Check every release status assignment
- run: ['grep', '-rn', '-e', '"status": "planned"', '-e', 'status.*planned', 'src/forgel'] — Check planned release status usage
- read_file: src/forgel/release_train.py
- read_file: tests/test_release_train.py
- read_file: tests/test_release_train.py
- read_file: tests/test_release_train.py
- run: ["grep", "-n", "-A", "12", "class ModelMessage", "src/forgel/model.py"] — Check ModelMessage constructor
- run: ["grep", "-n", "ModelMessage(", "src/forgel/controller.py", "src/forgel/product.py"] — See model message usage convention
- run: ['grep', '-n', '-A', '12', 'class ModelMessage', 'src/forgel/model.py'] — Check ModelMessage constructor
- run: ['grep', '-n', 'ModelMessage(', 'src/forgel/controller.py', 'src/forgel/product.py'] — See model message usage convention
- run: ['grep', '-rn', 'eligible_pending_task', 'tests'] — Find tests depending on pending task eligibility
- run: ["grep", "-rn", "-e", "plan_release(", "-e", "\"status\": \"planned\"", "tests"] — Find tests creating planned releases
- read_file: tests/test_planner.py
- read_file: tests/test_tasks.py
- read_file: tests/test_tasks.py
- read_file: tests/test_release_train.py
- read_file: tests/test_release_train.py
- read_file: tests/test_escalation_routing.py
- run: ['grep', '-n', '-A', '25', 'def schedule_key', 'src/forgel/tasks.py'] — Check pending task ordering fields
- run: ["grep", "-rn", "\"release_id\"", "src/forgel/tasks.py"] — Check task release field handling
- read_file: tests/test_runtime_model.py
- run: ["grep", "-n", "-A", "30", "def append_event", "src/forgel/ledger.py"] — Check ledger event API
- run: ['grep', '-n', '-A', '30', 'def append_event', 'src/forgel/ledger.py'] — Check ledger event API
- read_file: src/forgel/tasks.py
- write_file: src/forgel/selection.py
- run: ['grep', '-n', '-A', '4', 'lint', 'Makefile'] — Check lint rules
- run: ['python3', '-c', 'import forgel.selection'] — Smoke-import the new module
- edit_file: src/forgel/runtime_model.py — Add the selection stage to the code-owned process model
- edit_file: src/forgel/runtime_model.py — Declare the selection agent role boundary
- edit_file: src/forgel/runtime_model.py — Wire the selection agent into the control handoff map
- edit_file: src/forgel/daemon.py — Import the selection stage in the daemon
- edit_file: src/forgel/daemon.py — Add the daemon helper that runs the selection stage
- edit_file: src/forgel/daemon.py — Run selection when no release is active and handle a chosen roadmap entry
- write_file: tests/test_next_release_selection.py — Add unit tests for the next-release selection stage
- run: ['python3', '-m', 'unittest', 'tests.test_next_release_selection', '-v'] — Run the new selection tests
- run: ['python3', '-m', 'unittest', 'tests.test_runtime_model', 'tests.test_work_state', 'tests.test_daemon', 'tests.test_control_flow', '-q'] — Run affected existing test modules
- run: ['python3', '-m', 'unittest', 'tests.test_release_train', '-q'] — Check release train tests for regressions
- edit_file: src/forgel/selection.py — Compare full candidate data and isolate release activation
- edit_file: src/forgel/selection.py — Apply the chosen planned release before recording the selection
- edit_file: src/forgel/selection.py — Keep the stage idempotent while ensuring a chosen release is active
- edit_file: src/forgel/selection.py — Ensure an already recorded choice still activates its planned release
- run: ['python3', '-m', 'unittest', 'tests.test_next_release_selection', '-q'] — Re-run selection tests after the refinement
- edit_file: src/forgel/selection.py — Pass recorded candidate fields as they are instead of mapping invented signal names
- edit_file: src/forgel/selection.py — Carry every recorded field of each candidate to the selection agent
- edit_file: tests/test_next_release_selection.py — Assert the recorded candidate fields reach the selection agent
- run: ['python3', '-m', 'unittest', 'tests.test_next_release_selection', 'tests.test_runtime_model', 'tests.test_work_state', '-q'] — Re-run selection and process model tests
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Run the repository lint (compileall)
- run: ['grep', '-rn', '-e', 'intake and control', '-e', 'next-release', '-e', 'release train', 'docs/engine-behaviour.md', 'docs/engine-behaviour-audit.md', 'README.md'] — Check whether user docs enumerate pipeline stages
- edit_file: src/forgel/daemon.py — Do not start arbitrary pending work when no offered candidate was chosen
- run: ['python3', '-m', 'unittest', 'tests.test_next_release_selection', 'tests.test_daemon', '-q'] — Verify selection and daemon tests after the gate
- edit_file: tests/test_next_release_selection.py — Test that an invalid agent choice starts no pending work in the daemon
- run: ['python3', '-m', 'unittest', 'tests.test_next_release_selection', '-q'] — Run the full new test module
- edit_file: src/forgel/selection.py — Remove an unused constant
- run: ['python3', '-m', 'unittest', 'tests.test_next_release_selection', 'tests.test_runtime_model', 'tests.test_work_state', 'tests.test_control_flow', '-q'] — Final verification of the changed area
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Verify lint passes
