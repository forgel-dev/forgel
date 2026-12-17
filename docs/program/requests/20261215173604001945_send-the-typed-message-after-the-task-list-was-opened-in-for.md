# Feature: Send the typed message after the task list was opened in Forgel Code

## Document Information

| Field | Value |
|-------|-------|
| Feature | Send the typed message after the task list was opened in Forgel Code |
| Project | `forgel-1d2bf685` |
| Task | — |
| Plan | — |
| Repository | — |
| Status | New |
| Version | 1.0.0 |
| Created | 2026-12-15T17:36:04+00:00 |
| Source | Local console request (local) |
| Author | Forgel project agent |

## Research

- None recorded.

## Overview

The owner reports that pressing Enter in the Forgel Code input window does not send the typed message after the task list command was entered: the command shows no content, that empty output stays on the screen and takes over the keyboard, so the first Enter neither reaches the dialog nor sends the message. The request is to make Enter send the typed message again in every state the session can be in after the task list was opened, including an empty list or no current release, and to make an empty task list state plainly that there is nothing to show instead of leaving an area that holds the input.

## Product Intent

Forgel Code stays a responsive interactive terminal client: whatever the session shows, typing a message and pressing Enter sends it, and a view that has nothing to display never takes the keyboard away from the owner.

## User Experience

The owner opens the task list, sees that there is nothing to show (or sees the list), types a message in the input window and presses Enter once. The message appears in the dialog and the answer follows, exactly as it does when the task list was never opened. The task list still walks its own entries with the arrows while the input window holds no text, closes with Escape and on sending a message, and an empty list says so in words instead of showing a blank area.

## Roadmap

- None stated.

## Goals

- Enter sends the typed message after the task list command in every situation, including an empty task list.
- An empty task list never intercepts the input and says plainly that there is nothing to show.

## Non-Goals

- Redesigning the task list, its colours, its navigation or the selected task's detail view.
- Changing the engine's task listing or release reporting.
- Changing how other client commands or agent questions take the keyboard.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| D-082 | Pressing Enter in the Forgel Code input window must send the typed message; the current failure to send is a defect to fix. | Owner's message, item 1 of the earlier request (D-073) |
| D-083 | The Enter failure appears after the task list command: without it messages are sent, while the empty output of the command stays on the screen and intercepts the input, so this situation must be fixed. | Owner's current message |

## Functional Requirements

- **FR-1**: Pressing Enter in the input window sends the typed message in every state of the session, including immediately after the task list was opened, whether the list shows tasks, shows nothing, or reports that there is no current release.
- **FR-2**: A task list with nothing to show never holds the keyboard, never swallows Enter and never leaves an area on the screen that intercepts later typing; a single Enter on a typed message sends it.
- **FR-3**: The task view keeps its own keys only while the input window holds no text; once the owner types, the typed text belongs to the message being composed and Enter sends it, as it does when no task view is open.
- **FR-4**: When the typed message is sent while the task list or a task's detail is open, the view closes so the owner's message and the answer occupy the dialog.
- **FR-5**: An empty task list or a missing current release is stated in words rather than shown as a blank area.
- **FR-6**: An answer the session shows for a message sent after the task list was opened is the same answer the same message produces in a session where the task list was never opened.

## User Stories

- As the owner I want the first Enter after opening the task list to send what I typed, so that a view with nothing to show never makes me press twice or wonder where my message went.
- As the owner I want an empty task list to say that there is nothing to show, so that a blank area does not leave me guessing where the input went.

## Acceptance Criteria

- **AC-1**: After the task list was opened for a project with no current release or no tasks, typing a message and pressing Enter once sends it and the answer appears in the dialog.
- **AC-2**: After the task list was opened for a project with tasks, including while a task's detail is open, typing a message and pressing Enter once sends it.
- **AC-3**: An empty task list is displayed as an explicit statement, and Escape returns the keyboard to the input window with nothing left on the screen.
- **AC-4**: The first Enter after the task list command sends the typed message without a second press.
- **AC-5**: The behaviour is verified in a real interactive terminal session in the client's own terminal gate, covering the sequence: task list command with nothing to show, typing a message, Enter sends it.

## Work Packages

—

## End-to-end Scope

—

## Scope Boundaries

- Redesigning the task list, its colours, its navigation or the selected task's detail view.
- Changing the engine's task listing or release reporting.
- Changing how other client commands or agent questions take the keyboard.
- The verification is the real interactive terminal session of the client; simulated input and stand-ins are not acceptance evidence.
- The previously delivered client behaviour stays in force: the framed input window, the structured task list with navigation, colours and detail view, the working-state section, resize behaviour and the real-time progress display.
- The client stays a thin client over the engine's own commands and carries out nothing of them itself.

## Risks

- The task view may keep the keyboard in a situation the fix does not cover, such as a list that draws no rows because the window leaves no room for it.
- Closing the task view on send may hide a list the owner was still reading if the view's keys are given up too early.

## Open Questions

- None.

## Assumptions

- The fix belongs to the Forgel Code client; the engine's task listing and release reporting are unchanged.
- The empty-output behaviour the owner observed is the task list view left open with nothing to show; any other command whose output is empty is outside this request.

## Related Documents

- `docs/program/decisions.md`
- `docs/program/state.md`

## Revision History

- 1.0.0 — 2026-12-15 — Initial request recorded.
