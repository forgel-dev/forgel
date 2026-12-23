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
