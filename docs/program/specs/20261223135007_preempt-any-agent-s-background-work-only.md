# Task Spec: Preempt any agent's background work only at a step boundary inside the daemon

## Document Information

| Field | Value |
|-------|-------|
| Feature | Preempt any agent's background work only at a step boundary inside the daemon |
| Project | — |
| Task | `20261223135007_preempt-any-agent-s-background-work-only` |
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

The daemon already takes up a user message inside its own work cycle and already yields to it at a step boundary when the coding agent is working, but that boundary is not yet reached for every agent role and not on every kind of work the daemon performs — most visibly when a role other than the coding agent is carrying out a command submitted to the daemon. A message arriving then waits for that entire piece of work instead of for the next step. The foundation the whole release rests on — step-level preemption of any agent's background work inside the daemon without aborting the task — is therefore incomplete.

**Outcome:** Inside the daemon, background work driven by any agent role yields to a waiting user message only after the step in progress completes (one model call or one tool call), never mid-step and never only after a whole task or iteration; the message is handled while the work is suspended, and afterwards the work resumes from the step it reached with nothing lost, repeated or rolled back. Waiting messages are taken up one at a time in the order the owner sent them, and a message arriving while nothing runs is handled at once. The engine's own unit gate proves the boundary across several agent roles and the ordering of messages while a task is still running, and the declared real end-to-end scenarios prove the same boundary in a running daemon for the coding agent and for another agent role.

## Product Intent

Forgel is an autonomous software studio whose owner can talk to the running work at any moment: a message reaches the work in progress at the next step boundary, the chat agent answers or routes it, and the work continues from where it stopped. This task delivers the mechanism that makes every later routing and progress behaviour observable.

## User Experience

While the daemon is working, the owner sends a message. The step the agent is in finishes, the message is taken up at the daemon's step boundary, the chat agent handles it and the owner gets the normal outcome, and then the work continues from the step it reached — without the task being failed, cancelled or restarted, and without waiting for the whole task, plan or release to end. Several messages sent close together are answered one at a time in the order they were sent. A message sent while nothing is running is answered immediately.

## Roadmap

—

## Goals

- Every agent role the daemon runs reaches a step boundary after one model call and after one tool call, including work performed for a command submitted to the daemon.
- A taken-up message suspends the running work, is handled inside the daemon, and the work resumes from the step it reached without abort, restart or repeated steps.
- Waiting messages are taken up one at a time in arrival order and are never lost, merged or reordered; a message sent with nothing running is handled at once.
- The take-up, the suspension and the resumption are visible to the owner, and the engine's own unit checks plus the declared real end-to-end scenarios prove the boundary across several agent roles and the message ordering.

## Non-Goals

- Deciding what the chat agent does with a message — rewriting a task's requirements, replanning the current release, recording an unrelated request on the roadmap or starting it when no release is current — beyond keeping the existing behaviour intact; those branches are other tasks of this release.
- The real end-to-end proof of the other behaviours of the release — task respec, confined replanning, roadmap recording versus immediate start, cancelling a task or stopping a release — which belongs to other tasks of this release.
- Any change to the client surfaces, the documented daemon contract, the standalone client library or the messaging bot.
- Pausing, the peak-hour hold, retries with backoff and the live work lock.
- Introducing any repeat counter or hard limit that interrupts the development cycle.
- Adding tests or guards that read documentation text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | All user-message handlers live inside the daemon; a user message interrupts any background processing after the completion of one current step (a model call, a tool call and so on), for any agent and not only the coding agent — finish one step, not the whole task, then hand control to the chat agent until it finishes handling the message. | D-107, owner message item 2 |
| — | User messages and all command-line submissions are processed inside the daemon's single cycle; the command interface only forwards the call. A user message preempts background work after one completed step (a step inside an agent's work, not the whole task) for any agent, and the chat agent decides where to route the request. | D-120 in the owner decision log and in FORGEL.md |
| — | All other commands that go through the command-line interface live in one thread inside the daemon: all direct processing happens inside the daemon's own cycle, and the command interface only forwards the call to it. | D-109, owner message item 3 |
| — | An owner message is handled in the cycle on the nearest iteration, and the iteration in progress is not interrupted. | D-061, owner message during release work |
| — | The chat agent has access to the roadmap, the current release and its stage, the current task and its stage, and the runtime's control flow, and determines which action a request needs. | D-062 and D-063, owner message item 2 |
| — | No hard limits or retry counters that interrupt the development loop may be introduced. | D-085 and D-087 |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-123 |
| — | e2e rules are binding on plans, specifications, acceptance criteria, implementation, QA, review and release audit: every scenario has a deterministic verifiable outcome and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | D-122 |
| — | When a current release exists — running, planned, paused or between its tasks — a new unrelated owner request is recorded on the roadmap; only when no release is current is it handed straight to sizing and planning. | Planner question q-c0c4bc127209, owner answer 'Recorded whenever a release is current'; unchanged by this task |
| — | The owner message scenario of the step boundary is declared as a real end-to-end requirement of this work: the product request asks for the behaviour to be covered by unit tests and a real end-to-end run. | Recorded product request for the delivery of the roadmap item 'User messages handled inside the daemon: step-level preemption and chat-agent routing' |

## Functional Requirements

- **FR-1**: R1: Every agent role the daemon runs reaches a step boundary after each of its steps — one boundary after a completed model call and one after a completed tool call — for every agent role, not only the coding agent.
- **FR-2**: R2: The same boundary holds for work the daemon performs on behalf of a command submitted to it, not only for work it started on its own: whichever agent role works on that command yields to a waiting user message at its step boundary.
- **FR-3**: R3: A step in progress always runs to its end; no arriving user message cuts a model call or a tool call short, abandons it or causes it to be performed again.
- **FR-4**: R4: A user message that has arrived by the time a step completes is taken up at that boundary, before the working agent's next step begins, and never waits for a whole task, plan, review or release to finish.
- **FR-5**: R5: A taken-up message is handled while the running work is suspended, and the suspended work stays in place for the whole time the message is handled.
- **FR-6**: R6: After the message is handled, the suspended work resumes from the step it reached: every completed step stays recorded exactly once, none is lost, rolled back or repeated, and the work continues with the step that follows the one it finished.
- **FR-7**: R7: A user message never abandons, fails, cancels or restarts the work that was running; unless the message itself asks for such a change, that work reaches the same outcome it reaches without the message.
- **FR-8**: R8: Messages that arrive while an earlier message is being handled wait for it, and waiting messages are taken up one at a time in the order the owner sent them; none is lost, merged or reordered, and handling one message is never interrupted by another.
- **FR-9**: R9: A user message that arrives while no work is running for the project is handled at once, without waiting for any step to complete.
- **FR-10**: R10: Every message taken up is carried out exactly once, whether it was taken up at a step boundary or while nothing was running.
- **FR-11**: R11: The relation between a message and the running work is visible to the owner: the owner is told that the message was taken up at a step boundary, that background work is suspended while it is handled, and that the work resumes from the step it reached — the suspension being reported between the interrupted step and the resumed one — and the sender of the message still receives the normal outcome of its message.
- **FR-12**: R12: Behaviour that already works keeps working: the existing step-level interruption, message ordering and handling of submissions to the daemon are preserved as they are today.
- **FR-13**: R13: In a real running daemon, the same step boundary is observable for background work: a message that arrives during a step of the coding agent is taken up after that step and before the next one while the task still runs, several messages are answered in the order they were sent, and the task resumes from the step it reached to completion; the same holds when the interrupted work is that of another agent role, whose interrupted work is kept and continues.

## User Stories

- As the owner, while the daemon works on a task, I want a message I send to be taken up after the step the agent is in completes, so that I get an answer quickly without the work being ruined.
- As the owner, I want the task that was interrupted to continue from the step it reached, so that no completed work is repeated or lost and the task still finishes.
- As the owner, I want messages I send one after another to be answered one at a time in the order I sent them, so that nothing is dropped or mixed together.
- As the owner, I want to see that my message was taken up at a step boundary, that background work was suspended and that it resumed, so that I understand what happened to the running work.
- As the owner, I want the step boundary proven in a real running daemon for the coding agent and for another agent role, so that the guarantee is not only an internal property of the engine.

## Acceptance Criteria

- **AC-1**: AC1: Observable in the engine's own unit gate: a user message arriving during a step of the coding agent lets that step finish first, is handled before that agent's next step begins, and its sender receives the answer.
- **AC-2**: AC2: Observable in the engine's own unit gate: the same holds for at least two agent roles other than the coding agent, at least one of which is working on a command submitted to the daemon.
- **AC-3**: AC3: Observable in the engine's own unit gate: the same holds for an agent step that is a tool call — the tool call runs to its end before the message is handled, and that agent's next step begins only after the message is handled.
- **AC-4**: AC4: Observable in the engine's own unit gate: a task interrupted by a message reaches the same terminal status it reaches without the message, and the record of the interrupted work shows each completed step exactly once.
- **AC-5**: AC5: Observable in the engine's own unit gate: once the message is handled, the interrupted agent continues with the step that follows the one it finished instead of starting its work again.
- **AC-6**: AC6: Observable in the engine's own unit gate: two messages arriving during one running step are both answered in the order the owner sent them, and the second is not handled until the first has finished.
- **AC-7**: AC7: Observable in the engine's own unit gate: a message sent while no work is running for the project is handled without waiting for any step to complete.
- **AC-8**: AC8: Observable in the engine's own unit gate: every message taken up is carried out exactly once, and no message is dropped, merged or reordered.
- **AC-9**: AC9: Observable in the engine's own unit gate: the reported progress shows the take-up at a step boundary, the suspension of background work and the resumption from the step reached, in that order and around the interrupted step.
- **AC-10**: AC10: Observable in the declared real end-to-end run of a running daemon: while a task is being worked on, two owner messages are taken up in the order they were sent after the single step in progress and before the next one, the messages are answered while the task keeps running, and the task then resumes from the step it reached and runs to completion.
- **AC-11**: AC11: Observable in the declared real end-to-end run of a running daemon: the same step-level interruption holds when the interrupted work belongs to another agent role than the coding agent, and that role's interrupted work is kept and continues after the message is handled.
- **AC-12**: AC12: Judged by review: no automated check that reads documentation text is added, and the engine's full unit gate passes with no existing check removed, skipped or weakened.

## Work Packages

### 1. Step boundary for every agent role and every kind of work the daemon runs
- R1: Every agent role the daemon runs reaches a step boundary after each of its steps — one boundary after a completed model call and one after a completed tool call — for every agent role, not only the coding agent.
- R2: The same boundary holds for work the daemon performs on behalf of a command submitted to it, not only for work it started on its own: whichever agent role works on that command yields to a waiting user message at its step boundary.
- R3: A step in progress always runs to its end; no arriving user message cuts a model call or a tool call short, abandons it or causes it to be performed again.
- AC1: Observable in the engine's own unit gate: a user message arriving during a step of the coding agent lets that step finish first, is handled before that agent's next step begins, and its sender receives the answer.
- AC2: Observable in the engine's own unit gate: the same holds for at least two agent roles other than the coding agent, at least one of which is working on a command submitted to the daemon.
- AC3: Observable in the engine's own unit gate: the same holds for an agent step that is a tool call — the tool call runs to its end before the message is handled, and that agent's next step begins only after the message is handled.

### 2. Resumption of the interrupted work from the step it reached
- R4: A user message that has arrived by the time a step completes is taken up at that boundary, before the working agent's next step begins, and never waits for a whole task, plan, review or release to finish.
- R5: A taken-up message is handled while the running work is suspended, and the suspended work stays in place for the whole time the message is handled.
- R6: After the message is handled, the suspended work resumes from the step it reached: every completed step stays recorded exactly once, none is lost, rolled back or repeated, and the work continues with the step that follows the one it finished.
- R7: A user message never abandons, fails, cancels or restarts the work that was running; unless the message itself asks for such a change, that work reaches the same outcome it reaches without the message.
- AC4: Observable in the engine's own unit gate: a task interrupted by a message reaches the same terminal status it reaches without the message, and the record of the interrupted work shows each completed step exactly once.
- AC5: Observable in the engine's own unit gate: once the message is handled, the interrupted agent continues with the step that follows the one it finished instead of starting its work again.

### 3. Message order, exactly-once handling and direct handling when nothing runs
- R8: Messages that arrive while an earlier message is being handled wait for it, and waiting messages are taken up one at a time in the order the owner sent them; none is lost, merged or reordered, and handling one message is never interrupted by another.
- R9: A user message that arrives while no work is running for the project is handled at once, without waiting for any step to complete.
- R10: Every message taken up is carried out exactly once, whether it was taken up at a step boundary or while nothing was running.
- AC6: Observable in the engine's own unit gate: two messages arriving during one running step are both answered in the order the owner sent them, and the second is not handled until the first has finished.
- AC7: Observable in the engine's own unit gate: a message sent while no work is running for the project is handled without waiting for any step to complete.
- AC8: Observable in the engine's own unit gate: every message taken up is carried out exactly once, and no message is dropped, merged or reordered.

### 4. Visible take-up and resumption, with existing behaviour untouched
- R11: The relation between a message and the running work is visible to the owner: the owner is told that the message was taken up at a step boundary, that background work is suspended while it is handled, and that the work resumes from the step it reached — the suspension being reported between the interrupted step and the resumed one — and the sender of the message still receives the normal outcome of its message.
- R12: Behaviour that already works keeps working: the existing step-level interruption, message ordering and handling of submissions to the daemon are preserved as they are today.
- AC9: Observable in the engine's own unit gate: the reported progress shows the take-up at a step boundary, the suspension of background work and the resumption from the step reached, in that order and around the interrupted step.
- AC12: Judged by review: no automated check that reads documentation text is added, and the engine's full unit gate passes with no existing check removed, skipped or weakened.

### 5. Real run of the step boundary for the coding agent and for another agent role
- R13: In a real running daemon, the same step boundary is observable for background work: a message that arrives during a step of the coding agent is taken up after that step and before the next one while the task still runs, several messages are answered in the order they were sent, and the task resumes from the step it reached to completion; the same holds when the interrupted work is that of another agent role, whose interrupted work is kept and continues.
- AC10: Observable in the declared real end-to-end run of a running daemon: while a task is being worked on, two owner messages are taken up in the order they were sent after the single step in progress and before the next one, the messages are answered while the task keeps running, and the task then resumes from the step it reached and runs to completion.
- AC11: Observable in the declared real end-to-end run of a running daemon: the same step-level interruption holds when the interrupted work belongs to another agent role than the coding agent, and that role's interrupted work is kept and continues after the message is handled.

## End-to-end Scope

—

## Scope Boundaries

- The step boundary of every agent role the daemon runs background work for: after one model call and after one tool call.
- The same boundary for work the daemon performs on behalf of a command submitted to it, not only work it started on its own.
- Handling of user messages inside the daemon while the running work is suspended.
- Resumption of the suspended work from the step it reached, with completed steps kept exactly once.
- Ordering of several waiting messages: one at a time, in arrival order, none lost or merged.
- Immediate handling of a message when no work is running for the project.
- Visibility of the take-up, the suspension and the resumption in what the owner is told.
- Engine-side proof in the unit gate covering the step boundary across several agent roles and the ordering of messages while a task is still running.
- The declared real end-to-end scenarios that exercise the step boundary of the coding agent and of another agent role in a running daemon.
- Deciding what the chat agent does with a message — rewriting a task's requirements, replanning the current release, recording an unrelated request on the roadmap or starting it when no release is current — beyond keeping the existing behaviour intact; those branches are other tasks of this release.
- The real end-to-end proof of the other behaviours of the release — task respec, confined replanning, roadmap recording versus immediate start, cancelling a task or stopping a release — which belongs to other tasks of this release.
- Any change to the client surfaces, the documented daemon contract, the standalone client library or the messaging bot.
- Pausing, the peak-hour hold, retries with backoff and the live work lock.
- Introducing any repeat counter or hard limit that interrupts the development cycle.
- Adding tests or guards that read documentation text.

## Risks

- An agent role that does not reach the step boundary could silently keep the old whole-task behaviour; the gap stays invisible until a message waits too long.
- Work the daemon performs for a command submitted to it is the path easiest to overlook, because that work is started by the submission rather than by the daemon's own cycle.
- A boundary that fires while another message is being handled would let one message interrupt another; the deferral has to be proven.
- Improving responsiveness by cutting a long model call or tool call short would contradict the owner's definition of a step and must not become a shortcut.
- The existing behaviour of interruption, ordering and submitted commands is closely encoded in existing checks; changing the mechanism can break them, and that counts as a regression.
- The work happens inside the daemon's single work cycle; a mistake can deadlock the suspended work against the message that suspended it, or serve messages out of order.
- Proof that relies only on answers supplied from outside the product can pass while a real role still misses the boundary; the declared real end-to-end scenarios are the guard against that, and they must not be weakened or satisfied by a substitute path.
- The end-to-end scenarios drive a real daemon with a scripted model, so a timing-sensitive assertion could make the outcome non-deterministic; a scenario that becomes flaky must have its criterion made verifiable rather than retried.

## Open Questions

- None.

## Assumptions

- Parts of this machinery already exist in the engine — message handling inside the daemon, the step boundary for the coding agent and the boundary for roles the daemon itself drives — so this task completes and closes the gaps rather than adding a second mechanism.
- The two declared end-to-end scenarios that the engine's environment contract already names for the step boundary of the coding agent and of another agent role cover exactly this task's behaviour; this task keeps them passing and does not add further scenarios for the routing branches of other tasks.
- Those scenarios already run against a real daemon with a real scripted model and keep their own isolated home and workspace per run, so their outcomes are deterministic and unaffected by the order in which they run.
- A step means one model call or one tool call of the working agent, as the owner defined it.
- Messages still reach the daemon through the client surfaces that exist today; no new client surface, contract or transport is added here.
- The rule for an unrelated owner request — any current release, whether running, planned, paused or between its tasks, means the request is recorded on the roadmap, and only when no release is current is it handed straight to sizing and planning — is settled by the owner's recorded answer and belongs to another task of this release.
- The owner's recorded answer about the ranking criteria used when choosing the next release concerns that selection step and does not affect this task.

## Related Documents

- docs/engine-behaviour.md
- docs/daemon-api.md
- FORGEL.md
- AGENTS.md
- CHANGELOG.md

## Revision History

- 1.0.0 — initial specification for the step-boundary preemption foundation in the engine repository.
- 1.1.0 — requirements and acceptance criteria grouped into four cohesive work packages with integer indices, each covering at most four acceptance criteria; wording reduced to observable behaviour only.
- 1.2.0 — every work package given a title; acceptance criteria restated as observable outcomes of the engine's unit gate without naming any external answer source or test method.
- 1.3.0 — end-to-end scope declared: the declared run command with only the scenarios owner_message_step_boundary and owner_message_other_agent; the assumption deferring the real end-to-end proof to another task removed; the matching real-run requirement and acceptance criteria added, and the non-goal narrowed to the release's other behaviours; unit-gate coverage unchanged.
