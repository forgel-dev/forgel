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
| Created | 2026-12-14T10:50:13+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Forgel Code's work area does not reliably show the project's running work as it moves. It can omit or misstate the running, just-finished and next queued tasks, can mix in another project's work or name an invented project when no project is set, and an interactive session can end with a terminal-protocol failure. It must also update in place without changing rows outside the work area or scrolling the screen.

**Outcome:** In a real interactive terminal session the work area names the task in progress, the task that has just finished and the next queued task inside the compact section of at most two rows, with their counts where they apply, and follows their movement in place without appending history, changing rows outside the area or scrolling the screen. A selection made outside the work area survives the movement and copies unchanged; a copy over the work area's own rows yields what stands there at the moment of copying. A project-scoped session shows only its project's running work and ignores another project's movement; a session with no project shows the daemon's work unfiltered without naming a project. A session that runs through work movement and ends normally completes without a terminal-protocol failure and leaves the terminal usable. This is proven in the real interactive terminal against the real engine, with only the external model's answers supplied locally.

## Product Intent

The owner wants Forgel Code's work area to be an operative, always-current view of the project's running work: compact, updated where it stands, without disturbing what the owner is reading or selecting outside it, and honest about project scope. A project-scoped session speaks only of its project, while a session with no project shows everything the daemon does without inventing a project for it.

## User Experience

The owner starts the client in a folder of a repository attached to a project. The work area shows the task running now, the task that just finished with how many have finished, and the next task in the queue with how many are still queued. Work moves without the owner typing anything, and only those rows of the work area change; the screen does not scroll and nothing outside the area is rewritten. A selection the owner made elsewhere on the screen stays and copies what was selected; a copy taken over the work area copies what stands there at that moment. Started where no project is set, the same area shows everything the daemon is doing and names no project. Ending the session returns the terminal to its normal usable state.

## Roadmap

—

## Goals

- The work area names the in-progress task, the just-finished task and the next queued task with their counts, inside the compact dedicated section.
- Those entries move in place as the project's work moves, without appending lines, reprinting the rest of the screen or scrolling, so a selection outside the area stays and copies unchanged while a copy over the area yields current text.
- A project-scoped session shows only its project's running work; a no-project session shows the daemon's work unfiltered and names no project.
- The work area follows movement without owner input and reports the quiet state when there is nothing running or queued.
- An interactive session runs through the movement and ends normally without a terminal-protocol failure, proven in a real interactive terminal against the real engine that fails on regression.

## Non-Goals

- Changing how the active project is chosen: folder detection, explicit selection and the removal of inheritance from the engine stay as already recorded.
- Adding a project label to a no-project session or filtering the daemon's stream in that mode.
- Freezing the visible text of the work area while a selection stands over it; updates continue to move and a copy yields what stands there at copy time.
- Screen colours, borders, the startup identity block, resize artefact removal, multi-line paste, agent question rendering, slash command suggestions, input responsiveness, markdown and diff rendering, task accept and send-back — delivered work that stays as it is.
- Changing the engine's work order, task scheduling, project modes or release policy.
- A history of finished tasks inside the work area, scrollback of past tasks there, or any per-task detail beyond the three named entries and their counts.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-002 — The client is a thin UI over the engine's parameterized operations; it does not call the model, read project files or run checks itself. | User, 2026-11-16 18:31 |
| — | D-018 — The terminal client's reported defects (status reprinted on almost any terminal action such as scrolling or selection, selection immediately disappearing so text cannot be copied, input lag) must be fixed rather than worked around. | Owner message, 2026-12-02 |
| — | D-019 — Verification must be a full end-to-end run in a real terminal covering the main usage scenarios. | Owner message, 2026-12-02 |
| — | D-020 — Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | Owner message, 2026-12-02 |
| — | D-028 — Startup must not print the entire history of completed tasks; instead a dedicated section of at most two rows shows the current task, the last completed task with a completed count when there are any, and the next task in the queue with a remaining-queued count when there are any. | Owner's message, remark 1 |
| — | D-029 — The task section shows only tasks of the current project; when no project is selected it says so instead of showing tasks of other projects (no-project display later set by D-052). | Owner's message, remark 1 |
| — | D-032 — A dedicated section of at most two rows showing the current task, the last completed task with a completed count when there are any, and the next task in the queue with a remaining-queued count when there are any. | Owner message 'Замечания по Forgel Code', item 1 |
| — | D-033 — The task section shows only tasks of the current project; when no project is selected it says so instead of showing tasks of other projects. | Owner message 'Замечания по Forgel Code', item 1 |
| — | D-037 — The active project is determined automatically from the current folder: when the folder lies inside a repository that is attached to a project, that project is set active at start. | Owner message, item 1 of the earlier remarks |
| — | D-039 — The client must show current progress on the task or release in real time; today the task goes to the engine and nothing more is printed. | Owner message, item 3 of the earlier remarks |
| — | D-041 — The four remarks are the next part of the same client work; the previously delivered screen, colour and real-terminal requirements stay in force. | Owner message, the earlier remarks |
| — | D-047 — Exactly two project modes: an explicitly set project (by command or from the folder), where only its messages are shown and everything is attributed to it, or no project, where every daemon message is shown unfiltered. | Owner message, item 4 |
| — | D-048 — Inheriting the project from the engine's current project is removed. | Owner message, item 4 |
| — | D-051 — Real-terminal end-to-end verification remains mandatory and must fail on a regression. | D-019, D-020, D-041 and the owner's message |
| — | D-052 — When the project is set neither by the folder nor by an explicit choice, Forgel Code shows every daemon message unfiltered; inheritance from the engine is dropped (supersedes D-038). | Owner: «Вариант 1. Убираем старое решение D-038 и заменяем его новым…» |

## Functional Requirements

- **FR-1**: While the engine works on the project's tasks, the client's work area names the task now in progress, the task that has just finished and the next task waiting in the project's queue.
- **FR-2**: The work area shows the count of finished tasks when at least one task has finished and the count of tasks still queued when at least one task is still queued; when there are none of either, the corresponding count is not claimed.
- **FR-3**: The work area stays the small dedicated screen section already required, of at most two rows, and never becomes a list of the whole history of finished tasks.
- **FR-4**: When one task finishes and the next starts, the work area's entries change in place: the finished task becomes the just-finished entry, the next queued task becomes the in-progress entry and the following queued task becomes the next-queued entry; the update rewrites only the work area's own rows, appends no new line for the movement, reprints neither earlier content nor the rest of the screen, and does not scroll the screen.
- **FR-5**: An update changes no row outside the work area, so a selection made outside the area stays and copies unchanged, while a copy taken over the work area's own rows is whatever stands there at the moment of copying.
- **FR-6**: A session started in a folder that lies inside a repository attached to a project shows that project's running work in the work area and never another project's tasks.
- **FR-7**: A session in which no project is set, neither by the folder nor by a choice, shows the daemon's work unfiltered in the work area and names no project of its own; it neither filters the daemon's work for a project nor presents that work as belonging to a project the session is not attached to.
- **FR-8**: While a project is set, movement of another project's work changes nothing in the work area and never displaces the set project's own entries.
- **FR-9**: The work area follows the project's movement while the owner sends nothing during the running session.
- **FR-10**: When the project has no task in progress and nothing queued, the work area states that no work is in progress and does not keep the last task presented as running.
- **FR-11**: An interactive session that runs through work movement and ends normally completes without a terminal-protocol failure, and the terminal is left in its normal usable state afterwards.

## User Stories

- As the owner, I want the work area to name the task running now, the task that just finished and the next queued task with their counts, so that I know where the project's work stands without reading a history list.
- As the owner, I want those entries to change in place as work moves, so that what I was reading or selecting elsewhere on the screen is not disturbed and the screen does not scroll.
- As the owner, I want a selection I made outside the work area to stay and copy what I selected, so that I can copy from the terminal while work is moving.
- As the owner, I want a session opened in a repository of a project to show that project's running work and none of another project's, so that the view is not mixed.
- As the owner, I want a session with no project set to show everything the daemon does without naming a project, so that I see the work as it is rather than under an invented owner.
- As the owner, I want the session to run through the movement and end normally without breaking the terminal, so that I can keep using my shell.

## Acceptance Criteria

- **AC-1**: In the real interactive terminal session with project work running, the work area names the task in progress, the task that has just finished and the next queued task inside the compact section of at most two rows, and shows no list of earlier tasks.
- **AC-2**: In the same session, the completed count appears only when at least one task has finished and equals the number finished; the queued count appears only when at least one task is still queued and equals the number queued; when there are none of either, no count is claimed.
- **AC-3**: After work moves from a finished task to the next one, the work area shows the finished task as just-finished, the new task as in progress and the following queued task as next, at the same place on the screen, with nothing appended, no earlier content reprinted and no scrolling of the screen.
- **AC-4**: An update rewrites only the work area's own rows: the earlier conversation, the input window and every other screen region keep their content and position, the screen does not scroll, and a selection made outside the work area survives the update and copies unchanged.
- **AC-5**: A copy taken over the work area's own rows yields the text standing there at the moment of copying, including when the work moves while the selection stands over the area.
- **AC-6**: A session started in a folder of a repository attached to a project shows that project's running work and none of another project's, including while another project's work is moving.
- **AC-7**: A session with no project set shows the daemon's work unfiltered in the work area and names no project of its own, hiding none of the daemon's work behind a project filter and presenting none of it under a project name.
- **AC-8**: While another project's work moves, the work area of a project-scoped session keeps showing the set project's entries unchanged.
- **AC-9**: With the owner sending nothing, the work area follows the movement from one task to the next within the same session.
- **AC-10**: When the project has no task in progress and nothing queued, the work area states that no work is in progress rather than leaving the last task shown as running.
- **AC-11**: In the real interactive terminal session, a session that runs through work movement and ends normally finishes without a terminal-protocol failure, and afterwards the terminal accepts typed input and shows characters and the shell prompt as before; this run exercises the real client's terminal handling against the real engine, with only the external model's answers supplied locally.

## Work Packages

### 1. Compact work area with running, just-finished and next queued task and their counts
- While the engine works on the project's tasks, the client's work area names the task now in progress, the task that has just finished and the next task waiting in the project's queue.
- The work area shows the count of finished tasks when at least one task has finished and the count of tasks still queued when at least one task is still queued; when there are none of either, the corresponding count is not claimed.
- The work area stays the small dedicated screen section already required, of at most two rows, and never becomes a list of the whole history of finished tasks.
- In the real interactive terminal session with project work running, the work area names the task in progress, the task that has just finished and the next queued task inside the compact section of at most two rows, and shows no list of earlier tasks.
- In the same session, the completed count appears only when at least one task has finished and equals the number finished; the queued count appears only when at least one task is still queued and equals the number queued; when there are none of either, no count is claimed.

### 2. In-place movement of the work area, selection and copy, and following movement without input
- When one task finishes and the next starts, the work area's entries change in place: the finished task becomes the just-finished entry, the next queued task becomes the in-progress entry and the following queued task becomes the next-queued entry; the update rewrites only the work area's own rows, appends no new line for the movement, reprints neither earlier content nor the rest of the screen, and does not scroll the screen.
- An update changes no row outside the work area, so a selection made outside the area stays and copies unchanged, while a copy taken over the work area's own rows is whatever stands there at the moment of copying.
- The work area follows the project's movement while the owner sends nothing during the running session.
- After work moves from a finished task to the next one, the work area shows the finished task as just-finished, the new task as in progress and the following queued task as next, at the same place on the screen, with nothing appended, no earlier content reprinted and no scrolling of the screen.
- An update rewrites only the work area's own rows: the earlier conversation, the input window and every other screen region keep their content and position, the screen does not scroll, and a selection made outside the work area survives the update and copies unchanged.
- A copy taken over the work area's own rows yields the text standing there at the moment of copying, including when the work moves while the selection stands over the area.
- With the owner sending nothing, the work area follows the movement from one task to the next within the same session.

### 3. Project-scoped work area, another project's movement and no-project work area
- A session started in a folder that lies inside a repository attached to a project shows that project's running work in the work area and never another project's tasks.
- A session in which no project is set, neither by the folder nor by a choice, shows the daemon's work unfiltered in the work area and names no project of its own; it neither filters the daemon's work for a project nor presents that work as belonging to a project the session is not attached to.
- While a project is set, movement of another project's work changes nothing in the work area and never displaces the set project's own entries.
- A session started in a folder of a repository attached to a project shows that project's running work and none of another project's, including while another project's work is moving.
- A session with no project set shows the daemon's work unfiltered in the work area and names no project of its own, hiding none of the daemon's work behind a project filter and presenting none of it under a project name.
- While another project's work moves, the work area of a project-scoped session keeps showing the set project's entries unchanged.

### 4. Quiet state and a normal session end
- When the project has no task in progress and nothing queued, the work area states that no work is in progress and does not keep the last task presented as running.
- An interactive session that runs through work movement and ends normally completes without a terminal-protocol failure, and the terminal is left in its normal usable state afterwards.
- When the project has no task in progress and nothing queued, the work area states that no work is in progress rather than leaving the last task shown as running.
- In the real interactive terminal session, a session that runs through work movement and ends normally finishes without a terminal-protocol failure, and afterwards the terminal accepts typed input and shows characters and the shell prompt as before; this run exercises the real client's terminal handling against the real engine, with only the external model's answers supplied locally.

## End-to-end Scope

—

## Scope Boundaries

- The work area names the in-progress task, the just-finished task and the next queued task, with their counts where they apply, inside the compact dedicated section of at most two rows.
- Those entries move in place as the project's work moves, without appending lines, reprinting the rest of the screen or scrolling the screen.
- Selection and copy behaviour around the work area: rows outside the area stay unchanged, a selection outside the area copies unchanged, and a copy of the area's own rows is what stands there at copy time.
- Project-scoped work area: only the attached project's running work, unaffected by another project's movement.
- No-project work area: the daemon's work unfiltered, with no project named for the session.
- Following the movement without owner input during the running session, and reporting the quiet state when the project has no running or queued task.
- The interactive session continuing through work movement and ending normally without a terminal-protocol failure.
- Real interactive terminal end-to-end verification of all of the above that fails on regression.
- Changing how the active project is chosen: folder detection, explicit selection and the removal of inheritance from the engine stay as already recorded.
- Adding a project label to a no-project session or filtering the daemon's stream in that mode.
- Freezing the visible text of the work area while a selection stands over it; updates continue to move and a copy yields what stands there at copy time.
- Screen colours, borders, the startup identity block, resize artefact removal, multi-line paste, agent question rendering, slash command suggestions, input responsiveness, markdown and diff rendering, task accept and send-back — delivered work that stays as it is.
- Changing the engine's work order, task scheduling, project modes or release policy.
- A history of finished tasks inside the work area, scrollback of past tasks there, or any per-task detail beyond the three named entries and their counts.

## Risks

- Updating the work area could repeat the recorded defect of reprinting status on terminal actions and losing the user's selection; only the work area's own rows may be rewritten and the screen must not scroll.
- A selection over the work area may capture rows as they are rewritten while work moves; that is expected in a real terminal, and the contract is that a copy yields the current text rather than freezing the work area.
- A screen scroll during an update would shift text outside the work area and disturb a selection there.
- Project scoping could leave the work area empty while work is running if the work is attributed to a project the client does not recognise as the set one.
- A no-project session could again claim a project of its own or hide part of the daemon's work, contradicting the recorded two-mode decision.
- The terminal-protocol failure may arise when the session ends rather than when the work area updates; fixing only the work-area update would leave the session end broken.
- Counts could mislead when tasks are cancelled or removed rather than finished; they must follow the project's queue at the moment of the update.
- Rendered text alone would not show a selection lost, a status reprinted or the screen scrolling; only the real interactive terminal session is evidence.

## Open Questions

- None.

## Assumptions

- Forgel Code already receives the running task, the just-finished task, the queued tasks and their project attribution; this work is confined to presentation.
- The completed count is the number of tasks that have finished in the current line of work in that project, and the queued count is the number of tasks still waiting in that project's queue at the moment of the update.
- The next queued task is the first task waiting in the project's queue; when the project's queue is empty no next entry is shown.
- A task that is cancelled or removed simply stops appearing, and the counts follow what is in the project's queue at the moment of the update.
- In a no-project session the work area shows the work the daemon reports without attributing it to a project and without hiding any of it; this is the reading of the recorded two-mode decision that replaced inheritance from the engine.
- Selection safety is judged by rows outside the work area staying unchanged and the screen not scrolling, while copying over the work area yields the text present at the moment of copying.
- The updated session end without a terminal-protocol failure is a client session-lifecycle matter; the requirement is that a session running through work movement and ending normally leaves the terminal usable.
- 'In place' means the work area occupies the same screen rows throughout and those rows are rewritten, while the rest of the screen is untouched, never reprinted and never scrolled.

## Related Documents

- docs/engine-contract.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification of the client's running-work view as the project's work moves.
- 1.1.0 — end-to-end scope filled with the real interactive terminal scenario; simulated input rejected as evidence.
- 1.2.0 — end-to-end proof restated as the real interactive terminal run; simulators rejected as evidence.
- 1.3.0 — aligned the work-area update contract with the requirement that a selection outside the work area stays and copies unchanged while a copy of the area's own rows is whatever stands there when copied; restored the end-to-end scope with the real interactive terminal scenario and the rejection of simulators as evidence.
- 1.4.0 — grouped requirements and acceptance into four cohesive work packages of at most four acceptance criteria; removed remaining implementation wording from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.5.0 — removed the frozen-text-under-selection contradiction: the work area keeps moving, selection safety is restated as rewriting only the work area's own rows, changing no row outside it and never scrolling the screen, so a selection outside stays and copies unchanged while a copy over the area yields current text; filled the end-to-end scope with a real interactive terminal run against the real engine, with only external model answers supplied locally and no simulator or recorded transcript as evidence.
- 1.6.0 — gave every work package an explicit title and kept all requirements and acceptance criteria grouped into four cohesive packages of at most four acceptance criteria.
