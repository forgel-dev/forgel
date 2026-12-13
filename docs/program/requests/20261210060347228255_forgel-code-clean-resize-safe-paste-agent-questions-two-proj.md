# Feature: Forgel Code: clean resize, safe paste, agent questions, two project modes and slash-command entry

## Document Information

| Field | Value |
|-------|-------|
| Feature | Forgel Code: clean resize, safe paste, agent questions, two project modes and slash-command entry |
| Project | `forgel-1d2bf685` |
| Task | — |
| Plan | `20261210101435_make-the-forgel-code-terminal-client-red` |
| Repository | — |
| Status | Planned |
| Version | 1.0.0 |
| Created | 2026-12-10T06:03:47+00:00 |
| Source | Local console request (local) |
| Author | Forgel project agent |

## Research

- Claude Code's question contract: several questions, each with a few options carrying label and description, a multiSelect flag, a free-text escape hatch — https://code.claude.com/docs/en/agent-sdk/user-input
- Claude Code renders questions with radio buttons for single choice, checkboxes for multiple choice and an always available free-text answer — https://github.com/anthropics/claude-code/issues/115566
- Option labels mean predefined answers and anything else is the human's own typed answer — https://pkg.go.dev/github.com/dreamware-nz/askuserquestion-go
- A custom answer row deselects predefined options in single-select mode and coexists with them in multi-select mode — https://newreleases.io/project/github/Lexus2016/claude-code-studio/release/v5.5.0
- Slash entry: typing `/` opens a suggestion list that filters as the user types, arrows move the highlight, Enter accepts, and typing the full command works equally.

## Overview

The owner continues Forgel Code work with five remarks: (1) resizing the terminal leaves stray frame characters and garbage at the bottom of the screen; (2) pasting text containing a line break sends the message automatically instead of only filling the input; (3) agents need a universal question/answer mechanism — options plus a free-text answer, several questions shown as a list, a multi-select variant with checkboxes and free text, granted only to agents that need it — rendered in Forgel Code like Claude Code; (4) project selection has exactly two modes, an explicitly set project (by command or from the working folder) where only its own daemon messages are shown and everything is attributed to it, or no project where nothing is filtered, with inheritance from the engine removed; (5) the engine's commands are forwarded directly and entered through `/` with a suggestion list navigable by arrows and accepted with Enter while hand-typing also works.

## Product Intent

Make Forgel Code a genuinely usable, Claude Code-level interactive terminal client: a screen that stays correct when resized, an input that never sends what the owner did not send, a first-class structured question surface for the owner's decisions, two honest project modes (one explicit project or everything), and fast slash-command entry forwarding the engine's own commands.

## User Experience

In a folder inside an attached repository the project is active and only its messages appear, with everything typed attributed to it; with no project set the client shows every daemon message unfiltered. Agent questions appear as an option list with a free-text answer, several at once as a list, and multi-select ones with checkboxes. Typing `/a` narrows a suggestion list moved with arrows and accepted with Enter, while typing the command by hand still works. A multi-line paste fills the input and waits. Resizing redraws the screen cleanly.

## Roadmap

- The engine lets a granted agent pose structured questions with options, free text and multi-select, and returns the owner's answer to it.
- The engine's message stream carries an explicit project scope so a client can request one project or all messages.
- The client renders single- and multi-select questions with free-text answers and returns them to the engine.
- The client applies the two project modes and drops inheritance from the engine.
- The client offers slash-command suggestions with arrow and Enter handling while hand-typing keeps working.
- The client inserts a pasted multi-line text without sending it.
- The client redraws cleanly after a terminal resize.
- The real-terminal end-to-end verification covers all of it and fails on regression.

## Goals

- The screen is correct at any terminal size.
- A paste never sends a message by itself.
- Agents can obtain the owner's decisions through structured questions rendered like Claude Code.
- Project scoping is exactly one explicit project or everything.
- Commands are reachable through `/` with suggestions while hand-typing works.
- Every behaviour is proven in a real terminal.

## Non-Goals

- Redesigning the client's look.
- Implementing commands inside the client instead of forwarding them.
- Reworking the escalated unrelated changes.
- Changing how releases are audited or published.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| D-042 | Bottom-of-screen artefacts on resize must be removed. | New message, item 1 |
| D-043 | A pasted text with a line break must not send the message; it only fills the input. | New message, item 2 |
| D-044 | A universal agent question mechanism: options plus a free-text answer, several questions as a list, access granted only to agents that need it. | New message, item 3 |
| D-045 | Forgel Code renders questions as options with choose-or-type-your-own, like Claude Code. | New message, item 3 |
| D-046 | A separate multi-select variant with a checkbox UI and a free-text form is required. | New message, item 3 |
| D-047 | Exactly two project modes: an explicitly set project (by command or from the folder) where only its messages are shown and everything is attributed to it, or no project where every daemon message is shown unfiltered. | New message, item 4 |
| D-048 | Inheriting the project from the engine's current project is removed. | New message, item 4 |
| D-049 | The engine's commands are entered through `/` with a suggestion list navigable by arrows and accepted with Enter, and hand-typing must also work without breaking normal arrow and Enter behaviour. | New message, item 5 |
| D-050 | The free-text entry point may be excluded from the slash commands. | New message, item 5 |
| D-051 | Real-terminal end-to-end verification remains mandatory and must fail on a regression. | D-019, D-020, D-041 and the new message |

## Functional Requirements

- **FR-1**: Resizing the terminal leaves no artefacts: no stray frame characters, borders or misplaced text at the bottom of the screen.
- **FR-2**: Pasting text with line breaks inserts it into the input window and never sends the message.
- **FR-3**: A granted agent can ask a question with predefined options and can also receive the owner's own typed answer.
- **FR-4**: A question can accept several answers at once, with more than one option selected and a free-text answer added.
- **FR-5**: Several pending questions are presented together as a list and each is answered.
- **FR-6**: The question mechanism is generic; only agents granted access can use it.
- **FR-7**: The client shows a question as an option list with a custom-answer form and returns the answer to the asking agent.
- **FR-8**: The client shows a multi-select question with a distinct multiple-choice control and a free-text form.
- **FR-9**: With a project set explicitly by command or by the working folder, only that project's daemon messages appear, others are ignored, and everything sent is attributed to it explicitly.
- **FR-10**: With no project set, every daemon message appears and nothing is filtered.
- **FR-11**: The client no longer takes its project from the engine.
- **FR-12**: Typing `/` opens a filtered suggestion list of the engine's commands.
- **FR-13**: The suggestion list is navigable with the arrows, accepted with Enter, and hand-typing produces the same result.
- **FR-14**: The suggestion list does not break the ordinary behaviour of arrows and Enter.
- **FR-15**: A chosen or typed command is forwarded to the engine directly, and the free-text entry point is not offered as a slash command.
- **FR-16**: The real-terminal end-to-end verification covers resizing, pasting, single- and multi-select questions, both project modes and command entry.

## User Stories

- As the owner, I want a clean screen after resizing so that I can trust what I read.
- As the owner, I want a pasted multi-line text to wait in the input so that I do not send it by accident.
- As the owner, I want agent questions as options with my own answer possible so that I decide quickly.
- As the owner, I want checkboxes when several answers are valid so that I need not describe combinations in prose.
- As the owner, I want only my chosen project on screen so that it is unambiguous.
- As the owner, I want everything unfiltered when I chose no project.
- As the owner, I want `/` plus a couple of letters to bring up the command I need while still being able to type it.

## Acceptance Criteria

- **AC-1**: Repeated resizes in a real terminal leave no stray frame characters or misplaced text.
- **AC-2**: A pasted multi-line text fills the input and nothing is sent until the owner sends it.
- **AC-3**: A granted agent receives the selected option, and separately the owner's typed answer.
- **AC-4**: A multi-select question delivers exactly the selected options plus any free-text answer.
- **AC-5**: Several pending questions are shown as a list and all are answered.
- **AC-6**: An agent without access cannot pose a question.
- **AC-7**: With an explicit project, another project's message never appears and sent messages belong to the active project.
- **AC-8**: With no project set, messages from several projects all appear.
- **AC-9**: Starting outside an attached repository no longer activates the engine's project.
- **AC-10**: `/` plus a prefix shows matching commands, arrows move the highlight, Enter runs the command, and hand-typing runs the same command.
- **AC-11**: Arrows still move in the input and Enter still sends ordinary text when no suggestion list is open.
- **AC-12**: The real-terminal verification fails when any of these behaviours breaks.

## Work Packages

—

## End-to-end Scope

—

## Scope Boundaries

- Redesigning the client's look.
- Implementing commands inside the client instead of forwarding them.
- Reworking the escalated unrelated changes.
- Changing how releases are audited or published.
- The client stays a thin UI over the engine's commands and does not talk to the model, read project files or run checks.
- The client imports no engine internals.
- Stubs, fake screens, recorded transcripts and simulated input are not accepted as end-to-end evidence.
- Tests that read documentation text remain forbidden.
- The delivered look, colours and two-row working-state section stay in force.
- The escalated pending unrelated changes are outside this request.

## Risks

- Resize artefacts may recur at some sizes or during a running answer.
- Paste handling may still trigger the send path on terminals that deliver a paste as typed characters.
- The question mechanism may expand into a general interview framework and delay the rest.
- Question routing may be confused with the engine's approval gates.
- Project filtering may hide a needed message or leak another project's if the stream lacks a reliable project identity.
- Suggestion key handling may conflict with arrow behaviour on long wrapped lines and with Enter sending text.
- A single long real-terminal session may become slow and flaky.

## Open Questions

- None.

## Assumptions

- A predefined option clears a typed custom answer in single-select mode; in multi-select a typed answer coexists with checked options.
- An agent without the question mechanism continues or stops as it does today.
- The planner and the product agent are granted the mechanism in this release; others can be granted later without client changes.
- A question has a small number of options plus a free-text answer, and several questions are answered before the agent continues.
- The free-text entry point is the only command excluded from the suggestion list.
- Suggestions match by command prefix and all matches are listed with the first highlighted.
- The unfiltered mode is reached by clearing the project through the client's own selection.
- The delivered screen, colours, logo and working-state section stay unchanged except where this request requires otherwise.

## Related Documents

- `docs/program/decisions.md`
- `docs/program/state.md`

## Revision History

- 1.0.0 — 2026-12-10 — Initial request recorded.
