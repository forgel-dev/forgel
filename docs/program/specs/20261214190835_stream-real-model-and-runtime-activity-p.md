# Task Spec: Stream real model and runtime activity plus state transitions to the client

## Document Information

| Field | Value |
|-------|-------|
| Feature | Stream real model and runtime activity plus state transitions to the client |
| Project | — |
| Task | `20261214190835_stream-real-model-and-runtime-activity-p` |
| Plan | `20261214184801_deliver-live-uninterrupted-visibility-of` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-14T19:10:49+00:00 |
| Source | Plan `20261214184801_deliver-live-uninterrupted-visibility-of` |
| Author | Forgel requirements writer |

## Research

—

## Overview

While a product request and its release are being worked on, the engine gives its interactive client only coarse, on-request progress, so the client cannot show what the models and the runtime are actually doing at each stage, cannot follow task status changes and release stage transitions as they happen, and cannot tie that work to the project it belongs to. That is why the owner's request seems to vanish and nothing more appears until a later answer.

**Outcome:** While a product request and its release are active, the engine continuously reports, as the work happens, every action the models take at each stage and every runtime step taken between and around them, together with every task status change and every release stage transition, from the moment the request is submitted until the release completes, so the interactive client can follow the work live without asking for status or polling. Reported work is attributed to its project when a project scope is set, and other projects' work is never presented as belonging to it; when no project scope is set the reporting is unfiltered. Reporting never changes the course, the timing or the result of the work.

## Product Intent

Forgel Code is the owner's real interactive terminal client over the Forgel engine and must feel like Claude Code: from request submission to the end of a release it narrates what the models and the runtime are doing, continuously and unprompted. The engine owes the client that narration; the client owes its presentation.

## User Experience

The owner submits a product request and watches the work unfold: each model action and each runtime step at every stage is reported as it is taken, each task status change and each release stage transition is announced as it occurs, a long-running action keeps reporting that it is still going, and the owner never has to ask for status to find out what is happening. Inside a project scope, only that project's work appears as that project's; with no scope chosen, everything is visible as it arrives. Attaching in the middle of a running release shows the recent sequence and the current state at once.

## Roadmap

—

## Goals

- Make the engine report, as work happens, the real actions of the models and the runtime at every stage together with every task status change and release stage transition, from request submission to release completion.
- Attribute reported work to its project when a scope is set, and report unfiltered when no scope is set.
- Make the report followable live without status requests or polling, including for a follower attaching mid-run.
- Keep reporting harmless to the work and always consistent with the engine's recorded state.
- Prove the reporting in a real interactive terminal session on the full product stack, failing on regression.

## Non-Goals

- Presenting the report in the interactive client's layout — the structured live view, the bounded startup history, the clean input frame on window resize and the in-flight request indicator — which belongs to the client side of the same release.
- Changing how the owner submits requests, how a release is sized, planned, ordered or published, or the release policy.
- Changing the agent question mechanism, the project modes, paste behaviour, slash-command entry or the screen regions delivered earlier.
- Replacing or removing the engine's on-request status answers; they remain available but are no longer the way the work is followed.
- Changing recorded control artifacts, release versioning or publication steps.
- Adding pagination, search or new status surfaces.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-066: the client must show real-time progress of release and task work as the actual actions of the model and runtime at each stage plus status and stage transition messages, continuously from request submission to release completion, without the owner asking. | Owner message, item 1; recorded as D-066 in the product block and in the recorded request of release 20261214184720470682 |
| — | D-071: real-terminal end-to-end verification is mandatory and does not accept stub or simulated input as evidence. | D-019, D-020, D-051, D-071 in the product block |
| — | D-039: the client must show current progress on the task or release in real time; today the task goes to the engine and nothing more is printed. | Owner message, item 3 of the client remarks; product block D-039 |
| — | D-047, D-048 and D-052: exactly two project modes — an explicitly set project where only its messages are shown and everything is attributed to it, or no project where every message is unfiltered; inheriting the engine's project is removed. | Owner message, item 4, and the owner's choice of variant 1; product block D-047, D-048, D-052 |
| — | D-017, D-022 and D-026: changing the engine itself is permitted in this line of work when required for the agreed terminal experience, with the reason recorded in the task report. | Owner message 'Да можешь менять движок в этом релизе если это требуется'; product block D-017, D-022, D-026 |
| — | D-041: previously delivered screen, colour and real-terminal requirements stay in force. | Owner remarks on the client; product block D-041 |
| — | D-023 and D-106: correctness of documentation is judged by review only; automated checks that read documentation text are forbidden. | Owner message on the documentation check; FORGEL.md native rules D-106 |

## Functional Requirements

- **FR-1**: R1 [Live activity]: While a product request is being handled and its release runs, the engine reports, as the work happens and without being asked, the actual actions the models take at every stage of the work and the runtime steps taken between and around them, from submission through the stages of the release to its completion, so a follower can tell live what is being done.
- **FR-2**: R2 [Live activity]: Reporting begins no later than the moment the request is accepted for work and continues through every stage until the release completes or its work is stopped, with no interval in which work happens while nothing is reported.
- **FR-3**: R3 [Live activity]: Each reported item says which actor acted — a model role or the runtime — which stage of the work it belongs to, what was done and how it ended, including failure and retry, so a follower understands the step without asking for explanation.
- **FR-4**: R4 [Live activity]: While one action takes a long time, reporting continues with on-going progress so a follower can distinguish work still in progress from work that has stalled.
- **FR-5**: R5 [State transitions]: Every change of a task's status is reported as it happens, naming the task and the new status, covering entry into implementation, verification, review, failure, retry, cancellation and completion.
- **FR-6**: R6 [State transitions]: Every movement of a release from one stage of the release process to the next is reported as it happens, naming the stage entered.
- **FR-7**: R7 [State transitions]: Reported actions and transitions appear in the order in which they occurred, and the same action or transition is never reported twice within the same run.
- **FR-8**: R8 [Project attribution]: Reported work is attributed to the project it belongs to; when a project scope is set, that project's work is attributed to it and work of another project is never presented as belonging to it.
- **FR-9**: R9 [Project attribution]: When no project scope is set, all reported work is presented unfiltered — nothing is hidden, and nothing is attributed to a project it does not belong to.
- **FR-10**: R10 [Delivery]: Reported work reaches a follower as it happens, without the follower requesting status and without repeated asking; a follower that never asks still learns every step and every transition, and none of that is obtainable only by asking.
- **FR-11**: R11 [Delivery]: A follower that begins following while work is already running learns the recent sequence of actions and the current stage, task and status without waiting for the next action to occur.
- **FR-12**: R12 [Delivery]: Reporting never alters the work: task outcomes, verification verdicts and the release result are the same whether or not anything follows the reporting, and a follower that stops, fails or re-attaches never stops, delays, retries or otherwise changes the running work.
- **FR-13**: R13 [Delivery]: What is reported never contradicts the engine's own recorded state; a follower that attaches, detaches and attaches again always sees a report consistent with the recorded task and release state.
- **FR-14**: R14 [Real session]: In a real interactive terminal session on the full product stack, a request run to completion shows the actions of the models and the runtime at every stage, together with task status changes and release stage transitions, continuously and without the owner asking for status.
- **FR-15**: R15 [Real session]: The real-session check is treated as a gate: if that continuous unprompted reporting stops, is obtainable only by asking, or attributes work to the wrong project, the check fails rather than passing on stand-in content or simulated input.

## User Stories

- As the owner, I want the engine to report each action the models and the runtime take as it happens, so that the client can show me live what is being done instead of leaving me in silence.
- As the owner, I want task status changes and release stage transitions reported as they occur, so that I can tell where the work stands without asking.
- As the owner, I want reported work attributed to the project it belongs to, and everything unfiltered when I have chosen no project, so that the client's project modes stay truthful.
- As the owner, I want to attach to a running release and immediately see the recent steps and the current state, so that I do not have to wait for the next action.
- As the owner, I want the report never to disturb the work, so that following it can never delay, retry or change what is delivered.
- As the owner, I want the reporting proven in a real terminal session, so that the live view I rely on is real and fails loudly if it breaks.

## Acceptance Criteria

- **AC-1**: A1 [Live activity]: A request run through a complete release reports, while the work proceeds and with no status request from a follower, the model actions at each stage and the runtime steps between them, including at least a planning action, a change to the product's code, a verification action, a review action and the release steps. Judged by the repository's own checks.
- **AC-2**: A2 [Live activity]: A run in which a model action fails and is retried reports the failure and the retry as they happen. Judged by the repository's own checks.
- **AC-3**: A3 [Live activity]: During one long-running action, work in progress continues to be reported, so a follower sees the work still going rather than stalled. Judged by the repository's own checks.
- **AC-4**: A4 [Live activity]: Reporting covers every stage from submission to completion or stop, with no stage in which work happens while nothing is reported. Judged by the repository's own checks and by review of stage coverage.
- **AC-5**: A5 [State transitions]: Every task status change in a run appears as a reported transition naming the task and its new status. Judged by the repository's own checks.
- **AC-6**: A6 [State transitions]: Every release stage transition in a run appears as a reported transition naming the stage entered. Judged by the repository's own checks.
- **AC-7**: A7 [State transitions]: Reported actions and transitions appear in the order they occurred and none is reported twice within a run. Judged by the repository's own checks.
- **AC-8**: A8 [Project attribution]: With a project scope set, that project's work is reported as that project's and another project's work is not presented as belonging to it. Judged by the repository's own checks.
- **AC-9**: A9 [Project attribution]: With no project scope set, work belonging to more than one project is reported unfiltered. Judged by the repository's own checks.
- **AC-10**: A10 [Project attribution]: Work belonging to one project is never reported as another project's, including work done while a different project is the scoped one. Judged by the repository's own checks.
- **AC-11**: A11 [Delivery]: A follower that never asks for status still receives every reported action and transition as it happens. Judged by the repository's own checks and by observation in the real interactive session.
- **AC-12**: A12 [Delivery]: A follower attaching during a running release learns the recent sequence of actions and the current stage without waiting for the next action. Judged by the repository's own checks.
- **AC-13**: A13 [Delivery]: Task outcomes, verification verdicts and the release result are the same whether or not a follower consumes the report, and a follower that stops or fails never stops, delays or alters the work. Judged by the repository's own checks.
- **AC-14**: A14 [Delivery]: At any moment the engine's recorded task and release state agrees with what was last reported, so attaching, detaching and re-attaching a follower never shows a state contradicting the report. Judged by the repository's own checks.
- **AC-15**: A15 [Real session]: In a real interactive terminal session on the full product stack, submitting a request and letting the release progress shows continuously and unprompted the actions of the models and the runtime at every stage with task status changes and release stage transitions; the check fails if the report stops or is obtainable only by asking. Judged by the real interactive session on the full product stack.
- **AC-16**: A16 [Real session]: In that real session, a project-scoped run presents only the scoped project's work as its own and a run with no project scope presents reported work unfiltered, without the owner asking for status in either case. Judged by the real interactive session and by review of the evidence that the real client in a real terminal was exercised.

## Work Packages

### 1. Live activity reporting
- R1 [Live activity]: While a product request is being handled and its release runs, the engine reports, as the work happens and without being asked, the actual actions the models take at every stage of the work and the runtime steps taken between and around them, from submission through the stages of the release to its completion, so a follower can tell live what is being done.
- R2 [Live activity]: Reporting begins no later than the moment the request is accepted for work and continues through every stage until the release completes or its work is stopped, with no interval in which work happens while nothing is reported.
- R3 [Live activity]: Each reported item says which actor acted — a model role or the runtime — which stage of the work it belongs to, what was done and how it ended, including failure and retry, so a follower understands the step without asking for explanation.
- R4 [Live activity]: While one action takes a long time, reporting continues with on-going progress so a follower can distinguish work still in progress from work that has stalled.
- A1 [Live activity]: A request run through a complete release reports, while the work proceeds and with no status request from a follower, the model actions at each stage and the runtime steps between them, including at least a planning action, a change to the product's code, a verification action, a review action and the release steps. Judged by the repository's own checks.
- A2 [Live activity]: A run in which a model action fails and is retried reports the failure and the retry as they happen. Judged by the repository's own checks.
- A3 [Live activity]: During one long-running action, work in progress continues to be reported, so a follower sees the work still going rather than stalled. Judged by the repository's own checks.
- A4 [Live activity]: Reporting covers every stage from submission to completion or stop, with no stage in which work happens while nothing is reported. Judged by the repository's own checks and by review of stage coverage.

### 2. Task status and release stage transitions
- R5 [State transitions]: Every change of a task's status is reported as it happens, naming the task and the new status, covering entry into implementation, verification, review, failure, retry, cancellation and completion.
- R6 [State transitions]: Every movement of a release from one stage of the release process to the next is reported as it happens, naming the stage entered.
- R7 [State transitions]: Reported actions and transitions appear in the order in which they occurred, and the same action or transition is never reported twice within the same run.
- A5 [State transitions]: Every task status change in a run appears as a reported transition naming the task and its new status. Judged by the repository's own checks.
- A6 [State transitions]: Every release stage transition in a run appears as a reported transition naming the stage entered. Judged by the repository's own checks.
- A7 [State transitions]: Reported actions and transitions appear in the order they occurred and none is reported twice within a run. Judged by the repository's own checks.

### 3. Project attribution and unfiltered reporting
- R8 [Project attribution]: Reported work is attributed to the project it belongs to; when a project scope is set, that project's work is attributed to it and work of another project is never presented as belonging to it.
- R9 [Project attribution]: When no project scope is set, all reported work is presented unfiltered — nothing is hidden, and nothing is attributed to a project it does not belong to.
- A8 [Project attribution]: With a project scope set, that project's work is reported as that project's and another project's work is not presented as belonging to it. Judged by the repository's own checks.
- A9 [Project attribution]: With no project scope set, work belonging to more than one project is reported unfiltered. Judged by the repository's own checks.
- A10 [Project attribution]: Work belonging to one project is never reported as another project's, including work done while a different project is the scoped one. Judged by the repository's own checks.

### 4. Live delivery, non-intrusiveness and state consistency
- R10 [Delivery]: Reported work reaches a follower as it happens, without the follower requesting status and without repeated asking; a follower that never asks still learns every step and every transition, and none of that is obtainable only by asking.
- R11 [Delivery]: A follower that begins following while work is already running learns the recent sequence of actions and the current stage, task and status without waiting for the next action to occur.
- R12 [Delivery]: Reporting never alters the work: task outcomes, verification verdicts and the release result are the same whether or not anything follows the reporting, and a follower that stops, fails or re-attaches never stops, delays, retries or otherwise changes the running work.
- R13 [Delivery]: What is reported never contradicts the engine's own recorded state; a follower that attaches, detaches and attaches again always sees a report consistent with the recorded task and release state.
- A11 [Delivery]: A follower that never asks for status still receives every reported action and transition as it happens. Judged by the repository's own checks and by observation in the real interactive session.
- A12 [Delivery]: A follower attaching during a running release learns the recent sequence of actions and the current stage without waiting for the next action. Judged by the repository's own checks.
- A13 [Delivery]: Task outcomes, verification verdicts and the release result are the same whether or not a follower consumes the report, and a follower that stops or fails never stops, delays or alters the work. Judged by the repository's own checks.
- A14 [Delivery]: At any moment the engine's recorded task and release state agrees with what was last reported, so attaching, detaching and re-attaching a follower never shows a state contradicting the report. Judged by the repository's own checks.

### 5. Real interactive session gate
- R14 [Real session]: In a real interactive terminal session on the full product stack, a request run to completion shows the actions of the models and the runtime at every stage, together with task status changes and release stage transitions, continuously and without the owner asking for status.
- R15 [Real session]: The real-session check is treated as a gate: if that continuous unprompted reporting stops, is obtainable only by asking, or attributes work to the wrong project, the check fails rather than passing on stand-in content or simulated input.
- A15 [Real session]: In a real interactive terminal session on the full product stack, submitting a request and letting the release progress shows continuously and unprompted the actions of the models and the runtime at every stage with task status changes and release stage transitions; the check fails if the report stops or is obtainable only by asking. Judged by the real interactive session on the full product stack.
- A16 [Real session]: In that real session, a project-scoped run presents only the scoped project's work as its own and a run with no project scope presents reported work unfiltered, without the owner asking for status in either case. Judged by the real interactive session and by review of the evidence that the real client in a real terminal was exercised.

## End-to-end Scope

—

## Scope Boundaries

- Continuous unprompted reporting of the actual actions the models take at every stage of a request and its release, and of the runtime steps taken between and around them.
- Continuous reporting of every task status change and every release stage transition, in the order they occur and without repetition.
- Attribution of reported work to its project, and unfiltered reporting when no project scope is set.
- Delivery of the report as it happens, without status requests or repeated asking, including to a follower that attaches while work is already running.
- Guarantees that the report never changes the work and never contradicts the engine's own recorded state.
- Reporting of on-going progress during a single long-running action so work in progress is distinguishable from work that has stalled.
- Observation of the live report in a real interactive terminal session on the full product stack, which fails if the reporting regresses.
- Presenting the report in the interactive client's layout — the structured live view, the bounded startup history, the clean input frame on window resize and the in-flight request indicator — which belongs to the client side of the same release.
- Changing how the owner submits requests, how a release is sized, planned, ordered or published, or the release policy.
- Changing the agent question mechanism, the project modes, paste behaviour, slash-command entry or the screen regions delivered earlier.
- Replacing or removing the engine's on-request status answers; they remain available but are no longer the way the work is followed.
- Changing recorded control artifacts, release versioning or publication steps.
- Adding pagination, search or new status surfaces.

## Risks

- Reporting every model and runtime action can be voluminous; any throttling chosen for volume must not introduce gaps, reordering or repetition.
- If the report stays at task and stage level only, the owner's requirement is unmet even though the client side could pass formally; the acceptance demands actions at every stage.
- The visible outcome in the client also depends on the client side of the same release; this task proves the reporting and the real-session scenarios it affects, not the client's layout.
- A failure inside reporting must never stop or change the work; treating a follower's failure as a work failure would break the non-intrusive guarantee.
- Long model calls may offer few natural progress points, so on-going progress during a single long action risks being coarse and must still distinguish working from stalled.
- Misattribution — work of one project reported as another's — would corrupt the project modes delivered earlier, so scoped and unscoped behaviour must be re-proven in the real session.

## Open Questions

- None.

## Assumptions

- The report extends the progress the engine already sends to the interactive client rather than introducing a second, competing way to follow work, so existing consumers keep working.
- The actors reported include every role that acts on the work — product, planning, coding, verification, review, audit and finalization — as well as the runtime steps between them.
- Granularity, volume and retention of reported items are implementation choices provided there are no gaps, no reordering and no repetition, and a newly attached follower sees the recent sequence and the current state.
- On-going progress during a single long-running model or runtime action is expected, because silence during a long action is indistinguishable from a stall.
- The engine may be changed where the report cannot otherwise be produced, and each such change is justified in the task's report.
- The visible layout in the interactive client belongs to the client side of the release; this task guarantees the engine reports it and that the affected real-session scenarios keep passing.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- PLAN.md

## Revision History

- 1.2.0 — gave every work package a title, and removed remaining implementation wording from constraints and non-goals.
- 1.1.0 — regrouped requirements and acceptance into five cohesive work packages with at most four acceptance criteria each, added explicit requirements for the real interactive session, and removed implementation and verification-tooling detail from requirements, acceptance, constraints, goals, user stories, risks, assumptions and open questions.
- 1.0.0 — rewritten specification for the engine-side task of release 20261214184720470682, replacing the rejected placeholder version that stated no behaviour.
- 0.1.0 — initial placeholder version (empty requirements; rejected).
