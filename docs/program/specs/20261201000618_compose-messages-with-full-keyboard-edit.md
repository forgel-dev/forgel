# Task Spec: Compose messages with full keyboard editing

## Document Information

| Field | Value |
|-------|-------|
| Feature | Compose messages with full keyboard editing |
| Project | — |
| Task | `20261201000618_compose-messages-with-full-keyboard-edit` |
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

The client today asks for one line of text and answers it. The owner cannot move inside what was typed, cannot compose a multi-line or long message, cannot recall an earlier message, and loses the work when a request is refused. Every later part of the interactive environment rests on a real message editor, so the input surface has to be replaced first.

**Outcome:** The owner composes messages in a real editor inside the session: the cursor can be moved with the arrow keys and text edited anywhere, messages may span many lines and be arbitrarily long including a large pasted block, earlier messages can be recalled, sending is a deliberate gesture that delivers the composed text to the agent unaltered, and text that could not be delivered stays in the composer ready to be sent again.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, functionally comparable to Claude Code by the 20/80 principle, instead of a console wrapper with one linear ask-answer flow. The client stays thin and the engine keeps the model, sandbox, checks and releases; this task lays the input foundation the rest of that environment stands on.

## User Experience

The owner opens the client in a repository and types freely: arrow keys move the cursor, text is edited at the cursor, long blocks are pasted without loss, a message may have many lines, and earlier messages can be pulled back and edited. Sending clears the composer and hands the text to the agent; if the agent cannot be reached, the text stays where it was and the session says what happened and what to do next, in the owner's language.

## Roadmap

—

## Goals

- Replace single-line prompting with an editor in which the owner moves, edits, deletes and inserts anywhere in the message.
- Allow messages of many lines and arbitrary length, including a large pasted block that arrives complete and in place.
- Let the owner recall earlier messages, edit them and send them again without disturbing what was recorded before and without losing typed but unsent text.
- Make sending a deliberate gesture that submits the composed text to the agent exactly as composed and leaves the composer ready for the next message.
- Keep the composed text intact when the agent is unreachable or refuses the request, and tell the owner in their own language what happened and what to do next.

## Non-Goals

- Displaying the agent's answer as it is produced, and accepting a new message while an answer is in progress
- Separate screen regions for dialog, current answer, work state and input, and scrolling through the dialog
- Markdown rendering of replies
- Display of the agent's actions, their targets and results
- Diffs of file changes and in-session confirmation of a change
- Durable dialog history that survives a restart of the client
- Any change to the engine's behaviour or to its free-text entry point, and any engine version increment
- Any change to the client's existing non-interactive command surface
- Calling a model, reading project files or running checks from the client

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-001: the interactive client lives in a separate public repository in the same organization as the engine. | User decision log, 2026-11-16 21:14 |
| — | D-002: the client is a thin UI over the engine's parameterized commands; it does not call the model, read project files or run checks itself, and model access, the sandbox, QA, review and release approval stay in the engine. | User decision log, 2026-11-16 18:31 |
| — | D-003: the base parameterized command line stays in the engine and the separate client replaces the interactive chat mode. | User decision log, 2026-11-16 18:31 |
| — | D-004: the client's working name is Forgel Code, it is installed as its own console command, follows a Pareto 20/80 scope and imports nothing from the engine. | User decision log, 2026-11-16 18:34 |
| — | D-007: free text goes to the engine as a single free-text request, every client-facing operation is parameterized, and the active project is an engine-side session with the default key local. | User decision log, 2026-11-16 18:34 |

## Functional Requirements

- **FR-1**: Text typed while composing appears at the cursor position and the characters after the cursor keep their order; a line break can be inserted at the cursor position as part of the message.
- **FR-2**: The left and right arrow keys move the cursor one character; the up and down arrow keys move the cursor between the lines of a multi-line message while keeping the vertical position as close as possible; at either end of the text the cursor stays put and the text is unchanged.
- **FR-3**: Deleting removes one character before the cursor and one character after it, and at either end of the text removes nothing; deleting a word before the cursor removes exactly that word and leaves the rest of the message intact.
- **FR-4**: A composed message may contain many lines, and the line breaks the owner inserted are part of the message and are delivered with it.
- **FR-5**: Composition imposes no length limit: a block of several thousand characters is held in full, can be edited anywhere inside it, and every part of it remains reachable.
- **FR-6**: Text arriving in one insertion is inserted at the cursor as a whole and keeps the text already composed, never truncated; text arriving in several consecutive bursts is joined in the order it arrived without loss or reordering.
- **FR-7**: Content the terminal surrounds a pasted block with never becomes part of the message, and the pasted content appears exactly once, at the cursor.
- **FR-8**: Content that resembles an instruction to the client — text starting with a dash, quoted text, brace-delimited text, text naming a key or a command — is ordinary message text: it is composed, edited and delivered as typed and is never interpreted.
- **FR-9**: Every message the owner has submitted in the current session can be recalled into the composer, newest first; going further back reaches older messages and going forward returns towards the newest.
- **FR-10**: Recalling places the earlier text in the composer for further editing; editing and sending it leaves the record of the earlier message as it was, and the newly sent text becomes the newest entry.
- **FR-11**: Text the owner typed but had not sent is kept while messages are recalled and is returned when moving forward past the newest recalled message; when there is nothing earlier to recall the composer keeps its text and the session says so in the owner's language.
- **FR-12**: Sending is a deliberate gesture distinct from inserting a line break; when the owner sends, the whole composed message goes to the agent as one request and the composer is empty and ready for the next message.
- **FR-13**: A composition that is empty or only whitespace is not sent; the session says in the owner's language that there is nothing to send and the composer stays usable.
- **FR-14**: The request reaches the agent exactly as composed — nothing added, nothing stripped, no marker, notice or wrapping text — while the client's own notices about composing and sending are written in the owner's language.
- **FR-15**: A key the composer does not recognize leaves the composed text unchanged and keeps the session in composition rather than ending it.
- **FR-16**: When a request cannot be delivered because the agent is unreachable or refuses it, the composed text stays in the composer ready to be sent again and the session says in the owner's language what happened and what to do next; the session stays open for the next message.

## User Stories

- As the owner, I want to move the cursor with the arrow keys and fix a word in the middle of my message so that I do not have to retype everything.
- As the owner, I want to paste a long multi-line request and see it arrive complete so that I can hand the agent a real brief instead of a single line.
- As the owner, I want to pull back an earlier message, adjust it and send it again so that repeating a similar request costs seconds.
- As the owner, I want a refused or unreachable request to leave my text where it was so that a connection problem does not destroy my work.
- As the owner, I want the session's own wording in my language while my request reaches the agent exactly as I wrote it.

## Acceptance Criteria

- **AC-1**: Typing after moving the cursor into the middle of a message inserts the characters there, and the remainder of the message follows unchanged.
- **AC-2**: Pressing an arrow key that would leave the text keeps the cursor at the boundary and leaves the message unchanged.
- **AC-3**: In a message of several lines the up and down arrow keys move the cursor between lines and leave the composed text unchanged.
- **AC-4**: Deleting at the start and at the end of the message removes nothing, and deleting a word removes exactly that word and nothing else.
- **AC-5**: A message composed of several lines reaches the agent with every line present, in order and unchanged.
- **AC-6**: A pasted block of several thousand characters can be inspected at its beginning, middle and end inside the composed message and reaches the agent complete.
- **AC-7**: Pasting a block while text already exists inserts it at the cursor exactly once, leaves the existing text intact, and no character of what the terminal wrapped the paste in is visible in the message.
- **AC-8**: A message that begins with a dash and contains quotes and brace-delimited text reaches the agent exactly as composed and is not treated as an instruction to the client.
- **AC-9**: After several messages have been sent, each earlier message can be reached by recall in the reverse order of sending.
- **AC-10**: Moving forward after recalling returns the text that had been typed but not sent, character for character.
- **AC-11**: A recalled message is edited and sent, the earlier record is unchanged, and the new text appears as the most recent entry.
- **AC-12**: With nothing sent yet, recall leaves the composed text intact and the session says in the owner's language that there is nothing earlier.
- **AC-13**: A multi-line composed message reaches the agent as one request whose text matches what was composed, and the composer is empty afterwards.
- **AC-14**: Sending with an empty or whitespace-only composer submits nothing, the session says so in the owner's language, and the composer is still usable.
- **AC-15**: What the agent receives contains no client wording, no marker and no line the owner did not type.
- **AC-16**: Pressing a key the composer does not handle leaves the composed text exactly as it was and the composer usable.
- **AC-17**: When the agent is unreachable, the composed message is still in the composer after the attempt and a notice in the owner's language says what happened and what to do next.
- **AC-18**: After such a failure the owner sends the same text again and it reaches the agent as composed, without retyping.

## Work Packages

### 1. Editing at the cursor
- Text typed while composing appears at the cursor position and the characters after the cursor keep their order; a line break can be inserted at the cursor position as part of the message.
- The left and right arrow keys move the cursor one character; the up and down arrow keys move the cursor between the lines of a multi-line message while keeping the vertical position as close as possible; at either end of the text the cursor stays put and the text is unchanged.
- Deleting removes one character before the cursor and one character after it, and at either end of the text removes nothing; deleting a word before the cursor removes exactly that word and leaves the rest of the message intact.
- Typing after moving the cursor into the middle of a message inserts the characters there, and the remainder of the message follows unchanged.
- Pressing an arrow key that would leave the text keeps the cursor at the boundary and leaves the message unchanged.
- In a message of several lines the up and down arrow keys move the cursor between lines and leave the composed text unchanged.
- Deleting at the start and at the end of the message removes nothing, and deleting a word removes exactly that word and nothing else.

### 2. Long and multi-line composition
- A composed message may contain many lines, and the line breaks the owner inserted are part of the message and are delivered with it.
- Composition imposes no length limit: a block of several thousand characters is held in full, can be edited anywhere inside it, and every part of it remains reachable.
- Text arriving in one insertion is inserted at the cursor as a whole and keeps the text already composed, never truncated; text arriving in several consecutive bursts is joined in the order it arrived without loss or reordering.
- A message composed of several lines reaches the agent with every line present, in order and unchanged.
- A pasted block of several thousand characters can be inspected at its beginning, middle and end inside the composed message and reaches the agent complete.

### 3. Recalling earlier messages
- Every message the owner has submitted in the current session can be recalled into the composer, newest first; going further back reaches older messages and going forward returns towards the newest.
- Recalling places the earlier text in the composer for further editing; editing and sending it leaves the record of the earlier message as it was, and the newly sent text becomes the newest entry.
- Text the owner typed but had not sent is kept while messages are recalled and is returned when moving forward past the newest recalled message; when there is nothing earlier to recall the composer keeps its text and the session says so in the owner's language.
- After several messages have been sent, each earlier message can be reached by recall in the reverse order of sending.
- Moving forward after recalling returns the text that had been typed but not sent, character for character.
- A recalled message is edited and sent, the earlier record is unchanged, and the new text appears as the most recent entry.
- With nothing sent yet, recall leaves the composed text intact and the session says in the owner's language that there is nothing earlier.

### 4. Sending the composed message
- Content that resembles an instruction to the client — text starting with a dash, quoted text, brace-delimited text, text naming a key or a command — is ordinary message text: it is composed, edited and delivered as typed and is never interpreted.
- Sending is a deliberate gesture distinct from inserting a line break; when the owner sends, the whole composed message goes to the agent as one request and the composer is empty and ready for the next message.
- A composition that is empty or only whitespace is not sent; the session says in the owner's language that there is nothing to send and the composer stays usable.
- The request reaches the agent exactly as composed — nothing added, nothing stripped, no marker, notice or wrapping text — while the client's own notices about composing and sending are written in the owner's language.
- A message that begins with a dash and contains quotes and brace-delimited text reaches the agent exactly as composed and is not treated as an instruction to the client.
- A multi-line composed message reaches the agent as one request whose text matches what was composed, and the composer is empty afterwards.
- Sending with an empty or whitespace-only composer submits nothing, the session says so in the owner's language, and the composer is still usable.
- What the agent receives contains no client wording, no marker and no line the owner did not type.

### 5. Special input and failure of the composer
- Content the terminal surrounds a pasted block with never becomes part of the message, and the pasted content appears exactly once, at the cursor.
- A key the composer does not recognize leaves the composed text unchanged and keeps the session in composition rather than ending it.
- When a request cannot be delivered because the agent is unreachable or refuses it, the composed text stays in the composer ready to be sent again and the session says in the owner's language what happened and what to do next; the session stays open for the next message.
- Pasting a block while text already exists inserts it at the cursor exactly once, leaves the existing text intact, and no character of what the terminal wrapped the paste in is visible in the message.
- Pressing a key the composer does not handle leaves the composed text exactly as it was and the composer usable.
- When the agent is unreachable, the composed message is still in the composer after the attempt and a notice in the owner's language says what happened and what to do next.
- After such a failure the owner sends the same text again and it reaches the agent as composed, without retyping.

## Scope Boundaries

- Cursor movement and editing anywhere inside the composed message, including word deletion and line-to-line movement in a multi-line message
- Multi-line composition where the line breaks the owner inserted are part of the message
- No limit on message length, including a pasted block of several thousand characters inserted whole and never truncated
- Text arriving in several consecutive bursts joined in order without loss or reordering
- Content the terminal adds around a pasted block never becoming part of the message
- Recalling earlier submitted messages within the session, backwards and forwards, with unsent text preserved
- A deliberate send gesture separate from inserting a line break; sending clears the composer and submits the message as one request
- The message reaching the agent exactly as composed, with no client wording, marker or extra line added
- Text resembling an option, a command, quotes or brace-delimited data treated as ordinary message text
- The composed text surviving an unreachable or refusing agent and being sendable again without retyping
- Notices about composing and sending written in the owner's language
- An unrecognized key leaving the composed text unchanged and the session in composition
- Displaying the agent's answer as it is produced, and accepting a new message while an answer is in progress
- Separate screen regions for dialog, current answer, work state and input, and scrolling through the dialog
- Markdown rendering of replies
- Display of the agent's actions, their targets and results
- Diffs of file changes and in-session confirmation of a change
- Durable dialog history that survives a restart of the client
- Any change to the engine's behaviour or to its free-text entry point, and any engine version increment
- Any change to the client's existing non-interactive command surface
- Calling a model, reading project files or running checks from the client

## Risks

- The reference product's input behaviour is not described in the request beyond the gestures the owner listed, so the key bindings chosen here (return to send, a separate gesture plus a typed alternative for a line break) are decisions rather than copied behaviour; if the owner expects different bindings the composer will feel unfamiliar.
- Terminals differ in how they report modified keys and pasted blocks, so a composer that relies on one way of reporting can lose the line-break gesture or leak the terminal's wrapper text in a terminal it was not exercised in; the specification therefore requires a fallback gesture and forbids that wrapper text from reaching the message.
- Input behaviour is partly observed by a person using the session and partly by the session's own behaviour under a terminal that does not report every key the same way, so a gap that appears in one terminal emulator only can survive.
- Large pastes may arrive in several bursts or slower than typing, so a composer that assumes a single complete insertion can truncate text; the specification requires joining consecutive bursts without loss.
- Earlier steps of this release shipped a different product (a console wrapper), so drift back towards a line-based flow is the main way this task fails its intent.
- The interactive session becomes the client's default surface while the non-interactive commands must keep working, and a change that touches both at once can break the command surface silently.

## Open Questions

- None.

## Assumptions

- Sending is done with the plain return key and inserting a line break uses a separate gesture; because some terminals do not report that gesture distinctly, a typed alternative for inserting a line break is also offered so multi-line composition never depends on how a terminal reports a modified key.
- Only line-ending conventions are normalised when text is inserted: the visible content of a pasted block is preserved and its line endings become message line breaks.
- A composition made only of spaces and empty lines counts as empty and is not sent.
- Message recall covers the current session; a dialog that survives a restart of the client is a separate later step of the same release.
- The plan's recorded assumptions are carried by later steps: an answer interrupted by the owner stays in the session marked as interrupted, and a message typed while the agent works is accepted and handled right after the current answer.
- Similarity to the reference product means the behaviour and composition described in the requirements, not a pixel-identical reproduction of another product's screen.
- Where the agent itself asks for confirmation of a change, the session shows that decision instead of duplicating it (a later step of the same release).

## Related Documents

- docs/engine-contract.md
- README.md

## Revision History

- 1.0.0 — initial specification of the input foundation task for the interactive client release.
- 1.1.0 — grouped requirements and acceptance into five cohesive packages of at most four acceptance criteria each and removed implementation detail from the sections other than the dependency and document references.
- 1.2.0 — gave every work package its title, moved the pasted-block rule into the special-input package with the other input edge cases, and kept the send rules together with the delivery check.
