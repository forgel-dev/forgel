# Task Spec: Forgel Code shows the project's running work as it moves

## Document Information

| Field | Value |
|-------|-------|
| Feature | Forgel Code shows the project's running work as it moves |
| Project | — |
| Task | `20261213195445_forgel-code-shows-the-project-s-running-` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-13T22:03:59+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The client does not show the active project's running work truthfully as it moves. It reprints completed-task history instead of showing a compact work area, an update can disturb text outside the work area and scroll the screen, another project's work can appear, a session started inside a project's repository does not show that project's work, a session with no project names a project of its own or takes the engine's project, and the terminal session can end with a terminal-protocol failure.

**Outcome:** The client shows the active project's running work in a work area of at most two rows naming the task now in progress, the task that has just finished with a completed count when there is one, and the next queued task with a remaining-queued count when there is one. As work moves from one task to the next without the owner sending anything, the work area updates in place, rewrites only its own rows, changes no row outside it, never scrolls the screen and never reprints completed-task history. A selection over text outside the work area is untouched and copies unchanged, and a copy of the work area's own rows is whatever stands there at the moment of copying. A session started in a folder inside a repository attached to a project shows that project's work only; a session with no project set by the folder shows the daemon's work unfiltered, does not name a project of its own and never takes the engine's project. The terminal session completes without a terminal-protocol failure.

## Product Intent

The owner wants Forgel Code to be a truthful operative view of the running work: a compact work area that moves with the work instead of a reprinting log, exactly two project modes where only the active project's work is shown or everything when no project is set, and a terminal session that ends normally.

## User Experience

The owner starts the client inside a repository attached to a project and sees a work area of at most two rows naming the running task, the last finished task and the next queued task with their counts. As the engine moves from one task to the next and the owner types nothing, the two rows change while everything outside them stays put and the screen does not scroll; the owner can select text elsewhere and copy it unchanged, and copying the work area's rows yields whatever stands there at that moment. Started with no project, the client shows everything the daemon reports, unfiltered, and does not claim a project. The session ends normally and the terminal stays usable.

## Roadmap

—

## Goals

- The work area names the running, just-finished and next queued task with counts in at most two rows.
- The work area moves in place as the work moves without reprinting history, rewriting only its own rows, changing nothing outside and never scrolling.
- A selection outside the work area survives and copies unchanged; the work area's own rows copy as they stand.
- A session in a project's repository shows that project's work only.
- A session with no project shows everything unfiltered and names no project.
- The terminal session completes without a terminal-protocol failure.

## Non-Goals

- The logo, version identity block, region colouring and input-window border.
- Resize artefacts, paste behaviour, agent question rendering, command suggestions and long-line arrow navigation.
- Roadmaps, request sizing, chat-agent actions and other release features.
- Release version and tag policy.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine. It does not call the model, read project files or run checks itself. Model access, the sandbox, independent QA, review and release approval stay in the engine. | User decision log D-002 |
| — | Forgel Code is a thin UI client over the Forgel engine; the engine's own command line remains, and the chat mode is what gets replaced. | User decision log D-012 |
| — | The current Forgel Code client is unusable in a real terminal; the reported defects (status message reprinted on almost any terminal action such as scrolling or selection, selection immediately disappearing so text cannot be copied) must be fixed rather than worked around. | User decision log D-018 |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios — typing text, entering commands, scrolling, selection and copying, different answer formats such as diffs and markdown. | User decision log D-019 |
| — | Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | User decision log D-020 |
| — | Startup must not print the entire history of completed tasks as one continuous list; instead there is a dedicated section of the screen of at most two rows showing the current task, the last completed task with a completed count when there are any, and the next task in the queue with a remaining-queued count when there are any. | User decision log D-032 (same decision as D-028) |
| — | The task section shows only tasks of the current project; when no project is selected it says so instead of showing tasks of other projects. | User decision log D-033 (same decision as D-029) |
| — | The active project is determined automatically from the current folder: when the folder lies inside a repository that is attached to a project, that project is set active at start. | User decision log D-037 |
| — | Exactly two project modes: an explicitly set project (by the owner's instruction or from the folder) where only its work is shown and everything is attributed to it, or no project where everything the daemon reports is shown unfiltered. | User decision log D-047 |
| — | Inheriting the project from the engine's current project is removed. | User decision log D-048 |
| — | Real-terminal end-to-end verification remains mandatory and must fail on a regression. | User decision log D-051 |
| — | Project inheritance from the engine is dropped: when the project is set neither by the folder nor by an instruction from the owner, Forgel Code shows everything the daemon reports, unfiltered. | User decision log D-052 (supersedes D-038) |

## Functional Requirements

- **FR-1**: The work area occupies at most two rows and names, for the active project, the task now in progress when there is one, the task that has just finished with a completed count when there is a completed task, and the next queued task with a remaining-queued count when there is a queued task.
- **FR-2**: While the owner sends nothing and the work moves from one task to the next, the work area updates in place and does not reprint the history of completed tasks.
- **FR-3**: An update of the work area rewrites only the work area's own rows, changes no row outside the work area and never scrolls the screen.
- **FR-4**: A selection the owner made over text outside the work area survives a work-area update and copies unchanged; a copy of the work area's own rows is whatever stands there at the moment of copying.
- **FR-5**: A session started in a folder inside a repository attached to a project sets that project active and shows only that project's running work, none of another project's.
- **FR-6**: A session with no project set by the folder shows the daemon's work unfiltered, does not name a project of its own and does not take the engine's current project.
- **FR-7**: The terminal session completes without a terminal-protocol failure and leaves the terminal usable.

## User Stories

- As the owner, I want a compact work area that names the running, just-finished and next queued task with counts so that I can see where the work stands without reading a history log.
- As the owner, I want the work area to move as the work moves without reprinting history or scrolling the screen so that my view stays stable while the engine works.
- As the owner, I want a selection outside the work area to survive and copy unchanged so that I can copy what I was reading while the work continues.
- As the owner, I want a session started in my project's repository to show that project's work only so that another project's work does not confuse me.
- As the owner, I want a session with no project to show everything unfiltered and not claim a project so that I can watch the daemon's work without a false label.

## Acceptance Criteria

- **AC-1**: On start, the work area occupies at most two rows and names the active project's task now in progress when there is one, the task that has just finished with a completed count when there is one, and the next queued task with a remaining-queued count when there is one.
- **AC-2**: As the work moves from one task to the next while the owner sends nothing, the work area updates in place: its own rows change, no row outside it changes, the screen does not scroll, and completed-task history is not reprinted.
- **AC-3**: A selection over text outside the work area survives a work-area update and copies unchanged; a copy of the work area's own rows is whatever stands there at the moment of copying.
- **AC-4**: A session started in a folder inside a repository attached to a project shows that project's running work and none of another project's work.
- **AC-5**: A session with no project set by the folder shows the daemon's work unfiltered and does not name a project of its own; it does not take the engine's project.
- **AC-6**: The real terminal session completes and leaves the terminal usable, with no terminal-protocol failure.

## Work Packages

### 1. Work area content and counts
- The work area occupies at most two rows and names, for the active project, the task now in progress when there is one, the task that has just finished with a completed count when there is a completed task, and the next queued task with a remaining-queued count when there is a queued task.
- On start, the work area occupies at most two rows and names the active project's task now in progress when there is one, the task that has just finished with a completed count when there is one, and the next queued task with a remaining-queued count when there is one.

### 2. In-place movement that leaves the rest of the screen alone
- While the owner sends nothing and the work moves from one task to the next, the work area updates in place and does not reprint the history of completed tasks.
- An update of the work area rewrites only the work area's own rows, changes no row outside the work area and never scrolls the screen.
- As the work moves from one task to the next while the owner sends nothing, the work area updates in place: its own rows change, no row outside it changes, the screen does not scroll, and completed-task history is not reprinted.

### 3. Selection and copy across a work-area update
- A selection the owner made over text outside the work area survives a work-area update and copies unchanged; a copy of the work area's own rows is whatever stands there at the moment of copying.
- A selection over text outside the work area survives a work-area update and copies unchanged; a copy of the work area's own rows is whatever stands there at the moment of copying.

### 4. Project scope: folder-selected project and no project
- A session started in a folder inside a repository attached to a project sets that project active and shows only that project's running work, none of another project's.
- A session with no project set by the folder shows the daemon's work unfiltered, does not name a project of its own and does not take the engine's current project.
- A session started in a folder inside a repository attached to a project shows that project's running work and none of another project's work.
- A session with no project set by the folder shows the daemon's work unfiltered and does not name a project of its own; it does not take the engine's project.

### 5. Session ends normally
- The terminal session completes without a terminal-protocol failure and leaves the terminal usable.
- The real terminal session completes and leaves the terminal usable, with no terminal-protocol failure.

## End-to-end Scope

—

## Scope Boundaries

- The work area's content: the running task, the just-finished task and the next queued task with their counts, in at most two rows.
- In-place movement of the work area as the work moves from one task to the next.
- Selection and copy behaviour outside and inside the work area.
- Active-project-only content.
- The folder-selected project.
- The no-project unfiltered mode and the removal of engine inheritance.
- Normal terminal session completion without a terminal-protocol failure.
- The logo, version identity block, region colouring and input-window border.
- Resize artefacts, paste behaviour, agent question rendering, command suggestions and long-line arrow navigation.
- Roadmaps, request sizing, chat-agent actions and other release features.
- Release version and tag policy.

## Risks

- An implementation that tries to detect or freeze a selection contradicts the required in-place movement.
- Writing any row outside the work area, clearing the screen or scrolling during an update disturbs a selection outside the area and fails the criterion.
- Reprinting completed-task history or redrawing the whole screen fails the in-place requirement.
- The folder-to-project mapping can be ambiguous when a folder lies inside a repository attached to more than one project; the decided behaviour is no project.
- An implementation may fall back to the engine's project when the folder sets none; that is forbidden.
- Filtering by project may drop or include the wrong work when a task belongs to several projects.
- The capability to run the real terminal session may be missing; that blocks the task and is never a pass.
- The engine's reports may not mark the just-finished or next queued task explicitly; the client must derive them from what it receives.

## Open Questions

- None.

## Assumptions

- The work area is a dedicated region of at most two rows; everything else on the screen is outside it.
- A folder inside a repository attached to exactly one project sets that project active; a folder inside a repository attached to more than one project, or inside no attached repository, sets no project.
- The daemon's work means everything the engine reports about running work; unfiltered means none of it is dropped.
- Counts are numbers of tasks; a zero count may be left out.
- The owner's selection belongs to the terminal, so the client cannot know of it; the client controls only its own rows.
- The just-finished task is the most recently finished task of the active project, and the next queued task is the first not-yet-started task of the active project.
- Setting a project explicitly for a session is an existing capability; this task adds the folder-based selection and the no-project mode.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — 2026-12-13 — Initial request recorded.
- 1.1.0 — 2026-12-13 — Selection behaviour restated in real-terminal terms; end-to-end scope filled with a real interactive terminal scenario; simulators rejected as evidence.
- 1.2.0 — 2026-12-13 — Split into five cohesive work packages so no package carries more than four acceptance criteria; requirements, acceptance, constraints, goals, user stories, risks and assumptions restated as observable behaviour with no interface, command, file, tool or runtime step; work-area movement and selection kept mutually consistent.
- 1.3.0 — 2026-12-13 — Every work package given a title; indices stay whole numbers, each used once.
