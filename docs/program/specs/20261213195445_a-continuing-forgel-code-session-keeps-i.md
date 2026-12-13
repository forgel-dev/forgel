# Task Spec: A continuing Forgel Code session keeps its dialogue with the next message

## Document Information

| Field | Value |
|-------|-------|
| Feature | A continuing Forgel Code session keeps its dialogue with the next message |
| Project | — |
| Task | `20261213195445_a-continuing-forgel-code-session-keeps-i` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-13T20:42:39+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A Forgel Code session currently loses the thread of the conversation: the next message is not reliably answered as a continuation of what was already said, and the actions the agent took, the results it received, the decisions recorded on proposed changes and the part of an answer already delivered before an interruption do not travel forward with the dialogue. Nothing of that conversation survives the client being closed, so a restarted session begins from nothing, and an owner message that spans several lines or is very long risks being altered or cut on its way to the work.

**Outcome:** In a continuing Forgel Code session every next message is answered inside the same conversation, with the earlier owner messages, the agent's answers, the actions and their results, the decisions recorded on proposed changes and the delivered part of an interrupted answer all available to that answer; the conversation outlives the client, so a restart in the same working place shows the earlier turns again and answers the next message from them; the owner's text reaches the work unaltered, including text of several lines and text that is very long; and the whole behaviour is shown in a real interactive terminal session against the real engine.

## Product Intent

Forgel Code is the owner's working environment and must behave like one continuous dialogue rather than a series of unrelated prompts: what the owner said, what the agent answered, what it did and what was decided have to stay in play, and a restart or an interruption must not throw them away.

## User Experience

The owner writes a message, gets an answer, writes the next one and the agent answers as a continuation of the same exchange, not as a stranger's first question. The owner can refer back to what was said or done a few messages earlier and is understood. If the owner closes the client and opens it again in the same place, the conversation is still there and the next message continues it. If an answer is interrupted, the part that arrived stays in the conversation and the owner simply writes the next message, which continues from it. Pasting or typing a message of several lines sends nothing until the owner sends it, and nothing of what the owner wrote is lost or trimmed on the way. When the picture the agent answers from had to leave some of the oldest turns out, the owner is told how many.

## Roadmap

—

## Goals

- A continuing session answers every next message inside the same conversation, with the earlier owner messages and agent answers in play.
- What the agent did during an earlier answer, with its results, and what was decided on proposed changes stay part of that conversation.
- The conversation survives the client being closed and reopened in the same working place.
- An interrupted answer keeps its delivered part and the next message continues from it.
- The owner's text reaches the work unaltered, including text of several lines and very long text.
- The whole behaviour is shown in the real terminal in a real interactive session against the real engine.

## Non-Goals

- Starting a later roadmap release automatically, or changing roadmap behaviour in any way
- Changing the engine's own conversation handling, its agents or its process
- Changing the project modes, the command surface, the question rendering, the screen layout, the colours or the terminal redraw behaviour
- Changing the release version or tag policy
- Remembering a conversation across different working places, or sharing one working place's conversation with another
- Adding a conversation search, export or editing facility

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine; it does not call the model, read project files or run checks itself. | User decision log, D-002 |
| — | The single free-text entry point is the engine's own free-text entry; every client-facing operation is a parameterized operation, and the active project is an engine-side session. | User decision log, D-007 |
| — | The agent dialog must show tool calls and actions, diffs, Markdown-highlighted replies, and context/history, and must not be a single-threaded I/O loop. | User decision log, D-011 |
| — | A pasted text with a line break must not send the message; it only fills the input. | User decision log, D-043 |
| — | Real-terminal end-to-end verification remains mandatory and must fail on a regression. | User decision log, D-051 (with D-019 and D-020) |

## Functional Requirements

- **FR-1**: In a continuing session every next message is answered inside the same conversation: the earlier owner messages and the agent's answers are taken into account in the order they happened, and the earlier turns stay in view instead of each message opening a fresh conversation.
- **FR-2**: The actions the agent performed while answering an earlier message, together with their results, remain part of the conversation that the next message is answered from.
- **FR-3**: The decisions taken on proposed changes while answering an earlier message remain part of the conversation that the next message is answered from.
- **FR-4**: The conversation of a working place outlives the client: after the client is stopped and started again in the same working place, the earlier owner messages and agent answers are shown again in their order and the next message is answered from them, including the actions with their results and the decisions recorded on proposed changes.
- **FR-5**: An answer that was interrupted keeps the part already delivered as part of the conversation, is shown as interrupted rather than complete, and the following message continues from that part.
- **FR-6**: The owner's message reaches the work unaltered — wording, order, line breaks and length preserved, a line break inside the text never sending it, and a very long message delivered whole; when the earlier turns cannot all be carried with one message, the message itself is never shortened and the owner is told how many earlier turns were not carried.
- **FR-7**: A real interactive session against the real engine shows the continuing dialogue in the terminal itself: an exchange, the next message answered from it, and a message of several lines arriving whole.

## User Stories

- As the owner, I want the next message of a session to be answered as a continuation of what was already said so that I never have to repeat myself.
- As the owner, I want the agent to remember what it did during an earlier answer and what I decided about a proposed change so that a follow-up question is answered with that in mind.
- As the owner, I want my conversation to be there when I reopen the client in the same place so that an accidental close does not cost me the thread.
- As the owner, I want an interrupted answer to stay in the conversation and the next message to continue from it so that nothing that already arrived is wasted.
- As the owner, I want a long or many-lined message to reach the work exactly as I wrote it so that nothing of my wording is lost or sent before I mean it.

## Acceptance Criteria

- **AC-1**: A second message written in the same session is answered with the earlier question and the earlier answer taken into account, in the order they happened.
- **AC-2**: An action performed while answering an earlier message, with its result, is still part of what the next message is answered from within the same session.
- **AC-3**: A decision recorded on a proposed change while answering an earlier message is still part of what the next message is answered from within the same session.
- **AC-4**: After the client is stopped and started again in the same working place, the earlier owner message and the agent's answer are shown again in their order, and the next message is answered from them.
- **AC-5**: After such a restart, an action performed during an earlier answer, with its result, and the decision recorded on a proposed change are still part of the conversation that the next message is answered from.
- **AC-6**: An answer that was interrupted keeps the part already delivered, is shown as interrupted rather than complete, and the following message continues from that part.
- **AC-7**: A message of several lines is delivered and answered without losing a line, without reordering it, without trimming it, and without a line break inside it sending it.
- **AC-8**: A very long message is delivered whole and answered; when the earlier turns cannot all be carried with it, the message itself is not shortened and the number of earlier turns not carried is stated to the owner.
- **AC-9**: In a real interactive terminal session against the real engine, the continuing dialogue is shown: the first question with its answer, a second question answered with the first exchange in its context, and a message of several lines arriving whole.

## Work Packages

### 1. One conversation inside a session
- In a continuing session every next message is answered inside the same conversation: the earlier owner messages and the agent's answers are taken into account in the order they happened, and the earlier turns stay in view instead of each message opening a fresh conversation.
- The actions the agent performed while answering an earlier message, together with their results, remain part of the conversation that the next message is answered from.
- The decisions taken on proposed changes while answering an earlier message remain part of the conversation that the next message is answered from.
- A second message written in the same session is answered with the earlier question and the earlier answer taken into account, in the order they happened.
- An action performed while answering an earlier message, with its result, is still part of what the next message is answered from within the same session.
- A decision recorded on a proposed change while answering an earlier message is still part of what the next message is answered from within the same session.

### 2. The conversation outlives the client
- The conversation of a working place outlives the client: after the client is stopped and started again in the same working place, the earlier owner messages and agent answers are shown again in their order and the next message is answered from them, including the actions with their results and the decisions recorded on proposed changes.
- After the client is stopped and started again in the same working place, the earlier owner message and the agent's answer are shown again in their order, and the next message is answered from them.
- After such a restart, an action performed during an earlier answer, with its result, and the decision recorded on a proposed change are still part of the conversation that the next message is answered from.

### 3. An interrupted answer is kept and continued
- An answer that was interrupted keeps the part already delivered as part of the conversation, is shown as interrupted rather than complete, and the following message continues from that part.
- An answer that was interrupted keeps the part already delivered, is shown as interrupted rather than complete, and the following message continues from that part.

### 4. The owner's text arrives unaltered
- The owner's message reaches the work unaltered — wording, order, line breaks and length preserved, a line break inside the text never sending it, and a very long message delivered whole; when the earlier turns cannot all be carried with one message, the message itself is never shortened and the owner is told how many earlier turns were not carried.
- A message of several lines is delivered and answered without losing a line, without reordering it, without trimming it, and without a line break inside it sending it.
- A very long message is delivered whole and answered; when the earlier turns cannot all be carried with it, the message itself is not shortened and the number of earlier turns not carried is stated to the owner.

### 5. Shown in a real interactive session
- A real interactive session against the real engine shows the continuing dialogue in the terminal itself: an exchange, the next message answered from it, and a message of several lines arriving whole.
- In a real interactive terminal session against the real engine, the continuing dialogue is shown: the first question with its answer, a second question answered with the first exchange in its context, and a message of several lines arriving whole.

## End-to-end Scope

—

## Scope Boundaries

- The continuing dialogue of one session: earlier owner messages and agent answers taken into account, in order, when the next message is answered
- The actions the agent performed during an earlier answer, with their results, remaining part of the conversation
- The decisions taken on proposed changes during an earlier answer remaining part of the conversation
- The conversation of a working place surviving the client being stopped and started again
- The delivered part of an interrupted answer staying in the conversation and the following message continuing from it
- The owner's text arriving at the work unaltered, including several lines and very long text
- Proof of the continuing dialogue in a real interactive terminal session against the real engine
- Starting a later roadmap release automatically, or changing roadmap behaviour in any way
- Changing the engine's own conversation handling, its agents or its process
- Changing the project modes, the command surface, the question rendering, the screen layout, the colours or the terminal redraw behaviour
- Changing the release version or tag policy
- Remembering a conversation across different working places, or sharing one working place's conversation with another
- Adding a conversation search, export or editing facility

## Risks

- Carrying every earlier turn with every message has a practical limit; if that limit were crossed the next message could not be sent at all, which is why the turns nearest the message are carried and the rest are counted out loud.
- If the earlier turns are carried without stating how many were left out, the owner cannot tell that the agent answered from an incomplete picture.
- A conversation kept without any bound eventually slows the session, while forgetting it too eagerly loses exactly the continuity this work exists for.
- The real interactive proof may not by itself reach the restart of the client or an interrupted answer, so those parts of the behaviour rest on review of the delivered behaviour.
- Masking applied to the shown text could alter the owner's wording if it were applied to what is sent rather than only to what is displayed.
- A conversation cut short by an abrupt end of the client must not corrupt the rest of the dialogue on the next start.
- The client could grow into a second brain with its own memory of the work instead of remaining the thin interface the project decided on.
- A description of the continuing dialogue in user documentation can drift from the delivered behaviour; it is judged by reading, never by an automated check.

## Open Questions

- None.

## Assumptions

- The whole conversation stays in the session and on screen; what travels with one message is the nearest turns, and the count of the ones left out is stated to the owner, so a long conversation never grows into a message that cannot be sent.
- A conversation belongs to the working place it was held in; a client started elsewhere never reads another place's turns and they never take part in its answers.
- A conversation that cannot be kept does not break the running session: the dialogue in the terminal continues, the next message is still answered, and the next start simply has what was kept.
- A turn is kept once it is complete; an answer still arriving is kept when it ends, whether it ended complete, failed or interrupted.
- The engine remains the authority for the stage of the work, the project and the task; the client supplies the earlier turns and shows what the engine reports without altering it.
- The proof in a real interactive session covers the continuation of a dialogue and a many-lined message; the restart and the interrupted answer are judged by review of the delivered behaviour.

## Related Documents

- README.md
- AGENTS.md
- FORGEL.md

## Revision History

- 1.0.0 — initial specification of the continuing dialogue of a Forgel Code session.
- 1.1.0 — requirements and acceptance grouped into five titled work packages; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions; the real interactive proof expressed as observable behaviour.
