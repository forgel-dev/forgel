# Task Spec: Open an interactive terminal session with full keyboard input

## Document Information

| Field | Value |
|-------|-------|
| Feature | Open an interactive terminal session with full keyboard input |
| Project | — |
| Task | `20261130212016_open-an-interactive-terminal-session-wit` |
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

The Forgel Code client is still a linear console wrapper: it reads one line, sends it to the agent and shows the result, so the owner cannot move the cursor, edit input in place, recall what was sent, type several lines, paste a large block, or stop a running turn. Every later part of the interactive experience — a live answer, visible actions, diffs, marked-up replies, a kept conversation — depends on the client first owning the terminal and behaving like a real keyboard-driven application instead of a prompt loop.

**Outcome:** Starting the client with no request on the command line opens one continuous keyboard-driven session that owns the terminal: arrows move the cursor inside the text, text is edited in place, earlier requests come back through input history, several lines and large pasted blocks form one request with no length limit, a running turn can be interrupted, and the terminal is handed back in its ordinary state when the session ends or fails. The existing non-interactive operations behave exactly as before.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, functionally comparable to Claude Code by the 20/80 principle, instead of the linear ask-answer console utility that previous iterations shipped. This task delivers the input foundation of that environment: the client stops depending on one line at a time and runs a session that reads and edits what the owner types while work is in progress.

## User Experience

The owner starts the client in a repository and lands in a session with a visible input line and a work state, without giving a request on the command line. Typing behaves like a real terminal application: arrows move the cursor, the text is edited at the cursor, earlier requests come back through the arrow keys, submitting sends the request while a line break adds another line, and a pasted block of thousands of characters appears whole and is sent unchanged. While the agent works the owner can still type and move the cursor, and can stop the running turn and keep working in the same session. When a turn cannot be completed the session stays open and says what happened and what to do next. When the owner leaves, or the session ends badly, the terminal is back to ordinary typing and line behaviour.

## Roadmap

—

## Goals

- Starting the client with no request opens one continuous keyboard-driven session instead of a single-prompt loop.
- The entered text is edited in place under keyboard control, with the cursor movable inside the text and earlier requests recallable through history.
- Several lines and large pasted blocks form one request with no length limit imposed by the client.
- A running turn can be interrupted, and the session returns to a usable input state with a stated cause.
- The input stays responsive while a turn runs, and a failed turn does not end the session.
- The terminal is handed back in its ordinary state at the end of the session, whether it ended normally or badly.
- The client's existing non-interactive behaviour is preserved unchanged.

## Non-Goals

- Showing the answer progressively as it is produced, and sending the next request before the current answer ends (a later task of the same milestone)
- Marked-up rendering of replies and highlighted code (a later task of the same milestone)
- Display of agent actions with their targets and results (a later task of the same milestone)
- Diffs of file changes and confirmation of a file-changing action inside the session (a later task of the same milestone)
- A conversation kept across a restart of the client and continued in the same context (a later task of the same milestone)
- Any behaviour change in the engine, its operations or its published contract
- Removal or redesign of the client's existing non-interactive operations and their results
- Pixel-identical reproduction of another product's screen, and any capability of the reference product not listed in this specification

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-001: the interactive client lives in a separate public repository in the same organization as the engine. | User, 2026-11-16 21:14 |
| — | D-002: the client is a thin interface over the engine's existing operations; it does not reach the model, read project files or run checks itself, and model access, the sandbox, independent QA, review and release approval stay in the engine. | User, 2026-11-16 18:31 |
| — | D-003: the engine keeps its base command surface and the separate client replaces the interactive chat mode. | User, 2026-11-16 18:31 |
| — | D-004: the client's working name is Forgel Code, it follows a Pareto 20/80 scope and depends on nothing from the engine's internals. | User accepted the proposal, 2026-11-16 18:34 |
| — | D-005: the client repository is public and lives in the same organization as the engine. | User, 2026-11-16 21:14 |
| — | D-007: the engine's single free-text entry is a free-form request operation; every client-facing operation is a parameterized operation with an optional single machine-readable result, and the active project is held by the engine session. | User accepted the proposal, 2026-11-16 18:34 |

## Functional Requirements

- **FR-1**: Starting the client with no request on the command line opens one interactive session instead of taking a single line of text and exiting; the session stays open until the owner leaves it.
- **FR-2**: The session owns the terminal while it is open: what the owner presses takes effect as it is pressed, without waiting for a line to be completed.
- **FR-3**: When the session ends by the owner leaving it, and when it ends after an unexpected failure, the terminal is returned to its ordinary state, with normal typing and ordinary line behaviour for whatever runs next.
- **FR-4**: Starting the client with an explicit operation still performs that operation, shows its result and ends without opening a session, exactly as before this change.
- **FR-5**: The horizontal arrow keys move the cursor one character inside the text being entered, and the beginning and the end of a line can be reached without deleting text.
- **FR-6**: Typed characters appear at the cursor position and deletion removes the character before the cursor, so any part of the request can be corrected rather than only its end.
- **FR-7**: In a request of several lines, the vertical arrow keys move the cursor between the lines of the text being entered.
- **FR-8**: Requests already sent come back in order through the vertical arrow keys when nothing lies above or below the cursor, are shown ready to edit, and can be sent again unchanged or after editing; every send is remembered once more, and the history lasts for the session.
- **FR-9**: Submitting sends the request while a line break adds another line to the same request, and a request of several lines reaches the agent as one request with its lines and their order preserved.
- **FR-10**: A block pasted at once appears whole in the request and is sent unchanged; the client imposes no limit of its own on the length of a single request, so a request of several thousand characters is neither cut nor dropped.
- **FR-11**: While a turn is running the session shows that work is going on; a single interrupt action abandons that turn, stops the client waiting for it, states in the session that it was interrupted, and returns the session to accepting requests.
- **FR-12**: While a turn is running the entered text keeps accepting what the owner types, so typing, moving the cursor and editing in the next request are possible before the current turn ends.
- **FR-13**: When a turn fails because the agent cannot be reached or refuses the request, the session stays open, says in the session what happened and what to do next, and accepts the next request instead of ending the input flow.
- **FR-14**: The session's own wording follows the owner's language, and the owner's request reaches the agent unaltered — neither rewritten, shortened nor decorated.

## User Stories

- As an owner, I want to start the client in a repository and land in one continuous session, so that I work with the agent instead of issuing one line at a time.
- As an owner, I want arrows to move the cursor and let me edit anywhere in my message, so that a typo costs a cursor move rather than retyping the whole request.
- As an owner, I want my earlier requests back through input history, so that refining a request does not mean retyping it.
- As an owner, I want to write several lines and paste a large block into one message, so that I can hand the agent a real specification or log without losing text.
- As an owner, I want to interrupt a running turn and keep working in the same session, so that a wrong direction is cheap to stop.
- As an owner, I want to keep typing while the agent works, so that my next message is ready when the current turn ends.
- As an owner, I want the session to stay open and explain itself when the agent cannot be reached or refuses, so that a failure does not throw me out of my work.
- As an owner, I want my terminal back to normal after the session ends, so that the rest of my machine stays usable whatever happened inside the session.

## Acceptance Criteria

- **AC-1**: Started with no request on the command line, a session appears with an input line and a work state, no request was given on the command line, and the session stays open until the owner leaves it.
- **AC-2**: A single arrow-key press moves the cursor inside the entered text before the request is submitted, showing that presses act as they arrive.
- **AC-3**: After the owner leaves a session, and after a session that ended through an unexpected failure, typing in the same terminal again shows normal echo and ordinary line behaviour.
- **AC-4**: An explicit operation still shows its result and ends without a session, and the client's behaviour for such operations is unchanged from before this change.
- **AC-5**: Horizontal arrows move the cursor one character at a time, the beginning and end of a line are reachable, characters typed mid-text appear at the cursor, and deletion removes the character before the cursor instead of the last character of the request.
- **AC-6**: In a request of several lines the vertical arrows move the cursor between its lines, and an edit made there changes only that position.
- **AC-7**: Previously sent requests come back in order through the vertical arrows at the boundaries of the text, are editable before resending, and a resent request is delivered again and remembered once more.
- **AC-8**: A request of several lines, entered with line breaks, reaches the agent as one request with the same lines in the same order.
- **AC-9**: A single request of several thousand characters pasted at once appears whole and reaches the agent unchanged, with nothing cut, dropped or reordered.
- **AC-10**: With a turn running, the interrupt action ends the wait, the session says the turn was interrupted, and the next request can be sent in the same session.
- **AC-11**: With a turn running, typing and cursor movement change the entered text before that turn ends, and that text can be sent as the next request when the turn ends.
- **AC-12**: With the agent unreachable or refusing, the session stays open, states the cause and the next step in the session's own language, and a later request in the same session is accepted.
- **AC-13**: A request typed in the owner's language reaches the agent with the same characters in the same order, while the session's own messages appear in that language and are more than raw failure text.
- **AC-14**: Overall judgement: a fresh session driven only by the keyboard reads as one terminal application that owns its input rather than as a prompt loop of a single ask-answer line, and the capabilities this milestone defers are absent by design rather than by defect.

## Work Packages

### 1. Opening the session and owning the terminal
- Starting the client with no request on the command line opens one interactive session instead of taking a single line of text and exiting; the session stays open until the owner leaves it.
- The session owns the terminal while it is open: what the owner presses takes effect as it is pressed, without waiting for a line to be completed.
- When the session ends by the owner leaving it, and when it ends after an unexpected failure, the terminal is returned to its ordinary state, with normal typing and ordinary line behaviour for whatever runs next.
- Starting the client with an explicit operation still performs that operation, shows its result and ends without opening a session, exactly as before this change.
- Started with no request on the command line, a session appears with an input line and a work state, no request was given on the command line, and the session stays open until the owner leaves it.
- A single arrow-key press moves the cursor inside the entered text before the request is submitted, showing that presses act as they arrive.
- After the owner leaves a session, and after a session that ended through an unexpected failure, typing in the same terminal again shows normal echo and ordinary line behaviour.
- An explicit operation still shows its result and ends without a session, and the client's behaviour for such operations is unchanged from before this change.

### 2. Editing the request at the cursor and recalling earlier requests
- The horizontal arrow keys move the cursor one character inside the text being entered, and the beginning and the end of a line can be reached without deleting text.
- Typed characters appear at the cursor position and deletion removes the character before the cursor, so any part of the request can be corrected rather than only its end.
- In a request of several lines, the vertical arrow keys move the cursor between the lines of the text being entered.
- Requests already sent come back in order through the vertical arrow keys when nothing lies above or below the cursor, are shown ready to edit, and can be sent again unchanged or after editing; every send is remembered once more, and the history lasts for the session.
- Horizontal arrows move the cursor one character at a time, the beginning and end of a line are reachable, characters typed mid-text appear at the cursor, and deletion removes the character before the cursor instead of the last character of the request.
- In a request of several lines the vertical arrows move the cursor between its lines, and an edit made there changes only that position.
- Previously sent requests come back in order through the vertical arrows at the boundaries of the text, are editable before resending, and a resent request is delivered again and remembered once more.

### 3. Requests of several lines and large pasted blocks
- Submitting sends the request while a line break adds another line to the same request, and a request of several lines reaches the agent as one request with its lines and their order preserved.
- A block pasted at once appears whole in the request and is sent unchanged; the client imposes no limit of its own on the length of a single request, so a request of several thousand characters is neither cut nor dropped.
- A request of several lines, entered with line breaks, reaches the agent as one request with the same lines in the same order.
- A single request of several thousand characters pasted at once appears whole and reaches the agent unchanged, with nothing cut, dropped or reordered.

### 4. Interrupting a running turn and typing while work goes on
- While a turn is running the session shows that work is going on; a single interrupt action abandons that turn, stops the client waiting for it, states in the session that it was interrupted, and returns the session to accepting requests.
- While a turn is running the entered text keeps accepting what the owner types, so typing, moving the cursor and editing in the next request are possible before the current turn ends.
- With a turn running, the interrupt action ends the wait, the session says the turn was interrupted, and the next request can be sent in the same session.
- With a turn running, typing and cursor movement change the entered text before that turn ends, and that text can be sent as the next request when the turn ends.

### 5. Session resilience, the owner's language and overall judgement
- When a turn fails because the agent cannot be reached or refuses the request, the session stays open, says in the session what happened and what to do next, and accepts the next request instead of ending the input flow.
- The session's own wording follows the owner's language, and the owner's request reaches the agent unaltered — neither rewritten, shortened nor decorated.
- With the agent unreachable or refusing, the session stays open, states the cause and the next step in the session's own language, and a later request in the same session is accepted.
- A request typed in the owner's language reaches the agent with the same characters in the same order, while the session's own messages appear in that language and are more than raw failure text.
- Overall judgement: a fresh session driven only by the keyboard reads as one terminal application that owns its input rather than as a prompt loop of a single ask-answer line, and the capabilities this milestone defers are absent by design rather than by defect.

## Scope Boundaries

- Opening an interactive session when the client is started with no request on the command line
- Keyboard control of the entered text: cursor movement, editing at the cursor, beginning and end of a line
- Input history: earlier requests recalled in order and editable before resending
- Requests of several lines assembled and sent as one request with the line breaks preserved
- Large pasted blocks accepted whole, with no length limit imposed by the client
- Interrupting a running turn from the session while it is in progress
- The input staying responsive while a turn runs
- A failed turn leaving the session open with a stated cause and next step
- The terminal returned to its ordinary state on leaving the session and after an unexpected failure
- Showing the answer progressively as it is produced, and sending the next request before the current answer ends (a later task of the same milestone)
- Marked-up rendering of replies and highlighted code (a later task of the same milestone)
- Display of agent actions with their targets and results (a later task of the same milestone)
- Diffs of file changes and confirmation of a file-changing action inside the session (a later task of the same milestone)
- A conversation kept across a restart of the client and continued in the same context (a later task of the same milestone)
- Any behaviour change in the engine, its operations or its published contract
- Removal or redesign of the client's existing non-interactive operations and their results
- Pixel-identical reproduction of another product's screen, and any capability of the reference product not listed in this specification

## Risks

- The engine answers a request with one final result, so within this task the visible progress of a turn is limited to a work state and the final result; the live answer belongs to the next task and a reviewer could mistake its absence for a defect here.
- Interrupting a running turn can only be guaranteed on the client's side — stop waiting and return to input; if the engine keeps working, the next turn may still contend with the previous one.
- Behaviour of arrows, line breaks and large pastes differs between terminals, so a behaviour verified in one terminal may differ in another.
- A paste that arrives as a burst of input can be misread as commands to the session, which the requirement that pasted text arrive whole forbids.
- Returning the terminal to its ordinary state after an unexpected failure is easy to get wrong, and a session that leaves the terminal unusable would block the owner from using the machine afterwards.
- The owner asked for functional parity with a reference product; only the enumerated behaviours can be judged here, and a reviewer could read the deferred capabilities as unfinished work instead of a different task of the milestone.
- Existing behaviour of the non-interactive operations could be disturbed while the interactive path is added, which the constraint against relaxing it forbids.
- The conversation exists only for the life of the session in this task, so an owner expecting it back after a restart will not find it until the later task lands.

## Open Questions

- None.

## Assumptions

- The interactive session is the default surface when the client is started without an operation, and an explicit operation keeps its non-interactive behaviour.
- Submitting sends the request and a distinct key combination inserts a line break; the exact keys are a reversible detail decided during implementation and made discoverable in the interface itself.
- The vertical arrows move between the lines of a request of several lines and recall history at the boundaries of the text; a recalled request is placed at the cursor ready to edit.
- A single dedicated key interrupts a running turn; interrupting abandons that turn and does not end the session.
- The client's own messages follow the owner's language, while the text the owner typed is passed on unchanged.
- Similarity to the reference product means the behaviours enumerated in this specification, not a reproduction of its screen.
- Showing the answer progressively, action display, diffs with confirmation, marked-up rendering of replies and a conversation kept across a restart belong to later tasks of the same milestone.
- Where the engine already asks its own confirmation for a change, this task neither duplicates nor removes that behaviour.
- The conversation lasts for the life of the session in this task; keeping it across a restart belongs to a later task.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- docs/engine-contract.md
- README.md
- CHANGELOG.md

## Revision History

- 1.0.0 — initial specification for the interactive terminal session with full keyboard input; scoped the milestone's input layer and deferred live answer display, marked-up rendering, action display, diffs with confirmation and a conversation kept across a restart to later tasks of the same milestone.
- 1.1.0 — grouped requirements and acceptance into five cohesive packages of at most four acceptance criteria each and removed implementation detail from prose.
- 1.2.0 — gave every work package an explicit title, kept requirement and acceptance indices as integers appearing exactly once, and removed the remaining implementation references from prose.
