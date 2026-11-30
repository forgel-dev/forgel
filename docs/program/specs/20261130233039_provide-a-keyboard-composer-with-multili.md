# Task Spec: Provide a keyboard composer with multiline input, cursor control and history

## Document Information

| Field | Value |
|-------|-------|
| Feature | Provide a keyboard composer with multiline input, cursor control and history |
| Project | — |
| Task | `20261130233039_provide-a-keyboard-composer-with-multili` |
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

The client was criticised for being a console wrapper with one linear input-output flow: a single line of input, no cursor control, no recall of earlier messages, and text lost or limited when long. The interactive environment needs an input surface that behaves like a real terminal editor before anything else in the session can feel like an agent environment.

**Outcome:** The client composes messages in a real keyboard-driven input area: the cursor is visible and moved character- and word-wise, text is edited at the cursor across several lines, a message is submitted deliberately rather than by the line break, earlier messages are recalled and searched, and text of any length — typed or pasted — is accepted whole and delivered unaltered, including while the agent is working and after a failed delivery.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, functionally comparable to Claude Code by the 20/80 principle, instead of the linear ask-answer console utility that every previous iteration shipped. The engine and the client stay one installed pair; only the client is rebuilt.

## User Experience

The owner opens the session and types into an input area that behaves like an editor: arrows move the cursor, words and lines are inserted and deleted at that cursor, a message spans many lines and can be as long as needed, and recall and search bring back what was sent earlier. The message is sent on purpose, not by the line break. The input area never disappears behind the agent's output: the owner can keep typing, correct, recall and submit while the agent is working, and a message submitted mid-answer is visibly held and never lost.

## Roadmap

—

## Goals

- Replace the single line of input with a keyboard-driven composer whose cursor, editing and multi-line behaviour match an ordinary terminal editor.
- Guarantee that no message is truncated on paste, lost during recall, lost on failed delivery, or dropped when submitted while the agent is working.
- Make earlier messages of the session recallable and searchable with the draft always recoverable.
- Keep the input area as its own region that stays usable and intact while the agent produces an answer.
- Deliver the owner's text to the agent character for character while the session itself speaks the owner's language.

## Non-Goals

- Rendering the agent's answer incrementally as a live streaming region — owned by the streaming task of this release.
- Markdown rendering of answers, tool-call display, diff display and in-session confirmation of file changes — owned by their tasks of this release.
- Interrupting an answer in progress and the order in which held messages are processed — owned by the turn-lifecycle task; this task only guarantees that submitted text is accepted and never lost.
- Persisting the dialog so that it survives a restart of the client — owned by the context and history task; this task covers recall and search inside the running session.
- Any behaviour change in the engine or in the client's non-interactive command surface.
- Mouse interaction, configurable key bindings, themes and clipboard integration beyond ordinary terminal paste.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The interactive client lives in a separate public repository in the same organization as the engine. | D-001, user decision log |
| — | The client is a thin UI over the engine's parameterized commands; it does not call the model, read project files or run checks; model access, the sandbox, QA, review and release approval stay in the engine. | D-002, user decision log |
| — | The base parameterized command line stays in the engine; the separate client replaces the interactive chat mode. | D-003, user decision log |
| — | The client's working name is Forgel Code, it follows a Pareto 20/80 scope and does not import anything from the engine. | D-004, user decision log |
| — | The work happens in order: engine commands first, then the client and the console move, then removal of the replaced chat mode from the engine. | D-006, user decision log |
| — | The single free-text entry into the engine is one operation, and the active project is an engine-side session with the default key carried by the client. | D-007, user decision log |
| — | An interrupted answer is kept and marked as interrupted in the session, and a message typed while the agent is working is accepted and processed as soon as the current answer ends, so nothing is lost. | Owner clarification carried into this release's backlog; the composing side is this task, the ordering side belongs to the turn-lifecycle task |
| — | The key requirement is Claude Code-level functionality by the 20/80 principle: a live non-serial dialog, real keyboard input with arrows and no length limit, visible tool calls and actions, diffs confirmed inside the interface, formatting shown in answers and saved context — not a console utility with one ask-answer flow. | Owner statement recorded in the Forgel Code interactive agent environment request |

## Functional Requirements

- **FR-1**: The input area holds multi-line text: a line break is entered as text inside the message, and a message is submitted only through a deliberate submit action distinct from the line break, which is discoverable from inside the session.
- **FR-2**: The text cursor is visible and moves inside the message: character-wise in both directions, word-wise with the conventional modifier, to the start and end of the current line, and to the start and end of the message; the usual variants of these keys produce the same movements.
- **FR-3**: Editing happens at the cursor: typed characters insert at the cursor position and split a line when typed in the middle of one, one key removes the character before the cursor and a distinct key removes the character after it, a distinct key removes the word adjacent to the cursor, and the remaining text is preserved with line breaks joined or split as an editor does.
- **FR-4**: A message has no practical length limit: text typed or pasted in one action is accepted whole, never truncated, never silently dropped and never refused for size, and the input area wraps it into as many rows as needed while keeping the cursor visible.
- **FR-5**: Messages sent earlier in the session are reachable from the input area by stepping to older messages and back toward the newest, ending at the draft; the vertical arrows first move the cursor between the lines of the current message and start recall only at the boundary of the message in that direction.
- **FR-6**: The draft being composed survives recall and search: abandoning a recall or a search returns the owner to exactly the text being composed, including its cursor position.
- **FR-7**: An incremental search over earlier messages exists: as the owner types a query the most recent matching earlier message is shown, the owner can step to older matches, accept the shown message into the input area, and cancel the search.
- **FR-8**: A recalled or accepted message is editable exactly like newly typed text, can be submitted unchanged or after editing, and the text delivered to the agent matches the edited text.
- **FR-9**: The input area is its own region of the screen: it is never overwritten by the dialog history, by arriving answer text or by the work-state display, and the cursor never leaves it while the owner is typing.
- **FR-10**: The input area stays fully usable while the agent is working: typing, cursor movement, editing, recall, search and submission all respond without waiting for the answer to end, and arriving output neither takes the cursor away nor erases what is being typed.
- **FR-11**: A message submitted while a turn is in progress is accepted by the session, visibly shown as held for the current turn, and the input area is cleared only after the text has been retained; not a single submitted message is discarded.
- **FR-12**: The owner's text reaches the agent character for character: line breaks, non-Latin characters, punctuation, leading dashes, blank lines and text that resembles an option marker are delivered unchanged, never rewritten, escaped, stripped, reordered or otherwise normalised by the composer.
- **FR-13**: When a submission cannot be delivered because the agent cannot be reached or refuses the request, the session stays open, says in the owner's language what happened and what the owner can do next, keeps the typed text in the input area, and leaves the input area usable so the owner can retry, edit or continue.
- **FR-14**: A message containing no visible characters is not submitted: it stays in the input area and the session says that nothing was sent; the composer's own hints, prompts and notices follow the session's chat language while the message itself is passed on unaltered.

## User Stories

- As the owner, I want to compose a multi-line message with the cursor where I need it, so that I can phrase a request the way I think instead of in one line.
- As the owner, I want to send a message only when I decide to, so that a line break never sends half a thought.
- As the owner, I want to paste a long block of text and have every character arrive, so that I never have to shorten or split my request.
- As the owner, I want to recall and search what I already sent, so that I can repeat or refine earlier requests without retyping them.
- As the owner, I want to start typing my next message while the agent is still answering, so that the session feels like a conversation and not a queue of round trips.
- As the owner, I want my text to reach the agent exactly as I wrote it and to be told in my own language when something failed, so that I trust what was actually sent.

## Acceptance Criteria

- **AC-1**: A two-line message appears as two lines in the input area, and it is sent only through the deliberate submit action, never by the line break. Check: review of the running session in a fresh terminal.
- **AC-2**: In a message of several lines the arrows move the cursor character-wise and word-wise, the start and end of the line and of the message are reachable, and typed characters appear exactly at the cursor with the rest of the text unchanged. Check: review of the running session in a fresh terminal.
- **AC-3**: Deletion before and after the cursor and word deletion remove exactly the described text, removing a line break joins the two lines, and the remainder of the message is intact. Check: review of the running session in a fresh terminal.
- **AC-4**: A block of several thousand characters pasted in one action is shown whole in the input area, wrapped as needed with the cursor still visible, and the message delivered to the agent is identical to the pasted text. Check: review of the running session in a fresh terminal.
- **AC-5**: After three messages are sent, repeated backward steps show them newest-first, forward steps return to the draft, and the draft typed before stepping is restored exactly with its cursor position; inside a multi-line message the arrows first move between lines and reach recall only at the boundaries. Check: review of the running session in a fresh terminal.
- **AC-6**: Typing a query in search shows the most recent earlier message containing it, stepping moves to older matches, accepting places that text in the input area ready to edit, and cancelling restores the draft unchanged. Check: review of the running session in a fresh terminal.
- **AC-7**: A search whose query matches nothing leaves the draft exactly as it was and says that nothing matched, and an accepted earlier message edits like new text with the edited text being what reaches the agent. Check: review of the running session in a fresh terminal.
- **AC-8**: While a long answer is being produced the answer text does not overwrite the input area and the cursor stays where the owner left it. Check: review of the running session in a fresh terminal.
- **AC-9**: While the agent is working, cursor movement, editing, recall, search and submission all respond, the text typed before the answer arrived is unchanged when the answer finishes, and a long message typed meanwhile stays whole and is delivered unchanged. Check: review of the running session in a fresh terminal.
- **AC-10**: Submitting while the agent is working shows the message as held for the current turn, clears the input area, and the submitted text is still present afterwards as the message for the following turn. Check: review of the running session in a fresh terminal.
- **AC-11**: A message with non-Latin text, quotes, leading dashes, blank lines and a line that resembles an option marker arrives at the agent exactly as typed, including identical line breaks. Check: review of the running session in a fresh terminal.
- **AC-12**: When the agent cannot be reached, the session stays open and shows in the owner's language what happened and what to do next, the typed text stays editable in the input area, and a later retry delivers that same text. Check: review of the running session in a fresh terminal.
- **AC-13**: Submitting only whitespace sends nothing and says that nothing was sent while the typed text is kept, and a message written in another language is still delivered unchanged while the composer's hints and notices appear in the session's language. Check: review of the notices and of the delivered text in the running session.

## Work Packages

### 1. Cursor-driven editing and deliberate multi-line submission
- The input area holds multi-line text: a line break is entered as text inside the message, and a message is submitted only through a deliberate submit action distinct from the line break, which is discoverable from inside the session.
- The text cursor is visible and moves inside the message: character-wise in both directions, word-wise with the conventional modifier, to the start and end of the current line, and to the start and end of the message; the usual variants of these keys produce the same movements.
- Editing happens at the cursor: typed characters insert at the cursor position and split a line when typed in the middle of one, one key removes the character before the cursor and a distinct key removes the character after it, a distinct key removes the word adjacent to the cursor, and the remaining text is preserved with line breaks joined or split as an editor does.
- A message has no practical length limit: text typed or pasted in one action is accepted whole, never truncated, never silently dropped and never refused for size, and the input area wraps it into as many rows as needed while keeping the cursor visible.
- A two-line message appears as two lines in the input area, and it is sent only through the deliberate submit action, never by the line break. Check: review of the running session in a fresh terminal.
- In a message of several lines the arrows move the cursor character-wise and word-wise, the start and end of the line and of the message are reachable, and typed characters appear exactly at the cursor with the rest of the text unchanged. Check: review of the running session in a fresh terminal.
- Deletion before and after the cursor and word deletion remove exactly the described text, removing a line break joins the two lines, and the remainder of the message is intact. Check: review of the running session in a fresh terminal.
- A block of several thousand characters pasted in one action is shown whole in the input area, wrapped as needed with the cursor still visible, and the message delivered to the agent is identical to the pasted text. Check: review of the running session in a fresh terminal.

### 2. Recall, search and draft preservation
- Messages sent earlier in the session are reachable from the input area by stepping to older messages and back toward the newest, ending at the draft; the vertical arrows first move the cursor between the lines of the current message and start recall only at the boundary of the message in that direction.
- The draft being composed survives recall and search: abandoning a recall or a search returns the owner to exactly the text being composed, including its cursor position.
- An incremental search over earlier messages exists: as the owner types a query the most recent matching earlier message is shown, the owner can step to older matches, accept the shown message into the input area, and cancel the search.
- A recalled or accepted message is editable exactly like newly typed text, can be submitted unchanged or after editing, and the text delivered to the agent matches the edited text.
- After three messages are sent, repeated backward steps show them newest-first, forward steps return to the draft, and the draft typed before stepping is restored exactly with its cursor position; inside a multi-line message the arrows first move between lines and reach recall only at the boundaries. Check: review of the running session in a fresh terminal.
- Typing a query in search shows the most recent earlier message containing it, stepping moves to older matches, accepting places that text in the input area ready to edit, and cancelling restores the draft unchanged. Check: review of the running session in a fresh terminal.
- A search whose query matches nothing leaves the draft exactly as it was and says that nothing matched, and an accepted earlier message edits like new text with the edited text being what reaches the agent. Check: review of the running session in a fresh terminal.

### 3. Composer beside a working agent
- The input area is its own region of the screen: it is never overwritten by the dialog history, by arriving answer text or by the work-state display, and the cursor never leaves it while the owner is typing.
- The input area stays fully usable while the agent is working: typing, cursor movement, editing, recall, search and submission all respond without waiting for the answer to end, and arriving output neither takes the cursor away nor erases what is being typed.
- A message submitted while a turn is in progress is accepted by the session, visibly shown as held for the current turn, and the input area is cleared only after the text has been retained; not a single submitted message is discarded.
- While a long answer is being produced the answer text does not overwrite the input area and the cursor stays where the owner left it. Check: review of the running session in a fresh terminal.
- While the agent is working, cursor movement, editing, recall, search and submission all respond, the text typed before the answer arrived is unchanged when the answer finishes, and a long message typed meanwhile stays whole and is delivered unchanged. Check: review of the running session in a fresh terminal.
- Submitting while the agent is working shows the message as held for the current turn, clears the input area, and the submitted text is still present afterwards as the message for the following turn. Check: review of the running session in a fresh terminal.

### 4. Faithful delivery and failure handling
- The owner's text reaches the agent character for character: line breaks, non-Latin characters, punctuation, leading dashes, blank lines and text that resembles an option marker are delivered unchanged, never rewritten, escaped, stripped, reordered or otherwise normalised by the composer.
- When a submission cannot be delivered because the agent cannot be reached or refuses the request, the session stays open, says in the owner's language what happened and what the owner can do next, keeps the typed text in the input area, and leaves the input area usable so the owner can retry, edit or continue.
- A message containing no visible characters is not submitted: it stays in the input area and the session says that nothing was sent; the composer's own hints, prompts and notices follow the session's chat language while the message itself is passed on unaltered.
- A message with non-Latin text, quotes, leading dashes, blank lines and a line that resembles an option marker arrives at the agent exactly as typed, including identical line breaks. Check: review of the running session in a fresh terminal.
- When the agent cannot be reached, the session stays open and shows in the owner's language what happened and what to do next, the typed text stays editable in the input area, and a later retry delivers that same text. Check: review of the running session in a fresh terminal.
- Submitting only whitespace sends nothing and says that nothing was sent while the typed text is kept, and a message written in another language is still delivered unchanged while the composer's hints and notices appear in the session's language. Check: review of the notices and of the delivered text in the running session.

## Scope Boundaries

- A keyboard-driven input area in the interactive session with a visible cursor and cursor movement inside the text.
- Editing at the cursor across several lines, including joining and splitting lines.
- Multi-line messages with a submit action distinct from entering a line break, discoverable from inside the session.
- Message length without a practical limit, including a single large paste, wrapped inside the input area with the cursor kept visible.
- Recall of earlier messages of the session by stepping back and forward, and incremental search over those messages with accept, step and cancel.
- Preservation of the draft being composed across recall, search, cancel and failed delivery.
- The input area as its own screen region that stays usable and unchanged while the agent's answer arrives.
- Acceptance and visible holding of a message submitted while the agent is working.
- Delivery of the owner's text to the agent character for character, and composer feedback in the owner's language.
- Rendering the agent's answer incrementally as a live streaming region — owned by the streaming task of this release.
- Markdown rendering of answers, tool-call display, diff display and in-session confirmation of file changes — owned by their tasks of this release.
- Interrupting an answer in progress and the order in which held messages are processed — owned by the turn-lifecycle task; this task only guarantees that submitted text is accepted and never lost.
- Persisting the dialog so that it survives a restart of the client — owned by the context and history task; this task covers recall and search inside the running session.
- Any behaviour change in the engine or in the client's non-interactive command surface.
- Mouse interaction, configurable key bindings, themes and clipboard integration beyond ordinary terminal paste.

## Risks

- Reference-product capabilities were researched from secondary descriptions rather than a primary specification of Claude Code, so a capability the owner expects may be missing from this task's list; the missing description should be closed with one owner clarification or further research.
- Similarity to Claude Code is partly subjective; without the acceptance criteria above the result could again be judged as a different product, and with them the judgement still rests on review.
- The composer depends on the screen-composition and streaming tasks of the same release for what it shows while the agent works; if those land with a conflicting layout, the input area can regress.
- Terminal emulators differ in which keys and modifier combinations they report, so a key that works in one may be unrecognised in another; the in-session key reference and fallback movement keys reduce but do not remove this.
- Existing checks may assert the previous single-prompt flow and fail for reasons unrelated to the defect they were written for.
- Overlap with the turn-lifecycle and history tasks: if held-message ordering or stored-dialog persistence is implemented here too, behaviour can diverge between tasks.
- Very large pastes and very long messages can make redrawing slow enough to feel unresponsive if the input area redraws more than it must.

## Open Questions

- None.

## Assumptions

- A plain line break inside the input area inserts text; submission uses a distinct key combination that is shown on the input area, because one key cannot both break a line and send a message.
- Vertical arrows move the cursor between the lines of the current message first and reach recall only at the message boundaries, so both behaviours stay reachable with the same keys.
- Search over earlier messages covers the messages of the running session; recall of a stored dialog after a restart belongs to the context and history task and is out of this task.
- Characters that look like formatting markup in the owner's own message are delivered as typed; formatting applies to agent replies, not to the composer.
- The composer's own hints and notices follow the session's chat language, which is the language the session already speaks to the owner.
- Similarity to Claude Code means the behaviour and the layout described here, not a pixel-identical copy of another product's screen.
- Sending a message that contains only whitespace is refused locally, because an empty request carries no intent.
- Held messages are shown as held and preserved; the order in which they are processed is decided by the turn-lifecycle behaviour of the session, which is a separate task of this release.

## Related Documents

- README.md
- CHANGELOG.md
- docs/engine-contract.md
- AGENTS.md
- FORGEL.md

## Revision History

- 1.0.0 — Initial specification of the keyboard composer.
- 1.0.1 — Grouped requirements and acceptance into work packages with integer indices and removed automated-check wording from acceptance and constraints.
- 1.0.2 — Gave every work package a title and kept requirement and acceptance indices consistent across the four packages.
