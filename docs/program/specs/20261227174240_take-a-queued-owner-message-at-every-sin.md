# Task Spec: Take a queued owner message at every single step of every agent at every stage

## Document Information

| Field | Value |
|-------|-------|
| Feature | Take a queued owner message at every single step of every agent at every stage |
| Project | — |
| Task | `20261227174240_take-a-queued-owner-message-at-every-sin` |
| Plan | `20261227170451_make-forgel-code-and-the-engine-report-w` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-27T17:42:41+00:00 |
| Source | Plan `20261227170451_make-forgel-code-and-the-engine-report-w` |
| Author | Forgel requirements writer |

## Research

—

## Overview

An owner message sent while the engine is working must not wait for an agent to finish, hand over, or for a task or release to end. Today the engine takes a waiting owner message at some step boundaries of some agents only: stages driven apart from a task's own work, or acting on their own path, can hold the message until the stage, the task or the release ends. The owner therefore waits to be heard exactly when the work is longest.

**Outcome:** At every stage of the work and for every agent, a waiting owner message is taken up immediately after the single step in progress finishes — one model call, one tool call or one command — and before that agent takes its next step. The step in progress always completes and keeps its effect. The message is handled completely inside the daemon, the interrupted work resumes from the exact step it reached without repeating a completed step, none of the work is failed, paused or sent back by the message, several messages are handled in arrival order without loss, and a message of one project is taken only by that project's work. The engine's own description of its process says so, and the declared real end-to-end run proves it for every stage and turns red when any stage stops yielding.

## Product Intent

The owner wants Forgel Code to be a trustworthy live window into work that never makes the owner wait for an agent to finish or hand over: what the owner types is taken at the very next step of whatever is working, at every stage, and the work carries on from where it stood.

## User Experience

The owner writes a message while the engine is planning, writing requirements, coding, verifying quality, reviewing, auditing or finalizing a release, and does not wait for that agent, that task or that release to end: the message is picked up as soon as the single action in progress finishes, it is answered or acted upon inside the daemon, and the interrupted work carries on from the exact point it reached with nothing lost and no step done twice. Several messages in a row are never lost or reordered, and with two projects running at once a message never drifts into the other project's work.

## Roadmap

—

## Goals

- A waiting owner message is taken up after the next completed single step of whichever agent is working, at every stage, and never waits for a handover, a task end, a stage end or a release end.
- The step in progress finishes and keeps its effect, and the interrupted work resumes from the exact step it reached without repeating a completed step.
- The message is handled completely inside the daemon, several messages are handled in arrival order without loss, and none is left waiting when the daemon's working cycle ends.
- Stages outside task work take up waiting messages at their own step boundaries, and a message of one project is taken only by that project's work.
- The engine's own description of its process states the step-level uptake truthfully, and the declared real end-to-end run proves it for every stage and fails on regression.

## Non-Goals

- Keeping the sent message continuously visible in the Forgel Code window, the two-line project/release/task block, the main-area actions, diffs and release history, and the chat agent's truthful plain-language answers — those belong to other tasks of this release.
- Changing what a message causes: answering a question, rewriting a task's requirements, replanning a release, recording a roadmap item, cancelling a task and stopping a release stay exactly as recorded.
- Cutting short the step in progress: a running model call, a tool call or a command is never interrupted by a message.
- Introducing any hard limit or repeated-attempt counter that interrupts the development loop.
- A new client surface, a new repository or a new messaging channel.
- Changing the stages, gates or release policy of the work itself.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-157: Any user message is taken up at the next completed step of whatever agent is working — one model call, one tool call or one command — at every stage of every agent, not only between large units such as a handover between agents. | Current owner message, item 2 (recorded as D-157) |
| — | D-107 / D-120 / D-140: User messages are handled inside the daemon's single main loop; a user message preempts background work after one completed step (a step inside an agent's work, not the whole task) for any agent, and the chat agent decides where to route the request. | Owner messages recorded as D-107, D-120, D-140 |
| — | D-108: The chat agent decides where to route the message — answer, rewrite a task's requirements, replan the release, record a roadmap item while a release runs, or hand a new request to work when no release is active; this routing is unchanged. | Owner message recorded as D-108 |
| — | D-061: An owner message is handled in the main loop on the nearest iteration, and the step or iteration in progress is not interrupted. | Owner message recorded as D-061 |
| — | D-085 / D-100: No hard limits or repeated-attempt counters that interrupt the development loop may be introduced. | Owner messages recorded as D-085, D-087, D-094, D-100, D-102, D-104 |
| — | D-122: Every end-to-end scenario has a deterministic, reliably verifiable outcome, and state is fully reset between scenarios or scenario groups with a reset cost proportionate to the goal. | Owner message recorded as D-122 (also D-142) |
| — | D-123: Automated checks that read documentation files are forbidden; documentation correctness is established by review of the text. | Owner message recorded as D-023, D-123, D-143 |
| — | D-162 / D-121 / D-141: Changes concern Forgel Code mainly, and engine changes are permitted where they are needed. | Current owner message, opening paragraph; recorded also as D-121 and D-141 |

## Functional Requirements

- **FR-1**: While any agent is working and an owner message is waiting, the daemon takes that message up at the next completed single step of that agent and before the agent's following step, at every stage of the work: planning, requirements writing, coding, quality verification, review, release audit and release finalization, as well as the product, sizing and next-release selection stages.
- **FR-2**: A single step is the smallest unit of agent work — one model call, one tool call or one command; the step in progress always runs to its end and is never cut short by an incoming message.
- **FR-3**: A waiting owner message is never made to wait for a handover between agents, for a task to end, for a work stage to end or for a release to end, and no agent and no stage is exempt from uptake at its own step boundaries.
- **FR-4**: Once the message has been handled, the interrupted stage resumes from the exact step it reached and performs no step it had already completed a second time.
- **FR-5**: The step that was in progress when the message arrived leaves its full effect in place — a model answer, a tool action or a command's result — and the work after the boundary builds on those effects instead of repeating them.
- **FR-6**: A message taken up at a step boundary never fails, pauses, cancels, reworks or stops the task, stage or release that was in progress, and that work carries on to its normal outcome.
- **FR-7**: Several waiting owner messages are taken up one at a time in the order they arrived; each is handled and answered separately and none is dropped, merged or answered out of order.
- **FR-8**: A message that arrives while another message is being handled is not lost: it waits for that handling to end and is then taken up at the next step boundary of the work.
- **FR-9**: The whole handling of an owner message happens inside the daemon's own processing loop, and the interrupted work takes no further step until that handling has ended; the daemon's record of the work shows that a waiting message was taken at a step boundary and that the work resumed from the step it reached.
- **FR-10**: Stages driven apart from a task's own work — planning, sizing, next-release selection, the release audit including its separate review parts, and release finalization including its per-repository and per-file decisions — take up waiting messages at their own step boundaries under the same guarantees: after one model call, one tool call or one command.
- **FR-11**: With two projects being worked at the same time, a message of one project is taken up by that project's own work at its next step boundary without stopping or delaying the other project's work, and the other project's work never consumes it.
- **FR-12**: The engine's own description of its process, delivered to every role, states that a waiting owner message is taken up between the individual steps of whichever agent is working, at every stage, and not only at a handover between agents.
- **FR-13**: Project documentation that describes when and how owner messages are handled states the step-level uptake truthfully.

## User Stories

- As the owner, I want my message picked up after the single action in progress when an agent is planning, writing requirements, coding, verifying quality, reviewing, auditing or finalizing, so that I never wait for an agent to finish or hand over.
- As the owner, I want the work to resume from the exact step it reached after my message is handled, so that nothing already paid for is lost or done twice.
- As the owner, I want to send several messages in a row and have each answered in order, so that none of them disappears.
- As the owner, I want my message to one project to be taken only by that project's work, so that another project's work is neither delayed nor confused with mine.
- As the owner, I want the engine's own description of how it works to say this and the declared real end-to-end run to prove it, so that the guarantee cannot quietly disappear.

## Acceptance Criteria

- **AC-1**: In a real run of the full product stack with the real daemon and the real project records, a message sent while planning, while requirements are written, while code is written, while quality is verified, while a task is reviewed, while the release is audited and while the release is finalized is taken up after the single step that stage had in progress and before that stage's next step, and the stage then carries on. Verified by the declared real end-to-end run for this behaviour.
- **AC-2**: Evidence from that real run shows that for none of those stages did the uptake wait for a handover between agents, a task end, a stage end or a release end. Verified by the declared real end-to-end run, confirmed by review.
- **AC-3**: After a message is taken up in the middle of a stage, the task, the stage and the release still reach their normal successful outcome, and none of them is reported failed, paused, cancelled or sent back for rework on account of the message. Verified by the declared real end-to-end run.
- **AC-4**: The effect of the step that completed before the uptake appears in the finished work exactly once, and the resumed stage repeats no step it had already completed. Verified by the repository test gate and the declared real end-to-end run.
- **AC-5**: Two messages sent one after another while work runs are both taken up, in arrival order and answered separately, and after both the work resumes; neither is merged, dropped or answered out of order. Verified by the declared real end-to-end run.
- **AC-6**: A message sent while another message is being handled is handled after it at the next step boundary of the work, and the interrupted work performs no further step until that handling has ended. Verified by the repository test gate and the declared real end-to-end run.
- **AC-7**: The daemon's record of the work shows, for each uptake, that a waiting message was taken at a step boundary and that the interrupted work resumed from the step it reached; and when the daemon finishes its working cycle no owner message is left waiting or deferred. Verified by the declared real end-to-end run.
- **AC-8**: In a real run, a message sent while the release audit, including its separate review parts, is working and a message sent while release finalization is working are each taken up after the single step then in progress, and the work carries on from that step. Verified by the declared real end-to-end run.
- **AC-9**: With two projects worked at the same time, a message sent to one project is taken up by that project's own work at its next step boundary, the other project's work reaches its outcome undisturbed, and the other project never consumes the message. Verified by the repository test gate and the declared real end-to-end run.
- **AC-10**: The description of the process delivered to every role states the step-level uptake for every agent and every stage. Verified by review of the delivered description's text.
- **AC-11**: The declared real end-to-end run for this behaviour turns red, naming the stage, when any of the named stages stops taking up a waiting message at its steps. Verified by the declared real end-to-end run.

## Work Packages

### 1. Uptake between individual steps at every stage
- While any agent is working and an owner message is waiting, the daemon takes that message up at the next completed single step of that agent and before the agent's following step, at every stage of the work: planning, requirements writing, coding, quality verification, review, release audit and release finalization, as well as the product, sizing and next-release selection stages.
- A single step is the smallest unit of agent work — one model call, one tool call or one command; the step in progress always runs to its end and is never cut short by an incoming message.
- A waiting owner message is never made to wait for a handover between agents, for a task to end, for a work stage to end or for a release to end, and no agent and no stage is exempt from uptake at its own step boundaries.
- In a real run of the full product stack with the real daemon and the real project records, a message sent while planning, while requirements are written, while code is written, while quality is verified, while a task is reviewed, while the release is audited and while the release is finalized is taken up after the single step that stage had in progress and before that stage's next step, and the stage then carries on. Verified by the declared real end-to-end run for this behaviour.
- Evidence from that real run shows that for none of those stages did the uptake wait for a handover between agents, a task end, a stage end or a release end. Verified by the declared real end-to-end run, confirmed by review.

### 2. The interrupted work keeps its result and resumes from the step it reached
- Once the message has been handled, the interrupted stage resumes from the exact step it reached and performs no step it had already completed a second time.
- The step that was in progress when the message arrived leaves its full effect in place — a model answer, a tool action or a command's result — and the work after the boundary builds on those effects instead of repeating them.
- A message taken up at a step boundary never fails, pauses, cancels, reworks or stops the task, stage or release that was in progress, and that work carries on to its normal outcome.
- After a message is taken up in the middle of a stage, the task, the stage and the release still reach their normal successful outcome, and none of them is reported failed, paused, cancelled or sent back for rework on account of the message. Verified by the declared real end-to-end run.
- The effect of the step that completed before the uptake appears in the finished work exactly once, and the resumed stage repeats no step it had already completed. Verified by the repository test gate and the declared real end-to-end run.

### 3. Order, completeness and record of owner messages inside the daemon
- Several waiting owner messages are taken up one at a time in the order they arrived; each is handled and answered separately and none is dropped, merged or answered out of order.
- A message that arrives while another message is being handled is not lost: it waits for that handling to end and is then taken up at the next step boundary of the work.
- The whole handling of an owner message happens inside the daemon's own processing loop, and the interrupted work takes no further step until that handling has ended; the daemon's record of the work shows that a waiting message was taken at a step boundary and that the work resumed from the step it reached.
- Two messages sent one after another while work runs are both taken up, in arrival order and answered separately, and after both the work resumes; neither is merged, dropped or answered out of order. Verified by the declared real end-to-end run.
- A message sent while another message is being handled is handled after it at the next step boundary of the work, and the interrupted work performs no further step until that handling has ended. Verified by the repository test gate and the declared real end-to-end run.
- The daemon's record of the work shows, for each uptake, that a waiting message was taken at a step boundary and that the interrupted work resumed from the step it reached; and when the daemon finishes its working cycle no owner message is left waiting or deferred. Verified by the declared real end-to-end run.

### 4. Stages outside task work and per-project isolation
- Stages driven apart from a task's own work — planning, sizing, next-release selection, the release audit including its separate review parts, and release finalization including its per-repository and per-file decisions — take up waiting messages at their own step boundaries under the same guarantees: after one model call, one tool call or one command.
- With two projects being worked at the same time, a message of one project is taken up by that project's own work at its next step boundary without stopping or delaying the other project's work, and the other project's work never consumes it.
- In a real run, a message sent while the release audit, including its separate review parts, is working and a message sent while release finalization is working are each taken up after the single step then in progress, and the work carries on from that step. Verified by the declared real end-to-end run.
- With two projects worked at the same time, a message sent to one project is taken up by that project's own work at its next step boundary, the other project's work reaches its outcome undisturbed, and the other project never consumes the message. Verified by the repository test gate and the declared real end-to-end run.

### 5. Truthful process description and the real-run proof
- The engine's own description of its process, delivered to every role, states that a waiting owner message is taken up between the individual steps of whichever agent is working, at every stage, and not only at a handover between agents.
- Project documentation that describes when and how owner messages are handled states the step-level uptake truthfully.
- The description of the process delivered to every role states the step-level uptake for every agent and every stage. Verified by review of the delivered description's text.
- The declared real end-to-end run for this behaviour turns red, naming the stage, when any of the named stages stops taking up a waiting message at its steps. Verified by the declared real end-to-end run.

## End-to-end Scope

—

## Scope Boundaries

- Uptake of a queued owner message between the individual steps of every agent at every stage of the work: planning, requirements writing, coding, quality verification, review, release audit and release finalization, together with the product, sizing and next-release selection stages.
- Stages driven apart from a task's own work, including the release audit with its separate review parts and release finalization with its per-repository and per-file decisions.
- Completion of the step in progress, loss-free and repetition-free resumption of the interrupted work, and the daemon's own record of the uptake and resumption.
- Order, separateness and completeness of several waiting messages, and handling of a message that arrives while another message is being handled.
- Per-project isolation of the uptake when several projects are worked at once.
- The engine's own description of its process and the declared real end-to-end run for this behaviour.
- Keeping the sent message continuously visible in the Forgel Code window, the two-line project/release/task block, the main-area actions, diffs and release history, and the chat agent's truthful plain-language answers — those belong to other tasks of this release.
- Changing what a message causes: answering a question, rewriting a task's requirements, replanning a release, recording a roadmap item, cancelling a task and stopping a release stay exactly as recorded.
- Cutting short the step in progress: a running model call, a tool call or a command is never interrupted by a message.
- Introducing any hard limit or repeated-attempt counter that interrupts the development loop.
- A new client surface, a new repository or a new messaging channel.
- Changing the stages, gates or release policy of the work itself.

## Risks

- Stages driven separately from task work keep a message waiting until the stage ends when their individual model calls, tool calls or commands are not uptake points; missing any of planning, quality verification, review, release audit with its separate review parts, release finalization with its per-repository and per-file decisions, or selection leaves the owner waiting as before.
- A long command such as a full test run is one step, so a message sent during it waits for that command to finish; this is intended, but it is the visible delay the owner can still perceive and must not be mistaken for the defect.
- Resuming a stage at a step boundary after the message changed the same project records — a task's requirements, a release's plan — can overwrite newer state or fail the stage unless the newer state stands and the stage continues.
- Timing-dependent assertions about how fast a step boundary is reached would break the deterministic-outcome rule of the declared end-to-end scenarios.
- With two projects worked at once, a boundary that serves the wrong project's message, or a message taken by a project that does not own it, silently breaks per-project isolation.
- A stage that performs many model calls in a row can still look like a handover wait if the uptake points sit only at the end of the whole stage.

## Open Questions

- None.

## Assumptions

- The owner-message scenarios of the engine's release-session end-to-end run are the declared scenarios of this task: the same named scenarios are extended to cover planning, quality verification, review, release audit and release finalization as well as requirements writing and coding, each with a deterministic outcome and reset state of its own.
- The engine-side proof is the project's declared real end-to-end run that drives a real running daemon with the real project records; the Forgel Code screen behaviour of the sent message is proven by another task of this release.
- A unit of stage-internal bookkeeping that performs no model call, no tool call and no command belongs to the nearest such step; uptake happens after the next model call, tool call or command completes.
- 'Immediately after the step' means before the working agent's next step and without waiting for a later working cycle of the daemon.
- The stages named by the owner map to the product's stages: planning, requirements writing, coding, quality verification, review, release audit and release finalization; the product, sizing and next-release selection stages follow the same rule because they are driven by the same work.
- The owner message reaches the daemon exactly as it does today; no new client surface is introduced.
- The recorded owner answer about the ranking criteria of the next-release selection agent concerns ranking signals only and does not bear on this task; uptake of messages during the selection stage is unaffected by it.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/engine-behaviour.md
- docs/prompts.md

## Revision History

- 1.0.0 — Initial specification for the engine task 'Take a queued owner message at every single step of every agent at every stage'.
- 1.1.0 — Requirements and acceptance regrouped into five cohesive work packages of at most four acceptance criteria each, with integer package indices; implementation detail removed from requirements, acceptance, constraints, goals, user stories and risks; documentation correctness stated as review.
- 1.2.0 — Every work package now carries its own title; package contents otherwise unchanged.
