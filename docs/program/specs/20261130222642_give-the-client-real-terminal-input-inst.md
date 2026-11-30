# Task Spec: Give the client real terminal input instead of one prompt per line

## Document Information

| Field | Value |
|-------|-------|
| Feature | Give the client real terminal input instead of one prompt per line |
| Project | — |
| Task | `20261130222642_give-the-client-real-terminal-input-inst` |
| Plan | `20261130220006_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-30T22:26:42+00:00 |
| Source | Plan `20261130220006_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The client accepts a request one line at a time, so the owner's message is a single linear read: nothing typed can be corrected, extended, recalled or pasted safely, and the request is fixed the moment the line ends. That linear input is what makes the current client a console wrapper instead of an interactive terminal agent, and the rest of the interactive environment cannot be built on it.

**Outcome:** Typing in the client is terminal-grade input: the message is composed key by key on a surface where the caret moves anywhere in the text, characters and whole words are edited at the caret, earlier requests are recalled and edited again, the message spans several lines, and a long pasted block lands whole with nothing truncated and nothing read as keystrokes. The composed message reaches the engine exactly as typed, in one piece.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, functionally comparable by the 20/80 principle to the reference terminal agent product the owner named — the key requirement every previous iteration failed by shipping a linear ask-answer console. This task removes the single line-based input path; the engine and the client remain one installed pair and only the client changes.

## User Experience

The owner opens the client and writes the request the way text is written in a terminal application: arrow keys carry the caret through what has already been typed, parts of the text are corrected or removed in the middle without retyping the rest, a word is crossed or deleted in one move, the message continues onto another line, and a long block copied from a file or a page appears in full and intact. A phrase sent earlier is recalled, changed slightly and sent again. The owner later adds to the request while an answer is being produced, and the input surface still accepts it.

## Roadmap

—

## Goals

- The owner composes a message with the caret, editing and history of a real terminal application instead of a single line read.
- A multiline request and a long paste reach the engine complete and unaltered in one piece.
- Earlier requests are recalled, edited and reused inside the same session.
- The key-driven surface is the way a request is written when the client starts interactively, while the non-interactive behaviour stays unchanged.

## Non-Goals

- Displaying the answer incrementally while it is produced, interrupting an answer, and keeping input usable during an answer
- The composed screen with separate regions for dialog, current answer, work state and input, and scrolling through the dialog
- Markdown rendering of replies
- Displaying tool calls and agent actions
- Diffs and in-interface confirmation of file changes
- Persisting the dialog so a restart continues the same context
- Any change to the engine, its behaviour or its version
- Mouse input, line wrapping of the composed text beyond what the terminal does, and pixel-level similarity to another product's screen

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine; it does not call the model, read project files or run checks itself, and model access, the sandbox, QA, review and release approval stay in the engine. | D-002, docs/program/decisions.md, user 2026-11-16 18:31 |
| — | The client's working name is Forgel Code; it follows a Pareto 20/80 scope and imports nothing from the engine. | D-004, docs/program/decisions.md, user 2026-11-16 18:34 |
| — | The single free-text entry point is a free phrase; the owner's text reaches the engine unaltered while the active project is an engine-side session. | D-007, docs/program/decisions.md, user 2026-11-16 18:34 |
| — | The interactive client lives in a separate public repository in the same organization as the engine; only the client is rebuilt and the engine is not re-released without need. | D-001 and D-005, docs/program/decisions.md, user 2026-11-16 21:14 |

## Functional Requirements

- **FR-1**: R1 The session takes the owner's message key by key: every printable character typed appears at the caret instead of being accepted only when a line is finished.
- **FR-2**: R2 The caret moves inside the composed text with the arrow keys and with line-start and line-end keys, including across the boundaries of a multiline message, and typing inserts at the caret rather than at the end of the text.
- **FR-3**: R3 Editing takes effect at the caret: characters are inserted in the middle of existing text, removed backwards and forwards, and removed from the caret to the start or the end of the line.
- **FR-4**: R4 Movement and deletion by word reach the boundaries of adjacent words instead of one character at a time.
- **FR-5**: R5 The message spans several lines: a line break is inserted at the caret without submitting the message, and a multiline message is submitted as one message with its lines in the order they were written.
- **FR-6**: R6 A single request has no length limit: a block of several thousand characters pasted at once is accepted whole, with every character and every line break kept.
- **FR-7**: R7 Pasted content is inserted as literal text at the caret and is never read as keystrokes, however its content looks.
- **FR-8**: R8 Submitting and breaking a line are distinct actions, and submitting sends the whole composed text, multiline included, to the engine unaltered.
- **FR-9**: R9 Requests submitted earlier in the session are reachable from the input surface, and a recalled request is placed in the input for editing and resubmission instead of being sent again by itself.
- **FR-10**: R10 The owner walks backwards and forwards through earlier requests, and walking forward past the most recently submitted one restores the text that was being composed before the history was entered.
- **FR-11**: R11 A redraw of the screen, including after the terminal changes size, keeps the composed text and the caret where they were.
- **FR-12**: R12 A key sequence the terminal delivers in more than one piece is read as the intended key once complete, and a sequence the session does not act on leaves the composed text unchanged.
- **FR-13**: R13 Starting the client interactively offers the key-driven surface as the way a request is written, while the client's existing non-interactive behaviour performs exactly as before.

## User Stories

- As the owner, I want to move the caret back inside what I have written and correct it, so that a long request does not have to be retyped from the start.
- As the owner, I want to recall a request I already sent and change one part of it, so that refining a request costs seconds instead of retyping.
- As the owner, I want to write a request over several lines and paste long blocks whole, so that code, logs and multi-part instructions arrive exactly as I copied them.
- As the owner, I want the message to stay intact while the screen redraws or the terminal changes size, so that I never lose what I was composing.

## Acceptance Criteria

- **AC-1**: A1 Typing a phrase shows it in the input as it is typed, with the caret after the last character.
- **AC-2**: A2 After the caret is moved left, right, to the line start and to the line end, the next typed text appears at the caret rather than at the end of the message.
- **AC-3**: A3 Removing characters in the middle of the text with backward and forward deletion leaves the rest of the text intact and the caret where it was.
- **AC-4**: A4 A whole-word move and a whole-word deletion cross or remove one word in a single action; review judges that the reached boundaries are word boundaries and not single characters.
- **AC-5**: A5 A message of several lines is composed, submitted as one message, and reaches the engine with each line in the order it was written.
- **AC-6**: A6 A block of several thousand characters, line breaks included, is pasted at once, appears in full in the input, and reaches the engine unaltered.
- **AC-7**: A7 Pasted text whose content resembles key sequences appears in the input exactly as pasted and triggers no editing or session action.
- **AC-8**: A8 A line break inside the message does not submit it, and submitting sends the whole composed text as a single request.
- **AC-9**: A9 After several requests have been submitted, walking back through the input shows them in reverse order of submission.
- **AC-10**: A10 A recalled request is edited and submitted again, and the edited text is what reaches the engine.
- **AC-11**: A11 Walking forward past the most recently submitted request restores the text that was being composed before the history was entered.
- **AC-12**: A12 A redraw and a change of terminal size leave the composed text and the caret exactly where they were.
- **AC-13**: A13 A cursor key delivered in two pieces moves the caret once and leaves no stray characters in the composed text.
- **AC-14**: A14 Starting the client interactively presents the key-driven surface as the way a request is written; review judges this from the client's behaviour and from its user documentation, which must describe writing a request key by key and must not describe a request as one prompt per line.

## Work Packages

### 1. Key-driven input with a movable caret and editing at the caret
- R1 The session takes the owner's message key by key: every printable character typed appears at the caret instead of being accepted only when a line is finished.
- R2 The caret moves inside the composed text with the arrow keys and with line-start and line-end keys, including across the boundaries of a multiline message, and typing inserts at the caret rather than at the end of the text.
- R3 Editing takes effect at the caret: characters are inserted in the middle of existing text, removed backwards and forwards, and removed from the caret to the start or the end of the line.
- R4 Movement and deletion by word reach the boundaries of adjacent words instead of one character at a time.
- A1 Typing a phrase shows it in the input as it is typed, with the caret after the last character.
- A2 After the caret is moved left, right, to the line start and to the line end, the next typed text appears at the caret rather than at the end of the message.
- A3 Removing characters in the middle of the text with backward and forward deletion leaves the rest of the text intact and the caret where it was.
- A4 A whole-word move and a whole-word deletion cross or remove one word in a single action; review judges that the reached boundaries are word boundaries and not single characters.

### 2. Multiline requests and whole-block pasting without a length limit
- R5 The message spans several lines: a line break is inserted at the caret without submitting the message, and a multiline message is submitted as one message with its lines in the order they were written.
- R6 A single request has no length limit: a block of several thousand characters pasted at once is accepted whole, with every character and every line break kept.
- R7 Pasted content is inserted as literal text at the caret and is never read as keystrokes, however its content looks.
- R8 Submitting and breaking a line are distinct actions, and submitting sends the whole composed text, multiline included, to the engine unaltered.
- A5 A message of several lines is composed, submitted as one message, and reaches the engine with each line in the order it was written.
- A6 A block of several thousand characters, line breaks included, is pasted at once, appears in full in the input, and reaches the engine unaltered.
- A7 Pasted text whose content resembles key sequences appears in the input exactly as pasted and triggers no editing or session action.
- A8 A line break inside the message does not submit it, and submitting sends the whole composed text as a single request.

### 3. Recall, edit and reuse of earlier requests
- R9 Requests submitted earlier in the session are reachable from the input surface, and a recalled request is placed in the input for editing and resubmission instead of being sent again by itself.
- R10 The owner walks backwards and forwards through earlier requests, and walking forward past the most recently submitted one restores the text that was being composed before the history was entered.
- A9 After several requests have been submitted, walking back through the input shows them in reverse order of submission.
- A10 A recalled request is edited and submitted again, and the edited text is what reaches the engine.
- A11 Walking forward past the most recently submitted request restores the text that was being composed before the history was entered.

### 4. Faithful reading of terminal input, redraw stability and the interactive surface as the default
- R11 A redraw of the screen, including after the terminal changes size, keeps the composed text and the caret where they were.
- R12 A key sequence the terminal delivers in more than one piece is read as the intended key once complete, and a sequence the session does not act on leaves the composed text unchanged.
- R13 Starting the client interactively offers the key-driven surface as the way a request is written, while the client's existing non-interactive behaviour performs exactly as before.
- A12 A redraw and a change of terminal size leave the composed text and the caret exactly where they were.
- A13 A cursor key delivered in two pieces moves the caret once and leaves no stray characters in the composed text.
- A14 Starting the client interactively presents the key-driven surface as the way a request is written; review judges this from the client's behaviour and from its user documentation, which must describe writing a request key by key and must not describe a request as one prompt per line.

## Scope Boundaries

- A key-driven input surface that takes the owner's message key by key instead of one line per prompt
- Caret movement and editing anywhere inside the composed text, including whole-word movement and deletion
- Multiline composition with no limit on the length of a single request
- Whole-block pasting that keeps every character, including line breaks, and is never cut short
- Input history of earlier requests, recallable, editable and reusable
- Correct reading of what the terminal hands over, including a sequence delivered in pieces and a block of pasted text
- The composed text and the caret surviving a redraw of the screen and a change of terminal size
- The key-driven surface being the way a request is written when the client starts interactively, while the client's existing non-interactive behaviour stays as before
- Displaying the answer incrementally while it is produced, interrupting an answer, and keeping input usable during an answer
- The composed screen with separate regions for dialog, current answer, work state and input, and scrolling through the dialog
- Markdown rendering of replies
- Displaying tool calls and agent actions
- Diffs and in-interface confirmation of file changes
- Persisting the dialog so a restart continues the same context
- Any change to the engine, its behaviour or its version
- Mouse input, line wrapping of the composed text beyond what the terminal does, and pixel-level similarity to another product's screen

## Risks

- The reference product the owner named could not be researched while this specification was written, so its exact key map and multiline-entry convention stay unverified and the behaviour here is derived from the owner's description.
- Removing the line-based input alone does not make the session read as an interactive environment until the live-answer and screen-composition parts of the release land, so the milestone goal is not met by this task alone.
- Terminals that do not announce a pasted block can interleave a paste with the terminal's own interpretation of it, so a large paste may arrive in several pieces or with unexpected characters.
- Multi-byte characters and input-method composition can arrive in pieces, and a reader that assumes one piece equals one key can duplicate or drop text.
- An unbounded request can exhaust the session's memory or make it unresponsive, which risks a session that hangs instead of refusing politely.
- One rule for word boundaries may not match the owner's expectation for punctuation, paths or non-Latin scripts.
- A key chosen for history recall or line breaking may collide with a key the session already uses, and one behaviour then silently loses.

## Open Questions

- The reference product the owner named could not be researched while this specification was written, so that product's exact key map for line breaking, history recall and word movement is unknown; the behaviour here is decided from the owner's description and recorded as assumptions rather than left open.

## Assumptions

- Submitting is the plain enter key and a line break is inserted with a modified enter key, so a multiline message can be written without submitting it.
- While the message is one line, the up and down arrows walk the input history; while it has several lines they move the caret, so history stays reachable without a separate key and caret movement is never blocked.
- A request has no length limit other than the memory available to the session, and no truncation is acceptable at any size the terminal can deliver.
- Two identical requests submitted one after the other need not appear as two history entries; the most recent one must at least always be recallable.
- The history lives for the session; keeping it across a restart belongs to the dialog-persistence part of the release.
- A terminal that does not announce a pasted block delivers the paste as ordinary characters, and that path must also accept the whole block.
- Similarity to the reference product means the input behaviour described here, not a copy of another product's key map.

## Related Documents

- docs/engine-contract.md
- README.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — 2026-11-30 — Initial specification for terminal-grade input in the Forgel Code client.
- 1.1.0 — 2026-11-30 — Split into cohesive work packages of at most four acceptance criteria each, with integer indices.
- 1.2.0 — 2026-11-30 — Removed implementation detail and provider naming from requirements, acceptance, constraints, goals, user stories, risks, open questions and assumptions.
- 1.3.0 — 2026-11-30 — Gave every work package an explicit title.
