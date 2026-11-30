# Task Spec: Interrupt a running turn and hold a message delivered meanwhile

## Document Information

| Field | Value |
|-------|-------|
| Feature | Interrupt a running turn and hold a message delivered meanwhile |
| Project | — |
| Task | `20261130233039_interrupt-a-running-turn-and-hold-a-mess` |
| Plan | `20261130230805_forgel-code-interactive-agent-environmen` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-30T23:30:39+00:00 |
| Source | Plan `20261130230805_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine can currently only produce a turn that runs to its end: nothing can stop an answer that is already being produced, and a message that arrives while an answer is running has no defined fate. Without a decided, observable lifecycle for both moments an interactive client has no contract to drive — it can offer neither a stop nor 'keep typing while the agent works' without risking a lost message. The previous replan stalled exactly on these two behaviours; they are decided here and turned into engine behaviour: an interrupted answer is kept and marked as interrupted, and a message delivered mid-turn is accepted and processed as soon as the current answer ends.

**Outcome:** The engine owns a defined turn lifecycle for a session: a running turn can be stopped on request and ends early rather than complete; the answer produced up to that point stays in the session marked as interrupted; and the ending of a turn is reported so that interrupted, completed and failed are distinguishable. A message delivered while a turn is running is accepted, shown as waiting for that turn, and processed after the turn ends — in both endings — in the order it was delivered, so nothing typed during work is lost. The session's readable state and history show the running turn, the interrupted answer and the waiting message, and the session and the project continue afterwards. The interactive client can build its stop and its keep-typing interaction on this contract with no execution moving out of the engine.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, functionally comparable to Claude Code by the 20/80 principle: the answer is shown while it is produced, the owner can interrupt it, and the owner can keep typing the next message meanwhile without losing it. The engine keeps the model, the sandbox, independent QA, review and release approval; the client stays a thin terminal front-end. This task delivers the engine side of that interaction — the turn lifecycle the client needs before it can be rebuilt around one live screen.

## User Experience

The owner starts a request and, while the agent is answering, decides to stop it. The answer stops growing, what was already written stays in its place and is visibly marked as interrupted, and the owner can send the next message immediately instead of waiting for the answer to finish or for the session to recover. If instead the owner types a new message while the agent is still working, the message is taken and shown as waiting for the current answer; the agent answers it as soon as the current answer ends, whether that answer completed or was interrupted, and in the order the messages were typed. At no point does the owner have to guess whether the partial answer was kept, whether the stop worked, or whether the message typed during work was swallowed. After an interrupt the session keeps working and the project's other queued work moves on.

## Roadmap

—

## Goals

- Give the engine a decided turn lifecycle: a running turn can be stopped and ends early, and the answer produced so far is kept and marked as interrupted.
- Make the ending of a turn observable and unambiguous — completed, interrupted or failed — so the client can react to each without guessing.
- Accept a message delivered while a turn is running and process it after the current turn ends, in both endings and in delivery order, so nothing typed during work is lost.
- Expose the running turn, the interrupted answer, the waiting message and the state of an action caught mid-flight in the session's own readable history, and leave the session and the project able to continue after an interrupt.

## Non-Goals

- Rendering the session, the stop control or the waiting message on a terminal screen — that belongs to the interactive client.
- Presenting a turn's content in order as it is produced; that lands before this task and is not restated here.
- Surviving an engine restart with held messages or a half-written answer; holding is within the running session.
- Rolling back or discarding work a turn already produced or already applied when it is interrupted.
- Changing the engine's non-interactive behaviour or its behaviour for turns that run to completion.
- Moving model access, the sandbox, checks, review or release out of the engine.
- Assigning or publishing a version of any part of the product.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin front-end over the engine's own operations. It does not reach the model, read project files or run checks itself; model access, the sandbox, independent QA, review and release approval stay in the engine. | User decision D-002 (user, 2026-11-16 18:31) |
| — | The engine keeps its non-interactive surface; the separate client replaces the interactive chat mode. | User decision D-003 (user, 2026-11-16 18:31) |
| — | The order of work: engine capabilities a client can drive first, then the client and the console move, then removal of the replaced chat mode from the engine. | User decision D-006 (user accepted the proposal, 2026-11-16 18:34) |
| — | Free text reaches the engine through one dedicated entry, every client-facing operation is parameterized and offers one machine-readable result, and the active project is an engine-side session whose default key is the local one. | User decision D-007 (user accepted the proposal, 2026-11-16 18:34) |
| — | An interrupted answer is kept and marked as interrupted in the session, and a message typed while the agent is working is accepted and processed as soon as the current answer ends, so nothing is lost. | Owner decision recorded in the conversation and carried into this backlog by the milestone plan notes |

## Functional Requirements

- **FR-1**: A turn that is running in a session can be asked to stop from that session; once the request is accepted the turn stops producing further answer content and ends before its normal end.
- **FR-2**: An interrupted turn keeps what it already produced: the partial answer remains at its position in the dialog of the session and is marked as interrupted, so a reader can tell it apart from an answer that ran to completion.
- **FR-3**: The ending reported for a turn is exactly one of completed, interrupted or failed; an interrupted turn is reported as interrupted and never as a failure, and a failed turn is never reported as interrupted.
- **FR-4**: A stop request that arrives after the turn has already ended changes nothing about that turn — the answer stays as it ended — and the request is answered as no longer applicable rather than as an error or as a new turn.
- **FR-5**: A message delivered while a turn is running is accepted rather than rejected or lost, and the session's readable state shows it as waiting for the current turn.
- **FR-6**: A waiting message is not processed while the current turn is still running, and once that turn ends — whether it completed or was interrupted — the held message is taken for processing before any message delivered later.
- **FR-7**: Messages delivered while one turn is running are all kept and processed after that turn ends in the order they were delivered, with none dropped, duplicated or reordered.
- **FR-8**: The session's history shows, in dialog order, the answer of each turn — marked interrupted where it ended early — together with the positions occupied by messages that waited for it, and it says which turn is currently running.
- **FR-9**: An action that the turn had already started when the interrupt was accepted leaves one reported state: the session shows it either as finished or as stopped, never as both, and never reports something as having happened that did not.
- **FR-10**: Interrupting a turn leaves the project able to continue: the session remains usable for a new message and the project's other queued work is not held back by the interrupted turn.

## User Stories

- As the owner of a project, I want to stop an answer that is going the wrong way and keep what was already written, marked as interrupted, so that I can redirect the work without losing the part that was useful.
- As the owner, I want a message I type while the agent is still working to be taken and answered as soon as the current answer ends, so that I never lose a thought or have to retype it.
- As a builder of the interactive client, I want the engine to report unambiguously whether a turn completed, was interrupted or failed, so that the session reacts correctly instead of treating a deliberate stop as an error.
- As the owner, I want to see what was interrupted, what is still waiting to be answered and which turn is running, in the order things happened, so that I can trust the transcript of my session.
- As the owner, I want the session and the project to keep working after I interrupt an answer, so that stopping one answer is never the same as breaking my session.

## Acceptance Criteria

- **AC-1**: With a turn running, a stop request makes the turn end, and the session reports that turn as ended early rather than as complete.
- **AC-2**: The answer content produced before the interrupt is still visible at its place in the session and is marked as interrupted, visibly distinct from a completed answer.
- **AC-3**: A turn that fails alongside an interrupted turn yields three distinguishable endings: the interrupted turn is never reported as failed and the failed turn is never reported as interrupted.
- **AC-4**: A stop request arriving after the turn ended leaves the ended answer unmarked by that late request, and the request is answered as no longer applicable.
- **AC-5**: A message delivered while a turn is running is accepted, appears in the session as waiting for that turn, and produces an answer only after the current turn ends.
- **AC-6**: A message delivered during a turn is answered after that turn ends, both when the turn completed and when it was interrupted.
- **AC-7**: Several messages delivered during one turn are answered in the order they were delivered and none of them is missing.
- **AC-8**: The session shows each turn's answer in dialog order, marked interrupted where it ended early, with the positions of the messages that waited for it, and says which turn is currently running.
- **AC-9**: An action in progress when the interrupt was accepted is reported either as finished or as stopped, never as both.
- **AC-10**: After an interrupted turn the session accepts a new message without being restarted, and the project's other queued work proceeds.

## Work Packages

### 1. Stopping a running turn
- A turn that is running in a session can be asked to stop from that session; once the request is accepted the turn stops producing further answer content and ends before its normal end.
- An interrupted turn keeps what it already produced: the partial answer remains at its position in the dialog of the session and is marked as interrupted, so a reader can tell it apart from an answer that ran to completion.
- The ending reported for a turn is exactly one of completed, interrupted or failed; an interrupted turn is reported as interrupted and never as a failure, and a failed turn is never reported as interrupted.
- A stop request that arrives after the turn has already ended changes nothing about that turn — the answer stays as it ended — and the request is answered as no longer applicable rather than as an error or as a new turn.
- With a turn running, a stop request makes the turn end, and the session reports that turn as ended early rather than as complete.
- The answer content produced before the interrupt is still visible at its place in the session and is marked as interrupted, visibly distinct from a completed answer.
- A turn that fails alongside an interrupted turn yields three distinguishable endings: the interrupted turn is never reported as failed and the failed turn is never reported as interrupted.
- A stop request arriving after the turn ended leaves the ended answer unmarked by that late request, and the request is answered as no longer applicable.

### 2. Messages delivered while a turn is running
- A message delivered while a turn is running is accepted rather than rejected or lost, and the session's readable state shows it as waiting for the current turn.
- A waiting message is not processed while the current turn is still running, and once that turn ends — whether it completed or was interrupted — the held message is taken for processing before any message delivered later.
- Messages delivered while one turn is running are all kept and processed after that turn ends in the order they were delivered, with none dropped, duplicated or reordered.
- A message delivered while a turn is running is accepted, appears in the session as waiting for that turn, and produces an answer only after the current turn ends.
- A message delivered during a turn is answered after that turn ends, both when the turn completed and when it was interrupted.
- Several messages delivered during one turn are answered in the order they were delivered and none of them is missing.

### 3. Readable session state and continuing after an interrupt
- The session's history shows, in dialog order, the answer of each turn — marked interrupted where it ended early — together with the positions occupied by messages that waited for it, and it says which turn is currently running.
- An action that the turn had already started when the interrupt was accepted leaves one reported state: the session shows it either as finished or as stopped, never as both, and never reports something as having happened that did not.
- Interrupting a turn leaves the project able to continue: the session remains usable for a new message and the project's other queued work is not held back by the interrupted turn.
- The session shows each turn's answer in dialog order, marked interrupted where it ended early, with the positions of the messages that waited for it, and says which turn is currently running.
- An action in progress when the interrupt was accepted is reported either as finished or as stopped, never as both.
- After an interrupted turn the session accepts a new message without being restarted, and the project's other queued work proceeds.

## Scope Boundaries

- Stopping a running turn on request from the same session and ending it early.
- Keeping the answer produced before the interrupt in the session and marking it as interrupted.
- Reporting the ending of a turn so that interrupted, completed and failed are distinguishable.
- Accepting a message delivered while a turn is running and holding it as waiting for that turn.
- Processing held messages after the current turn ends, including when it ended by interrupt, in delivery order.
- Making the running turn, the interrupted answer, the waiting message and the state of an action caught mid-flight readable from the session's own state and history.
- Keeping the session usable and the project's other queued work unblocked after an interrupted turn.
- Rendering the session, the stop control or the waiting message on a terminal screen — that belongs to the interactive client.
- Presenting a turn's content in order as it is produced; that lands before this task and is not restated here.
- Surviving an engine restart with held messages or a half-written answer; holding is within the running session.
- Rolling back or discarding work a turn already produced or already applied when it is interrupted.
- Changing the engine's non-interactive behaviour or its behaviour for turns that run to completion.
- Moving model access, the sandbox, checks, review or release out of the engine.
- Assigning or publishing a version of any part of the product.

## Risks

- If the in-order presentation of a turn's content while it is produced is absent or differs from what this task assumes, the interrupt has nothing coherent to attach to and the lifecycle cannot be observed as specified.
- Reporting an interruption indistinguishably from a failure would make the interactive client treat a deliberate stop as an error, returning the product to the failure handling this milestone replaces.
- Holding a message is easy to build as discarding it or as intertwining it into the running answer; either reading can look acceptable while breaking the decided behaviour, so the judgement must rest on ordering and on the message being answered at all.
- An interrupt accepted in the middle of an action can leave an ambiguous report; if the session states both that the action finished and that it was stopped, the person cannot trust the transcript.
- A turn that is never released from the running state after an interrupt would hold the project's queue back and make the session look frozen.
- Writing any of the interactive client's screen behaviour into this task would make it unsatisfiable in one place and would blur the boundary the recorded decisions fix.

## Open Questions

- None.

## Assumptions

- A session runs at most one turn at a time, so 'the current turn' is unambiguous.
- Interruption is available in any session where a turn is running, including a non-interactive one, and is requested through the engine's own operations rather than by ending the engine.
- Holding a message applies to the running session only; keeping a waiting message or a partial answer across an engine restart is not part of this task.
- Marking a partial answer as interrupted is expressed in the session's own wording in the language of the session, not as a bare status token shown to the person.
- Where a turn had already applied an action before the interrupt, that action is not undone; the session reports it as it stands, consistent with the engine's rule that interruption keeps produced work.
- The in-order presentation of a turn's content while it is produced lands before this task; this task defines the lifecycle and the readable state on top of it and does not restate that presentation.
- The reference product's behaviour for these two moments is stopping a running answer and queuing what was typed while the agent works until the current answer ends; similarity means that behaviour, not an identical screen.

## Related Documents

- docs/engine-behaviour.md
- docs/program/decisions.md
- docs/program/state.md
- PLAN.md
- AGENTS.md
- FORGEL.md

## Revision History

- 1.0.0 — initial specification for the turn-lifecycle task: interrupt with a kept and marked partial answer, and a message delivered during a turn held and processed after it ends.
- 1.1.0 — requirements and acceptance grouped into cohesive work packages within the acceptance limit; process and implementation wording removed.
- 1.2.0 — every work package carries its title, and index lists stay integers; remaining implementation wording removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.3.0 — the remaining implementation-flavoured wording in the risks is restated as product behaviour; unrelated scope unchanged.
