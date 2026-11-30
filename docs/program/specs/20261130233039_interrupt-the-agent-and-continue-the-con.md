# Task Spec: Interrupt the agent and continue the conversation from the keyboard

## Document Information

| Field | Value |
|-------|-------|
| Feature | Interrupt the agent and continue the conversation from the keyboard |
| Project | — |
| Task | `20261130233039_interrupt-the-agent-and-continue-the-con` |
| Plan | `20261130230805_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-30T23:30:39+00:00 |
| Source | Plan `20261130230805_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The interactive client can begin a turn and stream the agent's answer into the session, but the owner has no way to stop an answer that is going the wrong way, and the session still treats the turn as exclusive: while the agent works the owner cannot hand over the next request, so the request is either blocked until the turn ends or lost. Without stopping and without holding, the session still reads as one ask-answer flow from the owner's side, and a correction the owner already knows they want cannot be expressed until the current answer has finished.

**Outcome:** The owner can stop a running answer from the keyboard, the part already shown stays in the session as a clearly marked interrupted turn, and the input surface is usable again immediately after the stop. A message submitted while the agent is working is accepted, stays visible as waiting, and is delivered intact when the current turn ends — after a completed answer or after an interrupted one — so nothing typed during a turn is dropped and the session never refuses input for the duration of a turn.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, functionally comparable to Claude Code by the 20/80 principle: the owner drives one continuous session, sees the answer as it arrives, can interrupt it and refine the request, and keeps working while the agent is busy. The client stays a thin front-end over the engine; the engine remains the owner of the model, sandbox, checks, review and releases.

## User Experience

The owner asks something, watches the answer grow, sees it drifting, stops the answer from the keyboard, and it halts where it is and stays on screen labelled as interrupted. The owner immediately types a correction and sends it; if the agent is still busy, the message appears in the session as waiting and is sent by itself the moment the current answer ends. The dialog stays scrollable and the input line keeps accepting and editing text throughout, so the owner never has to wait for the agent to be free before writing.

## Roadmap

—

## Goals

- The owner can stop a running answer from the keyboard and immediately keep working in the same session.
- The interrupted part of an answer stays in the session, clearly marked as interrupted, readable when scrolled back and after a restart.
- A message submitted while the agent is working is accepted, visibly waits, and is delivered intact when the current turn ends, including when that turn was interrupted.
- Nothing the owner submits during a turn is lost, duplicated or withheld without a stated reason.
- The session never makes the owner wait for a turn to end before they can write, edit or scroll.

## Non-Goals

- Replacing the incremental display of an answer, the screen composition, the keyboard editing layer, the visible action list, the diff view with in-session confirmation, or markdown rendering; those belong to their own tasks.
- Changing anything in the engine repository, its behaviour or its published versions.
- Changing the client's existing non-interactive command surface.
- Editing, reordering, cancelling or selectively resending messages that already wait for delivery.
- Adding a further owner confirmation step for stopping an answer or for a waiting message: both act without another prompt.
- Automated checks that read documentation files.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-001: The interactive client moves to a separate public repository in the same organization as the engine; this task changes only that client repository. | User, 2026-11-16 21:14 (recorded in the project user decision log) |
| — | D-002: The client is a thin UI over the engine's parameterized commands. It does not call the model, read project files or run checks itself. Model access, the sandbox, independent QA, review and release approval stay in the engine. | User, 2026-11-16 18:31 (recorded in the project user decision log) |
| — | D-003 and D-004: The parameterized engine command line stays in the engine, the separate client replaces the interactive chat mode, is named Forgel Code, is installed as a Python client and imports nothing from the engine. | User, 2026-11-16 18:31 and 18:34 (recorded in the project user decision log) |
| — | D-007: Every client-facing operation is a parameterized engine command with an optional single structured answer on the output; the owner's free text enters the engine as one unaltered request. | User, 2026-11-16 18:34 (recorded in the project user decision log) |
| — | An interrupted answer is kept and marked as interrupted in the session, and a message typed while the agent is working is accepted and processed as soon as the current answer ends, so nothing is lost. This is the owner decision the earlier blocked replan waited for and it is binding for this task. | Recorded owner decision carried in the release plan notes for this backlog |
| — | The client must be an interactive agent environment with Claude Code-level functionality by Pareto 20/80 — live non-serial dialog, interrupt, full keyboard input, visible actions and diffs, markdown — and every previous iteration that shipped a linear console wrapper was rejected. | User, 2026-11-30 (recorded request 'Forgel Code: interactive agent environment with Claude Code-level functionality') |

## Functional Requirements

- **FR-1**: R1. With an answer being produced, a keyboard stop from the session halts that answer: no further content of it is added to the session, and the input surface is usable again immediately.
- **FR-2**: R2. The part of the answer already shown at the moment of the stop stays in the session as a turn visibly marked as interrupted and distinguishable from a completed turn.
- **FR-3**: R3. Stopping an answer does not end the session, does not clear text the owner is composing, and does not remove dialog already shown.
- **FR-4**: R4. A message the owner submits while the agent is working is accepted and never discarded; it appears in the session as waiting for delivery, with the owner's text visible unaltered.
- **FR-5**: R5. A waiting message is handed to the engine unaltered as a single request when the current turn ends, after which it is treated as an ordinary submitted request and its waiting indication is cleared.
- **FR-6**: R6. When several messages are submitted while the agent works, they wait and are delivered in the order the owner submitted them, each as one request.
- **FR-7**: R7. A waiting message is delivered after the current turn ends for the ordinary reason and equally after that turn was interrupted, so stopping an answer never silently swallows an already submitted message.
- **FR-8**: R8. During a turn, including after an interrupt and while a message waits, the owner can type, edit, move within and submit text, reach earlier requests, and scroll the dialog; the session never refuses input because the agent is busy.
- **FR-9**: R9. If the current turn ends abnormally, a waiting message is still either delivered or reported in the session as not delivered with a clear reason; it is never dropped silently.
- **FR-10**: R10. Session wording around stopping an answer, an interrupted turn and a waiting message is produced in the owner's language, while the owner's text and the request handed to the engine remain unaltered.

## User Stories

- As the owner, I want to stop an answer that is going the wrong way from the keyboard so that I do not have to wait for it to finish before correcting the agent.
- As the owner, I want the part of the answer already shown to stay on screen as interrupted so that I can still read what the agent produced and refer back to it.
- As the owner, I want to hand over my next message while the agent is busy so that my correction is not lost and starts as soon as the current answer ends.
- As the owner, I want to see my waiting message in the session so that I know it was accepted and has not been swallowed.
- As the owner, I want to keep typing, editing and scrolling during a turn so that the session never feels like a single ask-answer console.

## Acceptance Criteria

- **AC-1**: A1. In a running session the owner starts a request, stops the answer while it is still appearing, and the answer stops growing at that point while the input line accepts and submits new text at once. Check: repository verification gate.
- **AC-2**: A2. After the stop the already shown part of that answer remains present, is labelled as interrupted, remains readable when the owner scrolls back, and is still present after the client is restarted. Check: repository verification gate.
- **AC-3**: A3. Stopping an answer leaves the session open, keeps a half-typed message in the input surface, and leaves the earlier dialog intact. Check: repository verification gate.
- **AC-4**: A4. With an answer in progress the owner submits a message; it is accepted immediately, appears with its text unaltered as waiting, and is delivered by itself when that turn ends, after which its waiting indication is gone. Check: repository verification gate.
- **AC-5**: A5. Two messages submitted while the agent works are delivered in submission order, each as one request, and both reach the engine with their text unchanged. Check: repository verification gate.
- **AC-6**: A6. A message submitted during a turn is delivered when that turn is stopped before the message could be handed over, and the session reports the delivery rather than losing the message. Check: repository verification gate.
- **AC-7**: A7. While the agent works, and while a message waits, the owner can scroll the dialog, edit and submit text, and reach earlier requests, with no interval in which the input line is blocked by the turn. Check: repository verification gate.
- **AC-8**: A8. The session's own wording about stopping an answer, an interrupted turn and a waiting message follows the owner's language, while the owner's submitted text and the request handed to the engine stay unaltered. Check: review.
- **AC-9**: A9. A fresh session reviewed end to end reads as interruptible and non-exclusive — the owner can stop an answer and keep writing without losing anything — rather than as a single ask-answer flow. Check: review.

## Work Packages

### 1. Stopping a running answer and keeping it as an interrupted turn
- R1. With an answer being produced, a keyboard stop from the session halts that answer: no further content of it is added to the session, and the input surface is usable again immediately.
- R2. The part of the answer already shown at the moment of the stop stays in the session as a turn visibly marked as interrupted and distinguishable from a completed turn.
- R3. Stopping an answer does not end the session, does not clear text the owner is composing, and does not remove dialog already shown.
- A1. In a running session the owner starts a request, stops the answer while it is still appearing, and the answer stops growing at that point while the input line accepts and submits new text at once. Check: repository verification gate.
- A2. After the stop the already shown part of that answer remains present, is labelled as interrupted, remains readable when the owner scrolls back, and is still present after the client is restarted. Check: repository verification gate.
- A3. Stopping an answer leaves the session open, keeps a half-typed message in the input surface, and leaves the earlier dialog intact. Check: repository verification gate.

### 2. Accepting a message while the agent works
- R4. A message the owner submits while the agent is working is accepted and never discarded; it appears in the session as waiting for delivery, with the owner's text visible unaltered.
- R5. A waiting message is handed to the engine unaltered as a single request when the current turn ends, after which it is treated as an ordinary submitted request and its waiting indication is cleared.
- R6. When several messages are submitted while the agent works, they wait and are delivered in the order the owner submitted them, each as one request.
- A4. With an answer in progress the owner submits a message; it is accepted immediately, appears with its text unaltered as waiting, and is delivered by itself when that turn ends, after which its waiting indication is gone. Check: repository verification gate.
- A5. Two messages submitted while the agent works are delivered in submission order, each as one request, and both reach the engine with their text unchanged. Check: repository verification gate.

### 3. Delivery of a waiting message when a turn ends, including after a stop and after an abnormal end
- R7. A waiting message is delivered after the current turn ends for the ordinary reason and equally after that turn was interrupted, so stopping an answer never silently swallows an already submitted message.
- R9. If the current turn ends abnormally, a waiting message is still either delivered or reported in the session as not delivered with a clear reason; it is never dropped silently.
- A6. A message submitted during a turn is delivered when that turn is stopped before the message could be handed over, and the session reports the delivery rather than losing the message. Check: repository verification gate.

### 4. Input and dialog stay usable throughout a turn
- R8. During a turn, including after an interrupt and while a message waits, the owner can type, edit, move within and submit text, reach earlier requests, and scroll the dialog; the session never refuses input because the agent is busy.
- A7. While the agent works, and while a message waits, the owner can scroll the dialog, edit and submit text, and reach earlier requests, with no interval in which the input line is blocked by the turn. Check: repository verification gate.

### 5. Session wording and the overall read of an interruptible session
- R10. Session wording around stopping an answer, an interrupted turn and a waiting message is produced in the owner's language, while the owner's text and the request handed to the engine remain unaltered.
- A8. The session's own wording about stopping an answer, an interrupted turn and a waiting message follows the owner's language, while the owner's submitted text and the request handed to the engine stay unaltered. Check: review.
- A9. A fresh session reviewed end to end reads as interruptible and non-exclusive — the owner can stop an answer and keep writing without losing anything — rather than as a single ask-answer flow. Check: review.

## Scope Boundaries

- Stopping a running answer from the keyboard from within the session.
- Marking and keeping the interrupted part of that answer as a turn of the session history.
- Accepting a message from the owner while the agent is working instead of blocking or discarding it.
- Showing the accepted message as waiting in the session until it is delivered.
- Delivering the held message, unaltered and once, when the current turn ends, whether it completed or was interrupted.
- Keeping the input surface and dialog scrolling usable during a turn, including after an interrupt.
- Session messages about interrupts and waiting deliveries in the owner's language.
- Replacing the incremental display of an answer, the screen composition, the keyboard editing layer, the visible action list, the diff view with in-session confirmation, or markdown rendering; those belong to their own tasks.
- Changing anything in the engine repository, its behaviour or its published versions.
- Changing the client's existing non-interactive command surface.
- Editing, reordering, cancelling or selectively resending messages that already wait for delivery.
- Adding a further owner confirmation step for stopping an answer or for a waiting message: both act without another prompt.
- Automated checks that read documentation files.

## Risks

- A terminal gives no uniform way to catch a stop gesture while output is being written; if it is caught too late the owner perceives the answer as unstoppable even though the session recovers afterwards.
- If the engine cannot abandon a run in progress, the client can only stop showing that answer; the next request may then arrive behind a run the engine still considers active, making the waiting message appear late.
- Distinguishing a finished turn from an interrupted one is easy to get wrong, and a mistake silently marks completed answers as interrupted or adds late output to a stopped answer.
- A waiting message can be delivered twice if the end of a turn is observed more than once, duplicating work in the engine.
- Storing the interrupted marker may conflict with the shape of conversations saved earlier, leaving older sessions unreadable.
- Wording for the stopped and waiting states is easy to hard-code in one language, contradicting the owner's-language requirement while the request itself must stay untouched.
- Showing a waiting message with the owner's text highlighted or rewritten would break the requirement that the request reaches the engine unaltered.

## Open Questions

- None.

## Assumptions

- The owner stops an answer with a dedicated keyboard gesture available while an answer is being produced; the developer chooses a conventional gesture for the session.
- A waiting message stays waiting until the current turn ends; the owner does not get to edit, reorder or cancel it before delivery in this task.
- An interrupted turn counts as an ended turn for the purpose of delivering what waits next.
- The interrupted turn is stored with its marker in the same saved conversation that already survives a restart, and a conversation saved before this behaviour still opens and simply shows no interrupted turns.
- The client's guarantee after a stop is that no further content of that answer is added and the input surface is free again; whatever the engine does with its own run afterwards is not shown as part of the interrupted turn.
- A message typed and submitted while nothing is running keeps its current behaviour and is not treated as waiting.
- Similarity to the reference product means the behaviour described here, not a copy of another product's key binding or screen.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- docs/engine-contract.md

## Revision History

- 1.0.0 — initial specification of the stopping and waiting behaviour for the client repository.
- 1.1.0 — grouped all requirements and acceptance criteria into five cohesive work packages with at most four acceptance criteria each; removed implementation wording from requirements, acceptance, constraints, goals, user stories, risks and assumptions; added a review check for the wording of stopped and waiting states.
- 1.2.0 — every work package now carries a title; indices are plain integers covering each requirement and acceptance criterion exactly once; no test command or automated check remains.
