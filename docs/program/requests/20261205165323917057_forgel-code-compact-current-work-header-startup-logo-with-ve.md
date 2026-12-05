# Feature: Forgel Code: compact current work header, startup logo with versions, and clearly separated screen sections

## Document Information

| Field | Value |
|-------|-------|
| Feature | Forgel Code: compact current work header, startup logo with versions, and clearly separated screen sections |
| Project | `forgel-1d2bf685` |
| Task | — |
| Plan | `20261205174242_rework-the-forgel-code-terminal-client-s` |
| Repository | — |
| Status | Planned |
| Version | 1.0.0 |
| Created | 2026-12-05T16:53:23+00:00 |
| Source | Local console request (local) |
| Author | Forgel project agent |

## Research

- None recorded.

## Overview

The owner reviewed the released Forgel Code client and reported three defects. On start the client prints the entire history of completed tasks as one continuous list, without choosing the current one; it should instead show a small dedicated section of the screen of no more than two rows stating the task in progress, the last completed task with a count of completed tasks, and the next task with a count of tasks still queued — only for the selected project, and stating plainly that no project is selected when none is. On start the client should also show an ASCII logo together with the engine version and the Forgel Code version. Finally, the screen's regions — current project, task list, input window and current work — should be visually distinct: different colours and a border around the input window. All of this must hold in a real terminal and must not reintroduce the earlier defects of repeated status output, a vanishing selection or a lagging keystroke, and it is proven by the real-terminal end-to-end verification the client already carries.

## Product Intent

Forgel Code should behave like a polished terminal application rather than a console that dumps engine output: on start the owner immediately sees where they are (project, the one task being worked on, the one just finished, the one coming next, with counts), sees the product's identity and the versions in play, and can tell the screen's regions apart at a glance instead of reading one undifferentiated stream of text. The client already behaves like Claude Code and must keep that behaviour: nothing it adds may disturb typing, scrolling, selecting or copying.

## User Experience

The owner runs `forgel` in a repository inside a real terminal. The first screen shows an ASCII logo, the engine version and the Forgel Code version, and a compact working-state section of at most two rows: the task currently in progress, the last completed task with how many are completed, and the next queued task with how many are still queued — all for the selected project only, and a plain statement that no project is selected when none is. The owner does not have to scroll past, or pick out the current task from, a long uniform list of finished work. While working, the project, the task list, the current work and the input window are distinguishable at a glance by colour, and the input window is drawn inside a border, so the owner always knows where they are typing. Typing, scrolling, selecting and copying behave exactly as in a normal terminal application.

## Roadmap

- Replace the startup dump of the full task history with a compact working-state section that shows only the task in progress, the last completed task and the next queued task for the selected project, with counts and an explicit no-project state
- Show an ASCII logo together with the engine version and the Forgel Code version on start
- Give the screen's regions — current project, task list, current work and input window — distinct colours and a border around the input window
- Extend the client's real-terminal end-to-end verification to cover the new startup screen and sectioning, and to keep failing on repeated status output, a vanishing selection and a delayed keystroke

## Goals

- The owner sees at a glance, on the first screen, which single task is being worked on, what was just finished and what comes next, for the selected project only
- The owner can tell the product identity and the two versions in play from the first screen
- The owner can tell the screen's regions apart and always knows where they are typing
- All of this holds in a real terminal without the earlier regressions of repeated output, lost selection or typing delay

## Non-Goals

- Changing how the engine records, orders or counts tasks and projects
- Redesigning the dialog, the answers, the diffs or the markdown rendering beyond the sectioning asked for
- Any change to the scripted or non-interactive output of the client
- Adding new commands or changing existing ones

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| D-028 | Startup must not print the entire history of completed tasks as one continuous list; instead there is a dedicated section of the screen of at most two rows showing the current task, the last completed task (with a count of completed tasks when there are any) and the next task in the queue (with a count of the remaining queued tasks when there are any) | Owner's message, remark 1 |
| D-029 | The task section shows only tasks of the current project; when no project is selected it says so instead of showing tasks of other projects | Owner's message, remark 1 |
| D-030 | On start the client shows an ASCII logo together with the engine version and the Forgel Code version | Owner's message, remark 2 |
| D-031 | The screen's regions — current project, task list, input window and current work — are made visibly distinct with different colours, and the input window has a border | Owner's message, remark 3 |

## Functional Requirements

- **FR-1**: On start the client shows a dedicated working-state section of the screen no more than two rows tall
- **FR-2**: That section states the task currently being worked on
- **FR-3**: That section states the last completed task together with the number of completed tasks when there is at least one
- **FR-4**: That section states the next task in the queue together with the number of tasks still queued when the queue is not empty
- **FR-5**: That section shows only tasks of the currently selected project and never mixes tasks of different projects
- **FR-6**: When no project is selected, the section states that no project is selected and shows no task of any project
- **FR-7**: The working-state section keeps showing the correct current, last completed and next task as work moves, without printing a new line for every change
- **FR-8**: On start the client no longer prints the whole history of completed tasks as one continuous list
- **FR-9**: On start the client shows an ASCII logo together with the engine version and the Forgel Code version
- **FR-10**: The current project, the task list, the current work and the input window are visually distinguishable from each other by colour
- **FR-11**: The input window is drawn inside a visible border
- **FR-12**: The client still echoes typed characters without a visible delay and never prints its status message again on scrolling, mouse selection or window resize
- **FR-13**: A mouse selection in the terminal still stays and can be copied, including over the new startup screen and section borders
- **FR-14**: An answer containing a diff or formatted markdown is still drawn correctly with the new startup screen and sectioning in place

## User Stories

- As the owner, I want the first screen to tell me the one task being worked on, the one just finished and the one coming next with their counts, so that I do not have to read a long uniform list to find out where the work stands
- As the owner, I want tasks of other projects never to be mixed into the task section, so that what I see belongs to the project I am working in
- As the owner, I want to be told plainly when no project is selected, so that I am not misled by an empty or foreign task list
- As the owner, I want the logo and both versions on the first screen, so that I know what I am running
- As the owner, I want the screen's regions to be visually distinct and the input window enclosed in a border, so that I can see immediately where I am typing
- As the owner, I want typing, scrolling, selecting and copying to keep behaving like a normal terminal application after these changes

## Acceptance Criteria

- **AC-1**: A real terminal run of the real client against the real engine on a project with a selected project and task history shows a working-state area of at most two rows naming the task in progress, the last completed task and the next queued task, with the completed and queued counts, and does not print the full history of completed tasks
- **AC-2**: A real terminal run of the real client with no project selected states that no project is selected and shows no task of any project
- **AC-3**: A real terminal run of the real client shows an ASCII logo with the engine version and the Forgel Code version on the first screen
- **AC-4**: In a real terminal the project, the task list, the current work and the input window are told apart by colour, and the input window is enclosed by a visible border
- **AC-5**: In a real terminal, scrolling, selecting text with the mouse, copying it and resizing the window produce no repeated status output and no lost selection
- **AC-6**: In a real terminal, typed characters appear immediately, including with the new startup screen and borders present
- **AC-7**: The real-terminal end-to-end verification of the client fails when the startup screen loses its logo, versions, compact task section or section borders, and keeps failing on repeated status output, a vanishing selection and a delayed keystroke

## Work Packages

—

## Scope Boundaries

- Changing how the engine records, orders or counts tasks and projects
- Redesigning the dialog, the answers, the diffs or the markdown rendering beyond the sectioning asked for
- Any change to the scripted or non-interactive output of the client
- Adding new commands or changing existing ones
- The client must remain a normal terminal application: no reprinting on scroll or selection, no lost selection, no typing delay, and the terminal's own scrollback, selection and clipboard keep working
- The change covers only the Forgel Code client's own screen; the engine's task and project facts are consumed as they are, not invented
- The existing terminal end-to-end verification remains the gate: a skipped or stub-based check never counts as a pass
- Work happens on the currently released client version as a new version; a published tag is never rewritten

## Risks

- A header area redrawn in place can reintroduce the earlier repeated status printing or break the terminal's own scrollback and selection
- Showing the working-state section while the owner scrolls or selects can steal or clear the selection
- Colours can render unreadably on terminals without colour support; the sections must still be tellable apart there
- The counts and the next task depend on engine data that may be absent or stale, so a wrong or mixed list can mislead the owner
- The new startup drawing can slow the first paint or the keystroke path, reintroducing the typing delay
- The real-terminal verification can become flaky in a container, and a flaky check is never a pass

## Open Questions

- None.

## Assumptions

- The logo is drawn from the product's own brand mark and is shown on every interactive start, not only on the first
- The working-state section stays visible and correct as work moves, and refreshes without appending a new line per change
- The counts are shown only when there is something to count; with nothing completed or queued the corresponding part is omitted rather than shown as zero
- The version of Forgel Code is the client's own version and the engine version is what the engine reports
- The visual distinction uses the client's existing colour support and degrades to borders and markers on a terminal without colour
- The scripted and redirected output keeps its current plain form

## Related Documents

- `docs/program/decisions.md`
- `docs/program/state.md`

## Revision History

- 1.0.0 — 2026-12-05 — Initial request recorded.
