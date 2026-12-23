# Task Spec: Respec a task named by a user request without disturbing the queue

## Document Information

| Field | Value |
|-------|-------|
| Feature | Respec a task named by a user request without disturbing the queue |
| Project | — |
| Task | `20261223135007_respec-a-task-named-by-a-user-request-wi` |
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

While the engine is working on a task, the owner can send a message that changes a task's requirements. The engine must take that message up inside the running engine at a step boundary, have the chat agent recognise it as a task respecification of exactly the task the owner named, and carry the respecification out without disturbing the work in progress or the queue: the task being worked on continues from where it was, a queued task stays queued with its rewritten requirements and the work returns to the task in progress. Part of this machinery already exists, so this task delivers and completes the respecification branch and proves both the current-task and the queued-task cases rather than duplicating what is there.

**Outcome:** While background work is suspended at a step boundary, an owner request that changes a task's requirements respecifies the named task: when the task being worked on is named, it continues from the step it reached to completion under the rewritten requirements; when a queued task is named, it stays queued with its rewritten requirements and control returns to the task that was in progress; nothing else in the queue, the release, its plan or the roadmap changes; an unmatched or ambiguous reference changes nothing and is reported as not carried out. Both cases are covered by checks that pass, the declared real end-to-end verification of this behaviour passes deterministically, and no existing check is removed, skipped or weakened.

## Product Intent

Forgel handles all owner messages inside its engine: a message that changes a task's requirements interrupts background work only after the current step completes, hands control to the chat agent, and the chat agent respecifies the task the owner named — the running task continues afterwards, a queued task stays queued and the work returns to the current one. The owner can steer work in flight without losing what is already done and without corrupting the queue.

## User Experience

The owner, watching Forgel work on a release, types a message such as 'change the requirements of the export task — it must also emit CSV'. The running work finishes its current step and pauses; the chat agent handles the message and answers which task changed, that its requirements were replaced, whether it continues where it was or stays queued, and the requirements now in force. If the owner named the task being worked on, that same work picks up from the step it stopped at and finishes without restarting; if the owner named a task still waiting its turn, it keeps its place in the queue with the new requirements and the work returns to the task that was running. The owner restarts nothing, loses no completed step, and sees no other task or record change.

## Roadmap

—

## Goals

- A requirements-change request from the owner respecifies the named task at a step boundary while background work is suspended.
- The task being worked on continues from the step it reached to completion; a queued task stays queued with its rewritten requirements and control returns to the task in progress.
- Nothing else in the queue, the release, its plan or the roadmap changes, and a reference that cannot be resolved changes nothing.
- Both cases are proven by passing checks and by the declared real end-to-end verification, with no existing check weakened.

## Non-Goals

- Answering a question directly, replanning the current release, and recording or immediately starting an unrelated request — the other branches of owner-message routing.
- Introducing or changing the general step-boundary suspension of background work for every agent; this task relies on that suspension.
- Any change to the terminal client; it already sends messages and renders replies.
- Creating, cancelling, pausing, stopping or sending a task back for rework, editing the roadmap, or starting or resuming a release.
- Changes to quality check, task review, release audit or publication behaviour beyond what the respecification itself performs.
- Replacing machinery that already exists in the engine instead of completing the gaps against these requirements.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-120: User messages and all client commands are processed inside the daemon's single main loop; a user message preempts background work after one completed step (a step inside an agent's work, not the whole task) for any agent, and the chat agent decides where to route the request. | Owner message on moving user-message handling and command processing into the daemon; recorded in the user decision log |
| — | D-107: All message handlers live inside the daemon; a user message interrupts any background processing after the completion of one current step (a model call, a tool call, and so on), for any agent and not only the coding agent — finish one step, then hand control to the chat agent until it finishes handling the message. | Owner message, item 2 of the daemon-handling request; recorded in the user decision log |
| — | D-108: The chat agent routes the message: answer a question; respecify a task whose requirements changed (the current task continues afterwards, a queued task stays queued and the work returns to the current one); replan the release for a change to the current release; record an unrelated request on the roadmap while a release has work in progress or start it immediately when there is no current release. | Owner message, item 2 of the daemon-handling request; recorded in the user decision log |
| — | D-060: At any moment during a release the owner can ask for the current status and request any changes. | Owner message on roadmap support and real-time interaction, item 2; recorded in the user decision log |
| — | D-061: An owner message is handled in the main loop on the nearest iteration, and the iteration in progress is not interrupted (refined by the later step-boundary decisions). | Owner message on roadmap support and real-time interaction, item 2; recorded in the user decision log |
| — | D-062: The chat agent has access to the roadmap, the current release and its current stage, the current task and its stage, and the control flow between agents, and answers any question about them. | Owner message on roadmap support and real-time interaction, item 2; recorded in the user decision log |
| — | D-064: The owner may ask, while work runs, for actions related or unrelated to the current release: add or remove functionality, cancel or change a specific task, add to or correct their own requirements, stop the work on a release, and add to or change the plans for later releases. | Owner message on roadmap support and real-time interaction, item 2; recorded in the user decision log |
| — | D-065: The chat agent needs the ability to cancel a task, to change a task's requirements, to replan a release with the new requirements, to stop the work on a release and to update the roadmap; some of this already works and the rest must be added. | Owner message on roadmap support and real-time interaction, item 2; recorded in the user decision log |
| — | D-122: The end-to-end rules are binding on plans, specifications, acceptance criteria, implementation, verification, review and release audit: every scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | Owner message introducing the binding end-to-end rules; recorded in the user decision log |
| — | D-123: Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | Owner messages on the rule prohibiting documentation tests; recorded in the user decision log |

## Functional Requirements

- **FR-1**: While the engine is working on a task, an owner message that asks to change a task's requirements is taken up inside the running engine at the next step boundary — once the single model call or tool call in progress has completed — and background work stays suspended until the message has been handled; taking the message up neither aborts nor restarts the task being worked on.
- **FR-2**: The chat agent decides from the owner's message that the request changes one task's requirements and respecifies exactly the task the owner named, whether that task is being worked on, is waiting in the queue, or is identified by the owner through its title or its content; a message naming only the task and the change it needs is enough.
- **FR-3**: The owner's reply names the task that was respecified, states that its requirements were replaced, states whether that task continues from where it was or stays queued, and lists the requirements now in force.
- **FR-4**: When the owner names the task currently being worked on, the respecification records the new requirements for that task, and the work already in progress continues from the step it reached to completion under them, without the task being requeued, restarted or sent back for rework and without repeating a step already performed.
- **FR-5**: The requirements the owner states replace the earlier ones, unless the owner asks to keep the rest unchanged; the requirements and acceptance criteria recorded for the task are the ones the owner asked for.
- **FR-6**: When the owner names a task waiting in the queue, the respecification records the new requirements while that task stays queued: it is not started as a side effect of the respecification, and its position in the queue and the queue order are unchanged.
- **FR-7**: After a queued task is respecified, control returns to the task that was in progress: that work resumes from the step it reached and continues to completion, and the respecified queued task is not taken ahead of it.
- **FR-8**: A queued task whose requirements were rewritten is worked and judged against its new requirements when its turn in the queue comes.
- **FR-9**: A respecification changes only the named task: no other task's requirements, status, result or queue position changes, no task is created and no task is cancelled, paused, stopped or sent back, and the current release, its plan and the roadmap stay unchanged, with no new planning or volume sizing started as a side effect.
- **FR-10**: When the task the owner names matches no task or matches several, nothing is changed and the reply states that the request was not carried out and why.
- **FR-11**: Both cases — the requirements change of the task being worked on and the requirements change of a queued task, including the return of control to the task in progress and its completion — are covered by checks that pass, and no existing check is removed, skipped or weakened.
- **FR-12**: The declared real end-to-end verification of this behaviour runs against the real running engine and yields a deterministic outcome, with state fully reset between scenarios; no declared scenario is removed without recorded justification.

## User Stories

- As the product owner I want to change the requirements of the task being worked on, so that the work already under way continues from where it is under the new requirements without being lost or restarted.
- As the product owner I want to correct a queued task's requirements, so that it keeps its place in the queue and the work returns to the task that is running.
- As the product owner I want Forgel to tell me which task changed and what its requirements are now, so that I can trust that nothing else moved.

## Acceptance Criteria

- **AC-1**: With work in progress, a requirements-change message from the owner is taken up at the next step boundary and answered while the task in progress is still running, background work is suspended only for the handling, and no task is aborted or restarted.
- **AC-2**: The task whose requirements are rewritten is exactly the one the owner named — the task in progress, a queued task, or a task identified through its title or its content — and no other task's requirements are rewritten.
- **AC-3**: After a request that changes the requirements of the task in progress, that task finishes under its rewritten requirements with no restart, no requeue and no repeated step.
- **AC-4**: The requirements and acceptance criteria recorded for the task are the owner's stated ones and no longer the replaced ones.
- **AC-5**: After a request that changes the requirements of a queued task, that task is still queued with the rewritten requirements, is not started, and keeps its position and the queue order.
- **AC-6**: The task that was in progress resumes from the step it reached and completes after the handling, and the respecified queued task is not run ahead of it.
- **AC-7**: After a respecification, every other task's requirements, status, result and position, the current release, its plan and the roadmap are unchanged, no task is created, and no planning or volume sizing starts.
- **AC-8**: A request naming a task that matches none or several changes nothing and the owner is told that the request was not carried out and why.
- **AC-9**: Passing checks assert the required outcome for both the current-task case and the queued-task case, and no pre-existing check is removed, skipped or weakened.
- **AC-10**: The declared real end-to-end verification of this behaviour passes and gives the same outcome when run alone, repeatedly and in another order.

## Work Packages

### 1. Taking up and answering a requirements-change request at the step boundary
- While the engine is working on a task, an owner message that asks to change a task's requirements is taken up inside the running engine at the next step boundary — once the single model call or tool call in progress has completed — and background work stays suspended until the message has been handled; taking the message up neither aborts nor restarts the task being worked on.
- The chat agent decides from the owner's message that the request changes one task's requirements and respecifies exactly the task the owner named, whether that task is being worked on, is waiting in the queue, or is identified by the owner through its title or its content; a message naming only the task and the change it needs is enough.
- The owner's reply names the task that was respecified, states that its requirements were replaced, states whether that task continues from where it was or stays queued, and lists the requirements now in force.
- With work in progress, a requirements-change message from the owner is taken up at the next step boundary and answered while the task in progress is still running, background work is suspended only for the handling, and no task is aborted or restarted.
- The task whose requirements are rewritten is exactly the one the owner named — the task in progress, a queued task, or a task identified through its title or its content — and no other task's requirements are rewritten.

### 2. Changing the requirements of the task being worked on
- When the owner names the task currently being worked on, the respecification records the new requirements for that task, and the work already in progress continues from the step it reached to completion under them, without the task being requeued, restarted or sent back for rework and without repeating a step already performed.
- The requirements the owner states replace the earlier ones, unless the owner asks to keep the rest unchanged; the requirements and acceptance criteria recorded for the task are the ones the owner asked for.
- After a request that changes the requirements of the task in progress, that task finishes under its rewritten requirements with no restart, no requeue and no repeated step.
- The requirements and acceptance criteria recorded for the task are the owner's stated ones and no longer the replaced ones.

### 3. Changing the requirements of a queued task and returning to the work in progress
- When the owner names a task waiting in the queue, the respecification records the new requirements while that task stays queued: it is not started as a side effect of the respecification, and its position in the queue and the queue order are unchanged.
- After a queued task is respecified, control returns to the task that was in progress: that work resumes from the step it reached and continues to completion, and the respecified queued task is not taken ahead of it.
- A queued task whose requirements were rewritten is worked and judged against its new requirements when its turn in the queue comes.
- After a request that changes the requirements of a queued task, that task is still queued with the rewritten requirements, is not started, and keeps its position and the queue order.
- The task that was in progress resumes from the step it reached and completes after the handling, and the respecified queued task is not run ahead of it.

### 4. Confining the change and reporting a reference that cannot be resolved
- A respecification changes only the named task: no other task's requirements, status, result or queue position changes, no task is created and no task is cancelled, paused, stopped or sent back, and the current release, its plan and the roadmap stay unchanged, with no new planning or volume sizing started as a side effect.
- When the task the owner names matches no task or matches several, nothing is changed and the reply states that the request was not carried out and why.
- After a respecification, every other task's requirements, status, result and position, the current release, its plan and the roadmap are unchanged, no task is created, and no planning or volume sizing starts.
- A request naming a task that matches none or several changes nothing and the owner is told that the request was not carried out and why.

### 5. Proving both cases without weakening existing checks
- Both cases — the requirements change of the task being worked on and the requirements change of a queued task, including the return of control to the task in progress and its completion — are covered by checks that pass, and no existing check is removed, skipped or weakened.
- The declared real end-to-end verification of this behaviour runs against the real running engine and yields a deterministic outcome, with state fully reset between scenarios; no declared scenario is removed without recorded justification.
- Passing checks assert the required outcome for both the current-task case and the queued-task case, and no pre-existing check is removed, skipped or weakened.
- The declared real end-to-end verification of this behaviour passes and gives the same outcome when run alone, repeatedly and in another order.

## End-to-end Scope

—

## Scope Boundaries

- Owner requests for a single task's requirement change while the engine is working, taken up inside the engine at the step boundary with background work suspended for the handling.
- Respecification of the task currently being worked on, with that work continuing from the step it reached.
- Respecification of a queued task, keeping it queued and returning the work to the task in progress.
- The chat agent's routing decision and reply for this branch, including a reference it cannot resolve uniquely.
- Checks covering both the current-task case and the queued-task case, and the declared real end-to-end verification of this behaviour.
- Answering a question directly, replanning the current release, and recording or immediately starting an unrelated request — the other branches of owner-message routing.
- Introducing or changing the general step-boundary suspension of background work for every agent; this task relies on that suspension.
- Any change to the terminal client; it already sends messages and renders replies.
- Creating, cancelling, pausing, stopping or sending a task back for rework, editing the roadmap, or starting or resuming a release.
- Changes to quality check, task review, release audit or publication behaviour beyond what the respecification itself performs.
- Replacing machinery that already exists in the engine instead of completing the gaps against these requirements.

## Risks

- The respecification shares its behaviour with the same operation used outside owner messages; changing how that operation treats a task in progress could requeue or restart the running task and break the continuation rule.
- The requirements rewrite happens while the interrupted work is suspended in the same working area; an operation that captures or reverts the suspended work would disturb the task that must continue.
- The chat agent must resolve the named task from the state it receives; if queued tasks are not visible enough there, it may respecify the wrong task or answer without acting.
- Much of the machinery already exists, so parallel handling could be added instead of closing the gaps, which would weaken or bypass existing checks.
- The real end-to-end verification must stay deterministic; a change to the role instructions or the reported state could make it order-dependent, in which case the binding end-to-end rules require changing the criterion or removing the scenario with recorded justification.
- An earlier recorded decision said the iteration in progress is not interrupted, while later recorded decisions require interruption after one completed step; this specification follows the later step-boundary rule.

## Open Questions

- None.

## Assumptions

- Respecification means recording a task's new requirements without starting, restarting or sending the task back for rework; this task builds on that existing behaviour and completes the branch reached from an owner message.
- Part of the step-boundary suspension, the owner-message path into the engine, the chat agent's ability to run engine operations and one real end-to-end scenario already exist; this task closes the gaps against these requirements rather than duplicating them.
- The current task is the task the engine is executing at the moment the message is taken up; a queued task is one that has not started its work.
- The owner may name a task by its title or by its content; a reference that matches nothing or several tasks is reported rather than guessed.
- The requirements the owner states replace the earlier ones unless the owner asks to keep the rest unchanged.
- The reply the owner sees is the chat agent's own answer built from the report of what the engine actually did.
- The real end-to-end verification is deterministic and does not depend on a live model provider, while the engine, its records and the repository under work are real.
- The earlier recorded owner answers about where an unrelated request goes when a release is current and about the selection agent's ranking criteria concern other routing branches and do not change this branch.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/prompts.md
- docs/daemon-api.md

## Revision History

- 1.0.0 — Initial specification of the task-respecification routing branch for owner messages handled inside the engine.
- 1.1.0 — Grouped requirements and acceptance into five work packages with integer indices and titles, restated requirements, acceptance, constraints, goals and risks as observable behaviour only, and removed implementation detail and check commands.
