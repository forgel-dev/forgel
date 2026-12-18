# Task Spec: Handle owner messages inside the daemon main loop

## Document Information

| Field | Value |
|-------|-------|
| Feature | Handle owner messages inside the daemon main loop |
| Project | — |
| Task | `20261218191549_handle-owner-messages-inside-the-daemon-` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-18T20:24:33+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Owner messages sent to a daemon that is busy working on a release are not handled where the work happens: they are taken up only at a coarse boundary, and the routing of an in-flight request (answer a question, rewrite task requirements, replan the current release, record an unrelated request, or start it when nothing is running) is not performed inside the daemon's own main loop. The daemon must instead treat an owner message as an interruption of background work after the single step in progress, for every agent role, and hand control to the chat agent until the message is handled, then let the interrupted task continue from where it stopped.

**Outcome:** A message from the owner that arrives while the daemon is working is handled inside the daemon: any agent's background work yields after the single step it is in (one model call or one tool call, not the whole task), the chat agent takes control and routes the request to the right outcome, and the interrupted task resumes exactly where it was without being abandoned, failed or restarted. The behaviour is observable on the real running product, deterministically and with full state reset between exercised cases, and the project's declared end-to-end verification states and guards the new step-level behaviour instead of the superseded iteration-boundary rule.

## Product Intent

The owner wants the daemon's own main loop to handle everything the owner says, at the granularity of one step of agent work rather than one whole task, so that questions and change requests are answered and acted upon promptly while work keeps its place; the chat agent is the single entry that decides where a request goes, and no request is dropped or turned into an abandoned task.

## User Experience

While Forgel is working on a release, the owner types a question or a change request in the client. At most one step of the current agent (a model call or a tool call) completes, then the answer or the action comes back; work then continues from the same step it reached. A question about the roadmap, the current release, the current task or how work passes between stages is answered directly. Asking to change a task's requirements rewrites them and the work continues: the current task carries on afterwards, and a queued task stays queued while the current task resumes. Asking for a change to the current release triggers a replan confined to that release. A new, unrelated request is recorded on the roadmap while a release has work in progress, or starts being sized and planned immediately when no release is active.

## Roadmap

—

## Goals

- Owner messages are handled inside the daemon's main loop at step granularity, for every agent.
- The interrupted task resumes from the step it reached and is never abandoned or restarted.
- The chat agent routes each message to the correct outcome and has the state needed to answer questions.
- The new step-level behaviour is visible and guarded on the real running product in the declared end-to-end verification, deterministically and with full state reset.

## Non-Goals

- Changing the release, planning or review process rules beyond the routing outcomes named here.
- Introducing a hard limit or retry counter that interrupts the development loop.
- Adding new client surfaces or UI work.
- Replacing the chat agent as the single entry for owner messages.
- Changing who owns task order.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-107: All user-message handlers live inside the daemon; a user message interrupts any agent's background work only after its current step completes (one model call or one tool call, for every agent, not only the coding agent) without aborting the task, then control passes to the chat agent until it finishes. | Owner message, item 2 (recorded in the user decision log) |
| — | D-108: The chat agent decides where to route the message: answer a question directly; respec a task whose requirements changed (the current task continues afterwards, a queued task stays queued and the coder returns to the current one); replan the release for a change to the current release; for an unrelated request, record it on the roadmap while a release has work in progress, or hand it to sizing and planning immediately when there is no current release. | Owner message, item 2 (recorded in the user decision log) |
| — | D-109: All other commands that currently go through the command-line interface must also live in one thread inside the daemon; the command interface only forwards the call to it. | Owner message, item 3 (recorded in the user decision log) |
| — | D-103: Replanning an existing release is fully confined to that release: no sizing, no recalculation or change of the roadmap, the product description, other requests' sizing or any other release. | Owner message, requirement 1 (recorded in the user decision log) |
| — | D-085 / D-087: No hard limits or retry counters that interrupt the development loop may be introduced. | Owner message (recorded in the user decision log) |
| — | D-113: An unreleased release is always driven to completion; a failed task is taken again automatically. | FORGEL.md and AGENTS.md project instructions |
| — | D-019 / D-020 / D-051 / D-071: Real end-to-end verification is mandatory, must not use stubs or simulated user behaviour, and must fail on a regression. | User decision log |

## Functional Requirements

- **FR-1**: A message the owner sends is handled inside the daemon's own main loop; no handler outside the daemon performs this handling.
- **FR-2**: While the daemon is working on a task, an owner message interrupts background work after the single step in progress — one model call or one tool call — for every agent role, not only the coding agent; this replaces the earlier rule where a message was awaited until a whole iteration had completed.
- **FR-3**: The interrupted task is neither abandoned, failed, cancelled nor restarted by the interruption; its state is kept and it resumes after the chat agent has finished handling the message, from the step it had reached.
- **FR-4**: A message that arrives while the chat agent is still handling an earlier one is not lost or reordered; each is handled in the order it arrived before background work resumes.
- **FR-5**: Control passes to the chat agent when a message is taken up and returns to background work only after the chat agent has finished handling that message.
- **FR-6**: The chat agent answers a question about the roadmap, the current release and its stage, the current task and its stage, and how work passes between stages, directly, with that state available to it.
- **FR-7**: When a request changes a task's requirements, the chat agent rewrites those requirements; afterwards a task that was current continues its work, and a queued task stays queued while the current task resumes.
- **FR-8**: The chat agent determines the action a request needs and performs it directly or hands control to the responsible agent; it does not ask the owner to choose an action it can determine.
- **FR-9**: The owner's existing abilities remain available through the chat agent — answering questions, cancelling or changing a task, changing the owner's own requirements, stopping the work on a release, and adding to or changing later roadmap items — and each follows the routing rules stated here instead of the earlier wait for a whole iteration.
- **FR-10**: When a request changes the current release, the chat agent replans that release, confined to that release: no sizing is started, the roadmap and the product description are unchanged, and other releases and other requests' sizing stay untouched.
- **FR-11**: When a request is a new request unrelated to the current release and a release has work in progress, the chat agent records it on the roadmap with its own set of functionality instead of starting it.
- **FR-12**: When there is no current release, a new request is handed immediately to sizing and planning instead of being recorded on the roadmap.
- **FR-13**: No hard limit or retry counter that interrupts the development loop is introduced anywhere in this behaviour.
- **FR-14**: On the real running product, with the real daemon serving a real client surface, an owner message sent while a task is being worked on is taken up after the single step in progress and not after the whole task, the interrupted task resumes from the step it reached, and each routing outcome stated above is observed with a deterministic outcome; the verification fails when any of these regresses.
- **FR-15**: Each behaviour exercised end-to-end has an outcome that is deterministic and can be verified reliably, and state is fully reset between exercised cases or their related groups so that the order in which they run cannot affect any outcome; a case whose outcome cannot be verified reliably is changed to a verifiable criterion or removed with recorded justification.
- **FR-16**: The project's declared end-to-end verification states and checks the new step-level behaviour: the previously declared check that encoded the earlier iteration-boundary rule no longer asserts it, and the declared set fails when an owner message is awaited until a whole iteration or task completes, or when the interrupted task is abandoned, failed or restarted instead of resuming.

## User Stories

- As the owner, I want my message taken up after one step of agent work so that I do not wait for a whole task to finish before getting an answer.
- As the owner, I want a question about the roadmap, release, task or how work passes between stages answered directly so that I can follow the work.
- As the owner, I want a requirement change on a task to rewrite it and the work to continue from where it was so that nothing is lost.
- As the owner, I want a change to the current release replanned inside that release so that other releases and the roadmap stay untouched.
- As the owner, I want a new request recorded on the roadmap while work runs, or started when nothing runs, so that I am not forced to interrupt an active release.
- As the owner, I want the new behaviour proven on the real running product so that a regression cannot silently return the old wait for a whole iteration.

## Acceptance Criteria

- **AC-1**: An owner message sent while a task runs is taken up inside the daemon after the single step of agent work in progress, observably before the task completes, and the sequence of agent steps the daemon reports shows the message handled between that step and the next.
- **AC-2**: The same step-level uptake is observed for an agent other than the coding agent, showing the rule is not coding-agent-specific.
- **AC-3**: After the chat agent finishes handling the message, the interrupted task continues from the step it had reached, with no part of its work lost, duplicated or restarted.
- **AC-4**: Two messages sent in quick succession are both handled, in the order sent, before background work resumes.
- **AC-5**: A question about the roadmap, the current release stage, the current task stage or how work passes between stages is answered directly by the chat agent from that state.
- **AC-6**: A request to change a task's requirements rewrites them; when the task was current it continues afterwards, and when it was queued it stays queued while the current task resumes.
- **AC-7**: The chat agent performs a needed action directly or hands control to the responsible agent, without asking the owner which action to take.
- **AC-8**: Each of the owner's existing actions — cancelling or changing a task, changing the owner's own requirements, stopping a release, updating later roadmap items — is carried out through the chat agent under the new routing rules.
- **AC-9**: A request to change the current release produces a replan confined to that release: no sizing run, no change to the roadmap or the product description, and no change to other releases or other requests' sizing.
- **AC-10**: A new, unrelated request made while a release has work in progress appears on the roadmap and is not started.
- **AC-11**: With no current release, a new request is handed to sizing and planning immediately instead of being recorded on the roadmap.
- **AC-12**: No hard limit or retry counter that interrupts the development loop is present in the delivered behaviour.
- **AC-13**: On the real running product, an owner message sent while a task is worked on is taken up after the single step in progress and not after the whole task, and the interrupted task resumes from the step it reached; the verification fails when this regresses.
- **AC-14**: In the same real running product verification, each routing outcome — a question answered, task requirements rewritten for a current and for a queued task, a confined release replan, an unrelated request recorded on the roadmap while a release has work in progress, and a request handed to sizing when no release is active — is observed with a deterministic outcome, and the verification fails when any of them regresses.
- **AC-15**: Each case exercised in the declared end-to-end verification has a deterministic, reliably verifiable outcome, and state is fully reset between cases or related groups so that execution order cannot affect any outcome; any case that could not be verified reliably is changed or removed with recorded justification.
- **AC-16**: The declared end-to-end verification no longer asserts the superseded iteration-boundary rule and fails if an owner message is awaited until a whole iteration or task completes, or if the interrupted task is abandoned, failed or restarted.

## Work Packages

### 1. Step-level preemption and resume inside the daemon
- A message the owner sends is handled inside the daemon's own main loop; no handler outside the daemon performs this handling.
- While the daemon is working on a task, an owner message interrupts background work after the single step in progress — one model call or one tool call — for every agent role, not only the coding agent; this replaces the earlier rule where a message was awaited until a whole iteration had completed.
- The interrupted task is neither abandoned, failed, cancelled nor restarted by the interruption; its state is kept and it resumes after the chat agent has finished handling the message, from the step it had reached.
- A message that arrives while the chat agent is still handling an earlier one is not lost or reordered; each is handled in the order it arrived before background work resumes.
- Control passes to the chat agent when a message is taken up and returns to background work only after the chat agent has finished handling that message.
- An owner message sent while a task runs is taken up inside the daemon after the single step of agent work in progress, observably before the task completes, and the sequence of agent steps the daemon reports shows the message handled between that step and the next.
- The same step-level uptake is observed for an agent other than the coding agent, showing the rule is not coding-agent-specific.
- After the chat agent finishes handling the message, the interrupted task continues from the step it had reached, with no part of its work lost, duplicated or restarted.
- Two messages sent in quick succession are both handled, in the order sent, before background work resumes.

### 2. Chat agent answers, task requirement changes and control handover
- The chat agent answers a question about the roadmap, the current release and its stage, the current task and its stage, and how work passes between stages, directly, with that state available to it.
- When a request changes a task's requirements, the chat agent rewrites those requirements; afterwards a task that was current continues its work, and a queued task stays queued while the current task resumes.
- The chat agent determines the action a request needs and performs it directly or hands control to the responsible agent; it does not ask the owner to choose an action it can determine.
- The owner's existing abilities remain available through the chat agent — answering questions, cancelling or changing a task, changing the owner's own requirements, stopping the work on a release, and adding to or changing later roadmap items — and each follows the routing rules stated here instead of the earlier wait for a whole iteration.
- A question about the roadmap, the current release stage, the current task stage or how work passes between stages is answered directly by the chat agent from that state.
- A request to change a task's requirements rewrites them; when the task was current it continues afterwards, and when it was queued it stays queued while the current task resumes.
- The chat agent performs a needed action directly or hands control to the responsible agent, without asking the owner which action to take.
- Each of the owner's existing actions — cancelling or changing a task, changing the owner's own requirements, stopping a release, updating later roadmap items — is carried out through the chat agent under the new routing rules.

### 3. Release change, new requests and the no-limit guard
- When a request changes the current release, the chat agent replans that release, confined to that release: no sizing is started, the roadmap and the product description are unchanged, and other releases and other requests' sizing stay untouched.
- When a request is a new request unrelated to the current release and a release has work in progress, the chat agent records it on the roadmap with its own set of functionality instead of starting it.
- When there is no current release, a new request is handed immediately to sizing and planning instead of being recorded on the roadmap.
- No hard limit or retry counter that interrupts the development loop is introduced anywhere in this behaviour.
- A request to change the current release produces a replan confined to that release: no sizing run, no change to the roadmap or the product description, and no change to other releases or other requests' sizing.
- A new, unrelated request made while a release has work in progress appears on the roadmap and is not started.
- With no current release, a new request is handed to sizing and planning immediately instead of being recorded on the roadmap.
- No hard limit or retry counter that interrupts the development loop is present in the delivered behaviour.

### 4. Real end-to-end verification of step-level message handling
- On the real running product, with the real daemon serving a real client surface, an owner message sent while a task is being worked on is taken up after the single step in progress and not after the whole task, the interrupted task resumes from the step it reached, and each routing outcome stated above is observed with a deterministic outcome; the verification fails when any of these regresses.
- Each behaviour exercised end-to-end has an outcome that is deterministic and can be verified reliably, and state is fully reset between exercised cases or their related groups so that the order in which they run cannot affect any outcome; a case whose outcome cannot be verified reliably is changed to a verifiable criterion or removed with recorded justification.
- The project's declared end-to-end verification states and checks the new step-level behaviour: the previously declared check that encoded the earlier iteration-boundary rule no longer asserts it, and the declared set fails when an owner message is awaited until a whole iteration or task completes, or when the interrupted task is abandoned, failed or restarted instead of resuming.
- On the real running product, an owner message sent while a task is worked on is taken up after the single step in progress and not after the whole task, and the interrupted task resumes from the step it reached; the verification fails when this regresses.
- In the same real running product verification, each routing outcome — a question answered, task requirements rewritten for a current and for a queued task, a confined release replan, an unrelated request recorded on the roadmap while a release has work in progress, and a request handed to sizing when no release is active — is observed with a deterministic outcome, and the verification fails when any of them regresses.
- Each case exercised in the declared end-to-end verification has a deterministic, reliably verifiable outcome, and state is fully reset between cases or related groups so that execution order cannot affect any outcome; any case that could not be verified reliably is changed or removed with recorded justification.
- The declared end-to-end verification no longer asserts the superseded iteration-boundary rule and fails if an owner message is awaited until a whole iteration or task completes, or if the interrupted task is abandoned, failed or restarted.

## End-to-end Scope

—

## Scope Boundaries

- Owner messages are handled inside the daemon's own main loop.
- A message interrupts any agent's background work after the single step in progress: one model call or one tool call, for every agent role, not only the coding agent.
- The interrupted task keeps its place and resumes after the chat agent finishes handling the message.
- The chat agent routes the message: answer a question; rewrite a task's requirements; replan the current release; record an unrelated request on the roadmap while a release has work in progress; hand a new request to sizing and planning immediately when no release is active.
- The chat agent has access to the roadmap, the current release and its stage, the current task and its stage, and how work passes between stages, and answers any question about them.
- The chat agent determines the action a request needs and can perform it directly or hand control to the responsible agent.
- The real end-to-end verification covers step-level uptake of an owner message and each routing outcome on the real running product, deterministically, with full state reset between exercised cases.
- The previously declared end-to-end check that stated the iteration-boundary rule is updated or replaced so the declared set states and checks the new step-level behaviour.
- Changing the release, planning or review process rules beyond the routing outcomes named here.
- Introducing a hard limit or retry counter that interrupts the development loop.
- Adding new client surfaces or UI work.
- Replacing the chat agent as the single entry for owner messages.
- Changing who owns task order.

## Risks

- The running daemon may assume the earlier wait-for-a-whole-iteration boundary in more than one place; a partial change can leave some agent roles still waiting, failing the step-level end-to-end verification.
- Resuming an interrupted task at the exact step it reached is delicate: a wrong continuation could repeat a step or drop its result, which the acceptance forbids.
- Recording an unrelated request on the roadmap while a release is active must not touch the roadmap for requests that belong to the current release, and a confined replan must not start sizing — a mistake here shows as a changed roadmap or product description.
- Deterministic observation of step-level uptake on the real running product may be hard to arrange; if the observation point is not reliable the case must be redesigned or removed with recorded justification.
- State reset between the added end-to-end cases must stay proportionate; reusing heavy setup could make the reset cost out of proportion to the goal.
- Removing the superseded iteration-boundary assertions is required, but weakening other existing checks is not allowed and would be rejected in review.

## Open Questions

- None.

## Assumptions

- The interrupted step boundary is the completion of one model call or one tool call, and no work inside that step is repeated after the chat agent has finished.
- The chat agent's handling of a message is itself a sequence of steps; messages arriving meanwhile are queued in arrival order and handled after the current handling finishes.
- Answers and routing outcomes reach the owner through the existing client path, which already forwards free text and displays daemon messages and agent questions, so no new client behaviour is needed.
- Work in progress means an active release in planning or execution; when no release is active, a new request immediately enters sizing and planning.
- Step-level uptake is observed in the declared end-to-end verification through the project's established way of provoking agent work deterministically, without a new verification apparatus.
- The existing declared check that encoded the iteration-boundary rule belongs to the session end-to-end set; it is updated to the new step-level behaviour and the new cases are added to the same declared set.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification.
- 1.1.0 — added the real end-to-end scope for step-level owner-message handling and routing, and required the superseded iteration-boundary check to be updated.
- 1.2.0 — grouped requirements and acceptance criteria into cohesive work packages so each package covers at most four acceptance criteria; removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.3.0 — each work package carries its title.
