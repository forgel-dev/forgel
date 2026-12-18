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
| Created | 2026-12-18T20:03:18+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Owner messages sent while Forgel is working are not handled inside the daemon's own loop: background work never yields at a single-step boundary and the chat agent does not route the message (answer a question, rewrite a task's requirements, replan the active release, record an unrelated request on the roadmap, or start it right away when nothing is running). As a result the owner cannot ask or change anything promptly during active work, and message handling does not follow the decided control flow for agents other than the coding agent.

**Outcome:** The daemon itself handles owner messages that arrive while work is in progress: the agent in the middle of work finishes only the single step it is executing (one act of model reasoning or one action it performs), for every agent and not only the coding agent; background work is suspended; the chat agent handles the message — answering, rewriting a task's requirements, replanning the active release, recording a new request on the roadmap, or starting it immediately when no release is active; and the suspended work then continues from the step it had reached. Several messages are taken up in order, the state of task, release, roadmap and queue is consistent at the interruption point, and the behaviour is demonstrated on the real running product with deterministic outcomes that fail when the behaviour regresses.

## Product Intent

Forgel is an autonomous software studio in which the owner can ask about and act on the running work in real time: the chat agent answers about the roadmap, the active release and the current task, and carries out requested changes while work continues, so the owner never has to wait for a whole unit of work to end.

## User Experience

The owner sends a message from the interactive client while Forgel is busy on a task. Without waiting for the task to finish, the step in progress completes, the chat agent replies or acts on the message, and the work then continues where it left off. A question receives a direct answer about the roadmap, the release, the task and how control moves; a request to change a queued task rewrites it while the current task keeps going; a change to the current release replans only that release; an unrelated request is written to the roadmap while a release runs, or begins being sized and planned immediately when nothing is running.

## Roadmap

—

## Goals

- Owner messages are handled inside the daemon, at a single-step boundary, while work is in progress.
- Every agent's work yields after one step, not only the coding agent's.
- The chat agent answers questions and performs the required routing for a message.
- The interrupted task continues afterwards and is never abandoned or restarted.
- A change to the active release stays confined to that release; an unrelated request waits on the roadmap or starts immediately when nothing is running.
- The behaviour is demonstrated on the real running product with deterministic outcomes that fail on regression.

## Non-Goals

- Moving command-line operations unrelated to owner messages into the daemon's single thread
- Redesigning the client-facing daemon contract, introducing a client library, changing the interactive client or adding a messaging bot
- Removing or replacing the engine's built-in Telegram bot
- Changing how any agent declares or executes actions with the model
- Changing release versioning, publication, or the structure of the roadmap
- Introducing hard limits or retry counters that interrupt the development loop
- Changes in any repository other than the engine

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-107: All user-message handlers live inside the daemon; a user message interrupts any background processing after the completion of one current step — one act of model reasoning or one action performed — for any agent and not only the coding agent: finish one step, not the whole task, then hand control to the chat agent until it finishes handling the message. | Owner message, item 2 |
| — | D-108: The chat agent routes the message — answer a question directly; rewrite a task whose requirements changed (the current task continues afterwards, a queued task stays queued while the current work resumes); replan the release for a change to the current release; for a new request unrelated to the current release, record it on the roadmap when an active release has work in progress, or hand it to sizing and planning immediately when there is no current release. | Owner message, item 2 |
| — | D-061: An owner message is handled in the main loop on the nearest iteration, and the iteration in progress is not interrupted. | Owner message, item 2 of the earlier request on roadmap and real-time interaction, with granularity later narrowed by D-107 |
| — | D-062: The chat agent has access to the roadmap, the current release and its stage, the current task and its stage, and how control moves through the process, and answers any question about them. | Owner message, item 2 of the earlier request |
| — | D-063: The chat agent determines the action a request needs and can call it directly or hand control to another agent. | Owner message, item 2 of the earlier request |
| — | D-064: While work runs, the owner may ask for actions related or unrelated to the current release: add or remove functionality, cancel or change a specific task, add to or correct their own requirements, stop the work on a release, and add to or change plans for later releases. | Owner message, item 2 of the earlier request |
| — | D-065: The chat agent can cancel a task, change a task's requirements, replan a release with new requirements, stop work on a release and update the roadmap; some of this already works and the rest must be added. | Owner message, item 2 of the earlier request |
| — | D-059: The chat agent has access to the roadmap as an operative working tool. | Owner message, item 1 of the earlier request |
| — | D-103: Replanning an existing release is fully confined to that release: no sizing, no change of the roadmap, the product description, other requests' sizing or any other release; the requirements added during the replan belong to the replanned release and enter its plan. | Owner message, requirement 1 of the replanning request |
| — | D-085: No hard limits or retry counters that interrupt the development loop may be introduced. | Owner message: «Никаких жёстких лимитов и счётчиков повторов, прерывающих цикл разработки, не вводить.» |
| — | D-092: Owner decisions D-120..D-127 in FORGEL.md are binding. | Owner message: «The owner decisions D-120..D-127 in FORGEL.md are binding.» |

## Functional Requirements

- **FR-1**: An owner message arriving while the daemon is working is taken up inside the daemon's own loop: the work in progress finishes only the single step it is executing — one act of model reasoning or one action it performs — background work is then suspended, the chat agent handles the message, and background work resumes afterwards.
- **FR-2**: Step-level preemption applies to every agent the daemon runs, not only the coding agent.
- **FR-3**: Work suspended by an owner message is neither abandoned nor restarted: it continues from the step it had reached, with no completed step lost and no step executed twice.
- **FR-4**: All handling of owner messages lives inside the daemon; the command surface only passes an owner message on to the daemon and performs no handling or routing of its own.
- **FR-5**: The chat agent decides what action a message requires and either performs it directly or hands control to the role that owns that action.
- **FR-6**: A message that is a question is answered directly by the chat agent from the current roadmap, the active release and its stage, the current task and its stage, and how control moves through the process, while background work is suspended; work then resumes.
- **FR-7**: A message asking to change a task's requirements rewrites those requirements: a queued task stays queued while the current task resumes, and the current task continues after its own requirements are rewritten.
- **FR-8**: Any other owner-requested action made while work runs — adding or removing functionality, cancelling or changing a specific task, adding to or correcting the owner's own requirements, stopping work on a release, or changing plans for later releases — is carried out by the role that owns it and is never silently dropped.
- **FR-9**: A message asking to change the active release produces a replan confined to that release: the roadmap, the product description, other requests' sizing and other releases stay untouched, and the added requirements enter that release's plan.
- **FR-10**: A new request unrelated to the active release is recorded on the roadmap while an active release has work in progress.
- **FR-11**: When no release is active, a new request is handed immediately to sizing and planning.
- **FR-12**: After the chat agent finishes handling a message, suspended work resumes and continues in its previous order to completion; completed work is never lost and no step runs twice.
- **FR-13**: Only one owner message is handled at a time; messages arriving while one is being handled are taken up in the order received and none is lost or merged.
- **FR-14**: At every point of the interruption the state of the task, the release, the roadmap and the remaining queue is consistent, so no partially applied change appears as finished work.
- **FR-15**: The relation between an owner message and the work in progress is visible while it happens: the owner sees that the message was taken up at a step boundary and that the work was then resumed.

## User Stories

- As the owner, I want a message I send while work is running to be taken up after the current single step, so that I get an answer promptly without losing the task.
- As the owner, I want to ask about the roadmap, the active release, the current task and the process at any moment and get an answer while work is suspended.
- As the owner, I want a request to change a queued task's requirements to rewrite that task while the current task keeps going.
- As the owner, I want a request to change the current release to replan exactly that release and nothing else.
- As the owner, I want an unrelated request to wait on the roadmap while a release runs, or to start right away when nothing is running.
- As the owner, I want any agent's long-running work to yield at a step boundary, not only the coding agent's.
- As the owner, I want to see that my message was taken up and that work was then resumed, so that an interruption during a running task is understandable.

## Acceptance Criteria

- **AC-1**: With the daemon working on a task, a message sent mid-work is taken up after the currently executing single step completes, not after the whole task finishes, and the task then continues.
- **AC-2**: The same interruption behaviour holds for agents other than the coding agent.
- **AC-3**: After the interruption the task continues from the step it had reached; it is neither abandoned nor restarted.
- **AC-4**: An owner message is only passed on by the command surface; all handling and routing happens inside the daemon.
- **AC-5**: A question sent during active work is answered by the chat agent while work is suspended, and the work then resumes.
- **AC-6**: A request to change a queued task's requirements rewrites that task, leaves it queued, and resumes the current task's work.
- **AC-7**: A request to change the current task's requirements rewrites them, and the task then continues.
- **AC-8**: A request made during work to add or remove functionality, cancel or change a task, correct the owner's own requirements or stop work on a release is carried out by the role that owns it and is not dropped.
- **AC-9**: A request to change the current release results in a replan confined to that release; the roadmap, the product description and other releases remain untouched, and the new requirements enter that release's plan.
- **AC-10**: A new unrelated request made during an active release is recorded on the roadmap.
- **AC-11**: A new request made with no release active is handed immediately to sizing and planning.
- **AC-12**: After the reply the suspended work resumes and continues to completion in its previous order; no completed step is lost and no step is repeated.
- **AC-13**: Messages arriving while one message is being handled are taken up in the order received, none lost and none merged.
- **AC-14**: At the interruption point the state of task, release, roadmap and queue is consistent; no partially applied change appears as finished work.
- **AC-15**: On the real running product, with the owner sending messages while a task is being worked on, the step-level interruption and each routing outcome above are observed deterministically, and the behaviour fails the declared end-to-end check when it regresses.

## Work Packages

### 1. Step-level preemption inside the daemon
- An owner message arriving while the daemon is working is taken up inside the daemon's own loop: the work in progress finishes only the single step it is executing — one act of model reasoning or one action it performs — background work is then suspended, the chat agent handles the message, and background work resumes afterwards.
- Step-level preemption applies to every agent the daemon runs, not only the coding agent.
- Work suspended by an owner message is neither abandoned nor restarted: it continues from the step it had reached, with no completed step lost and no step executed twice.
- All handling of owner messages lives inside the daemon; the command surface only passes an owner message on to the daemon and performs no handling or routing of its own.
- With the daemon working on a task, a message sent mid-work is taken up after the currently executing single step completes, not after the whole task finishes, and the task then continues.
- The same interruption behaviour holds for agents other than the coding agent.
- After the interruption the task continues from the step it had reached; it is neither abandoned nor restarted.
- An owner message is only passed on by the command surface; all handling and routing happens inside the daemon.

### 2. Chat-agent routing: questions, requirement changes and other owner actions
- The chat agent decides what action a message requires and either performs it directly or hands control to the role that owns that action.
- A message that is a question is answered directly by the chat agent from the current roadmap, the active release and its stage, the current task and its stage, and how control moves through the process, while background work is suspended; work then resumes.
- A message asking to change a task's requirements rewrites those requirements: a queued task stays queued while the current task resumes, and the current task continues after its own requirements are rewritten.
- Any other owner-requested action made while work runs — adding or removing functionality, cancelling or changing a specific task, adding to or correcting the owner's own requirements, stopping work on a release, or changing plans for later releases — is carried out by the role that owns it and is never silently dropped.
- A question sent during active work is answered by the chat agent while work is suspended, and the work then resumes.
- A request to change a queued task's requirements rewrites that task, leaves it queued, and resumes the current task's work.
- A request to change the current task's requirements rewrites them, and the task then continues.
- A request made during work to add or remove functionality, cancel or change a task, correct the owner's own requirements or stop work on a release is carried out by the role that owns it and is not dropped.

### 3. Release-scoped consequences: confined replan, roadmap recording, immediate start
- A message asking to change the active release produces a replan confined to that release: the roadmap, the product description, other requests' sizing and other releases stay untouched, and the added requirements enter that release's plan.
- A new request unrelated to the active release is recorded on the roadmap while an active release has work in progress.
- When no release is active, a new request is handed immediately to sizing and planning.
- A request to change the current release results in a replan confined to that release; the roadmap, the product description and other releases remain untouched, and the new requirements enter that release's plan.
- A new unrelated request made during an active release is recorded on the roadmap.
- A new request made with no release active is handed immediately to sizing and planning.

### 4. Continuity, ordering and state consistency across an interruption
- After the chat agent finishes handling a message, suspended work resumes and continues in its previous order to completion; completed work is never lost and no step runs twice.
- Only one owner message is handled at a time; messages arriving while one is being handled are taken up in the order received and none is lost or merged.
- At every point of the interruption the state of the task, the release, the roadmap and the remaining queue is consistent, so no partially applied change appears as finished work.
- After the reply the suspended work resumes and continues to completion in its previous order; no completed step is lost and no step is repeated.
- Messages arriving while one message is being handled are taken up in the order received, none lost and none merged.
- At the interruption point the state of task, release, roadmap and queue is consistent; no partially applied change appears as finished work.

### 5. Observable behaviour of an interrupted run on the real product
- The relation between an owner message and the work in progress is visible while it happens: the owner sees that the message was taken up at a step boundary and that the work was then resumed.
- On the real running product, with the owner sending messages while a task is being worked on, the step-level interruption and each routing outcome above are observed deterministically, and the behaviour fails the declared end-to-end check when it regresses.

## End-to-end Scope

—

## Scope Boundaries

- Taking up an owner message inside the daemon while background work runs, with the chat agent answering or acting before work resumes
- Step-level preemption: the working agent finishes exactly one step — one act of model reasoning or one action it performs — before control passes to the chat agent, for every agent and not only the coding agent
- Suspending and resuming background work without abandoning, restarting, repeating or losing a step
- Chat-agent routing of a message: direct question answer, rewrite of a task's requirements (a queued task stays queued, the current task continues), routing of other owner-requested actions to the role that owns them, a change to the active release confined to that release, recording an unrelated request on the roadmap during active release work, immediate sizing and planning when no release is active
- Handling several messages arriving while a message is being handled, in order
- Consistent state of task, release, roadmap and queue at the point of interruption
- Demonstrating the behaviour on the real running product with deterministic outcomes and state reset between scenarios
- Moving command-line operations unrelated to owner messages into the daemon's single thread
- Redesigning the client-facing daemon contract, introducing a client library, changing the interactive client or adding a messaging bot
- Removing or replacing the engine's built-in Telegram bot
- Changing how any agent declares or executes actions with the model
- Changing release versioning, publication, or the structure of the roadmap
- Introducing hard limits or retry counters that interrupt the development loop
- Changes in any repository other than the engine

## Risks

- A single model interaction can itself be long, so an owner message may still wait for the duration of the step in progress before the chat agent takes it; this matches the decision but is visible to the owner.
- An earlier recorded decision describes the iteration in progress as not interrupted, while the later decision narrows the granularity to one step; this specification follows the later, more specific decision, and if the owner meant a larger unit the behaviour would be wrong.
- An agent suspended mid-work may not preserve enough partial state to resume exactly at the completed step; an agent that cannot resume would restart or lose work and violate the no-abandon, no-restart requirement.
- A message-triggered replan while execution is suspended may race with release state in flight; the replan must remain confined to the release and leave other state untouched.
- Messages arriving faster than they are handled could be lost, merged or taken up out of order, or the same step could run twice after resumption.
- A real interactive session with a daemon working on a task is timing-sensitive; a non-deterministic scenario would be rejected by the release audit rather than failing the product.
- Concurrent work on the daemon's command surface and installers touches the same component; this task must stay inside owner-message handling only.

## Open Questions

- None.

## Assumptions

- A single step is one act of model reasoning or one action the agent performs, which is the granularity the owner gave when deciding step-level preemption.
- The daemon already accepts owner messages and runs background work; this task adds in-daemon handling, step-level preemption and chat-agent routing on top of it.
- The chat agent already has access to the roadmap, the active release, the current task and how control moves through the process, and actions to rewrite a task, replan a release, stop a release and update the roadmap exist in part; this task completes the routing behaviour.
- Message arrival can be observed and queued while the work loop is busy, without blocking it.
- The confined replan triggered by a message is the replan already decided for the active release.
- The interactive client benefits without changes, because it only sends messages and displays streamed events and replies.
- The deterministic end-to-end demonstration runs with the scripted model behaviour that the project's declared end-to-end checks already use.
- Display of the taking-up of a message and of the resumption is observational information for the owner and does not change what other recorded client behaviour does.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification for the task 'Handle owner messages inside the daemon main loop'.
- 1.1.0 — grouped requirements and acceptance into work packages of at most four acceptance criteria each and removed technical detail from the behavioural statements.
