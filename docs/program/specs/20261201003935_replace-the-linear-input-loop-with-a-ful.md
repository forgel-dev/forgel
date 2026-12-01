# Task Spec: Replace the linear input loop with a full-screen session

## Document Information

| Field | Value |
|-------|-------|
| Feature | Replace the linear input loop with a full-screen session |
| Project | — |
| Task | `20261201003935_replace-the-linear-input-loop-with-a-ful` |
| Plan | `20261201001510_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T00:39:35+00:00 |
| Source | Plan `20261201001510_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The interactive client today is one linear stream: the owner types a line, the client prints the answer once it is complete, ordinary keys carry no meaning, nothing can be edited or recalled, and a long or multi-line message cannot be composed at all. The owner has rejected that product shape and demands an interactive agent environment on the level of Claude Code. That environment needs a foundation first: a session that owns the whole screen and the whole keyboard, before anything else can be drawn into it.

**Outcome:** Starting the client puts the owner into one continuous full-screen session in which the conversation, the current activity, the work state and an input line are visible at once and never disturb each other. The conversation scrolls without disturbing typed text. Input is edited at the cursor, moved and deleted by character, word and line, and earlier messages are recalled from input history. Messages may span several lines, a large pasted block is kept whole, and the request reaches the agent exactly as composed. While the agent works the session stays responsive and keeps what the owner types. A refused request or an unreachable agent leaves the session open with an explanation and the message intact. Leaving the session restores the terminal to normal.

## Product Intent

The client must be a real interactive agent environment over the engine, comparable to Claude Code by the 20/80 principle — the key requirement that every previous iteration failed by shipping a different product, a linear ask-answer console utility.

## User Experience

The owner runs the client and works in one continuous session. The screen belongs to the client: past exchanges, what the agent is doing, the current work state and an input line with the cursor are in view together. The owner edits input like in a real application — moving the cursor, deleting and inserting mid-text, jumping by words, recalling earlier messages, composing several lines, pasting a large block without loss and with no cap on how long a request can be. While the agent works, the input line and the conversation stay usable and nothing typed is lost. If something fails, the session stays open, says what happened and what can be done next, and the message is still there to correct and send again. Leaving the session puts the terminal back to normal.

## Roadmap

—

## Goals

- Replace the single linear prompt-and-print loop with one continuous session that composes the screen itself.
- Keep the conversation, the current activity, the work state and the input line visible at once as separate regions that never overwrite each other, with scrolling through the conversation.
- Give input genuine keyboard handling: insertion at the cursor, cursor movement, character and word editing, line and word movement, and input history.
- Accept multi-line messages and pasted blocks of several thousand characters with no length cap, and deliver the composed message unchanged.
- Keep the session alive, responsive and in the owner's language, and restore the terminal on exit.
- Provide the foundation the remaining client tasks of this release draw into.

## Non-Goals

- Rendering the answer while it is produced, and interrupting it — a later task of the same release
- Displaying markdown (headings, lists, emphasis, code, tables, quotes) — a later task of the same release
- Showing each agent action with its target and its result — a later task of the same release
- Showing file changes as differences and confirming or rejecting them inside the session — a later task of the same release
- Saving the conversation and continuing it after a restart — a later task of the same release
- Any change to the engine's published behaviour
- Changing behaviour the owner relies on outside the interactive session
- Calling the model, reading project files or running checks from the client
- Windows terminal environments
- A pixel-identical reproduction of another product's screen

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The interactive client moves to a separate public repository in the same organization as the engine. | D-001, D-005 |
| — | The client is a thin UI over the engine's parameterized operations; it does not call the model, read project files or run checks itself. Model access, the sandbox, independent verification, review and release approval stay in the engine. | D-002 |
| — | The base parameterized interface stays in the engine; the separate client replaces the interactive chat mode. | D-003 |
| — | The client's working name is Forgel Code; it follows a Pareto 20/80 scope and depends on nothing from the engine's internals. | D-004 |
| — | Work proceeds in order: machine-readable engine operations first, then the client and the console move, then removal of the replaced chat mode from the engine. | D-006 |
| — | The single free-text entrance to the engine is one designated free-text operation; the active project is an engine-side session with a default local key, and each client-facing operation answers with at most one machine-readable object. | D-007 |
| — | The engine may be changed in this release where the requested behaviour requires it; the earlier contradiction between an unchanged engine and the requested behaviour is resolved in favour of the requested behaviour. | Owner in conversation: "Да можешь менять движок в этом релизе если это требуется" |

## Functional Requirements

- **FR-1**: Starting the interactive session takes over the whole terminal screen instead of printing line by line, and from then on the session composes the screen itself.
- **FR-2**: The screen shows four distinct regions at once: the conversation with past exchanges, the current activity, the work-state indication, and the input line with the cursor.
- **FR-3**: No region overwrites another: an update in one region never erases, duplicates or corrupts another region's content.
- **FR-4**: Content longer than its region scrolls inside that region, the newest conversation content is visible by default, older content can be reached by scrolling, and the live position can be returned to.
- **FR-5**: Scrolling never loses or alters text already typed into the input line.
- **FR-6**: After the terminal window is resized, all regions remain visible and usable without losing conversation content or typed text.
- **FR-7**: Typed characters are inserted at the cursor position, not only at the end of the text.
- **FR-8**: The cursor moves left and right within the composed message, line start and line end are reachable, and movement by word is supported.
- **FR-9**: Characters before and at the cursor can be deleted, whole words can be deleted, and the rest of the message is left intact.
- **FR-10**: Letters of any alphabet, digits, punctuation and spaces appear in the message exactly as typed.
- **FR-11**: Earlier submitted messages are recalled from input history in reverse order of submission, a recalled message can be edited before it is sent again, and moving forward through history restores the message that was being composed.
- **FR-12**: A line break is inserted into the message without submitting it, and submitting sends the whole composed message as one request.
- **FR-13**: There is no cap on the length of a message; a pasted block of several thousand characters is accepted in full.
- **FR-14**: A line break inside a pasted block becomes part of the message instead of submitting it.
- **FR-15**: The message the agent receives is exactly the composed text: no trimming of leading or trailing whitespace and blank lines, no re-wrapping, no character substitution, no shortening.
- **FR-16**: A message taller or longer than the input region shows a visible portion with the cursor always visible, and the whole message can be traversed and edited.
- **FR-17**: The session continuously indicates the current work state — waiting for the owner, working on a request, waiting for the owner's decision — and the indication follows the actual state.
- **FR-18**: While a request is being worked on the session stays responsive: text typed into the input line is preserved unchanged and not duplicated when the work finishes, and the conversation can be scrolled.
- **FR-19**: A refused or failed request, or an unreachable agent, does not end the session: it stays open, states what happened and what the owner can do next, keeps the refused message available for correction, and accepts a new request without a restart.
- **FR-20**: Ending the session restores the terminal window to its normal state, with the previous screen content and the normal cursor back and subsequent typing echoed normally.
- **FR-21**: The session's own messages — state notices, failure and refusal notices, hints about what to do next — are worded in the owner's language, while the owner's request is passed on exactly as composed.

## User Stories

- As the owner, I want the client to take over the whole screen with the conversation, the current activity, the work state and my input line visible together, so that I work inside one continuous session instead of reading printed lines.
- As the owner, I want to edit my message in place with the arrow keys, word and line movement and deletion, so that composing a request feels like using a real application.
- As the owner, I want to recall earlier messages from input history and edit them, so that I do not retype long requests.
- As the owner, I want to compose multi-line messages and paste large blocks with no length cap, so that a long brief reaches the agent whole and unchanged.
- As the owner, I want to scroll the conversation while keeping my typed text, so that I can check earlier answers without losing what I am writing.
- As the owner, I want the session to stay open and tell me what happened when a request fails, so that I can correct the message and send it again without restarting.
- As the owner, I want the terminal back to normal when I leave the session, so that my terminal stays usable.

## Acceptance Criteria

- **AC-1**: In a fresh session the four regions are visible simultaneously and the cursor sits in the input line.
- **AC-2**: With a conversation longer than the visible area, scrolling reaches older content while the text typed in the input line stays intact, and returning to the newest content is possible.
- **AC-3**: During an active session no screen update leaves fragments of a previously longer line, and no region appears twice.
- **AC-4**: After the terminal window is resized every region is still visible and usable, with conversation content and typed text intact.
- **AC-5**: With the cursor placed in the middle of typed text, further typing inserts at the cursor and the surrounding text is unchanged.
- **AC-6**: Character deletion, word deletion, line-start and line-end movement and word jumps act at the cursor position and leave the rest of the message intact.
- **AC-7**: After several messages are submitted, walking back through history recalls them in reverse order of submission, and walking forward restores the message that was being composed.
- **AC-8**: A recalled message can be edited and reaches the agent only after the owner submits it again.
- **AC-9**: A message typed over several lines reaches the agent with its line breaks and is not sent early.
- **AC-10**: A block of several thousand characters pasted in one action appears complete in the input area and reaches the agent in full.
- **AC-11**: Leading and trailing blank lines, spaces, punctuation and characters of any alphabet arrive exactly as composed.
- **AC-12**: While composing a message longer than the input region the cursor stays visible and the whole message can be traversed and edited.
- **AC-13**: The session shows whether it is waiting, working or waiting for a decision, and the indication changes when the state changes.
- **AC-14**: Text typed while the agent is working remains in the input line afterwards, unchanged and not duplicated.
- **AC-15**: After a request is refused or the agent cannot be reached, the session stays open, says what happened and what to do next, the refused message is still available, and a new request can be sent without restarting.
- **AC-16**: After the session ends the terminal window is back to its normal state, including the normal cursor and echoing.
- **AC-17**: The session's own notices are worded in the owner's language while the request text is unchanged (review).

## Work Packages

### 1. Full-screen session and its separate regions
- Starting the interactive session takes over the whole terminal screen instead of printing line by line, and from then on the session composes the screen itself.
- The screen shows four distinct regions at once: the conversation with past exchanges, the current activity, the work-state indication, and the input line with the cursor.
- No region overwrites another: an update in one region never erases, duplicates or corrupts another region's content.
- In a fresh session the four regions are visible simultaneously and the cursor sits in the input line.
- During an active session no screen update leaves fragments of a previously longer line, and no region appears twice.

### 2. Scrolling the conversation and surviving a resize
- Content longer than its region scrolls inside that region, the newest conversation content is visible by default, older content can be reached by scrolling, and the live position can be returned to.
- Scrolling never loses or alters text already typed into the input line.
- After the terminal window is resized, all regions remain visible and usable without losing conversation content or typed text.
- With a conversation longer than the visible area, scrolling reaches older content while the text typed in the input line stays intact, and returning to the newest content is possible.
- After the terminal window is resized every region is still visible and usable, with conversation content and typed text intact.

### 3. Keyboard editing at the cursor
- Typed characters are inserted at the cursor position, not only at the end of the text.
- The cursor moves left and right within the composed message, line start and line end are reachable, and movement by word is supported.
- Characters before and at the cursor can be deleted, whole words can be deleted, and the rest of the message is left intact.
- Letters of any alphabet, digits, punctuation and spaces appear in the message exactly as typed.
- With the cursor placed in the middle of typed text, further typing inserts at the cursor and the surrounding text is unchanged.
- Character deletion, word deletion, line-start and line-end movement and word jumps act at the cursor position and leave the rest of the message intact.

### 4. Input history of the session
- Earlier submitted messages are recalled from input history in reverse order of submission, a recalled message can be edited before it is sent again, and moving forward through history restores the message that was being composed.
- After several messages are submitted, walking back through history recalls them in reverse order of submission, and walking forward restores the message that was being composed.
- A recalled message can be edited and reaches the agent only after the owner submits it again.

### 5. Multi-line and unlimited message composition
- A line break is inserted into the message without submitting it, and submitting sends the whole composed message as one request.
- There is no cap on the length of a message; a pasted block of several thousand characters is accepted in full.
- A line break inside a pasted block becomes part of the message instead of submitting it.
- The message the agent receives is exactly the composed text: no trimming of leading or trailing whitespace and blank lines, no re-wrapping, no character substitution, no shortening.
- A message taller or longer than the input region shows a visible portion with the cursor always visible, and the whole message can be traversed and edited.
- A message typed over several lines reaches the agent with its line breaks and is not sent early.
- A block of several thousand characters pasted in one action appears complete in the input area and reaches the agent in full.
- Leading and trailing blank lines, spaces, punctuation and characters of any alphabet arrive exactly as composed.
- While composing a message longer than the input region the cursor stays visible and the whole message can be traversed and edited.

### 6. Work state and responsiveness during work
- The session continuously indicates the current work state — waiting for the owner, working on a request, waiting for the owner's decision — and the indication follows the actual state.
- While a request is being worked on the session stays responsive: text typed into the input line is preserved unchanged and not duplicated when the work finishes, and the conversation can be scrolled.
- The session shows whether it is waiting, working or waiting for a decision, and the indication changes when the state changes.
- Text typed while the agent is working remains in the input line afterwards, unchanged and not duplicated.

### 7. Resilience, clean exit and the owner's language
- A refused or failed request, or an unreachable agent, does not end the session: it stays open, states what happened and what the owner can do next, keeps the refused message available for correction, and accepts a new request without a restart.
- Ending the session restores the terminal window to its normal state, with the previous screen content and the normal cursor back and subsequent typing echoed normally.
- The session's own messages — state notices, failure and refusal notices, hints about what to do next — are worded in the owner's language, while the owner's request is passed on exactly as composed.
- After a request is refused or the agent cannot be reached, the session stays open, says what happened and what to do next, the refused message is still available, and a new request can be sent without restarting.
- After the session ends the terminal window is back to its normal state, including the normal cursor and echoing.
- The session's own notices are worded in the owner's language while the request text is unchanged (review).

## Scope Boundaries

- Replacing the single prompt-and-print loop with a session that composes the whole screen itself
- A screen with four separate regions: conversation, current activity, work state, input line
- Scrolling through the conversation while the input line keeps its text
- Keyboard-driven input: insertion at the cursor, cursor movement, character and word deletion, line start and end, word jumps
- Input history: recalling earlier messages in reverse order, editing a recalled message, restoring the draft
- Multi-line messages composed before submission
- Pasting large blocks of text with no length cap and no truncation
- Delivering the composed message to the agent exactly as written
- A continuous work-state indication: waiting for the owner, working, waiting for a decision
- Keeping the session open and the input usable when a request is refused or the agent cannot be reached
- Restoring the terminal to its normal state when the session ends
- Re-composing the screen after the terminal window is resized
- Rendering the answer while it is produced, and interrupting it — a later task of the same release
- Displaying markdown (headings, lists, emphasis, code, tables, quotes) — a later task of the same release
- Showing each agent action with its target and its result — a later task of the same release
- Showing file changes as differences and confirming or rejecting them inside the session — a later task of the same release
- Saving the conversation and continuing it after a restart — a later task of the same release
- Any change to the engine's published behaviour
- Changing behaviour the owner relies on outside the interactive session
- Calling the model, reading project files or running checks from the client
- Windows terminal environments
- A pixel-identical reproduction of another product's screen

## Risks

- Previous iterations shipped a console wrapper while the owner asked for a Claude Code-level environment; treating this foundation as a cosmetic improvement repeats the same rejection.
- Streaming, markdown, actions, differences and restart persistence are assigned to later tasks of the same release; if any is dropped or re-scoped smaller, the owner again sees less than the requested environment even though this task passes.
- Full-screen control of the terminal is the most environment-sensitive part of the client: unusual terminals, non-standard key presses, unexpected paste behaviour or a lost terminal state on an abrupt exit can make the session unusable or leave the owner's terminal broken.
- Very long messages, a very long conversation or many updates in one session can degrade responsiveness or corrupt the composition if the regions are not isolated.
- The judgement of whether the result reads like an interactive agent environment is subjective; a session that still reads as one ask-answer flow would be rejected by review even if every technical criterion passes.
- The owner allowed the engine to change in this release where the requested behaviour requires it; if the follow-up engine work is treated as forbidden, the environment cannot be completed and this foundation remains an empty shell.

## Open Questions

- None.

## Assumptions

- The interactive session is what the client starts by default; invoking anything else explicitly keeps its current behaviour.
- Similarity to Claude Code means the behaviour and layout described here, not a pixel-identical reproduction of another product's screen.
- Streaming of the reply, markdown, action display, differences, in-session confirmation and history across restarts belong to the following tasks of the same release; they are sequenced, not excluded, and this foundation must not block them.
- A pasted block is taken as text into the input surface, never interpreted as key presses or as several requests.
- The agent either accepts the request or reports a failure the session can show; staying alive is the session's responsibility.
- The work-state indication distinguishes at least waiting for the owner, working and waiting for a decision; further states may be added later.
- The session uses the whole screen of the terminal window; no separate graphical window is involved.
- History in this task means the input history of the running session; persistence of the conversation across restarts is a later task.

## Related Documents

- docs/engine-contract.md
- README.md
- CHANGELOG.md
- releases/0.3.0/plan.md

## Revision History

- 1.0.0 — initial specification for the foundation task: a full-screen session with real keyboard handling, multi-line unlimited input, input history, separated screen regions, session resilience and clean exit.
- 1.1.0 — requirements and acceptance grouped into cohesive work packages, each covering at most four acceptance criteria.
- 1.2.0 — every work package given an explicit title; implementation references removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
