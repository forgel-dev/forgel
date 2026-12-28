# Task Spec: Show a two-line live project, release and task block below the input window

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show a two-line live project, release and task block below the input window |
| Project | — |
| Task | `20261227174240_show-a-two-line-live-project-release-and` |
| Plan | `20261227170451_make-forgel-code-and-the-engine-report-w` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-28T13:20:41+00:00 |
| Source | Plan `20261227170451_make-forgel-code-and-the-engine-report-w` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Forgel Code does not show, at a glance and continuously, where the work actually stands. The owner has to ask or wait for a report to learn the current project, the current release and its stage, how many of its tasks are finished and what the current task is doing at this moment. There is no dedicated place on the screen directly under the input window that carries that state and keeps it true as the work moves, and with no project selected nothing states that plainly without mixing in work of other projects.

**Outcome:** Forgel Code shows a dedicated block of exactly two lines directly below the input window. The first line names the current project, the current release, the stage the release has reached across its life from planning to audit and finalization, and how many of the release's tasks are finished out of the total. The second line names the current task and the concrete stage that task is at, covering every stage the task passes through instead of a coarse state. The block updates by itself in real time while work runs and between requests, replacing its own two lines without disturbing the dialog, the shown answer, the typed text or the caret, and without changing the rest of the screen. It never states a stage or a count the engine did not report, states plainly when no project is selected without naming another project's work, and states plainly when nothing is under way without leaving anything stale behind.

## Product Intent

The owner wants Forgel Code to be a trustworthy live window into the work: the block under the input window answers 'where does the work stand right now' at every moment — which project, which release and at which stage, how far the release has got through its tasks, and what the current task is doing — without the owner asking, without stale or invented values, and without mixing in work that is not the selected project's.

## User Experience

In a real terminal the owner sees, directly below the framed input window, exactly two lines that never move away. The first line reads the current project, the current release, the release's stage and the finished-of-total task counts; the second line reads the current task with the concrete stage it is at. As a task moves from coding to quality verification to review, and as the release moves from planning through execution and verification to audit and finalization, the two lines change by themselves while the owner watches, without the dialog above being redrawn or the text being typed being touched. When no project is selected the block says so and shows nothing belonging to another project; when nothing is under way it says so and no finished task's name, stage or count stays on the lines.

## Roadmap

—

## Goals

- A dedicated two-line block sits directly below the input window of Forgel Code at all times and at every terminal size.
- The first line shows the current project, the current release with its stage across planning to finalization, and the finished-of-total task counts of that release; the second line shows the current task with its concrete stage.
- The block updates by itself in real time as the work moves, including while a request is in flight, replacing its own lines in place without disturbing the dialog, the typed text or the caret.
- The block never invents a stage or a count, states plainly when no project is selected without naming another project's work, and states plainly when nothing is under way without leaving stale content.
- The already delivered terminal behaviour is preserved and the release's real-terminal verification provides the real-terminal proof of the block updating while work is in flight.

## Non-Goals

- Changing the stages, roles, gates or release policy of the work; the block reports them, it does not change them.
- Changing the live work reporting of the engine itself, the step-level pickup of owner messages, the visibility of a sent message, the main-area actions, diffs and release history, or the chat agent's answers — those belong to other tasks of this release.
- Adding or changing a project-selection mode, project inheritance, slash commands or any other client input behaviour.
- Re-opening the already delivered typing-latency requirement, resize cleanliness, scroll and selection behaviour, message visibility or bounded start-up history; they stay in force and must not regress.
- Building a new client surface, a new repository or a new messaging channel.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The current project, current release and current task are shown in a separate block of two lines directly below the input window, updating in real time as work on the task and release progresses. | D-158, owner message item 3 |
| — | The task line shows the task's concrete stage — every role and stage it passes through, such as coding and review — updated in real time, not only a coarse state; the release line shows every stage from planning through audit and finalization together with the total and finished task counts. | D-159, owner message item 3 |
| — | Changes concern Forgel Code mainly, and changes to the engine are permitted where they are needed. | D-162, owner message opening paragraph |
| — | The task section shows only tasks of the current project; when no project is selected it says so instead of showing tasks of other projects. | D-029 and D-033, owner message 'Замечания по Forgel Code', item 1 |
| — | The screen's regions are made visibly distinct with different colours, and the input window has a border. | D-031 and D-035, owner message 'Замечания по Forgel Code', item 3 |
| — | Exactly two project modes: an explicitly set project (by command or from the folder), or no project where every daemon message is shown unfiltered; project inheritance from the engine is removed. | D-047, D-048 and D-052, owner messages on project selection |
| — | Real-terminal end-to-end verification remains mandatory and must fail on a regression; verification on stubs or simulated input does not count. | D-019, D-020, D-051 and D-071 |
| — | Every end-to-end scenario has a deterministic verifiable outcome and state is fully reset between scenarios or groups; documentation correctness is judged by review, never by a check that reads documentation. | D-122 and D-123 |
| — | The previously delivered client screen, colour and real-terminal requirements stay in force for this work. | D-041 |

## Functional Requirements

- **FR-1**: The client shows a dedicated block of exactly two lines directly below the input window, present throughout an interactive session — before any work has started, while work runs, when no project is selected and when nothing is under way.
- **FR-2**: The block keeps exactly its two lines and its place directly below the input window at every terminal width and height; a line longer than the terminal width is shortened to fit instead of wrapping, so the block never grows, never displaces other screen regions, and nothing from an earlier width remains after a resize.
- **FR-3**: The block is its own screen region, told apart from the current-project region, the task list, the current-work region and the input window by its own colour where colour is shown and by its own labels and separators where colour is not shown.
- **FR-4**: Updating the block replaces the text of its two lines in place and never disturbs the dialog history, the answer being shown, the text the owner is typing or the caret; a report that repeats what is already displayed leaves the screen unchanged.
- **FR-5**: The first line names the current project, the current release, the stage the release is at, and how many of the current release's tasks are finished out of its total.
- **FR-6**: The release stage covers the whole life of the work on the release, from planning through execution and verification up to audit and finalization, and the wording changes as the release moves to another stage.
- **FR-7**: The second line names the current task and the concrete stage that task is at, covering every stage the task passes through rather than a coarse status.
- **FR-8**: The block states only what the engine reports: a stage or a count the engine did not report is never invented or taken from another source, a coarse status is never shown as a task stage, and a task that is failed, blocked or paused is never shown as the current task.
- **FR-9**: Stages are worded in ordinary words the owner understands, and the same stage is worded the same way on either line.
- **FR-10**: When no project is selected, the block states plainly that no project is selected and names no project, release, task, stage or count of another project.
- **FR-11**: When the owner switches the selected project, the block shows the newly selected project's own current release and task and drops everything that belonged to the previous project.
- **FR-12**: When nothing is under way for the current project, the block states that plainly, and no name, stage or count left over from finished or earlier work stays on its two lines.
- **FR-13**: The block updates by itself in real time as the current project, the current release, the release's stage, the finished and total task counts, the current task or that task's stage changes, with no action by the owner, both while a request is being worked on and between requests.
- **FR-14**: While a request is in flight, the block follows the work as it moves — a task stage change, a release stage change and a count change — and shows each change while the work is still in progress.
- **FR-15**: The room the block occupies is accounted for in the layout, so at any terminal height the block and the main-area content never draw over each other, and a block update redraws only the block's own two lines.
- **FR-16**: The block leaves the already delivered terminal behaviour as it was: the input window stays framed, typing responsiveness, scrolling, selection and copying behave as before, and block updates cause no reprinting on scroll or selection and no residue on resize.

## User Stories

- As the owner, I want the current project, release and task with their real stages directly below the input window so that I always know where the work stands without asking.
- As the owner, I want the task line to show the concrete stage the task is at and the release line to show the release's stage and finished-of-total task counts so that 'running' or 'pending' tells me nothing I have to guess about.
- As the owner, I want the block to change by itself as the work moves, even while a request is being worked on, so that the screen is a live account of the work rather than a snapshot.
- As the owner, I want the block never to show a stage or count nobody reported, to say plainly that no project is selected when it is, and to say plainly when nothing is under way, so that what I see is true.

## Acceptance Criteria

- **AC-1**: The block is on the screen as exactly two lines directly below the input window at every moment of a session — before any work starts, while work runs, with no project selected and with nothing under way.
- **AC-2**: At several terminal widths and heights, including one narrower than the block's content and one where the block and main-area content compete for rows, the block still occupies exactly two lines directly below the input window, a longer row is shortened rather than wrapped, and nothing from an earlier width remains.
- **AC-3**: The block is drawn in a colour distinct from the other regions where colour is shown, and stays distinguishable by its own labels and separators where colour is not shown.
- **AC-4**: After an update of the block, the dialog, the shown answer, the typed text and the caret are exactly as they were, and a report repeating what is already shown writes nothing to the screen.
- **AC-5**: For reported states spanning planning, execution, verification, audit and finalization, the first line shows the current project, the current release, the release's stage and that release's finished and total task counts, and the wording changes as the stage changes.
- **AC-6**: For each stage a task passes through, including coding, quality verification and review, the second line shows the current task and its concrete stage; a coarse status word is never shown as the task's stage, and a failed, blocked or paused task is never shown as the current task.
- **AC-7**: A stage or count the engine did not report is absent rather than invented, the counts shown are the current release's own, the same stage is worded identically on both lines, and the wording is ordinary rather than internal jargon.
- **AC-8**: With no project selected the block states plainly that no project is selected and names no project's release, task, stage or count, including while work of other projects is being reported.
- **AC-9**: Switching the selected project makes the block show that project's current release and task and clears the previous project's release, task and stage; with nothing under way the block states that plainly and no finished task's name, stage or count remains on its lines.
- **AC-10**: While a request is in flight the block changes as the reported task stage, release stage and counts change, with no action by the owner, and each change is visible while the work is still running.
- **AC-11**: A block update redraws only the block's two lines and never the main area, and the block never draws over main-area content at any terminal height.
- **AC-12**: Typing responsiveness, the framed input window, scrolling, selection and copying, and clean redraw on window resize behave as they did before the block existed.
- **AC-13**: Real-terminal proof that the block updates while work is in flight is owned and delivered by the release's real-terminal verification task, which exercises the installed client against the real engine in a real terminal session and fails on regression; this task declares no end-to-end scenario of its own and proves the in-flight stage path through its own acceptance checks, so nothing is dropped silently.

## Work Packages

### 1. Place, shape and stability of the block
- The client shows a dedicated block of exactly two lines directly below the input window, present throughout an interactive session — before any work has started, while work runs, when no project is selected and when nothing is under way.
- The block keeps exactly its two lines and its place directly below the input window at every terminal width and height; a line longer than the terminal width is shortened to fit instead of wrapping, so the block never grows, never displaces other screen regions, and nothing from an earlier width remains after a resize.
- The block is its own screen region, told apart from the current-project region, the task list, the current-work region and the input window by its own colour where colour is shown and by its own labels and separators where colour is not shown.
- The block is on the screen as exactly two lines directly below the input window at every moment of a session — before any work starts, while work runs, with no project selected and with nothing under way.
- At several terminal widths and heights, including one narrower than the block's content and one where the block and main-area content compete for rows, the block still occupies exactly two lines directly below the input window, a longer row is shortened rather than wrapped, and nothing from an earlier width remains.
- The block is drawn in a colour distinct from the other regions where colour is shown, and stays distinguishable by its own labels and separators where colour is not shown.

### 2. In-place updates that leave the rest of the screen untouched
- Updating the block replaces the text of its two lines in place and never disturbs the dialog history, the answer being shown, the text the owner is typing or the caret; a report that repeats what is already displayed leaves the screen unchanged.
- The room the block occupies is accounted for in the layout, so at any terminal height the block and the main-area content never draw over each other, and a block update redraws only the block's own two lines.
- After an update of the block, the dialog, the shown answer, the typed text and the caret are exactly as they were, and a report repeating what is already shown writes nothing to the screen.
- A block update redraws only the block's two lines and never the main area, and the block never draws over main-area content at any terminal height.

### 3. What the two lines report
- The first line names the current project, the current release, the stage the release is at, and how many of the current release's tasks are finished out of its total.
- The release stage covers the whole life of the work on the release, from planning through execution and verification up to audit and finalization, and the wording changes as the release moves to another stage.
- The second line names the current task and the concrete stage that task is at, covering every stage the task passes through rather than a coarse status.
- The block states only what the engine reports: a stage or a count the engine did not report is never invented or taken from another source, a coarse status is never shown as a task stage, and a task that is failed, blocked or paused is never shown as the current task.
- Stages are worded in ordinary words the owner understands, and the same stage is worded the same way on either line.
- For reported states spanning planning, execution, verification, audit and finalization, the first line shows the current project, the current release, the release's stage and that release's finished and total task counts, and the wording changes as the stage changes.
- For each stage a task passes through, including coding, quality verification and review, the second line shows the current task and its concrete stage; a coarse status word is never shown as the task's stage, and a failed, blocked or paused task is never shown as the current task.
- A stage or count the engine did not report is absent rather than invented, the counts shown are the current release's own, the same stage is worded identically on both lines, and the wording is ordinary rather than internal jargon.

### 4. No project, nothing under way and a change of project
- When no project is selected, the block states plainly that no project is selected and names no project, release, task, stage or count of another project.
- When the owner switches the selected project, the block shows the newly selected project's own current release and task and drops everything that belonged to the previous project.
- When nothing is under way for the current project, the block states that plainly, and no name, stage or count left over from finished or earlier work stays on its two lines.
- With no project selected the block states plainly that no project is selected and names no project's release, task, stage or count, including while work of other projects is being reported.
- Switching the selected project makes the block show that project's current release and task and clears the previous project's release, task and stage; with nothing under way the block states that plainly and no finished task's name, stage or count remains on its lines.

### 5. Live updating as the work moves
- The block updates by itself in real time as the current project, the current release, the release's stage, the finished and total task counts, the current task or that task's stage changes, with no action by the owner, both while a request is being worked on and between requests.
- While a request is in flight, the block follows the work as it moves — a task stage change, a release stage change and a count change — and shows each change while the work is still in progress.
- While a request is in flight the block changes as the reported task stage, release stage and counts change, with no action by the owner, and each change is visible while the work is still running.

### 6. Preserved terminal behaviour and real-terminal proof
- The block leaves the already delivered terminal behaviour as it was: the input window stays framed, typing responsiveness, scrolling, selection and copying behave as before, and block updates cause no reprinting on scroll or selection and no residue on resize.
- Typing responsiveness, the framed input window, scrolling, selection and copying, and clean redraw on window resize behave as they did before the block existed.
- Real-terminal proof that the block updates while work is in flight is owned and delivered by the release's real-terminal verification task, which exercises the installed client against the real engine in a real terminal session and fails on regression; this task declares no end-to-end scenario of its own and proves the in-flight stage path through its own acceptance checks, so nothing is dropped silently.

## End-to-end Scope

—

## Scope Boundaries

- The dedicated two-line block below the input window of the Forgel Code terminal client and its live content: current project, current release with its stage and task counts, current task with its concrete stage.
- Real-time, in-place updating of that block as the work moves, including while a request is in flight.
- The block as its own screen region, its behaviour at every terminal width and height, and its compatibility with the already delivered terminal behaviour.
- Client-level acceptance of every behaviour above and the release's real-terminal proof of the block updating while work is in flight.
- Changing the stages, roles, gates or release policy of the work; the block reports them, it does not change them.
- Changing the live work reporting of the engine itself, the step-level pickup of owner messages, the visibility of a sent message, the main-area actions, diffs and release history, or the chat agent's answers — those belong to other tasks of this release.
- Adding or changing a project-selection mode, project inheritance, slash commands or any other client input behaviour.
- Re-opening the already delivered typing-latency requirement, resize cleanliness, scroll and selection behaviour, message visibility or bounded start-up history; they stay in force and must not regress.
- Building a new client surface, a new repository or a new messaging channel.

## Risks

- The block can show concrete stages and counts only as far as the engine reports them; where the engine reports only a coarse status the block correctly shows no stage, so completeness of the displayed stages depends on the engine-side reporting delivered in this release.
- A live-updating two-line block below the input window can bring back the previously fixed terminal defects — reprinting on scroll or selection, residue on resize, input lag — so its in-place redraw must stay confined to its own rows.
- Real-terminal proof of the in-flight block depends on the release's real-terminal verification task covering that case against the delivered client; this task declares no end-to-end scenario of its own, so that ownership must stay recorded explicitly and must not be read as a skipped check.
- In the no-project mode every daemon message stays unfiltered by a recorded decision while the block must name no other project's work; the two must coexist without presenting another project's work as the current work.
- The ordinary-word wording of stages is a presentation choice that can drift back into internal jargon in later edits.

## Open Questions

- None.

## Assumptions

- The two-line split is the recorded one: the first line carries the project together with the release, its stage and its task counts; the second line carries the current task and its concrete stage.
- The block belongs to the always-visible live area of the terminal screen, so its two lines are drawn in place rather than written into the scrollback.
- The engine already reports the live project, release, task, stage and count state of the running work as delivered elsewhere in this release; this task consumes that state and changes no engine behaviour.
- Where the engine reports only a coarse status for a task or a release and no concrete stage, the block shows no stage for it rather than inventing one; closing any gap in what the engine reports belongs to the engine-side tasks of this release.
- Layout details of the main area other than the room kept for the block's two rows are outside this task.
- Real-terminal proof of the block updating while work is in flight is delivered by the release's real-terminal verification task; this task's own proof is its acceptance checks, so nothing is dropped silently.

## Related Documents

- FORGEL.md
- AGENTS.md
- README.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification of the two-line live project, release and task block below the input window.
- 2.0.0 — rewritten for the reported defect: the declared end-to-end scope is left empty for the Forgel Code repository and the real-terminal in-flight scenario is explicitly owned by the release's real-terminal verification task; the in-flight stage path is stated as proven by this task's own acceptance checks.
- 3.0.0 — requirements and acceptance criteria grouped into six work packages of at most four acceptance criteria each with integer index lists, and implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 3.1.0 — every work package now carries its own title.
