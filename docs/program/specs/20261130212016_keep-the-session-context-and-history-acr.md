# Task Spec: Keep the session context and history across restarts

## Document Information

| Field | Value |
|-------|-------|
| Feature | Keep the session context and history across restarts |
| Project | — |
| Task | `20261130212016_keep-the-session-context-and-history-acr` |
| Plan | `20261130205813_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-30T21:20:16+00:00 |
| Source | Plan `20261130205813_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The interactive client keeps the whole conversation only while it runs, so when the owner closes it the dialogue, the actions that were shown and the decisions that were taken are gone. The next start begins an empty conversation, and the owner has to reconstruct what was already discussed. Without a dialogue that survives a restart the session is interactive only within one run, and it cannot be the continuous working environment the owner asked for.

**Outcome:** A conversation is kept locally as it happens and belongs to the project directory it was held in. Starting the client again in that directory shows the earlier dialogue before the owner types anything, every kept turn is reachable by scrolling, a message sent after the restart is appended to that same conversation, and the owner's new wording reaches the engine unaltered. A conversation interrupted by closing the client reads as unfinished rather than as an answer still being produced, and a conversation that cannot be kept, read or understood never blocks the session from starting.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, functionally comparable to Claude Code by the 20/80 principle — the key requirement every previous iteration failed to meet. A working environment keeps its conversation: the owner returns to the same dialogue with its answers, actions, diffs and decisions, and continues in it instead of starting over. The engine and the client stay one installed pair; only the client changes.

## User Experience

The owner works in one project directory over several days. On the next start the terminal shows the conversation as it was left: the requests, the answers as marked-up text, the actions with their targets and results, the diffs and the decisions. The owner scrolls back to re-read an earlier exchange, returns to the live end and sends the next message; the answer appears inside the same conversation. If a run was closed before an answer finished, that request is visible with an explicit statement that no completed answer exists, so nothing looks like it is still working. If the conversation could not be kept, the session still works and says that the dialogue will not be restored next time, together with what the owner can do about it.

## Roadmap

—

## Goals

- A conversation is kept locally as it happens and belongs to the project directory it was held in.
- Starting the client in the same project directory resumes the conversation and shows the earlier turns before the owner types.
- The whole kept dialogue, including turns from before the restart, is reachable by scrolling, and the input line stays usable throughout.
- A message sent after a restart continues the same conversation and its answer appears in it.
- The engine receives only the owner's new message, exactly as written, when a conversation is resumed.
- The project the owner selected survives the restart.
- A conversation cut short by closing the client reads as unfinished, never as still working.
- A conversation that cannot be kept, read or understood never blocks the session from starting and is reported with a next action.

## Non-Goals

- No editing, branching, forking, renaming or per-conversation deletion of a kept dialogue.
- No search inside the kept dialogue.
- No export, import or published format for a kept dialogue; it is the client's own display record and nothing else reads it.
- No synchronisation between machines, no shared or team history, and no part of the dialogue sent anywhere beyond the owner's ordinary request.
- No summary or compaction of an old dialogue, and no automatic trimming of it.
- No change to how the engine keeps its own project state or its own behaviour.
- No history browser beyond scrolling back and continuing the conversation.
- No change to the client's non-interactive behaviour.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-002: the client is a thin surface over the engine's parameterized commands; it does not call the model, read project files or run checks itself, and model access, the sandbox, independent quality checking, review and release approval stay in the engine. | User decision log, D-002 (2026-11-16 18:31) |
| — | D-004: the client's working name is Forgel Code; it is a Python client, follows a Pareto 20/80 scope and imports nothing from the engine. | User decision log, D-004 (2026-11-16 18:34) |
| — | D-007: the single free-text engine entry point is the engine's own free-text command; every client-facing operation is a parameterized command with an optional single machine-readable answer, and the active project is an engine-side session whose default key is local. | User decision log, D-007 (2026-11-16 18:34) |
| — | Claude Code-level functionality is the key requirement and every previous iteration failed it by shipping a different product; a continuous dialogue with visible actions, diffs, markdown answers and kept context is the accepted definition of the product, not a minimal console. | Owner statement in the conversation, 2026-11-30 |

## Functional Requirements

- **FR-1**: {'index': 0, 'text': "While the session runs, the conversation is kept locally on the owner's machine: every request the owner sends, every answer as it is finally shown, every action shown with its target and its result, every diff shown and every decision the owner makes in the session. Transient progress such as a spinner or a half-written line is not kept; a finished answer is kept once."}
- **FR-2**: {'index': 1, 'text': 'When the client is started again in the project directory where a conversation was held, that conversation is resumed and its kept turns are shown in the order they happened, before the owner types anything.'}
- **FR-3**: {'index': 2, 'text': "A conversation belongs to the project directory it was held in; starting the client in a different directory does not show another directory's conversation."}
- **FR-4**: {'index': 3, 'text': 'Every kept turn is reachable by scrolling back to the first turn of the conversation, including turns produced before the client was restarted; a later turn never overwrites or drops an earlier one.'}
- **FR-5**: {'index': 4, 'text': 'Scrolling through the kept dialogue does not take the session away from the owner: the turns being scrolled to are shown, the input line stays usable, and sending a message returns the view to the live end where the new turn appears.'}
- **FR-6**: {'index': 5, 'text': 'A conversation of many hundreds of turns stays fully scrollable and the session stays usable; no kept turn is silently shortened and the session never refuses to open because the dialogue is long.'}
- **FR-7**: {'index': 6, 'text': 'A message sent after a restart is appended to the resumed conversation and its answer is shown in that conversation, so the dialogue reads as one continuous session rather than as a new one.'}
- **FR-8**: {'index': 7, 'text': 'Resuming a conversation sends nothing back to the engine: the message the owner writes after the restart reaches the engine exactly as written and unaltered, and earlier turns are not repeated to it.'}
- **FR-9**: {'index': 8, 'text': 'The project the owner had selected in the session survives the restart, so the resumed conversation continues the work on that project rather than on whatever project the engine happens to have active.'}
- **FR-10**: {'index': 9, 'text': 'A request for which no answer was completed when the client was closed is resumed as an unfinished turn: the request is shown and the conversation states that no completed answer exists, never that an answer is still being produced.'}
- **FR-11**: {'index': 10, 'text': 'When the conversation cannot be kept, the session stays open and keeps working, the answer is shown as usual, and the session states that this dialogue will not be restored next time together with what the owner can do about it.'}
- **FR-12**: {'index': 11, 'text': 'When a kept conversation cannot be read or its content is damaged, the client still opens a working session, states what happened, and continues with an empty dialogue instead of ending or refusing to start.'}
- **FR-13**: {'index': 12, 'text': 'A conversation kept by an earlier version of the client is either resumed as a conversation or treated as unreadable in the sense of requirement 11; it never produces a broken or half-loaded session.'}

## User Stories

- As the owner, I want to close the client and come back later to the same conversation so that I do not have to reconstruct what was already discussed.
- As the owner, I want to scroll back through the kept dialogue so that I can re-read an earlier answer, action or diff before deciding what to ask next.
- As the owner, I want a message sent after a restart to continue the same conversation so that the work reads as one session rather than a series of disconnected ones.
- As the owner, I want a run that was closed mid-answer to say so when I return so that I do not mistake an unfinished answer for one still being produced.
- As the owner, I want a conversation that cannot be kept or read to be reported instead of blocking me so that I can keep working and know what will be lost.

## Acceptance Criteria

- **AC-1**: {'index': 0, 'criterion': 'After a session in which the owner sent at least one request, received an answer and saw at least one action with its target and result, closing the client and starting it again in the same project directory shows those turns in their original order, with the answer still reading as marked-up text and the action still shown with its target and result.'}
- **AC-2**: {'index': 1, 'criterion': 'Starting the client in a project directory that had no conversation shows an empty dialogue, not the turns of a conversation held in another directory.'}
- **AC-3**: {'index': 2, 'criterion': 'In a resumed session whose dialogue is longer than one screen, scrolling back reaches the first turn of the conversation held before the restart, and every turn in between can be read in its original order.'}
- **AC-4**: {'index': 3, 'criterion': 'While the owner is scrolled back in a live session the input line still accepts a message, and sending it returns the view to the live end where the new turn is visible.'}
- **AC-5**: {'index': 4, 'criterion': 'A resumed conversation of several hundred turns opens and stays usable, and scrolling reaches its very first turn with no turn missing, repeated or shortened.'}
- **AC-6**: {'index': 5, 'criterion': 'After a restart a newly sent message is shown after the kept turns and its answer appears in the same conversation, which reads as one continuous session.'}
- **AC-7**: {'index': 6, 'criterion': "During the request that follows a restart the engine is asked only for the owner's new message, exactly as typed; no earlier turn is sent again and the new message is unaltered by the resumed dialogue."}
- **AC-8**: {'index': 7, 'criterion': 'After a restart the session continues on the project the owner had selected before it, not on a different project the engine happens to have active.'}
- **AC-9**: {'index': 8, 'criterion': 'A conversation closed while one of its requests had no completed answer reopens showing that request together with an explicit statement that no completed answer exists, and nothing in the dialogue presents it as still working.'}
- **AC-10**: {'index': 9, 'criterion': 'When the conversation cannot be kept, the session stays open, the answer is still shown, and the session states that the dialogue will not be restored next time together with what the owner can do about it.'}
- **AC-11**: {'index': 10, 'criterion': 'When a kept conversation cannot be read or is damaged, the client opens a working session, states what happened, and accepts a new message with an empty dialogue.'}

## Work Packages

### 1. A conversation that survives a restart
- {'index': 0, 'text': "While the session runs, the conversation is kept locally on the owner's machine: every request the owner sends, every answer as it is finally shown, every action shown with its target and its result, every diff shown and every decision the owner makes in the session. Transient progress such as a spinner or a half-written line is not kept; a finished answer is kept once."}
- {'index': 1, 'text': 'When the client is started again in the project directory where a conversation was held, that conversation is resumed and its kept turns are shown in the order they happened, before the owner types anything.'}
- {'index': 2, 'text': "A conversation belongs to the project directory it was held in; starting the client in a different directory does not show another directory's conversation."}
- {'index': 0, 'criterion': 'After a session in which the owner sent at least one request, received an answer and saw at least one action with its target and result, closing the client and starting it again in the same project directory shows those turns in their original order, with the answer still reading as marked-up text and the action still shown with its target and result.'}
- {'index': 1, 'criterion': 'Starting the client in a project directory that had no conversation shows an empty dialogue, not the turns of a conversation held in another directory.'}

### 2. Scrollback through the kept dialogue
- {'index': 3, 'text': 'Every kept turn is reachable by scrolling back to the first turn of the conversation, including turns produced before the client was restarted; a later turn never overwrites or drops an earlier one.'}
- {'index': 4, 'text': 'Scrolling through the kept dialogue does not take the session away from the owner: the turns being scrolled to are shown, the input line stays usable, and sending a message returns the view to the live end where the new turn appears.'}
- {'index': 5, 'text': 'A conversation of many hundreds of turns stays fully scrollable and the session stays usable; no kept turn is silently shortened and the session never refuses to open because the dialogue is long.'}
- {'index': 2, 'criterion': 'In a resumed session whose dialogue is longer than one screen, scrolling back reaches the first turn of the conversation held before the restart, and every turn in between can be read in its original order.'}
- {'index': 3, 'criterion': 'While the owner is scrolled back in a live session the input line still accepts a message, and sending it returns the view to the live end where the new turn is visible.'}
- {'index': 4, 'criterion': 'A resumed conversation of several hundred turns opens and stays usable, and scrolling reaches its very first turn with no turn missing, repeated or shortened.'}

### 3. Continuing in the same conversation
- {'index': 6, 'text': 'A message sent after a restart is appended to the resumed conversation and its answer is shown in that conversation, so the dialogue reads as one continuous session rather than as a new one.'}
- {'index': 7, 'text': 'Resuming a conversation sends nothing back to the engine: the message the owner writes after the restart reaches the engine exactly as written and unaltered, and earlier turns are not repeated to it.'}
- {'index': 8, 'text': 'The project the owner had selected in the session survives the restart, so the resumed conversation continues the work on that project rather than on whatever project the engine happens to have active.'}
- {'index': 5, 'criterion': 'After a restart a newly sent message is shown after the kept turns and its answer appears in the same conversation, which reads as one continuous session.'}
- {'index': 6, 'criterion': "During the request that follows a restart the engine is asked only for the owner's new message, exactly as typed; no earlier turn is sent again and the new message is unaltered by the resumed dialogue."}
- {'index': 7, 'criterion': 'After a restart the session continues on the project the owner had selected before it, not on a different project the engine happens to have active.'}

### 4. Unfinished, unwritable and unreadable conversations
- {'index': 9, 'text': 'A request for which no answer was completed when the client was closed is resumed as an unfinished turn: the request is shown and the conversation states that no completed answer exists, never that an answer is still being produced.'}
- {'index': 10, 'text': 'When the conversation cannot be kept, the session stays open and keeps working, the answer is shown as usual, and the session states that this dialogue will not be restored next time together with what the owner can do about it.'}
- {'index': 11, 'text': 'When a kept conversation cannot be read or its content is damaged, the client still opens a working session, states what happened, and continues with an empty dialogue instead of ending or refusing to start.'}
- {'index': 12, 'text': 'A conversation kept by an earlier version of the client is either resumed as a conversation or treated as unreadable in the sense of requirement 11; it never produces a broken or half-loaded session.'}
- {'index': 8, 'criterion': 'A conversation closed while one of its requests had no completed answer reopens showing that request together with an explicit statement that no completed answer exists, and nothing in the dialogue presents it as still working.'}
- {'index': 9, 'criterion': 'When the conversation cannot be kept, the session stays open, the answer is still shown, and the session states that the dialogue will not be restored next time together with what the owner can do about it.'}
- {'index': 10, 'criterion': 'When a kept conversation cannot be read or is damaged, the client opens a working session, states what happened, and accepts a new message with an empty dialogue.'}

## Scope Boundaries

- Keeping the conversation locally while the session runs: owner requests, answers as finally shown, every action shown with its target and result, every diff shown, and every decision the owner makes.
- Resuming the conversation held in the same project directory when the client is started again, with the kept turns shown in their original order.
- Keeping separate conversations for separate project directories.
- Scrolling back through the whole kept dialogue, including turns from before the restart, and returning to the live end.
- Continuing a resumed conversation with a new message whose answer is appended to the same dialogue.
- Continuing on the project the owner had selected before the restart.
- Leaving the exchange with the engine unchanged while resuming: only the owner's new request is sent, exactly as written.
- Reporting the state of an answer that was cut short by the client being closed.
- Behaving safely when the conversation cannot be kept, read or understood.
- No editing, branching, forking, renaming or per-conversation deletion of a kept dialogue.
- No search inside the kept dialogue.
- No export, import or published format for a kept dialogue; it is the client's own display record and nothing else reads it.
- No synchronisation between machines, no shared or team history, and no part of the dialogue sent anywhere beyond the owner's ordinary request.
- No summary or compaction of an old dialogue, and no automatic trimming of it.
- No change to how the engine keeps its own project state or its own behaviour.
- No history browser beyond scrolling back and continuing the conversation.
- No change to the client's non-interactive behaviour.

## Risks

- The shown conversation can be continuous while what the agent itself remembers is not, because carrying a conversation inside the engine across a client restart is outside this repository; 'continued in the same conversation' may be met only on the client's side.
- A conversation tied to one project directory can look lost when the owner starts the client from a different sub-directory of the same project.
- Keeping every request, answer and diff puts what the owner typed and what the agent answered on the machine's disk, which matters on a shared machine.
- Keeping a dialogue in full lets it grow without bound, which can slow the start of a session and grow the local record indefinitely.
- A change of how the dialogue is kept between client versions can strand older dialogues; the fallback keeps that from breaking the session but not from losing the old dialogue.
- Sending only the new message while showing restored turns can be read as contradicting 'continuing in the same conversation'; the boundary must be stated where the owner can see it.

## Open Questions

- Whether the engine itself keeps its conversational context across a client restart cannot be settled inside this repository; the engine's own published description of how a session's context is held must be researched before continuity can be promised beyond the dialogue the client shows.

## Assumptions

- The conversation held in a project directory is resumed automatically when the client is started there; no chooser or extra step is needed, because one working directory means one continuous conversation.
- The dialogue is kept in full, without automatic trimming, summarising or ageing out.
- Only finished content is kept: the completed answer, each shown action with its result, each diff and each decision; partial rendering and transient progress stay display-only.
- A resumed conversation shows its kept turns the way they were shown when produced, so a kept answer still reads as marked-up text and a kept action still shows its target and result.
- The restart that matters is a normal restart of the client on the same machine and owner account; carrying a dialogue to another machine is out of scope.
- Similarity to Claude Code means the behaviour described here, not a pixel-identical reproduction of another product's screen.

## Related Documents

- docs/engine-contract.md
- FORGEL.md
- AGENTS.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — 2026-11-30 — Initial specification for keeping the session context and history across restarts.
- 1.1.0 — 2026-11-30 — Rewritten after review: removed the implementation detail from the constraints, grouped requirements and acceptance into numbered work packages, and dropped automated checks so that every criterion is judged by observation or review.
