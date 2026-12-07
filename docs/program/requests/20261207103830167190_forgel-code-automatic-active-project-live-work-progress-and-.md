# Feature: Forgel Code: automatic active project, live work progress, and correct long-line keyboard navigation

## Document Information

| Field | Value |
|-------|-------|
| Feature | Forgel Code: automatic active project, live work progress, and correct long-line keyboard navigation |
| Project | `forgel-1d2bf685` |
| Task | — |
| Plan | — |
| Repository | — |
| Status | New |
| Version | 1.0.0 |
| Created | 2026-12-07T10:38:30+00:00 |
| Source | Local console request (local) |
| Author | Forgel project agent |

## Research

- None recorded.

## Overview

The owner reports four further issues in the Forgel Code terminal client. First, the active project must be determined automatically from the current folder: when the folder lies inside a repository that belongs to a project, that project becomes active when the client starts. Second, when the client is started outside any repository attached to a project, it must inherit the project the engine is currently working on and show it as active. Third, the client must display the current progress of the running task or release in real time instead of silently handing the task to the engine and printing nothing afterwards. Fourth, keyboard up/down navigation must behave correctly on long lines: on a long final line the Down key must move to the end of the line instead of doing nothing, and the same start/end behaviour must apply across long wrapped lines so the whole text can be reached rather than only the part before the wrap.

## Product Intent

Forgel Code should feel like a normal session in the right project without any manual selection: the folder decides, and when the folder decides nothing the engine's own current project is used. While work runs, the owner must see it progressing rather than a silent wait. Navigating input with the keyboard must behave like a normal text editor, including on long, wrapped lines.

## User Experience

The owner opens the client in a folder inside a repository that belongs to a project and the header already shows that project as active, with its task list and work state. The owner opens the client elsewhere and the client shows the project the engine is working on. The owner sends a task and watches its progress appear and update while the engine works, instead of an empty screen. The owner types a long message that wraps over several rows and moves with Up and Down through the whole text — reaching the end of the last, wrapped row with Down and the beginning of the first with Up — instead of being stuck on the visible fragment.

## Roadmap

- Active project resolved automatically from the startup folder when that folder lies inside a repository attached to a project
- Active project inherited from the project the engine is currently working on when the startup folder lies in no attached repository
- Live, updating progress of the current task and release shown while the engine works
- Keyboard up/down navigation across wrapped long lines, including reaching the end of the last line and the start of the first
- Real-terminal verification of all four behaviours, failing when any of them regresses

## Goals

- Remove the need to select the active project by hand in the common cases
- Make long-running work visible while it happens
- Make keyboard navigation of input correct on long wrapped lines
- Prove all of it in a real terminal

## Non-Goals

- Changing the engine's own project selection rules
- Introducing mouse-driven editing beyond what already works
- Adding a second client or a web interface

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| D-037 | The active project is determined automatically from the current folder: when the folder lies inside a repository that is attached to a project, that project is set active at start. | message 1 of the new remarks |
| D-038 | When the client runs outside a repository attached to a project, the project is inherited from the engine's current project and shown as active in the client as well. | message 2 of the new remarks |
| D-039 | The client must show current progress on the task or release in real time; today the task goes to the engine and nothing more is printed. | message 3 of the new remarks |
| D-040 | Up/Down work when moving between lines but on long lines do not reach the start or the end; Down on a long last line must move to the end of the line, which today does nothing and shows only the part of the line before the wrap. | message 4 of the new remarks |
| D-041 | The four remarks are the next part of the same client work; the previously delivered screen, colour and real-terminal requirements stay in force. | the conversation about the client screen, plus this message |

## Functional Requirements

- **FR-1**: When the client starts in a folder that lies inside a repository attached to a project, that project is shown as the active project without any manual selection step.
- **FR-2**: When the client starts in a folder that lies in no repository attached to a project, the project the engine is currently working on is shown as the active project.
- **FR-3**: When neither rule yields a project, the client states plainly that no project is active, as it does today.
- **FR-4**: The automatically determined active project is the one used for the work-state section and the task list, and other projects are never mixed in.
- **FR-5**: After a task is sent, the client shows the progress of that work and keeps updating it while the engine works, instead of printing nothing until the answer arrives.
- **FR-6**: The progress shown covers the current task and, when a release is running, the current release stage, so the owner can tell what is happening and that work is moving.
- **FR-7**: When the work finishes, the client settles into its normal state and the completed result is shown as it is today.
- **FR-8**: Up and Down move the cursor between the visual rows of a long wrapped input line, not only between the rows of short lines.
- **FR-9**: Pressing Down on the last row of the input moves the cursor to the end of the text; pressing Up on the first row moves it to the beginning.
- **FR-10**: Because of that, the whole long line can be reached and edited, including the part after the wrap.
- **FR-11**: The existing real-terminal verification still fails on repeated status output, a vanishing selection and a delayed keystroke, and it now also covers the four behaviours above.
- **FR-12**: How the project was determined (from the folder or inherited from the engine) is understandable to the owner from the client's own screen.

## User Stories

- As the owner, I want the client to open with the right project already active so that I do not have to select it every time.
- As the owner, I want to see the task and release progress live so that I know the engine is working and what it is doing.
- As the owner, I want Up and Down to reach every part of a long wrapped line so that I can fix text wherever it is.

## Acceptance Criteria

- **AC-1**: Starting the client inside an attached repository shows that project as active with no manual action.
- **AC-2**: Starting the client outside any attached repository shows the engine's current project as active, and says plainly when there is none.
- **AC-3**: Sending a task makes progress visible in the client while the engine works and keeps it updating until the work ends.
- **AC-4**: In a long wrapped input line, Down reaches the end of the text and Up reaches the beginning, and every row of the line can be reached.
- **AC-5**: Real-terminal verification covers the automatic project selection, the live progress and the long-line navigation and fails when one of them regresses, while still failing on repeated status output, a vanishing selection and a delayed keystroke.

## Work Packages

—

## End-to-end Scope

—

## Scope Boundaries

- Changing the engine's own project selection rules
- Introducing mouse-driven editing beyond what already works
- Adding a second client or a web interface
- The client remains a normal terminal application: it keeps the terminal's own scrollback, text selection and clipboard, and never reprints status on scroll, selection or idle.
- Work-state display stays compact, as already established, and the new progress display does not turn into a scrolling log that breaks selection.
- Automatic project selection never overrides an explicit selection the owner makes during the session.
- The change preserves the single client surface; no second client or alternative entry point is introduced.

## Risks

- Live progress that redraws by reprinting would reintroduce the repeated-output and lost-selection defects.
- Inheriting the engine's project could conflict with a folder-derived project; the precedence must stay clear.
- Very long or streaming progress could break the compact work-state design.
- Keyboard navigation fixes could regress existing multiline editing behaviour.

## Open Questions

- None.

## Assumptions

- Folder-derived project takes precedence over the inherited engine project, and an explicit selection during the session overrides both for the rest of the session.
- 'Progress in real time' means the current task and release stage are shown and updated while work runs, not a full streaming transcript.
- Up/Down navigate by visual rows of the wrapped input line, so Down on the last visual row goes to the end of the text and Up on the first goes to the beginning.
- The real-terminal verification is extended rather than replaced, and the existing scenarios remain in force.

## Related Documents

- `docs/program/decisions.md`
- `docs/program/state.md`

## Revision History

- 1.0.0 — 2026-12-07 — Initial request recorded.
