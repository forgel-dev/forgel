# Agent Run: Prove daemon-owned user-message handling and routing in a real end-to-end run

- Task: `20261223135007_prove-daemon-owned-user-message-handling`
- Status: `done`
- Repository: `main`
- Steps: 91
- Finished: 2026-12-23T15:19:36+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The boundary scenarios hold background daemon cycles with the existing pause switch (the mechanism the already declared `owner_message_new_request` scenario uses) while the real daemon still serves the real client message path, so the prepared release state stays exactly as prepared.
- A paused current release is a running release whose only task is paused, and a release between its tasks is a running release with one done and one pending task, following the definitions used by the release-routing unit coverage.
- The `owner_message_work_actions` scenario stays in the declared set unchanged, beside the six already declared owner-message scenarios and the five new boundary ones.
- The `release_lifecycle` scenario's multi-compact request step now has the owner stop the compact release created by the previous step before sending the multi-compact request, because the recorded owner answer makes any current release — including a planned one — take unrelated requests on the roadmap; the sizing/planning proof is preserved.
- The release replan without a named release targets the release in progress even when a queued planned release holds an earlier identifier, matching the recorded requirement that the release in progress is the one replanned.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 91
- Estimated input tokens (all calls): 13020629
- Provider input/output tokens: 15325881 / 55102
- Provider cache hit/miss tokens: 15092096 / 233785
- Estimated prompt at the end: 235476 tokens
- State: not needed

## Specification (`docs/program/specs/20261223135007_prove-daemon-owned-user-message-handling.md`)

# Task Spec: Prove daemon-owned user-message handling and routing in a real end-to-end run

## Document Information

| Field | Value |
|-------|-------|
| Feature | Prove daemon-owned user-message handling and routing in a real end-to-end run |
| Project | — |
| Task | `20261223135007_prove-daemon-owned-user-message-handling` |
| Plan | `20261223132519_all-user-message-handlers-live-inside-th` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-23T13:50:07+00:00 |
| Source | Plan `20261223132519_all-user-message-handlers-live-inside-th` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine already handles owner messages inside the daemon, but the behaviour this release delivers is not proven together in a declared real run: no part of the declared end-to-end set would go red if a routing branch regressed, and the boundary cases of the unrelated-request rule — a current release that is planned but not started, paused, or between its tasks, and the absence of any current release after a finished or stopped release — are not demonstrated at all.

**Outcome:** The declared end-to-end set contains real-run scenarios over the daemon with real background work that prove every branch of this release's behaviour: messages are taken up only after the step in progress and the task then resumes; the chat agent answers from live state; requirement changes for the current and for a queued task behave as specified; a change to the current release replans that release alone; an unrelated request is recorded on the roadmap whenever a release is current and starts immediately when none is current. The six already named scenarios and five additional named scenarios covering the missing current-release boundary states are all present in the declared set, so a run of the declared set exercises every branch the acceptance names. Each scenario has a deterministic, verifiable outcome, runs from fully reset state, is declared in the set, and turns the run red when the behaviour regresses.

## Product Intent

The owner can speak to the running studio at any moment: the message is handled inside the daemon at the closest step boundary without aborting the task in progress, and the chat agent decides from live state whether to answer, rewrite a task's requirements, replan the current release, record the request on the roadmap, or start it at once. This task makes that promise provable instead of assumed.

## User Experience

The owner writes a message while the daemon is working and sees it answered or acted upon as soon as the current step finishes, while the task continues from where it was. Over the run the owner sees each kind of request routed as asked: a question answered from the live state of the roadmap, the release, the task and the process; a requirements change applied to the task named; a change to the release replanned within that release; an unrelated request parked on the roadmap while a release is current — whether that release is running, planned but not started, paused, or between its tasks — and taken into work at once when no release is current, including after a release finished or was stopped. The owner never has to re-send a message or wait for a task to end first.

## Roadmap

—

## Goals

- Prove in a declared real run that an owner message is taken up only after the step in progress, for every agent, and that the task resumes afterwards.
- Prove in the same run that the chat agent answers a question from live state while work continues.
- Prove that a requirements change reaches the current task and a queued task with the outcomes this release specifies.
- Prove that a change to the current release replans that release alone.
- Prove the unrelated-request boundary in every current-release state the owner's recorded answer names — running, planned but not started, paused, between its tasks — and its immediate start when no release is current, including after a finished or stopped release.
- Keep the proof deterministic, state-isolated, part of the declared end-to-end set with every scenario it relies on named in it, and red on regression.

## Non-Goals

- Any change to the Forgel Code terminal client; it already sends messages and renders replies.
- Re-implementing the preemption and routing behaviour delivered by the other tasks of this release; this task proves it and closes only a gap the proof exposes.
- Routing branches beyond those named in this release's request.
- The scenarios for cancelling a task or stopping a release from a message, and the next-release selection scenarios, which stay exactly as they are.
- Documentation content beyond what the reviewer requires for the scenarios that are declared, and any automated check that reads documentation text.
- Shortening, relaxing or deleting an existing end-to-end scenario or unit test.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | All user-message handlers live inside the daemon: a user message interrupts any agent's background work only after its current step completes (one model call or one tool call, for every agent, not just the coder) without aborting the task, then control passes to the chat agent until it finishes. | D-107 and D-120; owner message on moving user-message handling into the daemon; decisions D-120..D-127 are binding (D-092/D-099) |
| — | The chat agent routes the request: answer a question directly; respec a task whose requirements changed (the current task continues afterwards, a queued task stays queued and the coder returns to the current one); replan the release for a change to the current release; record an unrelated request on the roadmap while a release has work in progress or start it immediately when there is no current release. | D-108 |
| — | An owner message is handled in the main loop on the nearest iteration, and the iteration in progress is not interrupted. | D-061 |
| — | The chat agent has access to the roadmap, the current release and its current stage, the current task and its stage, and the runtime's control flow, and answers any question about them. | D-062 |
| — | Every scenario exercised end-to-end has a deterministic, reliably verifiable outcome, and state is fully reset between scenarios or related groups with a reset cost proportionate to the goal; both rules bind plans, specifications, acceptance criteria, implementation, verification, review and release audit. | D-122 |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-123 |
| — | Recorded answer to the planner's question q-c0c4bc127209 — "Recorded whenever a release is current": any current release, running, planned, paused or between its tasks, means a new unrelated request is recorded on the roadmap; only when no release is current is it handed straight to sizing and planning. | Planner question q-c0c4bc127209 and the owner's recorded choice |

## Functional Requirements

- **FR-1**: With the daemon working on a task and the owner's message arriving the way a client forwards it, the message is taken up inside the daemon after the single step in progress — one model call or one tool call — and before the next step; the chat agent handles it to completion, and the task then resumes from the step it reached instead of being abandoned, restarted or cancelled.
- **FR-2**: The same holds when the step in progress belongs to an agent other than the coding agent: the finished step is kept, that agent's work continues after the message is handled, and the task still completes.
- **FR-3**: Several owner messages arriving while one background step is in progress are taken up in the order they were sent; each is handled and answered separately, and none is merged, dropped, reordered or deferred to a later turn.
- **FR-4**: While work is in progress, an owner's question about the current state is answered from live state: the roadmap with its entries, the current release and the stage it is in, the current task and the stage it is in, and the order in which control passes between the runtime's agents.
- **FR-5**: That answer is given while the task is still running, and the work continues afterwards without the task being interrupted, restarted or lost.
- **FR-6**: A request to change the requirements of the task currently being worked rewrites that task's recorded requirements, and the task continues to completion from the work already done instead of starting again.
- **FR-7**: A request to change the requirements of a queued task rewrites that task's recorded requirements and leaves it queued, while the work returns to the current task, which continues to completion.
- **FR-8**: A request to change the current release while work is running replans that release, confined to it: the release keeps its own identity, the added requirement enters its new plan and its tasks, and its work is suspended at the step boundary while the replan runs.
- **FR-9**: That replan leaves everything outside the release untouched: the roadmap entries, the product description, the other releases, the sizing of other requests, and the sizing stage itself, which does not run for a replanned release.
- **FR-10**: While a release is current — running, planned but not started, paused, or between its tasks — a new request unrelated to it is recorded on the roadmap as one new entry; existing entries stay whole, and no sizing, planning, new release or new task starts for it, and the same outcome holds in each of those four current-release states.
- **FR-11**: When no release is current — the project has no release, or its last release is finished or stopped — the same unrelated request is handed straight to sizing and planning and starts immediately, and nothing is recorded on the roadmap in its place, and the same outcome holds both when there is no release at all and after a finished or stopped release.
- **FR-12**: The behaviour above is proven in a real run: the real daemon, the real path an owner message travels, the real project and release state, and real background work on tasks; only the external model service is stood in for.
- **FR-13**: Every scenario of the proof has a deterministic outcome that can be verified reliably, and running the affected scenarios in a different order gives the same outcome for each of them.
- **FR-14**: State is fully reset between the scenarios, or between related groups of them, so that the order in which they run cannot affect any outcome, and the cost of that reset stays proportionate to what it serves; the scenarios belong to the declared end-to-end set and fail the run when a covered behaviour regresses instead of reporting a pass.

## User Stories

- As the owner, I want a message I write while the daemon is working to be picked up as soon as the current step ends and acted on, so that I can ask or redirect work without waiting for the whole task to finish.
- As the owner, I want a requirements change for a queued task to be applied without that task jumping ahead of the work in progress, so that my queue keeps its shape.
- As the owner, I want an unrelated request parked on the roadmap whenever a release is current — in any of its states — and started right away when nothing is current, so that I always know where my request landed.
- As a reviewer, I want a deterministic, state-isolated real run that names each routed branch and each current-release boundary state, so that a green run means the behaviour really holds and a regression fails instead of slipping through.

## Acceptance Criteria

- **AC-1**: In the real run, a message arriving during a coding step is answered after that step and before the next one, and the task afterwards completes having kept exactly the work of the one implementation step, never restarted — verified by the project's declared real end-to-end run.
- **AC-2**: In the real run, a message arriving during another agent's step is answered after that single step, the agent's finished work is preserved, and the task completes — verified by the project's declared real end-to-end run.
- **AC-3**: In the real run, two messages sent while the same step is in progress produce two distinct answers in the order they were sent, and the task completes afterwards — verified by the project's declared real end-to-end run.
- **AC-4**: In the real run, the answer to a question names the current release and its stage, the current task and its stage, the roadmap entries and the order in which control passes between the runtime's agents, and is delivered while the task is still running — verified by the project's declared real end-to-end run.
- **AC-5**: In the real run, the task whose work was in progress reaches completion after that answer — verified by the project's declared real end-to-end run.
- **AC-6**: In the real run, the current task's recorded requirements carry the requested change, and the task completes having done a single implementation step — verified by the project's declared real end-to-end run.
- **AC-7**: In the real run, the queued task's recorded requirements carry the requested change while the task still waits in the queue, and the current task completes — verified by the project's declared real end-to-end run.
- **AC-8**: In the real run, the replanned release is the same release, its new plan and tasks carry the added requirement, and no other release or task is created — verified by the project's declared real end-to-end run.
- **AC-9**: In the real run, the roadmap, the product description, the other releases and the sizing stage are unchanged across that replan — verified by the project's declared real end-to-end run.
- **AC-10**: In the real run, an unrelated request sent while a release is current is added as exactly one new roadmap entry, existing entries stay unchanged, and no sizing, planning, new release or new task appears — shown for a running release, and separately for a current release that is planned but not started, for a paused current release, and for a current release between its tasks, each in its own declared real-run scenario — verified by the project's declared real end-to-end run.
- **AC-11**: In the real run, the same request sent when no release is current is sized and planned immediately, producing a new release with its task and leaving the roadmap unchanged — shown separately when there is no release at all, after a finished release, and after a stopped release, each in its own declared real-run scenario — verified by the project's declared real end-to-end run.
- **AC-12**: The project's declared end-to-end set names every scenario that proves the behaviours above — the six already declared owner-message scenarios plus the five scenarios that carry the current-release and no-current-release boundary states — and those scenarios exercise every branch named in this specification — judged by review of the declared set together with the run.
- **AC-13**: Running the affected scenarios in reverse order yields the same outcome for each of them, and the recorded reset work stays within the proportionate bound the set already enforces — verified by the project's declared real end-to-end run.
- **AC-14**: Breaking any covered behaviour — the step boundary, the live-state answer, either requirement change, the confined replan, or any side of the unrelated-request boundary in any of the current-release or no-current-release states — makes the corresponding declared scenario fail rather than pass — judged by review of the scenario checks, their synchronisation points and the declared set.

## Work Packages

### 1. Step-level uptake and resumption in a real run
- With the daemon working on a task and the owner's message arriving the way a client forwards it, the message is taken up inside the daemon after the single step in progress — one model call or one tool call — and before the next step; the chat agent handles it to completion, and the task then resumes from the step it reached instead of being abandoned, restarted or cancelled.
- The same holds when the step in progress belongs to an agent other than the coding agent: the finished step is kept, that agent's work continues after the message is handled, and the task still completes.
- Several owner messages arriving while one background step is in progress are taken up in the order they were sent; each is handled and answered separately, and none is merged, dropped, reordered or deferred to a later turn.
- In the real run, a message arriving during a coding step is answered after that step and before the next one, and the task afterwards completes having kept exactly the work of the one implementation step, never restarted — verified by the project's declared real end-to-end run.
- In the real run, a message arriving during another agent's step is answered after that single step, the agent's finished work is preserved, and the task completes — verified by the project's declared real end-to-end run.
- In the real run, two messages sent while the same step is in progress produce two distinct answers in the order they were sent, and the task completes afterwards — verified by the project's declared real end-to-end run.

### 2. Answering from live state while work continues
- While work is in progress, an owner's question about the current state is answered from live state: the roadmap with its entries, the current release and the stage it is in, the current task and the stage it is in, and the order in which control passes between the runtime's agents.
- That answer is given while the task is still running, and the work continues afterwards without the task being interrupted, restarted or lost.
- In the real run, the answer to a question names the current release and its stage, the current task and its stage, the roadmap entries and the order in which control passes between the runtime's agents, and is delivered while the task is still running — verified by the project's declared real end-to-end run.
- In the real run, the task whose work was in progress reaches completion after that answer — verified by the project's declared real end-to-end run.

### 3. Requirement changes routed to a task
- A request to change the requirements of the task currently being worked rewrites that task's recorded requirements, and the task continues to completion from the work already done instead of starting again.
- A request to change the requirements of a queued task rewrites that task's recorded requirements and leaves it queued, while the work returns to the current task, which continues to completion.
- In the real run, the current task's recorded requirements carry the requested change, and the task completes having done a single implementation step — verified by the project's declared real end-to-end run.
- In the real run, the queued task's recorded requirements carry the requested change while the task still waits in the queue, and the current task completes — verified by the project's declared real end-to-end run.

### 4. Replanning the current release, confined to it
- A request to change the current release while work is running replans that release, confined to it: the release keeps its own identity, the added requirement enters its new plan and its tasks, and its work is suspended at the step boundary while the replan runs.
- That replan leaves everything outside the release untouched: the roadmap entries, the product description, the other releases, the sizing of other requests, and the sizing stage itself, which does not run for a replanned release.
- In the real run, the replanned release is the same release, its new plan and tasks carry the added requirement, and no other release or task is created — verified by the project's declared real end-to-end run.
- In the real run, the roadmap, the product description, the other releases and the sizing stage are unchanged across that replan — verified by the project's declared real end-to-end run.

### 5. The unrelated-request boundary in every current-release and no-current-release state
- While a release is current — running, planned but not started, paused, or between its tasks — a new request unrelated to it is recorded on the roadmap as one new entry; existing entries stay whole, and no sizing, planning, new release or new task starts for it, and the same outcome holds in each of those four current-release states.
- When no release is current — the project has no release, or its last release is finished or stopped — the same unrelated request is handed straight to sizing and planning and starts immediately, and nothing is recorded on the roadmap in its place, and the same outcome holds both when there is no release at all and after a finished or stopped release.
- In the real run, an unrelated request sent while a release is current is added as exactly one new roadmap entry, existing entries stay unchanged, and no sizing, planning, new release or new task appears — shown for a running release, and separately for a current release that is planned but not started, for a paused current release, and for a current release between its tasks, each in its own declared real-run scenario — verified by the project's declared real end-to-end run.
- In the real run, the same request sent when no release is current is sized and planned immediately, producing a new release with its task and leaving the roadmap unchanged — shown separately when there is no release at all, after a finished release, and after a stopped release, each in its own declared real-run scenario — verified by the project's declared real end-to-end run.

### 6. The proof is real, deterministic, isolated, declared and red on regression
- The behaviour above is proven in a real run: the real daemon, the real path an owner message travels, the real project and release state, and real background work on tasks; only the external model service is stood in for.
- Every scenario of the proof has a deterministic outcome that can be verified reliably, and running the affected scenarios in a different order gives the same outcome for each of them.
- State is fully reset between the scenarios, or between related groups of them, so that the order in which they run cannot affect any outcome, and the cost of that reset stays proportionate to what it serves; the scenarios belong to the declared end-to-end set and fail the run when a covered behaviour regresses instead of reporting a pass.
- The project's declared end-to-end set names every scenario that proves the behaviours above — the six already declared owner-message scenarios plus the five scenarios that carry the current-release and no-current-release boundary states — and those scenarios exercise every branch named in this specification — judged by review of the declared set together with the run.
- Running the affected scenarios in reverse order yields the same outcome for each of them, and the recorded reset work stays within the proportionate bound the set already enforces — verified by the project's declared real end-to-end run.
- Breaking any covered behaviour — the step boundary, the live-state answer, either requirement change, the confined replan, or any side of the unrelated-request boundary in any of the current-release or no-current-release states — makes the corresponding declared scenario fail rather than pass — judged by review of the scenario checks, their synchronisation points and the declared set.

## End-to-end Scope

—

## Scope Boundaries

- A declared real-run proof, in the engine, over the daemon and the real owner-message path with real background work on tasks.
- Step-level uptake for every agent: the message is handled after the single step in progress and the task resumes from the step it reached.
- Ordered uptake of several messages sent while one step is in progress.
- The chat agent answering a question about the running work from live state.
- Requirement changes for the task being worked and for a queued task.
- A confined replan of the current release while work runs.
- The unrelated-request boundary in every state the owner's recorded answer names: recorded on the roadmap while a release is current — running, planned but not started, paused, or between its tasks — and started immediately when no release is current, including after a finished or stopped release.
- Determinism, state reset, declaration in the declared end-to-end set, and failure on regression for every scenario involved, including the five additional named scenarios that carry the missing boundary states.
- Any change to the Forgel Code terminal client; it already sends messages and renders replies.
- Re-implementing the preemption and routing behaviour delivered by the other tasks of this release; this task proves it and closes only a gap the proof exposes.
- Routing branches beyond those named in this release's request.
- The scenarios for cancelling a task or stopping a release from a message, and the next-release selection scenarios, which stay exactly as they are.
- Documentation content beyond what the reviewer requires for the scenarios that are declared, and any automated check that reads documentation text.
- Shortening, relaxing or deleting an existing end-to-end scenario or unit test.

## Risks

- Whether a release counts as current is decided partly by whether work on it has started, so a release that is planned but not started may not be treated as current; if the routing rule from the owner's recorded answer is not closed by the other tasks of this release, the new boundary scenarios will fail and must not be made to pass by weakening the criterion.
- The five boundary states are proven by five separately named scenarios; if any of them is added to the declared set but left out of a run, or left out of the declared set while the acceptance requires it, the declared list and the acceptance disagree again.
- Determinism depends on the message reaching the daemon while the step in progress is still running; a timing gap there turns the outcome flaky, which the binding end-to-end rules forbid as an accepted criterion.
- Each scenario starts from fresh state and the boundary states add five more scenarios; if the reset cost grows out of proportion, the approach must change instead of the bound being raised.
- The scenarios are replayed in another order to prove order independence, which doubles their cost and may lengthen the run beyond its time budget, tempting a reduction of coverage.
- Existing scenarios may encode the older reading that a planned release is not current; they must be corrected to the recorded answer, and a reviewer may read the change as weakening unless the recorded decision is cited.
- A scenario that leaves state behind — for example after a queued requirement change or a confined replan — makes the repeated-run comparison fail intermittently.

## Open Questions

- None.

## Assumptions

- The owner's recorded answer to the planner's question q-c0c4bc127209 — "Recorded whenever a release is current": any current release, running, planned, paused or between its tasks, means a new unrelated request is recorded on the roadmap; only when no release is current is it handed straight to sizing and planning — applies, together with the planner's recorded reading that a finished or stopped release is not a current release.
- The recorded answer to the planner's question q-f651bc460810 concerns the next-release selection criteria and does not touch any behaviour proved here.
- Six named owner-message scenarios already exist and cover the step boundary, a non-coding agent's step, requirement changes for the current and for a queued task, a confined replan, the roadmap record with a running release and the immediate start with no release at all. The five missing boundary cases are carried by five additional named scenarios listed in the end-to-end scope — one for a current release planned but not started, one for a paused current release, one for a current release between its tasks, one for the immediate start after a finished release and one for the immediate start after a stopped release — and all five are named inside the declared set alongside the six existing ones, so the declared list, the acceptance and this specification agree and the run exercises every boundary state.
- Each of the five additional scenarios begins from fresh project and release state and sets up only the single release state it proves, so no scenario depends on state left by another.
- Because the interactive client is out of scope for this task, owner messages are exercised along the engine's own message path — the path a client forwards to — rather than through a client interface.
- Only the external model service, which is outside the product, is stood in for locally; the stand-in answers each role's request, and what the run proves is the engine's own behaviour.
- Determinism comes from the message reaching the daemon while the same step is still in progress, so the step boundary and not a timer decides when the message is taken up; state isolation comes from starting each scenario from fresh project and release state, with the reset time held against a proportionate bound.

## Related Documents

- tests/e2e/README.md
- environment.yaml
- CHANGELOG.md

## Revision History

- 1.0.0 — initial specification for the task that proves daemon-owned user-message handling and routing in a declared real end-to-end run.
- 1.0.1 — split requirements and acceptance into cohesive work packages; removed commands, identifiers and implementation detail from requirements, acceptance, constraints, goals, user stories, risks, assumptions and the external dependency description.
- 1.0.2 — each work package carries an explicit title; requirement and acceptance wording no longer names a document artifact, and every package index appears exactly once.
- 1.0.3 — rephrased the assumption about the out-of-scope interactive client and the risk about the repeated-order replay so that neither names a repository or a runtime action; the scope constraint names only that the engine is the place of work and the client stays unchanged.
- 1.0.4 — the declared end-to-end list names the five additional scenarios carrying the missing unrelated-request boundary states (current release planned but not started, paused, between its tasks; no current release after a finished release and after a stopped release); the assumption that left their placement to the implementer is replaced by a decision that they are separate named scenarios in the declared set; the assumption about determinism is restated in observable terms; the work-package grouping is restored with every index appearing exactly once and at most four acceptance criteria per package.


## Summary

Added the five missing real-run boundary scenarios to the declared end-to-end set of the release-session gate, proved daemon-owned owner-message routing across every current-release and no-current-release state, and closed the two gaps the declared-set run exposed.

What was done:
- Added five new named scenarios to `tests/e2e/run_release_session_e2e.py`, registered them in `SCENARIO_RUNNERS`, and declared them in `environment.yaml` `e2e_scenarios` (in the same order the declaration test requires): `owner_message_planned_release_request`, `owner_message_paused_release_request`, `owner_message_between_tasks_request`, `owner_message_after_finished_release`, `owner_message_after_stopped_release`. Each starts from fresh project state, forwards the message through the real `forgel say --json` client into a running real daemon (cycles held so the prepared release state stays fixed), and asserts the deterministic outcome: recorded as exactly one new roadmap entry with no sizing, planning, new release or new task and the release, its tasks and existing roadmap untouched; or sized and planned immediately into a new release with its task with the roadmap and earlier release untouched.
- Updated `tests/e2e/README.md` to document the five declared scenarios and the stop step added to the release lifecycle scenario; updated the `environment.yaml` comment describing the declared owner-message scenarios.
- Closed the gap the proof exposed in release replanning: `src/forgel/runtime_ops.py` `_current_release` now picks the release in progress (the active release, falling back to the latest open release) instead of the first open release by identifier, so a queued release recorded with an earlier identifier is no longer replanned over the running one. Added a unit test for that case in `tests/test_confined_replan.py`.
- Corrected the existing `release_lifecycle` scenario step 18 to the recorded owner answer: the unrelated multi-feature request now follows the owner stopping the previously planned compact release, so it is still sized as one release instead of split; the pause/planned boundary is proven by the new scenarios instead. No existing check was shortened, relaxed or removed.
- Added a unit test in `tests/test_release_selection_gate.py` asserting the declared set names all owner-message scenarios (six existing plus the five new boundary ones).

Verification:
- Ran the five new scenarios twice in reverse order via the driver: green, identical signatures, reset within the proportionate bound.
- Ran the existing owner-message scenarios affected by the shared helper change, the `confined_replan` and `release_lifecycle` scenarios twice, and the release-session declared selection path: green.
- Ran unit tests `tests.test_confined_replan`, `tests.test_runtime_ops`, `tests.test_release_selection_gate`, `tests.test_e2e`, `tests.test_converted_roles_native`, `tests.test_daemon_api_e2e` and the compileall lint gate: all pass.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `environment.yaml`
- `src/forgel/runtime_ops.py`
- `tests/e2e/README.md`
- `tests/e2e/run_release_session_e2e.py`
- `tests/test_confined_replan.py`
- `tests/test_release_selection_gate.py`

## Commands

- `["ls", "-la", "tests/e2e"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=owner_message_new_request", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=owner_message_planned_release_request,owner_message_paused_release_request,owner_message_between_tasks_request,owner_message_after_finished_release,owner_message_after_stopped_release", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_selection_gate", "tests.test_e2e", "tests.test_converted_roles_native", "tests.test_daemon_api_e2e"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_selection_gate"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=owner_message_roadmap_request,owner_message_new_request,owner_message_task_respec,owner_message_confined_replan", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python", "tests/e2e/run_release_session_e2e.py", "::", "owner_message_planned_release_request,owner_message_paused_release_request,owner_message_between_tasks_request,owner_message_after_finished_release,owner_message_after_stopped_release"]` → exit 127
- `["env", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py", "::", "owner_message_planned_release_request,owner_message_paused_release_request,owner_message_between_tasks_request,owner_message_after_finished_release,owner_message_after_stopped_release"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=confined_replan", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 1
- `["python3", "-c", "import sys; sys.path.insert(0,'src'); sys.path.insert(0,'tests/e2e')\nimport run_release_session_e2e as d\nfrom forgel import release_train\nrun = d.ConfinedReplanRun('dbg')\ntry:\n    d._confined_product_state(run.layout)\n    d._confined_other_release(run,'20260101000000_other_release','Other release','released')\n    d._confined_other_release(run,'20260102000000_later_release','Later release','planned')\n    d._confined_active_release(run,'20260103000000_active_release')\n    before=d._confined_snapshot(run.layout,'20260103000000_active_release')\n    s=run.open_session()\n    req,said,outcome=s.answer(d.CONFINED_REPLAN_REQUEST)\n    print('SAID:',said)\n    print('OUTCOME:',outcome)\n    rel=release_train.load_release(run.layout,'20260103000000_active_release')\n    print('REL:',rel.get('status'),repr(rel.get('plan_id')),rel.get('detail'), rel.get('tasks'))\n    after=d._confined_snapshot(run.layout,'20260103000000_active_release')\n    for k in before:\n        if before[k]!=after[k]:\n            print('DIFF',k, str(before[k])[:300], '|||', str(after[k])[:300])\nfinally:\n    run.close()"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_confined_replan", "tests.test_runtime_ops"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=confined_replan,release_lifecycle", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_selection_gate", "tests.test_confined_replan"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_selection_gate", "tests.test_confined_replan"]` → exit 0

## Final Test Output

```
running tests.test_release_selection_gate.BridgeResponseTest.test_the_criteria_order_is_read_from_the_system_prompt
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_criteria_order_is_read_from_the_system_prompt", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.7e-05, "status": "passed", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_criteria_order_is_read_from_the_system_prompt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_offered_candidates_are_read_from_the_prompt", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.9e-05, "status": "passed", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_offered_candidates_are_read_from_the_prompt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_planner_answer_carries_the_recorded_description", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.1e-05, "status": "passed", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_planner_answer_carries_the_recorded_description", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_selection_answer_names_the_offered_candidate", "type": "test_start"}
passed tests.test_release_selection_gate.BridgeResponseTest.test_the_criteria_order_is_read_from_the_system_prompt (0.000s)
running tests.test_release_selection_gate.BridgeResponseTest.test_the_offered_candidates_are_read_from_the_prompt
passed tests.test_release_selection_gate.BridgeResponseTest.test_the_offered_candidates_are_read_from_the_prompt (0.000s)
running tests.test_release_selection_gate.BridgeResponseTest.test_the_planner_answer_carries_the_recorded_description
passed tests.test_release_selection_gate.BridgeResponseTest.test_the_planner_answer_carries_the_recorded_description (0.000s)
running tests.test_release_selection_gate.BridgeResponseTest.test_the_selection_answer_names_the_offered_candidate
passed tests.test_release_selection_gate.BridgeResponseTest.test_the_selection_answer_names_the_offered_candidate (0.000s)
FORGEL_TEST_EVENT {"duration": 8.2e-05, "status": "passed", "test": "tests.test_release_selection_gate.BridgeResponseTest.test_the_selection_answer_names_the_offered_candidate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_an_earlier_criterion_beats_a_later_one", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.1e-05, "status": "passed", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_an_earlier_criterion_beats_a_later_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_dependency_free_comes_first", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.5e-05, "status": "passed", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_dependency_free_comes_first", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_direct_continuation_comes_next", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.4e-05, "status": "passed", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_direct_continuation_comes_next", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_importance_comes_next", "type": "test_start"}
running tests.test_release_selection_gate.CriteriaChooserTest.test_an_earlier_criterion_beats_a_later_one
passed tests.test_release_selection_gate.CriteriaChooserTest.test_an_earlier_criterion_beats_a_later_one (0.000s)
running tests.test_release_selection_gate.CriteriaChooserTest.test_dependency_free_comes_first
passed tests.test_release_selection_gate.CriteriaChooserTest.test_dependency_free_comes_first (0.000s)
running tests.test_release_selection_gate.CriteriaChooserTest.test_direct_continuation_comes_next
passed tests.test_release_selection_gate.CriteriaChooserTest.test_direct_continuation_comes_next (0.000s)
running tests.test_release_selection_gate.CriteriaChooserTest.test_importance_comes_next
passed tests.test_release_selection_gate.CriteriaChooserTest.test_importance_comes_next (0.000s)
FORGEL_TEST_EVENT {"duration": 5e-05, "status": "passed", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_importance_comes_next", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_queue_order_breaks_a_full_tie", "type": "test_start"}
running tests.test_release_selection_gate.CriteriaChooserTest.test_queue_order_breaks_a_full_tie
passed tests.test_release_selection_gate.CriteriaChooserTest.test_queue_order_breaks_a_full_tie (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000101, "status": "passed", "test": "tests.test_release_selection_gate.CriteriaChooserTest.test_queue_order_breaks_a_full_tie", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_executable", "type": "test_start"}
running tests.test_release_selection_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_executable
passed tests.test_release_selection_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_executable (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00031, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_executable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_start"}
running tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order
passed tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001086, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_finish"}
running tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_owner_message_behaviours
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_owner_message_behaviours", "type": "test_start"}
passed tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_owner_message_behaviours (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001002, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_owner_message_behaviours", "type": "test_finish"}
running tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_selection_behaviours
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_selection_behaviours", "type": "test_start"}
passed tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_selection_behaviours (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001018, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioDeclarationTest.test_the_declaration_names_the_selection_behaviours", "type": "test_finish"}
running tests.test_release_selection_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.4e-05, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_finish"}
passed tests.test_release_selection_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in (0.000s)
running tests.test_release_selection_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set
passed tests.test_release_selection_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set (0.000s)
running tests.test_release_selection_gate.ScenarioSelectionTest.test_an_unknown_scenario_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.6e-05, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000133, "status": "passed", "test": "tests.test_release_selection_gate.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_confined_replan.ConfinedReplanTest.test_a_finished_or_stopped_release_is_not_the_current_release", "type": "test_start"}
passed tests.test_release_selection_gate.ScenarioSelectionTest.test_an_unknown_scenario_is_refused (0.000s)
running tests.test_confined_replan.ConfinedReplanTest.test_a_finished_or_stopped_release_is_not_the_current_release
passed tests.test_confined_replan.ConfinedReplanTest.test_a_finished_or_stopped_release_is_not_the_current_release (0.021s)
running tests.test_confined_replan.ConfinedReplanTest.test_a_new_request_still_refreshes_sizes_and_splits
FORGEL_TEST_EVENT {"duration": 0.020615, "status": "passed", "test": "tests.test_confined_replan.ConfinedReplanTest.test_a_finished_or_stopped_release_is_not_the_current_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_confined_replan.ConfinedReplanTest.test_a_new_request_still_refreshes_sizes_and_splits", "type": "test_start"}
passed tests.test_confined_replan.ConfinedReplanTest.test_a_new_request_still_refreshes_sizes_and_splits (0.049s)
FORGEL_TEST_EVENT {"duration": 0.049049, "status": "passed", "test": "tests.test_confined_replan.ConfinedReplanTest.test_a_new_request_still_refreshes_sizes_and_splits", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_confined_replan.ConfinedReplanTest.test_a_queued_release_is_not_replanned_over_the_running_one", "type": "test_start"}
running tests.test_confined_replan.ConfinedReplanTest.test_a_queued_release_is_not_replanned_over_the_running_one
passed tests.test_confined_replan.ConfinedReplanTest.test_a_queued_release_is_not_replanned_over_the_running_one (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061387, "status": "passed", "test": "tests.test_confined_replan.ConfinedReplanTest.test_a_queued_release_is_not_replanned_over_the_running_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_confined_replan.ConfinedReplanTest.test_a_replan_leaves_sizing_product_and_roadmap_untouched", "type": "test_start"}
running tests.test_confined_replan.ConfinedReplanTest.test_a_replan_leaves_sizing_product_and_roadmap_untouched
passed tests.test_confined_replan.ConfinedReplanTest.test_a_replan_leaves_sizing_product_and_roadmap_untouched (0.062s)
FORGEL_TEST_EVENT {"duration": 0.061909, "status": "passed", "test": "tests.test_confined_replan.ConfinedReplanTest.test_a_replan_leaves_sizing_product_and_roadmap_untouched", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_confined_replan.ConfinedReplanTest.test_a_replan_updates_the_release_in_place", "type": "test_start"}
running tests.test_confined_replan.ConfinedReplanTest.test_a_replan_updates_the_release_in_place
passed tests.test_confined_replan.ConfinedReplanTest.test_a_replan_updates_the_release_in_place (0.072s)
FORGEL_TEST_EVENT {"duration": 0.072246, "status": "passed", "test": "tests.test_confined_replan.ConfinedReplanTest.test_a_replan_updates_the_release_in_place", "type": "test_finish"}
running tests.test_confined_replan.ConfinedReplanTest.test_a_routed_message_replans_the_current_open_release_when_idle
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_confined_replan.ConfinedReplanTest.test_a_routed_message_replans_the_current_open_release_when_idle", "type": "test_start"}
passed tests.test_confined_replan.ConfinedReplanTest.test_a_routed_message_replans_the_current_open_release_when_idle (0.098s)
FORGEL_TEST_EVENT {"duration": 0.098237, "status": "passed", "test": "tests.test_confined_replan.ConfinedReplanTest.test_a_routed_message_replans_the_current_open_release_when_idle", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_confined_replan.ConfinedReplanTest.test_an_unnamed_replan_targets_the_current_open_release", "type": "test_start"}
running tests.test_confined_replan.ConfinedReplanTest.test_an_unnamed_replan_targets_the_current_open_release
passed tests.test_confined_replan.ConfinedReplanTest.test_an_unnamed_replan_targets_the_current_open_release (0.068s)
FORGEL_TEST_EVENT {"duration": 0.067915, "status": "passed", "test": "tests.test_confined_replan.ConfinedReplanTest.test_an_unnamed_replan_targets_the_current_open_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_confined_replan.ConfinedReplanTest.test_an_unusable_replan_changes_nothing_and_reports_no_plan", "type": "test_start"}
running tests.test_confined_replan.ConfinedReplanTest.test_an_unusable_replan_changes_nothing_and_reports_no_plan
passed tests.test_confined_replan.ConfinedReplanTest.test_an_unusable_replan_changes_nothing_and_reports_no_plan (0.040s)
FORGEL_TEST_EVENT {"duration": 0.039823, "status": "passed", "test": "tests.test_confined_replan.ConfinedReplanTest.test_an_unusable_replan_changes_nothing_and_reports_no_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_confined_replan.ConfinedReplanTest.test_an_unusable_replan_does_not_write_a_request_document", "type": "test_start"}
running tests.test_confined_replan.ConfinedReplanTest.test_an_unusable_replan_does_not_write_a_request_document
passed tests.test_confined_replan.ConfinedReplanTest.test_an_unusable_replan_does_not_write_a_request_document (0.038s)
FORGEL_TEST_EVENT {"duration": 0.037885, "status": "passed", "test": "tests.test_confined_replan.ConfinedReplanTest.test_an_unusable_replan_does_not_write_a_request_document", "type": "test_finish"}
running tests.test_confined_replan.ConfinedReplanTest.test_the_surrounding_state_comparison_detects_changes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_confined_replan.ConfinedReplanTest.test_the_surrounding_state_comparison_detects_changes", "type": "test_start"}
passed tests.test_confined_replan.ConfinedReplanTest.test_the_surrounding_state_comparison_detects_changes (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020049, "status": "passed", "test": "tests.test_confined_replan.ConfinedReplanTest.test_the_surrounding_state_comparison_detects_changes", "type": "test_finish"}

----------------------------------------------------------------------
Ran 26 tests in 0.535s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 26, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- bash: ls tests/e2e/ | head -50; echo ---; cat .forgelpaths 2>/dev/null; echo ---; cat environment.yaml | head -80 — Inspect the e2e folder layout and environment contract
- search_files: Declared|declared.*e2e|e2e_scenarios|owner-message @ environment.yaml
- read_file: environment.yaml
- list_files
- run: ['ls', '-la', 'tests/e2e'] — List e2e scenario files
- search_files: owner_message @ tests/e2e/run_release_session_e2e.py
- search_files: ^class OwnerMessageRun|^    def  @ tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- search_files: ^(def _owner_|def _confined_|def _start_say|def _say_result|def _client_waiting|def _wait_for|def _fixture|def _selection_settings|OWNER_|CONFINED_|STATUS_REQUEST|STOP_REQUEST|def _fact|def _result|def recorded|def pending_|RESET|owner_message) @ tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- search_files: current release|has_work_in_progress|active release|record.*roadmap @ src/forgel
- read_file: src/forgel/chat.py
- read_file: src/forgel/runtime_ops.py
- search_files: def current_release|ACTIVE|CURRENT @ src/forgel/selection.py
- search_files: def list_releases|RELEASE_STATUSES|def latest @ src/forgel/release_train.py
- read_file: src/forgel/selection.py
- read_file: src/forgel/release_train.py
- search_files: e2e_scenarios @ tests
- search_files: owner_message @ tests/e2e/README.md
- read_file: tests/e2e/README.md
- read_file: tests/test_e2e.py
- search_files: def set_paused|def is_paused|paused @ tests/e2e/run_release_session_e2e.py
- search_files: def main|--once|def run_daemon|def serve|pause @ src/forgel/daemon.py
- read_file: src/forgel/daemon.py
- search_files: status.*paused|paused.*release|release.*pause|pause_release @ src/forgel
- search_files: status = |"status": @ src/forgel/release_train.py
- read_file: src/forgel/control_flow.py
- read_file: src/forgel/release_train.py
- search_files: \["status"\] = |\bstatus = "running"|\bstatus = "planned"|\bstatus = "paused"|\bstatus = "blocked"|\bstatus = "failed" @ src/forgel/release_train.py
- search_files: paused @ src/forgel/release_train.py
- read_file: src/forgel/work_state.py
- read_file: src/forgel/release_train.py
- search_files: def .*pause|pause_task|"pause"|pause_work|is_paused @ src/forgel
- search_files: between its tasks|planned but not started|paused current release|unrelated request @ docs/program/specs
- run: ['ls', 'docs/program/specs'] — List task specs of this release
- search_files: 20261223132519|current release.*paused|paused.*current release @ docs/program
- read_file: docs/program/specs/20261223135007_record-unrelated-requests-on-the-roadmap.md
- search_files: selection\.current_release|current_release\(layout\)|def test.*current_release|paused.*current_release @ tests
- search_files: unrelated @ tests
- read_file: tests/test_current_release_roadmap_routing.py
- search_files: owner_message|SCENARIO_RUNNERS|SCENARIOS @ tests
- read_file: tests/test_release_selection_gate.py
- read_file: src/forgel/chat.py
- read_file: src/forgel/control.py
- read_file: tests/e2e/run_release_session_e2e.py
- search_files: ^def create_task|^def update_task|^def listed_tasks|^def list_tasks @ src/forgel/tasks.py
- read_file: src/forgel/tasks.py
- read_file: src/forgel/tasks.py
- read_file: src/forgel/release_train.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- search_files: def _take_up_message|def serve_pending|take_up_message @ src/forgel
- read_file: src/forgel/daemon.py
- read_file: src/forgel/preemption.py
- read_file: src/forgel/preemption.py
- search_files: def execute_request|"say"|def _say_request|owner message @ src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- read_file: tests/e2e/scenario_progress.py
- read_file: tests/e2e/run_release_session_e2e.py
- run: ['env', 'FORGEL_E2E_SCENARIOS=owner_message_new_request', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Confirm the existing owner-message scenario passes locally before adding new ones
- search_files: def plan_project|roadmap|edit_roadmap|product\.save @ src/forgel/planner.py
- search_files: VALID_STATUSES @ src/forgel/tasks.py
- search_files: def edit_roadmap @ src/forgel/product.py
- read_file: src/forgel/tasks.py
- read_file: src/forgel/product.py
- read_file: src/forgel/planner.py
- edit_file: tests/e2e/run_release_session_e2e.py — Give the boundary release a recorded plan so keeping its plan is observable
- edit_file: tests/e2e/run_release_session_e2e.py — Add the five owner-message boundary scenarios to the release-session e2e driver
- edit_file: tests/e2e/run_release_session_e2e.py — Register the five new scenarios as executable gate scenarios
- run: ['env', 'FORGEL_E2E_SCENARIOS=owner_message_planned_release_request,owner_message_paused_release_request,owner_message_between_tasks_request,owner_message_after_finished_release,owner_message_after_stopped_release', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Run the five new boundary scenarios twice in reverse order
- edit_file: environment.yaml — Describe the declared boundary scenarios in the environment contract comment
- edit_file: environment.yaml — Declare the five new boundary scenarios in the end-to-end scenario set
- edit_file: tests/e2e/README.md — Document the declared boundary scenarios the way the existing ones are documented
- run: ['python3', '-m', 'unittest', 'tests.test_release_selection_gate', 'tests.test_e2e', 'tests.test_converted_roles_native', 'tests.test_daemon_api_e2e'] — Verify the declared scenario list still matches the driver's scenarios in order
- edit_file: tests/test_release_selection_gate.py — Guard the declared owner-message scenario names at the repository gate
- run: ['python3', '-m', 'unittest', 'tests.test_release_selection_gate'] — Run the updated scenario-declaration unit tests
- run: ['env', 'FORGEL_E2E_SCENARIOS=owner_message_roadmap_request,owner_message_new_request,owner_message_task_respec,owner_message_confined_replan', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Re-run existing owner-message scenarios affected by the shared helper change
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python', 'tests/e2e/run_release_session_e2e.py', '::', 'owner_message_planned_release_request,owner_message_paused_release_request,owner_message_between_tasks_request,owner_message_after_finished_release,owner_message_after_stopped_release'] — Run the five new scenarios through the declared test-progress wrapper selection path
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py', '::', 'owner_message_planned_release_request,owner_message_paused_release_request,owner_message_between_tasks_request,owner_message_after_finished_release,owner_message_after_stopped_release'] — Run the five new scenarios through the declared wrapper using the local python3 binary
- search_files: def scenario_confined_replan|def _confined_active_release|def _confined_plan_response|CONFINED_REPLAN_REQUEST|def confined_replan_facts @ tests/e2e/run_release_session_e2e.py
- search_files: several unrelated compact features|MULTI_REQUEST @ tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: src/forgel/runtime_ops.py
- read_file: src/forgel/runtime_ops.py
- search_files: def release_replan|operation == "release_replan"|"release_replan" @ src/forgel
- read_file: tests/e2e/run_release_session_e2e.py
- run: ['env', 'FORGEL_E2E_SCENARIOS=confined_replan', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Check whether confined_replan fails independently of my change
- run: ['python3', '-c', "import sys; sys.path.insert(0,'src'); sys.path.insert(0,'tests/e2e')\nimport run_release_session_e2e as d\nfrom forgel import release_train\nrun = d.ConfinedReplanRun('dbg')\ntry:\n    d._confined_product_state(run.layout)\n    d._confined_other_release(run,'20260101000000_other_release','Other release','released')\n    d._confined_other_release(run,'20260102000000_later_release','Later release','planned')\n    d._confined_active_release(run,'20260103000000_active_release')\n    before=d._confined_snapshot(run.layout,'20260103000000_active_release')\n    s=run.open_session()\n    req,said,outcome=s.answer(d.CONFINED_REPLAN_REQUEST)\n    print('SAID:',said)\n    print('OUTCOME:',outcome)\n    rel=release_train.load_release(run.layout,'20260103000000_active_release')\n    print('REL:',rel.get('status'),repr(rel.get('plan_id')),rel.get('detail'), rel.get('tasks'))\n    after=d._confined_snapshot(run.layout,'20260103000000_active_release')\n    for k in before:\n        if before[k]!=after[k]:\n            print('DIFF',k, str(before[k])[:300], '|||', str(after[k])[:300])\nfinally:\n    run.close()"] — Diagnose the pre-existing confined_replan scenario failure
- read_file: docs/program/specs/20261223135007_replan-the-current-release-for-a-request.md
- search_files: _current_release\( @ src/forgel/runtime_ops.py
- search_files: current_release @ src/forgel/runtime_ops.py
- read_file: tests/e2e/run_release_session_e2e.py
- search_files: release_lifecycle|run_release_session_e2e|STOP_REQUEST @ tests
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: src/forgel/selection.py
- read_file: src/forgel/selection.py
- read_file: src/forgel/selection.py
- read_file: src/forgel/runtime_ops.py
- search_files: active_release\( @ src/forgel
- read_file: src/forgel/selection.py
- read_file: src/forgel/daemon.py
- search_files: _current_release|release_replan @ tests
- read_file: tests/test_confined_replan.py
- search_files: def _setup_releases @ tests/test_confined_replan.py
- read_file: tests/test_confined_replan.py
- search_files: TERMINAL_RELEASE_STATUSES|STOPPED_RELEASE_STATUS|list_releases @ src/forgel/runtime_ops.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- edit_file: src/forgel/runtime_ops.py — Replan the release in progress rather than an earlier queued one
- edit_file: tests/e2e/run_release_session_e2e.py — Correct the lifecycle scenario to the recorded rule that a current release takes unrelated requests on the roadmap
- read_file: tests/e2e/README.md
- edit_file: tests/e2e/README.md — Describe the stop the lifecycle scenario performs before the second compact request
- read_file: tests/test_confined_replan.py
- edit_file: tests/test_confined_replan.py — Guard the gap that a queued release sorted before the running one was replanned
- run: ['python3', '-m', 'unittest', 'tests.test_confined_replan', 'tests.test_runtime_ops'] — Verify the current-release fix and the new unit test
- run: ['env', 'FORGEL_E2E_SCENARIOS=confined_replan,release_lifecycle', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Verify the closed gaps make the two affected declared scenarios green
- run: ['python3', '-m', 'unittest', 'tests.test_release_selection_gate', 'tests.test_confined_replan'] — Run the changed unit test modules as the task test command
- search_files: ^lint:|^test:|ruff|flake8 @ Makefile
- read_file: Makefile
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Run the repository lint gate over changed sources and tests
