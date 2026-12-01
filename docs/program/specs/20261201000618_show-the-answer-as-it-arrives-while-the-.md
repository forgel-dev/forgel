# Task Spec: Show the answer as it arrives while the owner can still type

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show the answer as it arrives while the owner can still type |
| Project | — |
| Task | `20261201000618_show-the-answer-as-it-arrives-while-the-` |
| Plan | `20261130234209_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T00:06:18+00:00 |
| Source | Plan `20261130234209_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The client today answers a submitted message only once the whole answer is finished: the request goes out, the agent works silently, and a single block of text lands at the end. That one-request-one-response flow is what makes the client read as a console wrapper instead of an interactive agent environment, and it holds back every later step of the rebuild, because none of them can be shown while the answer stays invisible until completion.

**Outcome:** A session shows the answer growing in the dialog while it is being produced; the input surface stays usable throughout, a message submitted during an answer is kept and handled right after it, the owner can interrupt a running answer, and an interrupted answer stays in the dialog marked as interrupted with the text received before the interruption. The session never withholds an answer until it is complete and never locks the owner out while the agent works.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, functionally comparable to Claude Code by the 20/80 principle — the key requirement every previous iteration failed by shipping a linear ask-answer console. The owner's statement is explicit: the dialog must not be one serial input-output flow. The engine and the client stay one installed pair; only the client is rebuilt.

## User Experience

The owner sends a phrase and sees the agent's answer appear piece by piece, reading it as it grows and starting the next message without waiting. While the answer runs the owner moves the cursor, edits the line, recalls an earlier message or scrolls back through the dialog, and nothing already typed is lost. If the answer goes the wrong way the owner interrupts it there and then; the interrupted answer stays on screen, visibly marked as interrupted, and the next message is taken immediately. If the owner sent a message while the answer was running, that message is visibly waiting and is handled as soon as the current answer stops. If the agent drops or refuses mid-answer, the session stays open and says what happened instead of ending the flow.

## Roadmap

—

## Goals

- Remove the one-request-one-response flow: the answer is displayed while it is produced.
- Keep the owner unblocked during an answer: typing, editing, history recall, scrolling and submitting the next message.
- Let the owner interrupt a running answer from the session, leaving it in the dialog marked as interrupted.
- Handle a message submitted during an answer right after the current answer, without losing it.
- Keep the session open and honest when the agent is unavailable or refuses mid-answer.

## Non-Goals

- Markdown and code rendering of the answer text (its own later step).
- Displaying the agent's individual actions with their targets and results (its own later step).
- Showing file changes as diffs with in-session confirmation (its own later step).
- Durable dialog history that survives a client restart (its own later step).
- The keyboard and editing capabilities of the input layer themselves (established by the earlier input step; this task only requires that they stay usable during an answer).
- The overall screen composition of separate regions (established by the earlier screen step).
- The engine's behaviour, its version and its release; the engine is treated as published and unchanged.
- The client's existing non-interactive surface, which keeps its current behaviour.
- Model access, sandboxing, independent checks, review and release approval, which remain with the engine.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-002: The client is a thin surface over the engine. It does not call the model, read project files or run checks itself. Model access, the sandbox, independent QA, review and release approval stay in the engine. | User, 2026-11-16 18:31 |
| — | D-003: The base parameterized surface stays in the engine; the separate client replaces the interactive chat mode. | User, 2026-11-16 18:31 |
| — | D-004: The client is named Forgel Code, follows a Pareto 20/80 scope and imports nothing from the engine. | User accepted the proposal, 2026-11-16 18:34 |
| — | D-007: The single free-text engine entry is the one free-text operation; every client-facing operation is parameterized and answers with one structured object. | User accepted the proposal, 2026-11-16 18:34 |

## Functional Requirements

- **FR-1**: A1: When a submitted message receives an answer, the session shows that answer text as it is produced, so text is readable before the answer is complete; an answer is never withheld until it is finished and never appears only as one final block.
- **FR-2**: A2: While an answer is in progress the session's work state indicates that an answer is being produced, and returns to idle when that answer ends or is interrupted.
- **FR-3**: A3: If the agent becomes unavailable or declines the request while an answer is in progress, the session stays open, keeps the text received so far and the text the owner was writing, and states inside the session what happened and what the owner can do next.
- **FR-4**: B1: While an answer is in progress the input surface stays usable: the owner can type, move the cursor inside the text, edit it and recall earlier messages without waiting for the answer to finish and without losing text already written.
- **FR-5**: B2: While an answer is in progress the owner can scroll through the dialog without ending the answer, and returning to the input surface leaves the typed text exactly as the owner left it.
- **FR-6**: B3: A message submitted while an answer is in progress is accepted immediately, kept exactly as written, shown in the session as waiting for its turn, and handled after the current answer ends; no submitted message is dropped, truncated or merged with another.
- **FR-7**: C1: An answer in progress can be interrupted from within the session; after the interruption that answer stops receiving new text promptly and the input surface accepts a new message without further delay.
- **FR-8**: C2: An interrupted answer remains in the dialog marked as interrupted, keeps the text received before the interruption, and is never presented as a complete answer; a message that was waiting behind the interrupted answer is handled next.
- **FR-9**: D1: An answer of any length, and a dialog with many messages, leave the dialog history, the input surface and the work state intact and mutually readable, and the session accepts new messages afterwards.
- **FR-10**: D2: The session's own wording follows the owner's language, while the message the owner submits arrives at the agent unaltered.

## User Stories

- As the owner, I want the agent's answer to appear while it is being produced so that I read it as it grows instead of waiting for a finished block.
- As the owner, I want to keep typing, editing and scrolling while the agent works so that the session is a conversation and not a turn-based prompt.
- As the owner, I want a message I send during an answer to be kept and handled right after it so that I never have to repeat myself.
- As the owner, I want to interrupt an answer that is going the wrong way and see it kept and marked as interrupted so that I can steer without losing the context.
- As the owner, I want the session to stay open and explain itself when the agent drops or refuses so that a connection or agent problem does not end my work.

## Acceptance Criteria

- **AC-1**: In a fresh session a submitted request produces answer text visible in the dialog before the answer is complete, and that text keeps updating until the answer ends.
- **AC-2**: While an answer is being produced the work state shows the answer in progress, and it returns to idle when the answer ends or is interrupted.
- **AC-3**: When the agent stops responding or refuses during an answer, the session stays open, the text already received and the text being typed are still there, and the session states what happened and what to do next.
- **AC-4**: With an answer in progress, typed characters appear in the input surface, the cursor can be moved and text edited, and an earlier message can be recalled, all before the answer ends.
- **AC-5**: The dialog can be scrolled while an answer is streaming, and after returning to the input surface the typed text is unchanged and the input surface accepts input.
- **AC-6**: A message submitted during an answer is shown as waiting, kept with its exact text, and handled after the current answer completes, with nothing of it lost or reordered.
- **AC-7**: An answer in progress can be interrupted from the session, after which no further text of that answer is added and a new message is accepted immediately.
- **AC-8**: An interrupted answer remains visible in the dialog, is distinguishable as interrupted, keeps the text received before the interruption, and is not shown as a complete answer.
- **AC-9**: After a very long streaming answer ends, the dialog history, the input surface and the work state are intact and the session accepts a new message.
- **AC-10**: While an answer streams and after an interruption, the session's own wording follows the owner's language and the message the owner submitted is the one the agent received, unaltered.
- **AC-11**: A session used once, reviewed as a whole, reads as a live exchange with a non-serial dialog — the answer visible while produced and the input surface usable meanwhile — rather than a console wrapper with one ask-answer flow.

## Work Packages

### 1. Live arrival of the answer
- A1: When a submitted message receives an answer, the session shows that answer text as it is produced, so text is readable before the answer is complete; an answer is never withheld until it is finished and never appears only as one final block.
- A2: While an answer is in progress the session's work state indicates that an answer is being produced, and returns to idle when that answer ends or is interrupted.
- A3: If the agent becomes unavailable or declines the request while an answer is in progress, the session stays open, keeps the text received so far and the text the owner was writing, and states inside the session what happened and what the owner can do next.
- In a fresh session a submitted request produces answer text visible in the dialog before the answer is complete, and that text keeps updating until the answer ends.
- While an answer is being produced the work state shows the answer in progress, and it returns to idle when the answer ends or is interrupted.
- When the agent stops responding or refuses during an answer, the session stays open, the text already received and the text being typed are still there, and the session states what happened and what to do next.

### 2. The owner keeps working during an answer
- B1: While an answer is in progress the input surface stays usable: the owner can type, move the cursor inside the text, edit it and recall earlier messages without waiting for the answer to finish and without losing text already written.
- B2: While an answer is in progress the owner can scroll through the dialog without ending the answer, and returning to the input surface leaves the typed text exactly as the owner left it.
- B3: A message submitted while an answer is in progress is accepted immediately, kept exactly as written, shown in the session as waiting for its turn, and handled after the current answer ends; no submitted message is dropped, truncated or merged with another.
- With an answer in progress, typed characters appear in the input surface, the cursor can be moved and text edited, and an earlier message can be recalled, all before the answer ends.
- The dialog can be scrolled while an answer is streaming, and after returning to the input surface the typed text is unchanged and the input surface accepts input.
- A message submitted during an answer is shown as waiting, kept with its exact text, and handled after the current answer completes, with nothing of it lost or reordered.

### 3. Interrupting a running answer
- C1: An answer in progress can be interrupted from within the session; after the interruption that answer stops receiving new text promptly and the input surface accepts a new message without further delay.
- C2: An interrupted answer remains in the dialog marked as interrupted, keeps the text received before the interruption, and is never presented as a complete answer; a message that was waiting behind the interrupted answer is handled next.
- An answer in progress can be interrupted from the session, after which no further text of that answer is added and a new message is accepted immediately.
- An interrupted answer remains visible in the dialog, is distinguishable as interrupted, keeps the text received before the interruption, and is not shown as a complete answer.

### 4. Session integrity and overall impression
- D1: An answer of any length, and a dialog with many messages, leave the dialog history, the input surface and the work state intact and mutually readable, and the session accepts new messages afterwards.
- D2: The session's own wording follows the owner's language, while the message the owner submits arrives at the agent unaltered.
- After a very long streaming answer ends, the dialog history, the input surface and the work state are intact and the session accepts a new message.
- While an answer streams and after an interruption, the session's own wording follows the owner's language and the message the owner submitted is the one the agent received, unaltered.
- A session used once, reviewed as a whole, reads as a live exchange with a non-serial dialog — the answer visible while produced and the input surface usable meanwhile — rather than a console wrapper with one ask-answer flow.

## Scope Boundaries

- Progressive display of an answer inside the session while it is being produced.
- A work state that shows an answer in progress and an idle state when it ends or is interrupted.
- Input surface kept usable during an answer: typing, cursor movement, editing, history recall.
- Scrolling the dialog during an answer without losing typed text.
- A message submitted during an answer: accepted, kept verbatim, shown as waiting, handled after the current answer.
- Interrupting an answer in progress from the session.
- An interrupted answer retained in the dialog, marked as interrupted, not presented as complete.
- Handling of a message that was waiting behind an interrupted answer.
- Session integrity for very long answers and for many messages in one dialog.
- Staying open with an explanation and preserved text when the agent becomes unavailable or refuses mid-answer.
- The session's own wording follows the owner's language while the submitted message arrives unaltered.
- Markdown and code rendering of the answer text (its own later step).
- Displaying the agent's individual actions with their targets and results (its own later step).
- Showing file changes as diffs with in-session confirmation (its own later step).
- Durable dialog history that survives a client restart (its own later step).
- The keyboard and editing capabilities of the input layer themselves (established by the earlier input step; this task only requires that they stay usable during an answer).
- The overall screen composition of separate regions (established by the earlier screen step).
- The engine's behaviour, its version and its release; the engine is treated as published and unchanged.
- The client's existing non-interactive surface, which keeps its current behaviour.
- Model access, sandboxing, independent checks, review and release approval, which remain with the engine.

## Risks

- The reference product Claude Code is named by the owner, but its behaviour was not described in the conversation: how an interruption is triggered, how a waiting message is presented and how an answer in progress is distinguished were decided by this specification and may not match the owner's expectation, risking another rejection of the whole client.
- If the agent reports an answer only after it is finished, progressive display cannot be achieved from the client alone; the client would be forced into a weaker behaviour and the milestone goal would not be met.
- A progressive display produced by splitting an already finished answer would satisfy the letter of a check while reproducing the rejected product; the whole-session review is the safeguard and may still miss it.
- Very fast or very large streams can appear to freeze the input if the screen is refreshed in large blocks, contradicting the requirement that the owner keeps typing while the answer runs.
- Terminals differ in how they report cursor and control keys and how they handle scrolling; behaviour that works in one may not work in another.
- Interrupting may leave the agent's work running while the session stops showing it, so the next answer could be influenced by work the owner believes was cancelled.
- This task touches the same session, screen and input areas as the neighbouring steps of the rebuild, so concurrent edits there could conflict with or duplicate this behaviour.

## Open Questions

- None.

## Assumptions

- An answer interrupted by the owner stays in the session marked as interrupted (recorded assumption in the plan notes).
- A message typed while the agent works is accepted and handled right after the current answer (recorded assumption in the plan notes).
- If the current answer is interrupted while a message is waiting, the waiting message is handled next; the interruption ends only the running answer.
- Interruption is available at any moment during an answer, including while the owner is in the middle of typing, and does not discard the text already typed.
- Similarity to Claude Code means the behaviour described here — a visible progressive answer, non-blocked input, an interruptible answer, a kept waiting message — not a reproduction of another product's exact keys or screen.
- The agent makes its answer available while it is being produced rather than only when it is complete; the session shows what it is given and does not manufacture progress by splitting a finished answer.
- The dialog shown by this task is the live session; persistence across a restart belongs to a later step.
- Answer text is shown as plain characters here; marked-up rendering arrives with its own later step.

## Related Documents

- releases/0.4.0/plan.md

## Revision History

- 1.0.0 — 2026-11-30 — Initial specification for the live-answer step of the Forgel Code rebuild.
- 1.1.0 — 2026-11-30 — Regrouped requirements and acceptance into four work packages of at most four criteria each, and removed implementation-level wording.
- 1.2.0 — 2026-11-30 — Named every work package with an explicit title so the grouping is readable.
