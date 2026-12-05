# Feature: Forgel Code: compact current-work header, startup identity with versions, and visually separated screen regions

## Document Information

| Field | Value |
|-------|-------|
| Feature | Forgel Code: compact current-work header, startup identity with versions, and visually separated screen regions |
| Project | `forgel-1d2bf685` |
| Task | — |
| Plan | — |
| Repository | — |
| Status | New |
| Version | 1.0.0 |
| Created | 2026-12-05T18:50:40+00:00 |
| Source | Local console request (local) |
| Author | Forgel project agent |

## Research

- None recorded.

## Overview

The owner reviewed Forgel Code and reported three usability defects: startup prints the entire completed-task history as one continuous list, startup does not show product identity and versions, and the screen regions are not visually distinct. The client must instead show a compact project-scoped work-state section of at most two rows, an ASCII logo with the engine version and Forgel Code version, and clearly colored screen regions with a bordered input window, while preserving normal terminal typing, scrolling, selection, and copying. The release is also to be replanned before continuing, carrying over already-started work instead of restarting it.

## Product Intent

Forgel Code should behave like a polished terminal application rather than a console that dumps engine output. On start the owner should immediately see where they are: the selected project, the one task being worked on, the one just finished, and the one coming next, with counts where relevant. The owner should also see the product identity and the versions in play, and should be able to tell the screen regions apart at a glance instead of reading one undifferentiated stream of text. The client already behaves like Claude Code and must keep that behavior: nothing added for this feature may disturb typing, scrolling, selecting, or copying.

## User Experience

The owner runs `forgel` in a repository inside a real terminal. The first screen shows an ASCII logo, the engine version, and the Forgel Code version, plus a compact working-state section of at most two rows: the task currently in progress, the last completed task with how many are completed, and the next queued task with how many are still queued. This section covers only the selected project and plainly states when no project is selected. The owner does not have to scroll past, or pick the current task out of, a long uniform list of finished work. While working, the current project, task list, current work, and input window are distinguishable at a glance by color, and the input window is drawn inside a border, so the owner always knows where they are typing. Typing, scrolling, selecting, and copying behave exactly as in a normal terminal application.

## Roadmap

- None stated.

## Goals

- On startup, replace the full completed-task history dump with a dedicated project-scoped work-state section of at most two rows showing the task in progress, the last completed task with its completed count, and the next queued task with its queued count.
- On startup, show an ASCII logo together with the engine version and the Forgel Code version.
- Make the current project, the task list, the current work area, and the input window visually distinguishable by color, with a visible border around the input window.
- Keep normal terminal behavior intact: typed characters appear immediately, selection and copying remain stable, and status output is not reprinted on scrolling, mouse selection, or resizing.
- Replan the release before continuing execution, preserving already-started work rather than starting over.

## Non-Goals

- Changing how the engine records, orders, or counts tasks and projects.
- Redesigning the dialog, the answers, the diffs, or the markdown rendering beyond the sectioning requested here.
- Changing the scripted or non-interactive output of the client.
- Adding new commands or changing existing commands.
- Mixing tasks from other projects into the work-state section.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| D-032 | Startup must not print the entire history of completed tasks as one continuous list; instead there is a dedicated section of the screen of at most two rows showing the current task, the last completed task with a completed count when there are any, and the next task in the queue with a remaining-queued count when there are any. | Owner message 'Замечания по Forgel Code', item 1 |
| D-033 | The task section shows only tasks of the current project; when no project is selected it says so instead of showing tasks of other projects. | Owner message 'Замечания по Forgel Code', item 1 |
| D-034 | On start the client shows an ASCII logo together with the engine version and the Forgel Code version. | Owner message 'Замечания по Forgel Code', item 2 |
| D-035 | The screen's regions — current project, task list, input window, and current work — are made visibly distinct with different colors, and the input window has a border. | Owner message 'Замечания по Forgel Code', item 3 |
| D-036 | Replan the release before continuing execution. | Owner's latest message: 'Перепланируй релиз' |

## Functional Requirements

- **FR-1**: On interactive startup, the client must not print the whole history of completed tasks as one continuous list; it must show a dedicated working-state section of the screen no more than two rows tall.
- **FR-2**: The working-state section must state the task currently being worked on.
- **FR-3**: The working-state section must state the last completed task together with the number of completed tasks when there is at least one completed task.
- **FR-4**: The working-state section must state the next task in the queue together with the number of tasks still queued when the queue is not empty.
- **FR-5**: The working-state section must show only tasks of the currently selected project and must never mix tasks from different projects.
- **FR-6**: When no project is selected, the section must state that no project is selected and must show no task from any project.
- **FR-7**: The working-state section must keep showing the correct current, last completed, and next task as work moves, without printing a new line for every change and without reprinting on scroll, selection, or resize.
- **FR-8**: On startup the client must show an ASCII logo together with the engine version and the Forgel Code version.
- **FR-9**: The current project, the task list, the current work area, and the input window must be visually distinguishable from each other by color.
- **FR-10**: The input window must be drawn inside a visible border.
- **FR-11**: The client must still echo typed characters without a visible delay.
- **FR-12**: The client must not print its status message again on scrolling, mouse selection, or window resize.
- **FR-13**: A mouse selection in the terminal must stay put and remain copyable, including over the new startup screen and section borders.
- **FR-14**: An answer containing a diff or formatted markdown must still be drawn correctly with the new startup screen and sectioning in place.
- **FR-15**: The client's real-terminal end-to-end verification must cover the new startup screen and sectioning and must keep failing on repeated status output, a vanishing selection, and a delayed keystroke.

## User Stories

- None stated.

## Acceptance Criteria

- **AC-1**: A real-terminal run of the real client against the real engine, on a project with a selected project and task history, shows a working-state area of at most two rows naming the task in progress, the last completed task, and the next queued task, with completed and queued counts, and does not print the full history of completed tasks.
- **AC-2**: A real-terminal run of the real client with no project selected states that no project is selected and shows no task from any project.
- **AC-3**: A real-terminal run of the real client shows an ASCII logo with the engine version and the Forgel Code version on the first screen.
- **AC-4**: In a real terminal, the current project, the task list, the current work area, and the input window are told apart by color, and the input window is enclosed by a visible border.
- **AC-5**: In a real terminal, scrolling, selecting text with the mouse, copying it, and resizing the window produce no repeated status output and no lost selection.
- **AC-6**: In a real terminal, typed characters appear immediately, including with the new startup screen and section borders present.
- **AC-7**: The real-terminal end-to-end verification of the client fails when the startup screen loses its logo, versions, compact task section, or section borders, and keeps failing on repeated status output, a vanishing selection, and a delayed keystroke.

## Work Packages

—

## Scope Boundaries

- Changing how the engine records, orders, or counts tasks and projects.
- Redesigning the dialog, the answers, the diffs, or the markdown rendering beyond the sectioning requested here.
- Changing the scripted or non-interactive output of the client.
- Adding new commands or changing existing commands.
- Mixing tasks from other projects into the work-state section.
- The feature must work in a real terminal, not only against stubs or simulated input.
- The existing terminal end-to-end verification remains the gate; a skipped or stub-based check never counts as a pass.
- Engine task and project facts must be consumed as the engine reports them; the client must not invent counts, ordering, or task membership.
- The client must remain a normal terminal application: the terminal's own scrollback, selection, and clipboard must keep working.
- Color distinction must degrade acceptably on terminals without color support; sections must still be tellable apart by borders or markers.
- Work happens on the currently released client version as a new version; a published tag is never rewritten.
- The release must be replanned before continuing execution, and already-started work on the compact work-state section should be carried over into the new plan rather than restarted from scratch.

## Risks

- A header area redrawn in place can reintroduce the earlier repeated status printing or break the terminal's own scrollback and selection.
- Showing or updating the working-state section while the owner scrolls or selects can steal or clear the selection.
- Colors can render unreadably on terminals without color support; the sections must still be tellable apart there.
- The counts and next task depend on engine data that may be absent or stale, so a wrong or mixed list can mislead the owner.
- The new startup drawing can slow the first paint or the keystroke path, reintroducing the typing delay.
- The real-terminal verification can become flaky in a container, and a flaky check is never a pass.
- Replanning the release can lose in-flight work if the already-started compact work-state task is not carried over.

## Open Questions

- None.

## Assumptions

- The logo is drawn from the product's own brand mark and is shown on every interactive start, not only the first.
- The working-state section stays visible and correct as work moves and refreshes in place rather than appending a new line per change.
- Counts are shown only when there is something to count; with nothing completed or queued, the corresponding part is omitted rather than shown as zero.
- The Forgel Code version is the client's own version, and the engine version is what the engine reports.
- The visual distinction uses the client's existing color support and falls back to borders and markers on a terminal without color.
- Scripted and redirected output keeps its current plain form.
- The exact palette, logo artwork, and compact-section wording are left to implementation within the stated behavior and constraints.

## Related Documents

- `docs/program/decisions.md`
- `docs/program/state.md`

## Revision History

- 1.0.0 — 2026-12-05 — Initial request recorded.
