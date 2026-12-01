# Task Spec: Open a keyboard-driven interactive terminal session with independent input and output

## Document Information

| Field | Value |
|-------|-------|
| Feature | Open a keyboard-driven interactive terminal session with independent input and output |
| Project | — |
| Task | `20261201123012_open-a-keyboard-driven-interactive-termi` |
| Plan | `20261201121303_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T12:30:12+00:00 |
| Source | Plan `20261201121303_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Launching Forgel Code currently drops the owner into a one-stream ask-answer console: input is read one line at a time in sequence with output, there is no keyboard editing, no history, no multiline entry, no live prompt while an answer is being produced, and no way to interrupt a running request. This does not match the interactive agent environment the owner asked for and explicitly rejects (D-008, D-009, D-010, D-011).

**Outcome:** Launching Forgel Code opens one continuous interactive session in which the prompt is a real line editor (arrow keys, cursor movement, line and word editing, input history, multiline entry, pasting large blocks with no practical length limit), the agent's reply appears in a scrollback area that does not take over or block the prompt, the current work state stays visible, a running request can be interrupted from the session, and a message the owner types while a reply is running is accepted, retained and delivered after the current reply ends instead of being lost or rejected.

## Product Intent

Forgel Code must be a genuine interactive agent environment over the Forgel engine, comparable to Claude Code by the 20/80 principle (D-008, D-009), not a console wrapper around line-based request/response. It stays a thin UI client over the engine (D-002, D-012, D-014); this task builds the session core of that environment.

## User Experience

The owner launches Forgel Code in a working environment and lands in one continuous session instead of being handed back to a shell prompt between messages. They type a request, see the answer fill the scrollback area as it arrives, keep reading and scrolling, and can begin the next message while the answer is still coming. Arrow keys move the cursor, editing works mid-line and mid-word, earlier messages can be recalled, multiline entry and a pasted block of thousands of characters both survive intact. A stuck or unwanted run can be interrupted from the keyboard. Nothing the owner types during a run vanishes: it is shown as pending and sent when the run ends. The session does not close after one exchange, and the prompt never freezes while an answer is being produced.

## Roadmap

—

## Goals

- Deliver the core of the Claude Code-level environment: one continuous interactive session that replaces the line-based wrapper as the interactive entry behaviour.
- Give the prompt real terminal input behaviour: arrow keys, cursor movement, editing, history, multiline entry, large paste and no practical length limit.
- Keep the prompt independent of output so the owner can read, scroll, keep typing and interrupt while a reply is produced.
- Keep the work state visible and never lose a message typed during a run.
- Keep the client thin and the scripted command surface intact.

## Non-Goals

- Rendering tool calls and actions in order (owned by another task)
- Showing file changes as diffs with in-session confirmation (owned by another task)
- Markup rendering of replies (owned by another task)
- Persisting and restoring the dialog across client restarts (owned by another task)
- A pixel-identical reproduction of Claude Code's screen
- Full Claude Code feature parity beyond the agreed 20/80 slice
- Moving model access, sandbox execution, QA, review or release control into the client
- Changing or removing the parameterized command surface used by scripts
- Inventing requirements outside the owner's feature document, including the cancelled machine-readable-failures work
- Any change to the engine; the session core is delivered by the client alone

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Rework Forgel Code into a full interactive agent environment like Claude Code; the existing console utility with one input-output stream is explicitly rejected. | D-008, owner statement recorded in the decision log |
| — | The 20/80 requirement means a real slice of Claude Code functionality, not the approximately 1% delivered by prior console iterations. | D-009, owner statement recorded in the decision log |
| — | The client must provide non-linear I/O, keyboard handling such as arrows, unlimited input length and markup highlighting in replies. | D-010, owner statement recorded in the decision log |
| — | The agent dialog must show tool calls and actions, diffs, highlighted replies and context/history, and must not be a single-threaded I/O loop. | D-011, owner statement recorded in the decision log |
| — | Forgel Code is a thin UI client over the Forgel engine; the parameterized command surface remains and the chat mode is what gets replaced. | D-012, owner statement recorded in the decision log |
| — | The client is a thin UI over the engine's parameterized operations; it does not call the model, read project files or run checks itself. | D-002, owner statement recorded in the decision log |
| — | The base parameterized command line stays in the engine; the separate client replaces the interactive chat mode. | D-003, owner statement recorded in the decision log |
| — | The client lives in a second public repository in the same organization as the engine. | D-013 and D-005, owner statements recorded in the decision log |
| — | The client follows a Pareto 20/80 scope, installs as a stable copy and imports nothing from the engine. | D-004 and D-014, owner acceptance recorded in the decision log |
| — | The blocked Forgel Code release must be replanned into ordered, independently verifiable tasks rather than left as one oversized task. | D-016, owner statement recorded in the decision log |
| — | The Forgel engine may be changed in this release if required to deliver the Claude Code-level environment. | D-017, owner statement recorded in the decision log |

## Functional Requirements

- **FR-1**: Starting the client without a scripted operation opens one interactive session by default; the session remains open across many messages until the owner leaves it, rather than returning to the shell after one request and reply.
- **FR-2**: The prompt accepts keyboard editing: left and right arrow keys move the cursor, up and down arrow keys recall earlier submitted messages, and editing inserts or deletes at the cursor position within the line, including mid-line and mid-word, without losing surrounding text.
- **FR-3**: The input supports multiline entry: a request spanning several lines is accepted and its line breaks are preserved in what the agent receives.
- **FR-4**: The input supports pasting large blocks: a pasted block of several thousand characters is accepted without truncation and is not subject to a practical request-length limit.
- **FR-5**: Typing, editing and scrolling remain responsive while a reply is being produced; the prompt does not freeze for the duration of a reply and continues to accept keystrokes.
- **FR-6**: Arriving reply text is displayed in a scrollback area that does not overwrite, redraw over or otherwise clobber the prompt line the owner is editing.
- **FR-7**: The current work state (idle, running, or a message pending delivery) is visible throughout the session and is updated as the state changes.
- **FR-8**: A reply that is still being produced can be interrupted from the keyboard, and after an interruption the session returns to a usable prompt that accepts the next message.
- **FR-9**: A message submitted while a reply is running is accepted, kept, and shown as pending; it is delivered once the current reply ends, in the order it was submitted, and is never silently dropped.
- **FR-10**: Characters beyond the ASCII range, including wide East Asian characters, are echoed at the cursor correctly so that editing and cursor movement stay aligned with the visible text.
- **FR-11**: When the available display area changes size, the prompt and the scrollback area reflow without losing the text currently being edited or corrupting the display.

## User Stories

- As the owner, I want to launch Forgel Code and stay in one interactive session, so that I converse with the agent continuously instead of firing single operations from a shell.
- As the owner, I want the prompt to handle arrow keys, editing, history and multiline entry, so that composing a real instruction is not limited to a single line.
- As the owner, I want reply text to arrive in its own area while my prompt stays live, so that I can read and keep typing at the same time.
- As the owner, I want to interrupt a running request and have a message I typed mid-run delivered afterwards, so that nothing I type is lost and I stay in control.

## Acceptance Criteria

- **AC-1**: In a fresh interactive session, submitting a request and then submitting a second request without leaving the session produces two consecutive agent replies in one continuous session; review of the recorded session confirms one session, not two separate invocations.
- **AC-2**: Pressing left and right arrows, moving into the middle of a line and editing there, and pressing up to recall a previously submitted message each change the visible input as described; review of the recorded session confirms cursor movement, mid-line editing and recall.
- **AC-3**: A request entered over several lines arrives with its line breaks intact and produces an answer, and a pasted block of several thousand characters arrives unchanged without truncation; review of the recorded session confirms both.
- **AC-4**: While a long answer is still arriving, keystrokes for the next message are accepted and the prompt continues to respond; review of the recorded session confirms the prompt accepted input during the run.
- **AC-5**: The visible work state changes between running and idle as a request is submitted and answered, and an in-progress reply can be interrupted, after which the prompt accepts the next message; review of the recorded session confirms both.
- **AC-6**: A message typed during a run is shown as pending and is delivered after the running reply ends; review of the recorded session confirms the message was kept in submission order and not lost.
- **AC-7**: Multi-byte and wide characters typed into the prompt are shown at the cursor and editing around them keeps the cursor aligned with the visible text; review of the recorded session confirms this.
- **AC-8**: The session reads and behaves as a continuous interactive environment rather than a console wrapper with one request and one reply; review confirms the overall benchmark and rejects a result that is single-threaded or limited to single-line input. Live terminal behaviour is verified in a real interactive session.

## Work Packages

### 1. Continuous interactive session with a live, non-blocking prompt
- Starting the client without a scripted operation opens one interactive session by default; the session remains open across many messages until the owner leaves it, rather than returning to the shell after one request and reply.
- Typing, editing and scrolling remain responsive while a reply is being produced; the prompt does not freeze for the duration of a reply and continues to accept keystrokes.
- Arriving reply text is displayed in a scrollback area that does not overwrite, redraw over or otherwise clobber the prompt line the owner is editing.
- The current work state (idle, running, or a message pending delivery) is visible throughout the session and is updated as the state changes.
- In a fresh interactive session, submitting a request and then submitting a second request without leaving the session produces two consecutive agent replies in one continuous session; review of the recorded session confirms one session, not two separate invocations.
- While a long answer is still arriving, keystrokes for the next message are accepted and the prompt continues to respond; review of the recorded session confirms the prompt accepted input during the run.

### 2. Keyboard-driven input editor with history, multiline entry and large paste
- The prompt accepts keyboard editing: left and right arrow keys move the cursor, up and down arrow keys recall earlier submitted messages, and editing inserts or deletes at the cursor position within the line, including mid-line and mid-word, without losing surrounding text.
- The input supports multiline entry: a request spanning several lines is accepted and its line breaks are preserved in what the agent receives.
- The input supports pasting large blocks: a pasted block of several thousand characters is accepted without truncation and is not subject to a practical request-length limit.
- Characters beyond the ASCII range, including wide East Asian characters, are echoed at the cursor correctly so that editing and cursor movement stay aligned with the visible text.
- Pressing left and right arrows, moving into the middle of a line and editing there, and pressing up to recall a previously submitted message each change the visible input as described; review of the recorded session confirms cursor movement, mid-line editing and recall.
- A request entered over several lines arrives with its line breaks intact and produces an answer, and a pasted block of several thousand characters arrives unchanged without truncation; review of the recorded session confirms both.
- Multi-byte and wide characters typed into the prompt are shown at the cursor and editing around them keeps the cursor aligned with the visible text; review of the recorded session confirms this.

### 3. Interruption and messages typed during a run
- A reply that is still being produced can be interrupted from the keyboard, and after an interruption the session returns to a usable prompt that accepts the next message.
- A message submitted while a reply is running is accepted, kept, and shown as pending; it is delivered once the current reply ends, in the order it was submitted, and is never silently dropped.
- The visible work state changes between running and idle as a request is submitted and answered, and an in-progress reply can be interrupted, after which the prompt accepts the next message; review of the recorded session confirms both.
- A message typed during a run is shown as pending and is delivered after the running reply ends; review of the recorded session confirms the message was kept in submission order and not lost.

### 4. Display stability and the overall interactive-environment benchmark
- When the available display area changes size, the prompt and the scrollback area reflow without losing the text currently being edited or corrupting the display.
- The session reads and behaves as a continuous interactive environment rather than a console wrapper with one request and one reply; review confirms the overall benchmark and rejects a result that is single-threaded or limited to single-line input. Live terminal behaviour is verified in a real interactive session.

## Scope Boundaries

- An interactive session that starts when the client is launched, replacing the line-by-line wrapper as the interactive entry behaviour
- A keyboard-driven input editor with arrow keys, cursor movement, line and word editing, input history, multiline entry and pasted blocks without a practical length limit
- A reply area and a prompt that live side by side, so output arriving during a request does not own the display and the prompt stays responsive
- A continuously visible work state indicating whether the session is idle, running or holding a pending message
- Interrupting a running request from the session
- Accepting, retaining and later delivering a message typed while a reply is running
- Echoing multi-byte and wide characters correctly in the editor without breaking cursor position
- Keeping the session usable and readable when the display area changes size
- Rendering tool calls and actions in order (owned by another task)
- Showing file changes as diffs with in-session confirmation (owned by another task)
- Markup rendering of replies (owned by another task)
- Persisting and restoring the dialog across client restarts (owned by another task)
- A pixel-identical reproduction of Claude Code's screen
- Full Claude Code feature parity beyond the agreed 20/80 slice
- Moving model access, sandbox execution, QA, review or release control into the client
- Changing or removing the parameterized command surface used by scripts
- Inventing requirements outside the owner's feature document, including the cancelled machine-readable-failures work
- Any change to the engine; the session core is delivered by the client alone

## Risks

- The central risk is repeating the previous failure and shipping another console wrapper: if the session is still single-threaded or single-line, this task has not delivered its intent and acceptance rejects it.
- Live terminal behaviour is hard to judge automatically; if acceptance leans on an unbounded reading of the whole change set it can again exceed an inspection limit and leave the task without a verdict, so evidence must be concrete and bounded.
- Independent input and output in a terminal can regress across terminal environments, especially paste handling, wide-character width and resizing, and can leave the prompt corrupted after an interrupt.
- A message typed during a run may be lost or duplicated at the boundary where the reply ends and the pending message is delivered; the session must keep submission order and never drop the message.
- Interrupting a run may leave the engine's view and the client's view out of step; the session must return to a usable state rather than hang.
- The engine side of streaming and interruption is delivered by other tasks; if it does not expose incremental reply text and interruption, this session core cannot meet its requirements and the dependency must be reconciled before acceptance.
- Publication of the release may stay blocked for reasons outside this task, so the session core can be complete while the release remains unpublished.
- Engine-version integration may still be broken in the owner's environment, preventing the owner from running the delivered session as a stable installed copy.

## Open Questions

- None.

## Assumptions

- The release under discussion is the blocked Forgel Code release being replanned into ordered tasks; this task is its session core layer, delivered after the engine's live-session and change-proposal work that other tasks own.
- The engine can already, or in this release is made to, deliver reply text incrementally and accept interruption and follow-up messages; this task builds the client's session behaviour on top and does not itself change the engine.
- A recorded interactive session is acceptable, bounded evidence for live behaviour that cannot be judged by automated checks alone.
- Reply text arriving during a run can be placed in a scrollback area while the prompt is kept separate, because the owner requires regions that do not clobber one another (D-011).
- Where the engine already requires its own confirmation for a change, this task leaves that decision to the engine; surfacing it inside the session belongs to the diff-confirmation task.
- Deferring tool-call rendering, diff display, markup rendering and durable history to their own tasks is consistent with the owner's 20/80 slice, which names those behaviours but not as one indivisible change.
- In ordinary terminal environments the owner uses, arrow keys, multiline entry and paste are available without administrator rights.

## Related Documents

- AGENTS.md
- FORGEL.md
- README.md

## Revision History

- 1.0.0 — initial specification for the session-core task of the replanned Forgel Code release
- 1.1.0 — grouped requirements and acceptance into four cohesive work packages; removed remaining implementation detail from requirements, constraints, goals, risks and assumptions
- 1.2.0 — gave every work package an explicit title and removed the remaining implementation wording from scope, constraints, assumptions and risks
