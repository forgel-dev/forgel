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
