# Agent Run: Show a two-line live project, release and task block below the input window

- Task: `20261227174240_show-a-two-line-live-project-release-and`
- Status: `done`
- Repository: `code`
- Steps: 474
- Finished: 2026-12-28T13:40:03+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The block takes stages only from the concrete stage fields the documented daemon API carries (`release_stage` on snapshot/release progress frames, `task_stage` on task entries and task progress reports); a report without a concrete stage shows none.
- A work event's `title` is the title of the task or release it moves, never the project's name; the project name comes from the snapshot's `name` field.
- Real-terminal proof of the block updating while a request is in flight is owned by the release's real-terminal verification task (AC-13); this task proves that path through its own client-level checks against the documented frame shape.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 474
- Estimated input tokens (all calls): 60461834
- Provider input/output tokens: 78791802 / 358309
- Provider cache hit/miss tokens: 77779200 / 1012602
- Estimated prompt at the end: 117605 tokens
- State: not needed

## Specification (`docs/program/specs/20261227174240_show-a-two-line-live-project-release-and.md`)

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


## Summary

Brought the two-line live work block in line with the rewritten specification (version 3.1.0) and kept the previous change set. The block stays a dedicated two-row region directly below the framed input window, updates in place from the daemon feed, states plainly when no project is selected or nothing is under way, and never names another project's work.

In-flight stage reporting (the previously rejected defect): while a request is in flight the upper line takes the release stage from the concrete `release_stage` field of snapshot and release progress frames (never the recorded status in `stage`), the lower line applies the `task_stage` carried by task progress reports so the task stage moves with the task, stages are worded as ordinary words (e.g. carrying out the work, quality verification, auditing the release, finalizing the release) with the same wording on both lines, and a coarse state is never shown as a stage. This round also fixed a defect the in-flight test exposed: a task or release progress report's `title` (the task/release title) was read as the project name and replaced the project on the upper line; `feed_project_name` now ignores `title` on work events so the block keeps naming the actual project.

Tests: `tests/fake_daemon.py` builds snapshot and progress frames in the documented daemon API shape (recorded status in `status`/`stage`, concrete stages in `release_stage`/`task_stage`); `tests/test_work_block.py` covers the in-flight path with a task stage change (coding → quality verification), a release stage change (carrying out the work → auditing the release), a task count change (1 of 3 → 2 of 3 finished) and the project name staying the project's while the request still runs, plus ordinary-word wording, same stage on both lines, absent unreported stages/counts, failed/blocked/paused tasks never current, no-project and project-switch clearing, in-place redraw of only the block rows and clean resize. The declared task test command and the neighbouring feed/history/order/session suites pass (269 + 148 tests).

Per AC-13, this task declares no end-to-end scenario of its own: the real-terminal proof that the block updates while work is in flight belongs to the release's real-terminal verification task, which exercises the installed client against the real engine and brings the "nothing below the input frame" expectations into line; nothing is dropped silently. The spec lists the project/release/task/count acceptance as judged by this repository's own checks.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `README.md`
- `forgel_code/interactive.py`
- `forgel_code/screen.py`
- `tests/fake_daemon.py`
- `tests/test_in_flight_indicator.py`
- `tests/test_live_activity.py`
- `tests/test_live_work.py`
- `tests/test_prompt_echo.py`
- `tests/test_regions.py`
- `tests/test_resize_redraw.py`
- `tests/test_screen.py`
- `tests/test_slash.py`
- `tests/test_startup_history.py`
- `tests/test_work_as_it_moves.py`
- `tests/test_work_block.py`
- `tests/test_work_history_and_diffs.py`
- `tests/test_work_section.py`

## Commands

- `["python3", "-c", "import sdk, inspect, os; print(sdk.__file__); print(os.path.dirname(sdk.__file__))"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_regions"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_resize_redraw"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_resize_redraw"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_resize_redraw", "tests.test_work_section"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_screen", "tests.test_regions"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_idle_session", "tests.test_startup_history", "tests.test_typing_delay", "tests.test_work_as_it_moves", "tests.test_redraw_scope", "tests.test_retained_text", "tests.test_sent_message_visible", "tests.test_prompt_echo"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_startup_history.StartupIdentityTest.test_empty_and_short_history_are_unchanged_by_the_bound"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_startup_history", "tests.test_prompt_echo", "tests.test_live_work"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_in_flight_indicator", "tests.test_work_as_it_moves", "tests.test_idle_session", "tests.test_live_activity", "tests.test_redraw_scope", "tests.test_retained_text", "tests.test_sent_message_visible", "tests.test_typing_delay", "tests.test_work_feed"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_interactive", "tests.test_questions", "tests.test_task_list_view", "tests.test_conversation", "tests.test_enter_send", "tests.test_paste", "tests.test_proposal", "tests.test_actions", "tests.test_release_audit_session", "tests.test_slash", "tests.test_live_activity"]` → exit 1
- `["python3", "-c", "from forgel_code import slash, screen, markup, interactive; print(list(slash.COMMANDS)); c=screen.Composition(interactive._screen_labels('en'), markup.RAW); c.set_work(['project: none','state: ready'],['project: none']); c.set_section(['no task in progress']); c.set_suggestions({'entries': list(slash.COMMANDS), 'index': 0}); lines,cur=c.frame(80,24,'/', 'forgel> ',1); print(len(lines)); print(chr(10).join(lines))"]` → exit 0
- `["python3", "-c", "from forgel_code import slash, screen, markup, interactive; c=screen.Composition(interactive._screen_labels('en'), markup.RAW); c.set_work(['state: ready'],['project: none']); c.set_section(['no task in progress']); c.set_suggestions({'entries': list(slash.COMMANDS), 'index': 0}); lines,cur=c.frame(80,24,'/','forgel> ',1); print([ (i, l[:30]) for i,l in enumerate(lines)])"]` → exit 0
- `["python3", "-c", "from forgel_code import slash, screen, markup, interactive; c=screen.Composition(interactive._screen_labels('en'), markup.RAW); c.set_work(['state: ready'],['project: none']); c.set_section(['no task in progress']); c.set_suggestions({'entries': list(slash.COMMANDS), 'index': 0}); lines,cur=c.frame(80,24,'/','forgel> ',1); print([(i, l[:30]) for i,l in enumerate(lines)])"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_list_view", "tests.test_slash"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_task_list_view", "tests.test_slash", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work", "tests.test_work_as_it_moves", "tests.test_startup_history", "tests.test_prompt_echo", "tests.test_in_flight_indicator", "tests.test_live_activity", "tests.test_idle_session", "tests.test_redraw_scope", "tests.test_retained_text", "tests.test_sent_message_visible", "tests.test_typing_delay", "tests.test_work_feed", "tests.test_questions", "tests.test_conversation", "tests.test_enter_send", "tests.test_paste", "tests.test_proposal", "tests.test_actions", "tests.test_release_audit_session", "tests.test_interactive"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live_activity"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_work_block"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_section", "tests.test_live_work", "tests.test_idle_session", "tests.test_work_feed", "tests.test_live_order", "tests.test_display", "tests.test_input"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_localization", "tests.test_identity_block", "tests.test_session_stream", "tests.test_remote_target", "tests.test_no_daemon", "tests.test_minimum_engine", "tests.test_engine_confirmation", "tests.test_extras", "tests.test_markup", "tests.test_cli", "tests.test_cli_extra", "tests.test_cli_help_description", "tests.test_stub_contract", "tests.test_version_report", "tests.test_harness_isolation", "tests.test_check_cleanup", "tests.test_packaging", "tests.test_packaging_types"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_startup_history", "tests.test_prompt_echo", "tests.test_in_flight_indicator", "tests.test_work_as_it_moves", "tests.test_live_activity", "tests.test_typing_delay", "tests.test_redraw_scope", "tests.test_retained_text", "tests.test_sent_message_visible", "tests.test_interactive", "tests.test_release_audit_session", "tests.test_questions", "tests.test_conversation", "tests.test_enter_send", "tests.test_paste", "tests.test_proposal", "tests.test_actions"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_work_block", "tests.test_live_work"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_list_view", "tests.test_slash", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_work_block", "tests.test_startup_history", "tests.test_prompt_echo"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash", "tests.test_localization"]` → exit 0
- `["python3", "-c", "from forgel_code import interactive, screen, markup\nL={'dialog':'dialog','answer':'answer','state':'state','you':'you','interrupted':'(interrupted)','above':'x','failed':'f'}\nfor name,kw in [('project',dict(project='acme',release='0.16.0',stage='quality_verification',entries=[{'id':'t-1','state':'done'},{'id':'t-2','state':'running','stage':'coding','title':'write docs'},{'id':'t-3','state':'ready'}],task={'id':'t-2','state':'running','stage':'coding','title':'write docs'})),('no release',dict(project='acme')),('no project',dict(project='')),('unknown',dict(project='',unknown=True))]:\n rows=interactive.work_block(name if name!='project' else 'acme','en',**kw)\n c=screen.Composition(dict(L),markup.RAW); c.set_work(['state: ready'],['project: acme']); c.set_section(['in progress: t-2 write docs']); c.set_block(rows)\n lines,_=c.frame(90,20,'typed','forgel> ',1)\n print(name,'->',repr(lines[-3]),'|',repr(lines[-2]),'|',repr(lines[-1]))"]` → exit 1
- `["python3", "-c", "from forgel_code import interactive, screen, markup\nL={'dialog':'dialog','answer':'answer','state':'state','you':'you','interrupted':'(interrupted)','above':'x','failed':'f'}\ncases=[('project',('acme',),dict(release='0.16.0',stage='quality_verification',entries=[{'id':'t-1','state':'done'},{'id':'t-2','state':'running','stage':'coding','title':'write docs'},{'id':'t-3','state':'ready'}],task={'id':'t-2','state':'running','stage':'coding','title':'write docs'})),('no release',('acme',),{}),('no project',('',),{}),('unknown',('',),dict(unknown=True))]\nfor name,args,kw in cases:\n rows=interactive.work_block(*args,'en',**kw)\n c=screen.Composition(dict(L),markup.RAW); c.set_work(['state: ready'],['project: acme']); c.set_section(['in progress: t-2 write docs']); c.set_block(rows)\n lines,_=c.frame(90,20,'typed','forgel> ',1)\n print(name,'->',repr(lines[-3]),'|',repr(lines[-2]),'|',repr(lines[-1]))"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash"]` → exit 0
- `["python3", "-c", "import sdk, inspect; print(inspect.getsource(sdk.ProjectState)); print(inspect.getsource(sdk.WorkEvent))"]` → exit 0
- `["python3", "-c", "import sdk, inspect, pkgutil; print(sdk.__file__); print([m.name for m in pkgutil.iter_modules(sdk.__path__)])"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_work_section", "tests.test_work_feed", "tests.test_work_as_it_moves"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_work_block"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_feed", "tests.test_work_history_and_diffs", "tests.test_task_list_view", "tests.test_interactive", "tests.test_idle_session", "tests.test_localization"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_work_section", "tests.test_task_list_view"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash"]` → exit 0
- `["grep", "-n", "release_stage\\|task_stage\\|def feed_stage\\|def feed_progress_task\\|def stage_wording", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-n", "release_stage\\|task_stage", "tests/fake_daemon.py", "tests/test_work_block.py", "tests/test_work_feed.py", "docs/daemon-api.md"]` → exit 2
- `["python3", "-c", "import sdk, inspect; print(sdk.__file__); import sdk as s; print([n for n in dir(s) if not n.startswith('_')])"]` → exit 0
- `["python3", "-c", "import sdk, inspect; print(inspect.getsource(sdk.WorkEvent)); print(inspect.getsource(sdk.ProjectState))"]` → exit 0
- `["python3", "-c", "import sdk.events as e, inspect; src=inspect.getsource(e); print(len(src)); print(src)"]` → exit 0
- `["python3", "-c", "import sdk, os; p=os.path.dirname(os.path.dirname(sdk.__file__)); print(p); print(sorted(os.listdir(p))[:80])"]` → exit 0
- `["grep", "-n", "release_stage\\|task_stage\\|\"stage\"\\|'stage'\\|snapshot\\|progress", "docs/engine-contract.md"]` → exit 0
- `["grep", "-n", "def apply_feed_event\\|def feed_stage\\|def feed_progress_task\\|def feed_work\\|def read_reported_beside_input\\|def follow_project_work\\|def sync_work\\|def follow_work", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-n", "snapshot=True\\|def apply_feed\\|feed_projects\\[", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-rn", "release_stage\\|task_stage", "docs", "README.md", "releases", "tests", "forgel_code", "--include=*.py", "--include=*.md"]` → exit 0
- `["grep", "-rln", "e2e\\|run_client_terminal", ".", "--include=*.py", "--include=*.md", "--include=*.yaml"]` → exit 0
- `["grep", "-n", "stream\\|WorkEvent\\|project_state\\|events", "tests/fake_daemon.py"]` → exit 0
- `["grep", "-n", "_event_snapshots\\|_work_event_frame\\|def _project_state\\|state_file\\|\"work\"", "tests/fake_daemon.py"]` → exit 0
- `["grep", "-rn", "\"event\":\\|event=.snapshot\\|push_event\\|\"work\": \"task\"\\|\"work\": \"release\"\\|\"snapshot\"", "tests", "--include=*.py"]` → exit 0
- `["grep", "-n", "def task_entries\\|def task_state\\|def task_name\\|def task_key\\|TASK_WORKING_STATES =\\|TASK_DONE_STATES =\\|def _field", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-n", "block_\\|\"stage\"\\|stage:", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-rn", "implementing the change\\|working on the release tasks\\|quality_verification\\|finalization\\|verification", "forgel_code", "tests", "README.md", "--include=*.py", "--include=*.md"]` → exit 0
- `["which", "forgel"]` → exit 0
- `["grep", "-rn", "stage_wording", "forgel_code", "tests", "--include=*.py"]` → exit 0
- `["grep", "-n", "stage\\|block\\|release\\|task", "README.md"]` → exit 0
- `["python3", "-c", "import glob; print(glob.glob('/Users/okalistratov/.local/share/forgel/*'))"]` → exit 0
- `["python3", "-c", "import glob; print(glob.glob('/Users/okalistratov/.local/share/forgel/versions/*')); print(glob.glob('/Users/okalistratov/.local/share/forgel/venv/lib/*/site-packages/forgel*'))"]` → exit 0
- `["python3", "-c", "import glob; print(glob.glob('/Users/okalistratov/.local/share/forgel/versions/0.23.0-48569/*')); print(glob.glob('/Users/okalistratov/.local/share/forgel/versions/0.23.0-48569/venv/lib/*/site-packages/*'))"]` → exit 0
- `["python3", "-c", "import glob; print(glob.glob('/Users/okalistratov/.local/share/forgel/versions/0.23.0-48569/src/*')); print(glob.glob('/Users/okalistratov/.local/share/forgel/versions/0.23.0-48569/src/forgel/*.py')[:60])"]` → exit 0
- `["grep", "-rn", "\"stage\": \"", "tests", "forgel_code", "--include=*.py"]` → exit 0
- `["grep", "-rn", "stage=", "tests", "--include=*.py"]` → exit 0
- `["grep", "-n", "RELEASE_STAGE_KEYS\\|RELEASE_KEYS =\\|RELEASE_ID_FIELDS\\|FEED_\\|\"stage\":", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-rn", "writing the\\|code the\\|reviewing\\|auditing\\|finalis\\|finaliz\\|planning\\|requirements\\b", "forgel_code", "tests", "README.md", "--include=*.py", "--include=*.md"]` → exit 0
- `["grep", "-n", "def update_section\\|def show_section\\|def sync_work\\|def follow_release_row\\|def paint", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-rn", "apply_feed_snapshot\\|apply_feed_event\\|\"event\": \"snapshot\"\\|snapshot =", "tests", "--include=*.py"]` → exit 0
- `["grep", "-rn", "stage: ", "tests", "--include=*.py"]` → exit 0
- `["grep", "-n", "def release_present\\|def release_counts\\|def feed_release_marker\\|def feed_release_name", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-n", "def _message", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-n", "stage_wording", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-n", "from _feed_release_stage", "forgel_code/interactive.py"]` → exit 1
- `["grep", "-n", "self.active", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-n", "(\"stage\", \"step\")", "forgel_code/interactive.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_work_feed", "tests.test_work_history_and_diffs", "tests.test_work_section"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_work_block"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_feed", "tests.test_work_history_and_diffs", "tests.test_live_order", "tests.test_release_audit_session", "tests.test_idle_session", "tests.test_typing_delay", "tests.test_task_list_view", "tests.test_interactive", "tests.test_localization", "tests.test_session_stream", "tests.test_sent_message_visible", "tests.test_actions"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash", "tests.test_work_feed", "tests.test_work_history_and_diffs", "tests.test_live_order", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash"]` → exit 0
- `["grep", "-n", "release_stage\\|task_stage\\|def feed_stage\\|def feed_progress_task\\|def stage_wording\\|def _feed_release_stage", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-n", "def test_", "tests/test_work_block.py"]` → exit 0
- `["grep", "-rn", "e2e\\|end-to-end", "README.md", "docs", "tests", "--include=*.md", "--include=*.py"]` → exit 0
- `["grep", "-n", "work_block(", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-n", "counts\\|tasks_finished\\|tasks_total\\|\"finished\"\\|def apply_feed_snapshot\\|def apply_feed_event\\|def feed_counts", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-n", "release_stage\\|task_stage\\|progress\\|snapshot\\|finished\\|total", "tests/fake_daemon.py"]` → exit 0
- `["grep", "-n", "of 3 finished\\|count\\|finished", "tests/test_work_block.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block"]` → exit 1
- `["grep", "-n", "def feed_project_name", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-n", "progress\\|snapshot\\|title\\|project\\b", "docs/engine-contract.md"]` → exit 0
- `["grep", "-n", "feed_project_name", "forgel_code/interactive.py", "tests/test_work_block.py"]` → exit 0
- `["grep", "-rn", "task_stage\\|release_stage", "tests", "docs", "--include=*.py", "--include=*.md"]` → exit 0
- `["grep", "-n", "def _work_event_frame", "tests/fake_daemon.py"]` → exit 0
- `["grep", "-rn", "work_event\\|work event\\|event.*progress\\|_work_event_frame", "forgel_code", "tests", "docs", "--include=*.py", "--include=*.md"]` → exit 0
- `["ls", "docs"]` → exit 0
- `["python3", "-c", "import sdk, inspect, glob, os; print(sdk.__file__); print(getattr(sdk,'WorkEvent',None)); print(inspect.getsource(sdk.WorkEvent) if hasattr(sdk,'WorkEvent') else '')"]` → exit 0
- `["grep", "-rn", "release_stage\\|task_stage", "/Users/okalistratov/.local/share/forgel/versions/0.23.0-48569/src/forgel"]` → exit 0
- `["grep", "-rn", "\"progress\"\\|'progress'\\|work_event\\|release_stage=", "/Users/okalistratov/.local/share/forgel/versions/0.23.0-48569/src/forgel"]` → exit 0
- `["grep", "-rn", "apply_feed_event\\|\"project\": \"acme\"\\|\"title\":", "tests/test_work_feed.py", "tests/test_work_as_it_moves.py", "tests/test_work_history_and_diffs.py", "--include=*.py"]` → exit 0
- `["grep", "-rn", "feed_project_name\\|state\\[.label.\\]\\|\"label\"", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-rn", "event.*progress\\|\"event\":\\s*\"progress\\|event_type\\|title.*task\\|frame", "/Users/okalistratov/.local/share/forgel/versions/0.23.0-48569/src/forgel/work_state.py"]` → exit 0
- `["grep", "-rln", "release_stage", "/Users/okalistratov/.local/share/forgel/versions/0.23.0-48569/src/forgel"]` → exit 0
- `["grep", "-rn", "\"name\":", "tests/test_work_feed.py", "tests/test_work_as_it_moves.py", "tests/test_work_history_and_diffs.py", "tests/test_work_block.py", "--include=*.py"]` → exit 0
- `["grep", "-n", "def apply_feed_activity", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-rn", "release_stage\\|task_stage\\|\"event\":\\s*\"progress\\|def _event\\|work_event", "/Users/okalistratov/.local/share/forgel/versions/0.23.0-48569/src/forgel"]` → exit 0
- `["grep", "-rn", "\"title\":\\s*\"[A-Za-z ]*\"\\s*,\\s*$", "tests", "--include=*.py"]` → exit 0
- `["grep", "-n", "project_label\\|\\.get(\"label\")\\|state\\[\"name\"\\]", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-rn", "\"work\": \"task\"", "tests", "forgel_code", "--include=*.py"]` → exit 0
- `["grep", "-rn", "work.*progress\\|work_events\\|event.*progress", "/Users/okalistratov/.local/share/forgel/versions/0.23.0-48569/venv/lib/python3.14/site-packages/sdk"]` → exit 0
- `["grep", "-rn", "\"progress\"", "/Users/okalistratov/.local/share/forgel/versions/0.23.0-48569/src/forgel/daemon.py", "/Users/okalistratov/.local/share/forgel/versions/0.23.0-48569/src/forgel/daemon_api.py"]` → exit 1
- `["grep", "-rln", "\"progress\"", "/Users/okalistratov/.local/share/forgel/versions/0.23.0-48569/src/forgel"]` → exit 0
- `["grep", "-rn", "apply_feed_event", "tests", "--include=*.py"]` → exit 0
- `["grep", "-rn", "feed_project_name\\|label\\b.*project\\|project.*label", "tests", "--include=*.py"]` → exit 1
- `["grep", "-rn", "\"title\"", "forgel_code/interactive.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_feed", "tests.test_work_history_and_diffs", "tests.test_live_order", "tests.test_task_list_view", "tests.test_idle_session", "tests.test_localization", "tests.test_session_stream", "tests.test_interactive"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_block", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw", "tests.test_work_section", "tests.test_live_work", "tests.test_live_activity", "tests.test_in_flight_indicator", "tests.test_prompt_echo", "tests.test_startup_history", "tests.test_work_as_it_moves", "tests.test_slash"]` → exit 0

## Final Test Output

```
running tests.test_work_block.BlockScreenTest.test_a_row_too_long_for_the_window_is_shortened_not_wrapped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockScreenTest.test_a_row_too_long_for_the_window_is_shortened_not_wrapped", "type": "test_start"}
passed tests.test_work_block.BlockScreenTest.test_a_row_too_long_for_the_window_is_shortened_not_wrapped (0.000s)
running tests.test_work_block.BlockScreenTest.test_the_block_carries_a_colour_of_its_own
FORGEL_TEST_EVENT {"duration": 0.00046, "status": "passed", "test": "tests.test_work_block.BlockScreenTest.test_a_row_too_long_for_the_window_is_shortened_not_wrapped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockScreenTest.test_the_block_carries_a_colour_of_its_own", "type": "test_start"}
passed tests.test_work_block.BlockScreenTest.test_the_block_carries_a_colour_of_its_own (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000408, "status": "passed", "test": "tests.test_work_block.BlockScreenTest.test_the_block_carries_a_colour_of_its_own", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockScreenTest.test_the_block_holds_exactly_two_rows_directly_under_the_window", "type": "test_start"}
running tests.test_work_block.BlockScreenTest.test_the_block_holds_exactly_two_rows_directly_under_the_window
passed tests.test_work_block.BlockScreenTest.test_the_block_holds_exactly_two_rows_directly_under_the_window (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000259, "status": "passed", "test": "tests.test_work_block.BlockScreenTest.test_the_block_holds_exactly_two_rows_directly_under_the_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockScreenTest.test_the_block_keeps_its_two_rows_at_every_window_size", "type": "test_start"}
running tests.test_work_block.BlockScreenTest.test_the_block_keeps_its_two_rows_at_every_window_size
passed tests.test_work_block.BlockScreenTest.test_the_block_keeps_its_two_rows_at_every_window_size (0.002s)
running tests.test_work_block.BlockScreenTest.test_without_colour_the_labels_keep_the_block_apart
FORGEL_TEST_EVENT {"duration": 0.001719, "status": "passed", "test": "tests.test_work_block.BlockScreenTest.test_the_block_keeps_its_two_rows_at_every_window_size", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockScreenTest.test_without_colour_the_labels_keep_the_block_apart", "type": "test_start"}
passed tests.test_work_block.BlockScreenTest.test_without_colour_the_labels_keep_the_block_apart (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000263, "status": "passed", "test": "tests.test_work_block.BlockScreenTest.test_without_colour_the_labels_keep_the_block_apart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_a_coarse_state_is_never_shown_as_the_task_stage", "type": "test_start"}
running tests.test_work_block.BlockShapeTest.test_a_coarse_state_is_never_shown_as_the_task_stage
passed tests.test_work_block.BlockShapeTest.test_a_coarse_state_is_never_shown_as_the_task_stage (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000151, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_a_coarse_state_is_never_shown_as_the_task_stage", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_a_failed_blocked_or_paused_task_is_never_the_current_task", "type": "test_start"}
running tests.test_work_block.BlockShapeTest.test_a_failed_blocked_or_paused_task_is_never_the_current_task
passed tests.test_work_block.BlockShapeTest.test_a_failed_blocked_or_paused_task_is_never_the_current_task (0.000s)
FORGEL_TEST_EVENT {"duration": 9.5e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_a_failed_blocked_or_paused_task_is_never_the_current_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_a_project_that_could_not_be_determined_is_stated_as_such", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.9e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_a_project_that_could_not_be_determined_is_stated_as_such", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_a_release_reads_the_same_way_from_status_and_snapshot", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000157, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_a_release_reads_the_same_way_from_status_and_snapshot", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_a_snapshot_and_progress_report_carry_the_stage_in_its_own_field", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000102, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_a_snapshot_and_progress_report_carry_the_stage_in_its_own_field", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_a_stage_and_a_count_the_engine_did_not_report_are_never_stated", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.6e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_a_stage_and_a_count_the_engine_did_not_report_are_never_stated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_no_project_is_stated_and_no_other_projects_work_is_named", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.7e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_no_project_is_stated_and_no_other_projects_work_is_named", "type": "test_finish"}
running tests.test_work_block.BlockShapeTest.test_a_project_that_could_not_be_determined_is_stated_as_such
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_nothing_under_way_is_stated_plainly_and_nothing_stale_stays", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_nothing_under_way_is_stated_plainly_and_nothing_stale_stays", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_the_block_speaks_the_owners_language", "type": "test_start"}
passed tests.test_work_block.BlockShapeTest.test_a_project_that_could_not_be_determined_is_stated_as_such (0.000s)
running tests.test_work_block.BlockShapeTest.test_a_release_reads_the_same_way_from_status_and_snapshot
passed tests.test_work_block.BlockShapeTest.test_a_release_reads_the_same_way_from_status_and_snapshot (0.000s)
running tests.test_work_block.BlockShapeTest.test_a_snapshot_and_progress_report_carry_the_stage_in_its_own_field
passed tests.test_work_block.BlockShapeTest.test_a_snapshot_and_progress_report_carry_the_stage_in_its_own_field (0.000s)
running tests.test_work_block.BlockShapeTest.test_a_stage_and_a_count_the_engine_did_not_report_are_never_stated
passed tests.test_work_block.BlockShapeTest.test_a_stage_and_a_count_the_engine_did_not_report_are_never_stated (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000121, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_the_block_speaks_the_owners_language", "type": "test_finish"}
running tests.test_work_block.BlockShapeTest.test_no_project_is_stated_and_no_other_projects_work_is_named
passed tests.test_work_block.BlockShapeTest.test_no_project_is_stated_and_no_other_projects_work_is_named (0.000s)
running tests.test_work_block.BlockShapeTest.test_nothing_under_way_is_stated_plainly_and_nothing_stale_stays
passed tests.test_work_block.BlockShapeTest.test_nothing_under_way_is_stated_plainly_and_nothing_stale_stays (0.000s)
running tests.test_work_block.BlockShapeTest.test_the_block_speaks_the_owners_language
passed tests.test_work_block.BlockShapeTest.test_the_block_speaks_the_owners_language (0.000s)
running tests.test_work_block.BlockShapeTest.test_the_counts_are_the_named_releases_own_counts
passed tests.test_work_block.BlockShapeTest.test_the_counts_are_the_named_releases_own_counts (0.000s)
running tests.test_work_block.BlockShapeTest.test_the_same_stage_reads_the_same_way_on_both_lines
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_the_counts_are_the_named_releases_own_counts", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.7e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_the_counts_are_the_named_releases_own_counts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_the_same_stage_reads_the_same_way_on_both_lines", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_the_same_stage_reads_the_same_way_on_both_lines", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_the_stages_read_as_ordinary_words", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_the_stages_read_as_ordinary_words", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_the_two_lines_name_the_project_release_and_task_with_the_counts", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.1e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_the_two_lines_name_the_project_release_and_task_with_the_counts", "type": "test_finish"}
passed tests.test_work_block.BlockShapeTest.test_the_same_stage_reads_the_same_way_on_both_lines (0.000s)
running tests.test_work_block.BlockShapeTest.test_the_stages_read_as_ordinary_words
passed tests.test_work_block.BlockShapeTest.test_the_stages_read_as_ordinary_words (0.000s)
running tests.test_work_block.BlockShapeTest.test_the_two_lines_name_the_project_release_and_task_with_the_counts
passed tests.test_work_block.BlockShapeTest.test_the_two_lines_name_the_project_release_and_task_with_the_counts (0.000s)
running tests.test_work_block.BlockUpdateTest.test_a_report_that_says_the_same_writes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockUpdateTest.test_a_report_that_says_the_same_writes_nothing", "type": "test_start"}
passed tests.test_work_block.BlockUpdateTest.test_a_report_that_says_the_same_writes_nothing (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000939, "status": "passed", "test": "tests.test_work_block.BlockUpdateTest.test_a_report_that_says_the_same_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockUpdateTest.test_a_reported_change_replaces_the_two_rows_in_place", "type": "test_start"}
running tests.test_work_block.BlockUpdateTest.test_a_reported_change_replaces_the_two_rows_in_place
passed tests.test_work_block.BlockUpdateTest.test_a_reported_change_replaces_the_two_rows_in_place (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000736, "status": "passed", "test": "tests.test_work_block.BlockUpdateTest.test_a_reported_change_replaces_the_two_rows_in_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockUpdateTest.test_the_dialogue_and_the_typed_text_stay_after_a_block_update", "type": "test_start"}
running tests.test_work_block.BlockUpdateTest.test_the_dialogue_and_the_typed_text_stay_after_a_block_update
passed tests.test_work_block.BlockUpdateTest.test_the_dialogue_and_the_typed_text_stay_after_a_block_update (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000688, "status": "passed", "test": "tests.test_work_block.BlockUpdateTest.test_the_dialogue_and_the_typed_text_stay_after_a_block_update", "type": "test_finish"}
running tests.test_work_block.LiveBlockTest.test_a_repeated_report_leaves_the_screen_as_it_is
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_a_repeated_report_leaves_the_screen_as_it_is", "type": "test_start"}
passed tests.test_work_block.LiveBlockTest.test_a_repeated_report_leaves_the_screen_as_it_is (0.073s)
FORGEL_TEST_EVENT {"duration": 0.072826, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_a_repeated_report_leaves_the_screen_as_it_is", "type": "test_finish"}
running tests.test_work_block.LiveBlockTest.test_idle_tasks_are_not_named_and_a_coarse_state_is_not_a_stage
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_idle_tasks_are_not_named_and_a_coarse_state_is_not_a_stage", "type": "test_start"}
passed tests.test_work_block.LiveBlockTest.test_idle_tasks_are_not_named_and_a_coarse_state_is_not_a_stage (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065685, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_idle_tasks_are_not_named_and_a_coarse_state_is_not_a_stage", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_nothing_under_way_is_stated_and_nothing_stale_stays", "type": "test_start"}
running tests.test_work_block.LiveBlockTest.test_nothing_under_way_is_stated_and_nothing_stale_stays
passed tests.test_work_block.LiveBlockTest.test_nothing_under_way_is_stated_and_nothing_stale_stays (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067489, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_nothing_under_way_is_stated_and_nothing_stale_stays", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_switching_project_shows_the_new_projects_block", "type": "test_start"}
running tests.test_work_block.LiveBlockTest.test_switching_project_shows_the_new_projects_block
passed tests.test_work_block.LiveBlockTest.test_switching_project_shows_the_new_projects_block (0.073s)
FORGEL_TEST_EVENT {"duration": 0.07337, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_switching_project_shows_the_new_projects_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_the_block_follows_the_work_with_no_action_of_the_owner", "type": "test_start"}
running tests.test_work_block.LiveBlockTest.test_the_block_follows_the_work_with_no_action_of_the_owner
passed tests.test_work_block.LiveBlockTest.test_the_block_follows_the_work_with_no_action_of_the_owner (0.072s)
FORGEL_TEST_EVENT {"duration": 0.07173, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_the_block_follows_the_work_with_no_action_of_the_owner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_the_block_names_the_project_release_stage_counts_and_task", "type": "test_start"}
running tests.test_work_block.LiveBlockTest.test_the_block_names_the_project_release_stage_counts_and_task
passed tests.test_work_block.LiveBlockTest.test_the_block_names_the_project_release_stage_counts_and_task (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061091, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_the_block_names_the_project_release_stage_counts_and_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_the_counts_are_counted_over_the_current_releases_tasks", "type": "test_start"}
running tests.test_work_block.LiveBlockTest.test_the_counts_are_counted_over_the_current_releases_tasks
passed tests.test_work_block.LiveBlockTest.test_the_counts_are_counted_over_the_current_releases_tasks (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061127, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_the_counts_are_counted_over_the_current_releases_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_the_release_name_and_counts_stay_stable_across_reports", "type": "test_start"}
running tests.test_work_block.LiveBlockTest.test_the_release_name_and_counts_stay_stable_across_reports
passed tests.test_work_block.LiveBlockTest.test_the_release_name_and_counts_stay_stable_across_reports (0.060s)
FORGEL_TEST_EVENT {"duration": 0.060171, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_the_release_name_and_counts_stay_stable_across_reports", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_the_reported_release_counts_are_used", "type": "test_start"}
running tests.test_work_block.LiveBlockTest.test_the_reported_release_counts_are_used
passed tests.test_work_block.LiveBlockTest.test_the_reported_release_counts_are_used (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062213, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_the_reported_release_counts_are_used", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_while_a_request_runs_the_block_follows_the_reported_stages", "type": "test_start"}
running tests.test_work_block.LiveBlockTest.test_while_a_request_runs_the_block_follows_the_reported_stages
passed tests.test_work_block.LiveBlockTest.test_while_a_request_runs_the_block_follows_the_reported_stages (5.068s)
FORGEL_TEST_EVENT {"duration": 5.068102, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_while_a_request_runs_the_block_follows_the_reported_stages", "type": "test_finish"}
running tests.test_work_block.LiveBlockTest.test_with_no_project_the_block_states_it_and_names_no_other_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_with_no_project_the_block_states_it_and_names_no_other_project", "type": "test_start"}
passed tests.test_work_block.LiveBlockTest.test_with_no_project_the_block_states_it_and_names_no_other_project (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060514, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_with_no_project_the_block_states_it_and_names_no_other_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_a_multiline_message_keeps_the_caret_in_sight", "type": "test_start"}
running tests.test_screen.CompositionTest.test_a_multiline_message_keeps_the_caret_in_sight
passed tests.test_screen.CompositionTest.test_a_multiline_message_keeps_the_caret_in_sight (0.000s)
running tests.test_screen.CompositionTest.test_an_interrupted_answer_stays_visible_and_is_marked
FORGEL_TEST_EVENT {"duration": 0.000308, "status": "passed", "test": "tests.test_screen.CompositionTest.test_a_multiline_message_keeps_the_caret_in_sight", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_an_interrupted_answer_stays_visible_and_is_marked", "type": "test_start"}
passed tests.test_screen.CompositionTest.test_an_interrupted_answer_stays_visible_and_is_marked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000191, "status": "passed", "test": "tests.test_screen.CompositionTest.test_an_interrupted_answer_stays_visible_and_is_marked", "type": "test_finish"}
running tests.test_screen.CompositionTest.test_moving_back_and_returning_to_the_live_tail
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_moving_back_and_returning_to_the_live_tail", "type": "test_start"}
passed tests.test_screen.CompositionTest.test_moving_back_and_returning_to_the_live_tail (0.001s)
running tests.test_screen.CompositionTest.test_the_answer_grows_without_touching_the_input
FORGEL_TEST_EVENT {"duration": 0.000532, "status": "passed", "test": "tests.test_screen.CompositionTest.test_moving_back_and_returning_to_the_live_tail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_the_answer_grows_without_touching_the_input", "type": "test_start"}
passed tests.test_screen.CompositionTest.test_the_answer_grows_without_touching_the_input (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00021, "status": "passed", "test": "tests.test_screen.CompositionTest.test_the_answer_grows_without_touching_the_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_the_answer_is_shown_exactly_as_it_was_written", "type": "test_start"}
running tests.test_screen.CompositionTest.test_the_answer_is_shown_exactly_as_it_was_written
passed tests.test_screen.CompositionTest.test_the_answer_is_shown_exactly_as_it_was_written (0.000s)
running tests.test_screen.CompositionTest.test_the_four_regions_are_separate
FORGEL_TEST_EVENT {"duration": 0.0002, "status": "passed", "test": "tests.test_screen.CompositionTest.test_the_answer_is_shown_exactly_as_it_was_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_the_four_regions_are_separate", "type": "test_start"}
passed tests.test_screen.CompositionTest.test_the_four_regions_are_separate (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000185, "status": "passed", "test": "tests.test_screen.CompositionTest.test_the_four_regions_are_separate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_the_newest_content_is_shown_at_the_live_position", "type": "test_start"}
running tests.test_screen.CompositionTest.test_the_newest_content_is_shown_at_the_live_position
passed tests.test_screen.CompositionTest.test_the_newest_content_is_shown_at_the_live_position (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000239, "status": "passed", "test": "tests.test_screen.CompositionTest.test_the_newest_content_is_shown_at_the_live_position", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.LogPainterTest.test_an_unchanged_state_is_not_written_twice", "type": "test_start"}
running tests.test_screen.LogPainterTest.test_an_unchanged_state_is_not_written_twice
passed tests.test_screen.LogPainterTest.test_an_unchanged_state_is_not_written_twice (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000115, "status": "passed", "test": "tests.test_screen.LogPainterTest.test_an_unchanged_state_is_not_written_twice", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.LogPainterTest.test_it_writes_a_growing_answer_once_and_in_order", "type": "test_start"}
running tests.test_screen.LogPainterTest.test_it_writes_a_growing_answer_once_and_in_order
passed tests.test_screen.LogPainterTest.test_it_writes_a_growing_answer_once_and_in_order (0.000s)
running tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_drawn_once_where_it_stands
FORGEL_TEST_EVENT {"duration": 0.000226, "status": "passed", "test": "tests.test_screen.LogPainterTest.test_it_writes_a_growing_answer_once_and_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_drawn_once_where_it_stands", "type": "test_start"}
passed tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_drawn_once_where_it_stands (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000582, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_drawn_once_where_it_stands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_written_once_as_it_arrives", "type": "test_start"}
running tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_written_once_as_it_arrives
passed tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_written_once_as_it_arrives (0.001s)
running tests.test_screen.ScreenPainterTest.test_a_keystroke_draws_the_input_without_rewriting_the_dialog
FORGEL_TEST_EVENT {"duration": 0.000675, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_written_once_as_it_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_a_keystroke_draws_the_input_without_rewriting_the_dialog", "type": "test_start"}
passed tests.test_screen.ScreenPainterTest.test_a_keystroke_draws_the_input_without_rewriting_the_dialog (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000197, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_a_keystroke_draws_the_input_without_rewriting_the_dialog", "type": "test_finish"}
running tests.test_screen.ScreenPainterTest.test_a_new_entry_is_written_once_below_what_was_shown
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_a_new_entry_is_written_once_below_what_was_shown", "type": "test_start"}
passed tests.test_screen.ScreenPainterTest.test_a_new_entry_is_written_once_below_what_was_shown (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000275, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_a_new_entry_is_written_once_below_what_was_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_a_resize_draws_the_live_part_without_repeating_the_journal", "type": "test_start"}
running tests.test_screen.ScreenPainterTest.test_a_resize_draws_the_live_part_without_repeating_the_journal
passed tests.test_screen.ScreenPainterTest.test_a_resize_draws_the_live_part_without_repeating_the_journal (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000552, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_a_resize_draws_the_live_part_without_repeating_the_journal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_an_unchanged_screen_is_not_drawn_again", "type": "test_start"}
running tests.test_screen.ScreenPainterTest.test_an_unchanged_screen_is_not_drawn_again
passed tests.test_screen.ScreenPainterTest.test_an_unchanged_screen_is_not_drawn_again (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000244, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_an_unchanged_screen_is_not_drawn_again", "type": "test_finish"}
running tests.test_screen.ScreenPainterTest.test_answer_text_is_drawn_as_the_session_holds_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_answer_text_is_drawn_as_the_session_holds_it", "type": "test_start"}
passed tests.test_screen.ScreenPainterTest.test_answer_text_is_drawn_as_the_session_holds_it (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000302, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_answer_text_is_drawn_as_the_session_holds_it", "type": "test_finish"}
running tests.test_regions.FramedInputTest.test_a_display_too_short_for_the_message_still_shows_the_frame
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.FramedInputTest.test_a_display_too_short_for_the_message_still_shows_the_frame", "type": "test_start"}
passed tests.test_regions.FramedInputTest.test_a_display_too_short_for_the_message_still_shows_the_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000214, "status": "passed", "test": "tests.test_regions.FramedInputTest.test_a_display_too_short_for_the_message_still_shows_the_frame", "type": "test_finish"}
running tests.test_regions.FramedInputTest.test_a_message_of_several_rows_stays_inside_the_frame
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.FramedInputTest.test_a_message_of_several_rows_stays_inside_the_frame", "type": "test_start"}
passed tests.test_regions.FramedInputTest.test_a_message_of_several_rows_stays_inside_the_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000174, "status": "passed", "test": "tests.test_regions.FramedInputTest.test_a_message_of_several_rows_stays_inside_the_frame", "type": "test_finish"}
running tests.test_regions.FramedInputTest.test_a_narrow_window_wraps_the_text_inside_the_frame
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.FramedInputTest.test_a_narrow_window_wraps_the_text_inside_the_frame", "type": "test_start"}
passed tests.test_regions.FramedInputTest.test_a_narrow_window_wraps_the_text_inside_the_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00012, "status": "passed", "test": "tests.test_regions.FramedInputTest.test_a_narrow_window_wraps_the_text_inside_the_frame", "type": "test_finish"}
running tests.test_regions.FramedInputTest.test_the_frame_surrounds_the_text_being_typed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.FramedInputTest.test_the_frame_surrounds_the_text_being_typed", "type": "test_start"}
passed tests.test_regions.FramedInputTest.test_the_frame_surrounds_the_text_being_typed (0.000s)
FORGEL_TEST_EVENT {"duration": 7.1e-05, "status": "passed", "test": "tests.test_regions.FramedInputTest.test_the_frame_surrounds_the_text_being_typed", "type": "test_finish"}
running tests.test_regions.FramedInputTest.test_the_input_window_is_framed_before_anything_is_typed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.FramedInputTest.test_the_input_window_is_framed_before_anything_is_typed", "type": "test_start"}
passed tests.test_regions.FramedInputTest.test_the_input_window_is_framed_before_anything_is_typed (0.000s)
FORGEL_TEST_EVENT {"duration": 6.4e-05, "status": "passed", "test": "tests.test_regions.FramedInputTest.test_the_input_window_is_framed_before_anything_is_typed", "type": "test_finish"}
running tests.test_regions.FramedInputTest.test_the_typed_text_is_never_drawn_outside_the_frame
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.FramedInputTest.test_the_typed_text_is_never_drawn_outside_the_frame", "type": "test_start"}
passed tests.test_regions.FramedInputTest.test_the_typed_text_is_never_drawn_outside_the_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000417, "status": "passed", "test": "tests.test_regions.FramedInputTest.test_the_typed_text_is_never_drawn_outside_the_frame", "type": "test_finish"}
running tests.test_regions.NoColourTest.test_nothing_the_screen_draws_carries_a_colour_escape
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.NoColourTest.test_nothing_the_screen_draws_carries_a_colour_escape", "type": "test_start"}
passed tests.test_regions.NoColourTest.test_nothing_the_screen_draws_carries_a_colour_escape (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000123, "status": "passed", "test": "tests.test_regions.NoColourTest.test_nothing_the_screen_draws_carries_a_colour_escape", "type": "test_finish"}
running tests.test_regions.NoColourTest.test_the_empty_states_read_as_words_with_no_marking
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.NoColourTest.test_the_empty_states_read_as_words_with_no_marking", "type": "test_start"}
passed tests.test_regions.NoColourTest.test_the_empty_states_read_as_words_with_no_marking (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000125, "status": "passed", "test": "tests.test_regions.NoColourTest.test_the_empty_states_read_as_words_with_no_marking", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.NoColourTest.test_the_regions_stay_apart_by_their_labels_and_frame", "type": "test_start"}
running tests.test_regions.NoColourTest.test_the_regions_stay_apart_by_their_labels_and_frame
passed tests.test_regions.NoColourTest.test_the_regions_stay_apart_by_their_labels_and_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000117, "status": "passed", "test": "tests.test_regions.NoColourTest.test_the_regions_stay_apart_by_their_labels_and_frame", "type": "test_finish"}
running tests.test_regions.RegionColourTest.test_a_drawn_colour_takes_no_cells_of_its_own
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_a_drawn_colour_takes_no_cells_of_its_own", "type": "test_start"}
passed tests.test_regions.RegionColourTest.test_a_drawn_colour_takes_no_cells_of_its_own (0.000s)
FORGEL_TEST_EVENT {"duration": 6.1e-05, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_a_drawn_colour_takes_no_cells_of_its_own", "type": "test_finish"}
running tests.test_regions.RegionColourTest.test_an_empty_task_list_is_drawn_in_the_task_lists_colour
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_an_empty_task_list_is_drawn_in_the_task_lists_colour", "type": "test_start"}
passed tests.test_regions.RegionColourTest.test_an_empty_task_list_is_drawn_in_the_task_lists_colour (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000119, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_an_empty_task_list_is_drawn_in_the_task_lists_colour", "type": "test_finish"}
running tests.test_regions.RegionColourTest.test_every_row_of_a_region_carries_that_regions_colour
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_every_row_of_a_region_carries_that_regions_colour", "type": "test_start"}
passed tests.test_regions.RegionColourTest.test_every_row_of_a_region_carries_that_regions_colour (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000133, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_every_row_of_a_region_carries_that_regions_colour", "type": "test_finish"}
running tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_a_resize
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_a_resize", "type": "test_start"}
passed tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_a_resize (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000255, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_a_resize", "type": "test_finish"}
running tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_the_work_moves
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_the_work_moves", "type": "test_start"}
passed tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_the_work_moves (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000232, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_the_work_moves", "type": "test_finish"}
running tests.test_regions.RegionColourTest.test_the_empty_states_are_drawn_in_their_own_regions_colour
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_the_empty_states_are_drawn_in_their_own_regions_colour", "type": "test_start"}
passed tests.test_regions.RegionColourTest.test_the_empty_states_are_drawn_in_their_own_regions_colour (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00014, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_the_empty_states_are_drawn_in_their_own_regions_colour", "type": "test_finish"}
running tests.test_regions.RegionColourTest.test_the_four_regions_carry_four_different_colours
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_the_four_regions_carry_four_different_colours", "type": "test_start"}
passed tests.test_regions.RegionColourTest.test_the_four_regions_carry_four_different_colours (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000131, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_the_four_regions_carry_four_different_colours", "type": "test_finish"}
running tests.test_regions.SurfaceTest.test_a_diff_and_a_marked_up_answer_are_drawn_whole_with_regions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.SurfaceTest.test_a_diff_and_a_marked_up_answer_are_drawn_whole_with_regions", "type": "test_start"}
passed tests.test_regions.SurfaceTest.test_a_diff_and_a_marked_up_answer_are_drawn_whole_with_regions (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000871, "status": "passed", "test": "tests.test_regions.SurfaceTest.test_a_diff_and_a_marked_up_answer_are_drawn_whole_with_regions", "type": "test_finish"}
running tests.test_regions.SurfaceTest.test_a_resize_draws_the_framed_window_at_the_new_width
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.SurfaceTest.test_a_resize_draws_the_framed_window_at_the_new_width", "type": "test_start"}
passed tests.test_regions.SurfaceTest.test_a_resize_draws_the_framed_window_at_the_new_width (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000603, "status": "passed", "test": "tests.test_regions.SurfaceTest.test_a_resize_draws_the_framed_window_at_the_new_width", "type": "test_finish"}
running tests.test_regions.SurfaceTest.test_a_screen_that_did_not_change_writes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.SurfaceTest.test_a_screen_that_did_not_change_writes_nothing", "type": "test_start"}
passed tests.test_regions.SurfaceTest.test_a_screen_that_did_not_change_writes_nothing (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000378, "status": "passed", "test": "tests.test_regions.SurfaceTest.test_a_screen_that_did_not_change_writes_nothing", "type": "test_finish"}
running tests.test_regions.SurfaceTest.test_a_typed_character_is_drawn_at_the_keystroke_and_nothing_else_is
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.SurfaceTest.test_a_typed_character_is_drawn_at_the_keystroke_and_nothing_else_is", "type": "test_start"}
passed tests.test_regions.SurfaceTest.test_a_typed_character_is_drawn_at_the_keystroke_and_nothing_else_is (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000428, "status": "passed", "test": "tests.test_regions.SurfaceTest.test_a_typed_character_is_drawn_at_the_keystroke_and_nothing_else_is", "type": "test_finish"}
running tests.test_regions.SurfaceTest.test_the_scripted_output_of_a_coloured_surface_is_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.SurfaceTest.test_the_scripted_output_of_a_coloured_surface_is_unchanged", "type": "test_start"}
passed tests.test_regions.SurfaceTest.test_the_scripted_output_of_a_coloured_surface_is_unchanged (0.000s)
FORGEL_TEST_EVENT {"duration": 5.4e-05, "status": "passed", "test": "tests.test_regions.SurfaceTest.test_the_scripted_output_of_a_coloured_surface_is_unchanged", "type": "test_finish"}
running tests.test_regions.SurfaceTest.test_the_scripted_output_stays_plain_with_no_frame
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.SurfaceTest.test_the_scripted_output_stays_plain_with_no_frame", "type": "test_start"}
passed tests.test_regions.SurfaceTest.test_the_scripted_output_stays_plain_with_no_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 5.2e-05, "status": "passed", "test": "tests.test_regions.SurfaceTest.test_the_scripted_output_stays_plain_with_no_frame", "type": "test_finish"}
running tests.test_resize_redraw.InteractionTest.test_an_open_question_and_an_open_list_survive_a_resize
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.InteractionTest.test_an_open_question_and_an_open_list_survive_a_resize", "type": "test_start"}
passed tests.test_resize_redraw.InteractionTest.test_an_open_question_and_an_open_list_survive_a_resize (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001478, "status": "passed", "test": "tests.test_resize_redraw.InteractionTest.test_an_open_question_and_an_open_list_survive_a_resize", "type": "test_finish"}
running tests.test_resize_redraw.InteractionTest.test_typing_lands_in_the_window_after_a_resize
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.InteractionTest.test_typing_lands_in_the_window_after_a_resize", "type": "test_start"}
passed tests.test_resize_redraw.InteractionTest.test_typing_lands_in_the_window_after_a_resize (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00082, "status": "passed", "test": "tests.test_resize_redraw.InteractionTest.test_typing_lands_in_the_window_after_a_resize", "type": "test_finish"}
running tests.test_resize_redraw.NewSizeTest.test_a_narrower_window_is_laid_out_for_its_width
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_narrower_window_is_laid_out_for_its_width", "type": "test_start"}
passed tests.test_resize_redraw.NewSizeTest.test_a_narrower_window_is_laid_out_for_its_width (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000913, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_narrower_window_is_laid_out_for_its_width", "type": "test_finish"}
running tests.test_resize_redraw.NewSizeTest.test_a_resize_clears_what_a_previous_layout_left_below_the_window
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_clears_what_a_previous_layout_left_below_the_window", "type": "test_start"}
passed tests.test_resize_redraw.NewSizeTest.test_a_resize_clears_what_a_previous_layout_left_below_the_window (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000895, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_clears_what_a_previous_layout_left_below_the_window", "type": "test_finish"}
running tests.test_resize_redraw.NewSizeTest.test_a_resize_draws_the_window_again_even_when_its_text_is_the_same
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_draws_the_window_again_even_when_its_text_is_the_same", "type": "test_start"}
passed tests.test_resize_redraw.NewSizeTest.test_a_resize_draws_the_window_again_even_when_its_text_is_the_same (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000997, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_draws_the_window_again_even_when_its_text_is_the_same", "type": "test_finish"}
running tests.test_resize_redraw.NewSizeTest.test_a_resize_while_an_answer_arrives_writes_no_row_twice
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_while_an_answer_arrives_writes_no_row_twice", "type": "test_start"}
passed tests.test_resize_redraw.NewSizeTest.test_a_resize_while_an_answer_arrives_writes_no_row_twice (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000709, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_while_an_answer_arrives_writes_no_row_twice", "type": "test_finish"}
running tests.test_resize_redraw.NewSizeTest.test_a_resize_while_waiting_for_input_keeps_the_window_usable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_while_waiting_for_input_keeps_the_window_usable", "type": "test_start"}
passed tests.test_resize_redraw.NewSizeTest.test_a_resize_while_waiting_for_input_keeps_the_window_usable (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001049, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_while_waiting_for_input_keeps_the_window_usable", "type": "test_finish"}
running tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_is_laid_out_for_its_height
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_is_laid_out_for_its_height", "type": "test_start"}
passed tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_is_laid_out_for_its_height (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000885, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_is_laid_out_for_its_height", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_lays_out_an_answer_that_is_still_arriving", "type": "test_start"}
running tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_lays_out_an_answer_that_is_still_arriving
passed tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_lays_out_an_answer_that_is_still_arriving (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000633, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_lays_out_an_answer_that_is_still_arriving", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_taller_window_is_laid_out_for_its_height", "type": "test_start"}
running tests.test_resize_redraw.NewSizeTest.test_a_taller_window_is_laid_out_for_its_height
passed tests.test_resize_redraw.NewSizeTest.test_a_taller_window_is_laid_out_for_its_height (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000877, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_taller_window_is_laid_out_for_its_height", "type": "test_finish"}
running tests.test_resize_redraw.NewSizeTest.test_a_wider_window_is_laid_out_for_its_width
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_wider_window_is_laid_out_for_its_width", "type": "test_start"}
passed tests.test_resize_redraw.NewSizeTest.test_a_wider_window_is_laid_out_for_its_width (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00097, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_wider_window_is_laid_out_for_its_width", "type": "test_finish"}
running tests.test_resize_redraw.NoResidueTest.test_no_row_of_the_previous_layout_survives_a_resize
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NoResidueTest.test_no_row_of_the_previous_layout_survives_a_resize", "type": "test_start"}
passed tests.test_resize_redraw.NoResidueTest.test_no_row_of_the_previous_layout_survives_a_resize (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000831, "status": "passed", "test": "tests.test_resize_redraw.NoResidueTest.test_no_row_of_the_previous_layout_survives_a_resize", "type": "test_finish"}
running tests.test_resize_redraw.NoResidueTest.test_the_bottom_of_the_screen_holds_the_closing_border_and_the_block
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NoResidueTest.test_the_bottom_of_the_screen_holds_the_closing_border_and_the_block", "type": "test_start"}
passed tests.test_resize_redraw.NoResidueTest.test_the_bottom_of_the_screen_holds_the_closing_border_and_the_block (0.004s)
running tests.test_resize_redraw.NoResidueTest.test_the_caret_rests_inside_the_input_window
FORGEL_TEST_EVENT {"duration": 0.003942, "status": "passed", "test": "tests.test_resize_redraw.NoResidueTest.test_the_bottom_of_the_screen_holds_the_closing_border_and_the_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NoResidueTest.test_the_caret_rests_inside_the_input_window", "type": "test_start"}
passed tests.test_resize_redraw.NoResidueTest.test_the_caret_rests_inside_the_input_window (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001526, "status": "passed", "test": "tests.test_resize_redraw.NoResidueTest.test_the_caret_rests_inside_the_input_window", "type": "test_finish"}
running tests.test_resize_redraw.PresentationTest.test_a_screen_with_no_project_still_says_so_after_a_resize
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.PresentationTest.test_a_screen_with_no_project_still_says_so_after_a_resize", "type": "test_start"}
passed tests.test_resize_redraw.PresentationTest.test_a_screen_with_no_project_still_says_so_after_a_resize (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000585, "status": "passed", "test": "tests.test_resize_redraw.PresentationTest.test_a_screen_with_no_project_still_says_so_after_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.PresentationTest.test_the_completed_and_queued_counts_survive_a_resize", "type": "test_start"}
running tests.test_resize_redraw.PresentationTest.test_the_completed_and_queued_counts_survive_a_resize
passed tests.test_resize_redraw.PresentationTest.test_the_completed_and_queued_counts_survive_a_resize (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000647, "status": "passed", "test": "tests.test_resize_redraw.PresentationTest.test_the_completed_and_queued_counts_survive_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.PresentationTest.test_the_regions_keep_their_colours_and_the_window_its_border", "type": "test_start"}
running tests.test_resize_redraw.PresentationTest.test_the_regions_keep_their_colours_and_the_window_its_border
passed tests.test_resize_redraw.PresentationTest.test_the_regions_keep_their_colours_and_the_window_its_border (0.001s)
running tests.test_resize_redraw.PresentationTest.test_the_startup_identity_is_shown_once_and_intact
FORGEL_TEST_EVENT {"duration": 0.00108, "status": "passed", "test": "tests.test_resize_redraw.PresentationTest.test_the_regions_keep_their_colours_and_the_window_its_border", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.PresentationTest.test_the_startup_identity_is_shown_once_and_intact", "type": "test_start"}
passed tests.test_resize_redraw.PresentationTest.test_the_startup_identity_is_shown_once_and_intact (0.001s)
running tests.test_resize_redraw.PresentationTest.test_the_working_state_section_stays_within_two_rows
FORGEL_TEST_EVENT {"duration": 0.001291, "status": "passed", "test": "tests.test_resize_redraw.PresentationTest.test_the_startup_identity_is_shown_once_and_intact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.PresentationTest.test_the_working_state_section_stays_within_two_rows", "type": "test_start"}
passed tests.test_resize_redraw.PresentationTest.test_the_working_state_section_stays_within_two_rows (0.001s)
running tests.test_resize_redraw.PresentationTest.test_typed_text_and_its_caret_survive_a_resize
FORGEL_TEST_EVENT {"duration": 0.000861, "status": "passed", "test": "tests.test_resize_redraw.PresentationTest.test_the_working_state_section_stays_within_two_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.PresentationTest.test_typed_text_and_its_caret_survive_a_resize", "type": "test_start"}
passed tests.test_resize_redraw.PresentationTest.test_typed_text_and_its_caret_survive_a_resize (0.001s)
running tests.test_resize_redraw.RealWindowSizeTest.test_narrow_and_short_windows_keep_one_complete_frame
FORGEL_TEST_EVENT {"duration": 0.000983, "status": "passed", "test": "tests.test_resize_redraw.PresentationTest.test_typed_text_and_its_caret_survive_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.RealWindowSizeTest.test_narrow_and_short_windows_keep_one_complete_frame", "type": "test_start"}
passed tests.test_resize_redraw.RealWindowSizeTest.test_narrow_and_short_windows_keep_one_complete_frame (0.007s)
running tests.test_resize_redraw.RealWindowSizeTest.test_the_real_terminal_size_is_not_raised_to_a_minimum
FORGEL_TEST_EVENT {"duration": 0.006834, "status": "passed", "test": "tests.test_resize_redraw.RealWindowSizeTest.test_narrow_and_short_windows_keep_one_complete_frame", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.RealWindowSizeTest.test_the_real_terminal_size_is_not_raised_to_a_minimum", "type": "test_start"}
passed tests.test_resize_redraw.RealWindowSizeTest.test_the_real_terminal_size_is_not_raised_to_a_minimum (0.001s)
running tests.test_resize_redraw.RepeatedResizesTest.test_a_long_series_of_resizes_leaves_one_correct_screen
FORGEL_TEST_EVENT {"duration": 0.00135, "status": "passed", "test": "tests.test_resize_redraw.RealWindowSizeTest.test_the_real_terminal_size_is_not_raised_to_a_minimum", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.RepeatedResizesTest.test_a_long_series_of_resizes_leaves_one_correct_screen", "type": "test_start"}
passed tests.test_resize_redraw.RepeatedResizesTest.test_a_long_series_of_resizes_leaves_one_correct_screen (0.002s)
running tests.test_resize_redraw.RepeatedResizesTest.test_a_resize_writes_no_finished_row_of_the_dialogue_again
FORGEL_TEST_EVENT {"duration": 0.002425, "status": "passed", "test": "tests.test_resize_redraw.RepeatedResizesTest.test_a_long_series_of_resizes_leaves_one_correct_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.RepeatedResizesTest.test_a_resize_writes_no_finished_row_of_the_dialogue_again", "type": "test_start"}
passed tests.test_resize_redraw.RepeatedResizesTest.test_a_resize_writes_no_finished_row_of_the_dialogue_again (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000799, "status": "passed", "test": "tests.test_resize_redraw.RepeatedResizesTest.test_a_resize_writes_no_finished_row_of_the_dialogue_again", "type": "test_finish"}
running tests.test_resize_redraw.RepeatedResizesTest.test_the_earlier_dialogue_stays_in_the_scrollback
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.RepeatedResizesTest.test_the_earlier_dialogue_stays_in_the_scrollback", "type": "test_start"}
passed tests.test_resize_redraw.RepeatedResizesTest.test_the_earlier_dialogue_stays_in_the_scrollback (0.001s)
running tests.test_resize_redraw.SessionResizeTest.test_a_narrow_window_keeps_the_input_usable
FORGEL_TEST_EVENT {"duration": 0.001159, "status": "passed", "test": "tests.test_resize_redraw.RepeatedResizesTest.test_the_earlier_dialogue_stays_in_the_scrollback", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_a_narrow_window_keeps_the_input_usable", "type": "test_start"}
passed tests.test_resize_redraw.SessionResizeTest.test_a_narrow_window_keeps_the_input_usable (0.006s)
running tests.test_resize_redraw.SessionResizeTest.test_a_resize_writes_no_finished_row_of_the_dialogue
FORGEL_TEST_EVENT {"duration": 0.005638, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_a_narrow_window_keeps_the_input_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_a_resize_writes_no_finished_row_of_the_dialogue", "type": "test_start"}
passed tests.test_resize_redraw.SessionResizeTest.test_a_resize_writes_no_finished_row_of_the_dialogue (0.001s)
running tests.test_resize_redraw.SessionResizeTest.test_an_answer_that_arrives_across_a_resize_continues_in_the_journal
FORGEL_TEST_EVENT {"duration": 0.001395, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_a_resize_writes_no_finished_row_of_the_dialogue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_an_answer_that_arrives_across_a_resize_continues_in_the_journal", "type": "test_start"}
passed tests.test_resize_redraw.SessionResizeTest.test_an_answer_that_arrives_across_a_resize_continues_in_the_journal (0.002s)
running tests.test_resize_redraw.SessionResizeTest.test_enter_after_a_resize_sends_the_typed_text
FORGEL_TEST_EVENT {"duration": 0.00167, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_an_answer_that_arrives_across_a_resize_continues_in_the_journal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_enter_after_a_resize_sends_the_typed_text", "type": "test_start"}
passed tests.test_resize_redraw.SessionResizeTest.test_enter_after_a_resize_sends_the_typed_text (0.003s)
running tests.test_resize_redraw.SessionResizeTest.test_scrolling_and_redrawing_after_a_resize_write_nothing
FORGEL_TEST_EVENT {"duration": 0.003458, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_enter_after_a_resize_sends_the_typed_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_scrolling_and_redrawing_after_a_resize_write_nothing", "type": "test_start"}
passed tests.test_resize_redraw.SessionResizeTest.test_scrolling_and_redrawing_after_a_resize_write_nothing (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001602, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_scrolling_and_redrawing_after_a_resize_write_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_the_arrows_still_move_the_caret_inside_the_window", "type": "test_start"}
running tests.test_resize_redraw.SessionResizeTest.test_the_arrows_still_move_the_caret_inside_the_window
passed tests.test_resize_redraw.SessionResizeTest.test_the_arrows_still_move_the_caret_inside_the_window (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014573, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_the_arrows_still_move_the_caret_inside_the_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_typed_text_is_kept_and_unsent_across_a_resize", "type": "test_start"}
running tests.test_resize_redraw.SessionResizeTest.test_typed_text_is_kept_and_unsent_across_a_resize
passed tests.test_resize_redraw.SessionResizeTest.test_typed_text_is_kept_and_unsent_across_a_resize (0.004s)
running tests.test_resize_redraw.SessionResizeTest.test_typing_after_a_resize_lands_in_the_window
FORGEL_TEST_EVENT {"duration": 0.003559, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_typed_text_is_kept_and_unsent_across_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_typing_after_a_resize_lands_in_the_window", "type": "test_start"}
passed tests.test_resize_redraw.SessionResizeTest.test_typing_after_a_resize_lands_in_the_window (0.002s)
running tests.test_resize_redraw.TightWindowTest.test_a_narrow_window_keeps_the_window_inside_the_screen
FORGEL_TEST_EVENT {"duration": 0.001736, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_typing_after_a_resize_lands_in_the_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.TightWindowTest.test_a_narrow_window_keeps_the_window_inside_the_screen", "type": "test_start"}
passed tests.test_resize_redraw.TightWindowTest.test_a_narrow_window_keeps_the_window_inside_the_screen (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004412, "status": "passed", "test": "tests.test_resize_redraw.TightWindowTest.test_a_narrow_window_keeps_the_window_inside_the_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.TightWindowTest.test_a_screen_too_short_for_the_frame_keeps_the_live_part_inside", "type": "test_start"}
running tests.test_resize_redraw.TightWindowTest.test_a_screen_too_short_for_the_frame_keeps_the_live_part_inside
passed tests.test_resize_redraw.TightWindowTest.test_a_screen_too_short_for_the_frame_keeps_the_live_part_inside (0.002s)
running tests.test_resize_redraw.TightWindowTest.test_a_short_window_keeps_the_live_part_inside_the_screen
FORGEL_TEST_EVENT {"duration": 0.00193, "status": "passed", "test": "tests.test_resize_redraw.TightWindowTest.test_a_screen_too_short_for_the_frame_keeps_the_live_part_inside", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.TightWindowTest.test_a_short_window_keeps_the_live_part_inside_the_screen", "type": "test_start"}
passed tests.test_resize_redraw.TightWindowTest.test_a_short_window_keeps_the_live_part_inside_the_screen (0.003s)
running tests.test_resize_redraw.TightWindowTest.test_a_window_too_narrow_for_the_prompt_keeps_its_border_and_text
FORGEL_TEST_EVENT {"duration": 0.003326, "status": "passed", "test": "tests.test_resize_redraw.TightWindowTest.test_a_short_window_keeps_the_live_part_inside_the_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.TightWindowTest.test_a_window_too_narrow_for_the_prompt_keeps_its_border_and_text", "type": "test_start"}
passed tests.test_resize_redraw.TightWindowTest.test_a_window_too_narrow_for_the_prompt_keeps_its_border_and_text (0.001s)
running tests.test_resize_redraw.TightWindowTest.test_resizing_between_narrow_and_wide_sizes_settles_cleanly
FORGEL_TEST_EVENT {"duration": 0.000863, "status": "passed", "test": "tests.test_resize_redraw.TightWindowTest.test_a_window_too_narrow_for_the_prompt_keeps_its_border_and_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.TightWindowTest.test_resizing_between_narrow_and_wide_sizes_settles_cleanly", "type": "test_start"}
passed tests.test_resize_redraw.TightWindowTest.test_resizing_between_narrow_and_wide_sizes_settles_cleanly (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002045, "status": "passed", "test": "tests.test_resize_redraw.TightWindowTest.test_resizing_between_narrow_and_wide_sizes_settles_cleanly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.TightWindowTest.test_the_shortest_screen_that_holds_the_frame_keeps_it", "type": "test_start"}
running tests.test_resize_redraw.TightWindowTest.test_the_shortest_screen_that_holds_the_frame_keeps_it
passed tests.test_resize_redraw.TightWindowTest.test_the_shortest_screen_that_holds_the_frame_keeps_it (0.001s)
running tests.test_work_section.AnswerRenderingTest.test_a_diff_and_a_marked_up_answer_are_still_drawn_as_such
FORGEL_TEST_EVENT {"duration": 0.000818, "status": "passed", "test": "tests.test_resize_redraw.TightWindowTest.test_the_shortest_screen_that_holds_the_frame_keeps_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.AnswerRenderingTest.test_a_diff_and_a_marked_up_answer_are_still_drawn_as_such", "type": "test_start"}
passed tests.test_work_section.AnswerRenderingTest.test_a_diff_and_a_marked_up_answer_are_still_drawn_as_such (0.001s)
running tests.test_work_section.AnswerRenderingTest.test_an_unchanged_section_and_input_are_not_drawn_again
FORGEL_TEST_EVENT {"duration": 0.000661, "status": "passed", "test": "tests.test_work_section.AnswerRenderingTest.test_a_diff_and_a_marked_up_answer_are_still_drawn_as_such", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.AnswerRenderingTest.test_an_unchanged_section_and_input_are_not_drawn_again", "type": "test_start"}
passed tests.test_work_section.AnswerRenderingTest.test_an_unchanged_section_and_input_are_not_drawn_again (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000359, "status": "passed", "test": "tests.test_work_section.AnswerRenderingTest.test_an_unchanged_section_and_input_are_not_drawn_again", "type": "test_finish"}
running tests.test_work_section.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_start"}
passed tests.test_work_section.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing (0.069s)
FORGEL_TEST_EVENT {"duration": 0.06945, "status": "passed", "test": "tests.test_work_section.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.MovingWorkTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_start"}
running tests.test_work_section.MovingWorkTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing
passed tests.test_work_section.MovingWorkTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061219, "status": "passed", "test": "tests.test_work_section.MovingWorkTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.MovingWorkTest.test_typing_leaves_the_section_and_the_journal_as_they_were", "type": "test_start"}
running tests.test_work_section.MovingWorkTest.test_typing_leaves_the_section_and_the_journal_as_they_were
passed tests.test_work_section.MovingWorkTest.test_typing_leaves_the_section_and_the_journal_as_they_were (0.059s)
running tests.test_work_section.MovingWorkTest.test_work_that_moves_changes_the_same_rows_in_place
FORGEL_TEST_EVENT {"duration": 0.059069, "status": "passed", "test": "tests.test_work_section.MovingWorkTest.test_typing_leaves_the_section_and_the_journal_as_they_were", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.MovingWorkTest.test_work_that_moves_changes_the_same_rows_in_place", "type": "test_start"}
passed tests.test_work_section.MovingWorkTest.test_work_that_moves_changes_the_same_rows_in_place (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063984, "status": "passed", "test": "tests.test_work_section.MovingWorkTest.test_work_that_moves_changes_the_same_rows_in_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_a_listing_built_from_the_projects_it_holds_names_each_one", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_a_listing_built_from_the_projects_it_holds_names_each_one
passed tests.test_work_section.OpeningScreenTest.test_a_listing_built_from_the_projects_it_holds_names_each_one (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052719, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_a_listing_built_from_the_projects_it_holds_names_each_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_a_long_history_takes_the_same_room_as_a_short_one", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_a_long_history_takes_the_same_room_as_a_short_one
passed tests.test_work_section.OpeningScreenTest.test_a_long_history_takes_the_same_room_as_a_short_one (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065113, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_a_long_history_takes_the_same_room_as_a_short_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_entry_keeps_its_state_current", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_entry_keeps_its_state_current
passed tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_entry_keeps_its_state_current (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053285, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_entry_keeps_its_state_current", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_with_indented_entries_keeps_both_identities", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_with_indented_entries_keeps_both_identities
passed tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_with_indented_entries_keeps_both_identities (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053251, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_with_indented_entries_keeps_both_identities", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_a_project_without_a_task_shows_its_own_empty_state", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_a_project_without_a_task_shows_its_own_empty_state
passed tests.test_work_section.OpeningScreenTest.test_a_project_without_a_task_shows_its_own_empty_state (0.060s)
FORGEL_TEST_EVENT {"duration": 0.060254, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_a_project_without_a_task_shows_its_own_empty_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_a_shorter_state_replaces_the_longer_wording_it_moved_past", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_a_shorter_state_replaces_the_longer_wording_it_moved_past
passed tests.test_work_section.OpeningScreenTest.test_a_shorter_state_replaces_the_longer_wording_it_moved_past (0.054s)
running tests.test_work_section.OpeningScreenTest.test_one_completed_task_and_an_empty_queue_show_no_zero
FORGEL_TEST_EVENT {"duration": 0.053634, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_a_shorter_state_replaces_the_longer_wording_it_moved_past", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_one_completed_task_and_an_empty_queue_show_no_zero", "type": "test_start"}
passed tests.test_work_section.OpeningScreenTest.test_one_completed_task_and_an_empty_queue_show_no_zero (0.059s)
FORGEL_TEST_EVENT {"duration": 0.05865, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_one_completed_task_and_an_empty_queue_show_no_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_only_the_selected_projects_tasks_are_shown", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_only_the_selected_projects_tasks_are_shown
passed tests.test_work_section.OpeningScreenTest.test_only_the_selected_projects_tasks_are_shown (0.060s)
FORGEL_TEST_EVENT {"duration": 0.060374, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_only_the_selected_projects_tasks_are_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_switching_the_project_shows_the_new_projects_work", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_switching_the_project_shows_the_new_projects_work
passed tests.test_work_section.OpeningScreenTest.test_switching_the_project_shows_the_new_projects_work (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067023, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_switching_the_project_shows_the_new_projects_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_daemon_listing_stays_beside_each_projects_work", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_the_daemon_listing_stays_beside_each_projects_work
passed tests.test_work_section.OpeningScreenTest.test_the_daemon_listing_stays_beside_each_projects_work (0.073s)
FORGEL_TEST_EVENT {"duration": 0.072587, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_daemon_listing_stays_beside_each_projects_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_first_screen_is_drawn_before_the_engine_is_asked_for_a_daemon", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_the_first_screen_is_drawn_before_the_engine_is_asked_for_a_daemon
passed tests.test_work_section.OpeningScreenTest.test_the_first_screen_is_drawn_before_the_engine_is_asked_for_a_daemon (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062162, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_first_screen_is_drawn_before_the_engine_is_asked_for_a_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_first_screen_names_the_work_in_two_rows_and_no_history", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_the_first_screen_names_the_work_in_two_rows_and_no_history
passed tests.test_work_section.OpeningScreenTest.test_the_first_screen_names_the_work_in_two_rows_and_no_history (0.060s)
running tests.test_work_section.OpeningScreenTest.test_the_listing_keeps_each_projects_state_current_and_stays
FORGEL_TEST_EVENT {"duration": 0.060234, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_first_screen_names_the_work_in_two_rows_and_no_history", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_listing_keeps_each_projects_state_current_and_stays", "type": "test_start"}
passed tests.test_work_section.OpeningScreenTest.test_the_listing_keeps_each_projects_state_current_and_stays (0.082s)
running tests.test_work_section.OpeningScreenTest.test_the_section_is_masked_before_it_is_kept
FORGEL_TEST_EVENT {"duration": 0.081533, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_listing_keeps_each_projects_state_current_and_stays", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_section_is_masked_before_it_is_kept", "type": "test_start"}
passed tests.test_work_section.OpeningScreenTest.test_the_section_is_masked_before_it_is_kept (0.061s)
running tests.test_work_section.OpeningScreenTest.test_the_selected_project_is_shown_before_its_state_arrives
FORGEL_TEST_EVENT {"duration": 0.060525, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_section_is_masked_before_it_is_kept", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_selected_project_is_shown_before_its_state_arrives", "type": "test_start"}
passed tests.test_work_section.OpeningScreenTest.test_the_selected_project_is_shown_before_its_state_arrives (0.057s)
running tests.test_work_section.OpeningScreenTest.test_the_work_area_keeps_two_rows_before_the_state_arrives
FORGEL_TEST_EVENT {"duration": 0.056844, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_selected_project_is_shown_before_its_state_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_work_area_keeps_two_rows_before_the_state_arrives", "type": "test_start"}
passed tests.test_work_section.OpeningScreenTest.test_the_work_area_keeps_two_rows_before_the_state_arrives (0.062s)
running tests.test_work_section.OpeningScreenTest.test_with_no_project_selected_the_section_shows_the_daemons_work
FORGEL_TEST_EVENT {"duration": 0.061592, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_work_area_keeps_two_rows_before_the_state_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_with_no_project_selected_the_section_shows_the_daemons_work", "type": "test_start"}
passed tests.test_work_section.OpeningScreenTest.test_with_no_project_selected_the_section_shows_the_daemons_work (0.061s)
running tests.test_work_section.OpeningScreenTest.test_work_wording_stays_out_of_the_listing_block
FORGEL_TEST_EVENT {"duration": 0.061207, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_with_no_project_selected_the_section_shows_the_daemons_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_work_wording_stays_out_of_the_listing_block", "type": "test_start"}
passed tests.test_work_section.OpeningScreenTest.test_work_wording_stays_out_of_the_listing_block (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052637, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_work_wording_stays_out_of_the_listing_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_a_line_longer_than_the_display_is_shortened_to_it", "type": "test_start"}
running tests.test_work_section.SectionShapeTest.test_a_line_longer_than_the_display_is_shortened_to_it
passed tests.test_work_section.SectionShapeTest.test_a_line_longer_than_the_display_is_shortened_to_it (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000254, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_a_line_longer_than_the_display_is_shortened_to_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_a_long_completed_history_offers_only_its_last_entry", "type": "test_start"}
running tests.test_work_section.SectionShapeTest.test_a_long_completed_history_offers_only_its_last_entry
passed tests.test_work_section.SectionShapeTest.test_a_long_completed_history_offers_only_its_last_entry (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000254, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_a_long_completed_history_offers_only_its_last_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_a_project_in_flight_names_the_three_entries_with_their_counts", "type": "test_start"}
running tests.test_work_section.SectionShapeTest.test_a_project_in_flight_names_the_three_entries_with_their_counts
passed tests.test_work_section.SectionShapeTest.test_a_project_in_flight_names_the_three_entries_with_their_counts (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000109, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_a_project_in_flight_names_the_three_entries_with_their_counts", "type": "test_finish"}
running tests.test_work_section.SectionShapeTest.test_a_project_with_nothing_to_name_states_that_state
passed tests.test_work_section.SectionShapeTest.test_a_project_with_nothing_to_name_states_that_state (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_a_project_with_nothing_to_name_states_that_state", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.6e-05, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_a_project_with_nothing_to_name_states_that_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_a_task_that_is_neither_working_nor_done_nor_queued_is_not_named", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.4e-05, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_a_task_that_is_neither_working_nor_done_nor_queued_is_not_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_an_empty_queue_leaves_out_the_queued_part_and_shows_no_zero", "type": "test_start"}
running tests.test_work_section.SectionShapeTest.test_a_task_that_is_neither_working_nor_done_nor_queued_is_not_named
passed tests.test_work_section.SectionShapeTest.test_a_task_that_is_neither_working_nor_done_nor_queued_is_not_named (0.000s)
running tests.test_work_section.SectionShapeTest.test_an_empty_queue_leaves_out_the_queued_part_and_shows_no_zero
passed tests.test_work_section.SectionShapeTest.test_an_empty_queue_leaves_out_the_queued_part_and_shows_no_zero (0.000s)
FORGEL_TEST_EVENT {"duration": 6.1e-05, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_an_empty_queue_leaves_out_the_queued_part_and_shows_no_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_nothing_completed_leaves_out_the_completed_part", "type": "test_start"}
running tests.test_work_section.SectionShapeTest.test_nothing_completed_leaves_out_the_completed_part
passed tests.test_work_section.SectionShapeTest.test_nothing_completed_leaves_out_the_completed_part (0.000s)
running tests.test_work_section.SectionShapeTest.test_the_section_never_takes_more_than_two_rows
FORGEL_TEST_EVENT {"duration": 8.7e-05, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_nothing_completed_leaves_out_the_completed_part", "type": "test_finish"}
passed tests.test_work_section.SectionShapeTest.test_the_section_never_takes_more_than_two_rows (0.000s)
running tests.test_work_section.SectionShapeTest.test_the_section_speaks_the_owners_language
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_the_section_never_takes_more_than_two_rows", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.3e-05, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_the_section_never_takes_more_than_two_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.2e-05, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_finish"}
passed tests.test_work_section.SectionShapeTest.test_the_section_speaks_the_owners_language (0.000s)
running tests.test_work_section.UnfilteredWorkAreaTest.test_every_project_block_is_rendered_whole_at_gate_size
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_every_project_block_is_rendered_whole_at_gate_size", "type": "test_start"}
passed tests.test_work_section.UnfilteredWorkAreaTest.test_every_project_block_is_rendered_whole_at_gate_size (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000733, "status": "passed", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_every_project_block_is_rendered_whole_at_gate_size", "type": "test_finish"}
running tests.test_work_section.UnfilteredWorkAreaTest.test_the_input_window_stays_whole_when_the_display_is_short
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_input_window_stays_whole_when_the_display_is_short", "type": "test_start"}
passed tests.test_work_section.UnfilteredWorkAreaTest.test_the_input_window_stays_whole_when_the_display_is_short (0.000s)
running tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_closed_by_a_frame_corner
FORGEL_TEST_EVENT {"duration": 0.000244, "status": "passed", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_input_window_stays_whole_when_the_display_is_short", "type": "test_finish"}
passed tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_closed_by_a_frame_corner (0.000s)
running tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_drawn_above_the_work_rows_and_the_input_window
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_closed_by_a_frame_corner", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.7e-05, "status": "passed", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_closed_by_a_frame_corner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_drawn_above_the_work_rows_and_the_input_window", "type": "test_start"}
passed tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_drawn_above_the_work_rows_and_the_input_window (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000165, "status": "passed", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_drawn_above_the_work_rows_and_the_input_window", "type": "test_finish"}
running tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_reads_as_its_own_block_above_the_work_rows
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_reads_as_its_own_block_above_the_work_rows", "type": "test_start"}
passed tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_reads_as_its_own_block_above_the_work_rows (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000568, "status": "passed", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_reads_as_its_own_block_above_the_work_rows", "type": "test_finish"}
running tests.test_work_section.UnfilteredWorkAreaTest.test_the_rendered_section_keeps_its_first_rows_when_room_is_tight
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_rendered_section_keeps_its_first_rows_when_room_is_tight", "type": "test_start"}
passed tests.test_work_section.UnfilteredWorkAreaTest.test_the_rendered_section_keeps_its_first_rows_when_room_is_tight (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000524, "status": "passed", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_rendered_section_keeps_its_first_rows_when_room_is_tight", "type": "test_finish"}
running tests.test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged", "type": "test_start"}
passed tests.test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged (2.469s)
FORGEL_TEST_EVENT {"duration": 2.469008, "status": "passed", "test": "tests.test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs", "type": "test_start"}
running tests.test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs
passed tests.test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs (2.480s)
FORGEL_TEST_EVENT {"duration": 2.480214, "status": "passed", "test": "tests.test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs", "type": "test_finish"}
running tests.test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing", "type": "test_start"}
passed tests.test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing (2.474s)
FORGEL_TEST_EVENT {"duration": 2.474332, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown
passed tests.test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown (1.273s)
FORGEL_TEST_EVENT {"duration": 1.27324, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves
passed tests.test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves (2.482s)
running tests.test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives
FORGEL_TEST_EVENT {"duration": 2.482034, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives", "type": "test_start"}
passed tests.test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives (2.479s)
FORGEL_TEST_EVENT {"duration": 2.478668, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it
passed tests.test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it (2.481s)
FORGEL_TEST_EVENT {"duration": 2.481418, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work
passed tests.test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work (2.484s)
FORGEL_TEST_EVENT {"duration": 2.484322, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached
passed tests.test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached (2.477s)
FORGEL_TEST_EVENT {"duration": 2.476792, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached", "type": "test_finish"}
running tests.test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached", "type": "test_start"}
passed tests.test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000134, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached", "type": "test_finish"}
running tests.test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display
passed tests.test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000133, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.9e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.4e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated", "type": "test_start"}
running tests.test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own
passed tests.test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own (0.000s)
running tests.test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached
passed tests.test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached (0.000s)
running tests.test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated
passed tests.test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated (0.000s)
running tests.test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it
FORGEL_TEST_EVENT {"duration": 4.3e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.6e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_start"}
passed tests.test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it (0.000s)
running tests.test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language
FORGEL_TEST_EVENT {"duration": 0.000171, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.3e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it", "type": "test_start"}
passed tests.test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language (0.000s)
running tests.test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work
passed tests.test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work (0.000s)
running tests.test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it
passed tests.test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it (2.491s)
running tests.test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome
FORGEL_TEST_EVENT {"duration": 2.491227, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome", "type": "test_start"}
passed tests.test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome (3.688s)
running tests.test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed
FORGEL_TEST_EVENT {"duration": 3.688488, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed", "type": "test_start"}
passed tests.test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed (1.277s)
FORGEL_TEST_EVENT {"duration": 1.276725, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed", "type": "test_finish"}
running tests.test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted", "type": "test_start"}
passed tests.test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted (23.170s)
FORGEL_TEST_EVENT {"duration": 23.169962, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted", "type": "test_finish"}
running tests.test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back", "type": "test_start"}
passed tests.test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000287, "status": "passed", "test": "tests.test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are", "type": "test_start"}
running tests.test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are
passed tests.test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are (2.481s)
FORGEL_TEST_EVENT {"duration": 2.480901, "status": "passed", "test": "tests.test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_start"}
running tests.test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing
passed tests.test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing (2.477s)
FORGEL_TEST_EVENT {"duration": 2.476837, "status": "passed", "test": "tests.test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_finish"}
running tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it", "type": "test_start"}
passed tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it (0.073s)
FORGEL_TEST_EVENT {"duration": 0.073112, "status": "passed", "test": "tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean", "type": "test_start"}
running tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean
passed tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean (0.069s)
running tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity
FORGEL_TEST_EVENT {"duration": 0.068867, "status": "passed", "test": "tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity", "type": "test_start"}
passed tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity (0.074s)
FORGEL_TEST_EVENT {"duration": 0.073655, "status": "passed", "test": "tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity", "type": "test_finish"}
running tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry", "type": "test_start"}
passed tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry (0.086s)
FORGEL_TEST_EVENT {"duration": 0.085737, "status": "passed", "test": "tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry", "type": "test_finish"}
running tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing", "type": "test_start"}
passed tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing (2.717s)
FORGEL_TEST_EVENT {"duration": 2.717094, "status": "passed", "test": "tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing", "type": "test_finish"}
running tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay", "type": "test_start"}
passed tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay (2.497s)
FORGEL_TEST_EVENT {"duration": 2.497423, "status": "passed", "test": "tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay", "type": "test_finish"}
running tests.test_in_flight_indicator.CoexistenceTest.test_resize_while_the_indicator_is_shown_leaves_the_screen_clean
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.CoexistenceTest.test_resize_while_the_indicator_is_shown_leaves_the_screen_clean", "type": "test_start"}
passed tests.test_in_flight_indicator.CoexistenceTest.test_resize_while_the_indicator_is_shown_leaves_the_screen_clean (1.694s)
FORGEL_TEST_EVENT {"duration": 1.693597, "status": "passed", "test": "tests.test_in_flight_indicator.CoexistenceTest.test_resize_while_the_indicator_is_shown_leaves_the_screen_clean", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.CoexistenceTest.test_typing_and_submitting_while_the_indicator_is_shown", "type": "test_start"}
running tests.test_in_flight_indicator.CoexistenceTest.test_typing_and_submitting_while_the_indicator_is_shown
passed tests.test_in_flight_indicator.CoexistenceTest.test_typing_and_submitting_while_the_indicator_is_shown (4.100s)
FORGEL_TEST_EVENT {"duration": 4.099891, "status": "passed", "test": "tests.test_in_flight_indicator.CoexistenceTest.test_typing_and_submitting_while_the_indicator_is_shown", "type": "test_finish"}
running tests.test_in_flight_indicator.InPlaceTest.test_burst_updates_rewrite_only_the_indicator_row
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.InPlaceTest.test_burst_updates_rewrite_only_the_indicator_row", "type": "test_start"}
passed tests.test_in_flight_indicator.InPlaceTest.test_burst_updates_rewrite_only_the_indicator_row (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003275, "status": "passed", "test": "tests.test_in_flight_indicator.InPlaceTest.test_burst_updates_rewrite_only_the_indicator_row", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.LiveActionTest.test_a_burst_of_updates_leaves_one_indicator_with_the_newest_action", "type": "test_start"}
running tests.test_in_flight_indicator.LiveActionTest.test_a_burst_of_updates_leaves_one_indicator_with_the_newest_action
passed tests.test_in_flight_indicator.LiveActionTest.test_a_burst_of_updates_leaves_one_indicator_with_the_newest_action (0.504s)
FORGEL_TEST_EVENT {"duration": 0.504393, "status": "passed", "test": "tests.test_in_flight_indicator.LiveActionTest.test_a_burst_of_updates_leaves_one_indicator_with_the_newest_action", "type": "test_finish"}
running tests.test_in_flight_indicator.LiveActionTest.test_reported_actions_replace_each_other_in_place
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.LiveActionTest.test_reported_actions_replace_each_other_in_place", "type": "test_start"}
passed tests.test_in_flight_indicator.LiveActionTest.test_reported_actions_replace_each_other_in_place (1.588s)
FORGEL_TEST_EVENT {"duration": 1.588107, "status": "passed", "test": "tests.test_in_flight_indicator.LiveActionTest.test_reported_actions_replace_each_other_in_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.PresenceTest.test_cancellation_removes_the_indicator", "type": "test_start"}
running tests.test_in_flight_indicator.PresenceTest.test_cancellation_removes_the_indicator
passed tests.test_in_flight_indicator.PresenceTest.test_cancellation_removes_the_indicator (0.094s)
FORGEL_TEST_EVENT {"duration": 0.09358, "status": "passed", "test": "tests.test_in_flight_indicator.PresenceTest.test_cancellation_removes_the_indicator", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.PresenceTest.test_error_removes_the_indicator", "type": "test_start"}
running tests.test_in_flight_indicator.PresenceTest.test_error_removes_the_indicator
passed tests.test_in_flight_indicator.PresenceTest.test_error_removes_the_indicator (0.686s)
FORGEL_TEST_EVENT {"duration": 0.685821, "status": "passed", "test": "tests.test_in_flight_indicator.PresenceTest.test_error_removes_the_indicator", "type": "test_finish"}
running tests.test_in_flight_indicator.PresenceTest.test_indicator_appears_at_submission_persists_and_leaves
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.PresenceTest.test_indicator_appears_at_submission_persists_and_leaves", "type": "test_start"}
passed tests.test_in_flight_indicator.PresenceTest.test_indicator_appears_at_submission_persists_and_leaves (1.080s)
FORGEL_TEST_EVENT {"duration": 1.079719, "status": "passed", "test": "tests.test_in_flight_indicator.PresenceTest.test_indicator_appears_at_submission_persists_and_leaves", "type": "test_finish"}
running tests.test_prompt_echo.PromptEchoTest.test_a_long_line_is_accepted_whole_and_stays_in_view
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_long_line_is_accepted_whole_and_stays_in_view", "type": "test_start"}
passed tests.test_prompt_echo.PromptEchoTest.test_a_long_line_is_accepted_whole_and_stays_in_view (0.008s)
FORGEL_TEST_EVENT {"duration": 0.00834, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_long_line_is_accepted_whole_and_stays_in_view", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_multi_line_paste_is_kept_whole_and_in_order", "type": "test_start"}
running tests.test_prompt_echo.PromptEchoTest.test_a_multi_line_paste_is_kept_whole_and_in_order
passed tests.test_prompt_echo.PromptEchoTest.test_a_multi_line_paste_is_kept_whole_and_in_order (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003741, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_multi_line_paste_is_kept_whole_and_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_running_answer_adds_only_what_the_work_reports", "type": "test_start"}
running tests.test_prompt_echo.PromptEchoTest.test_a_running_answer_adds_only_what_the_work_reports
passed tests.test_prompt_echo.PromptEchoTest.test_a_running_answer_adds_only_what_the_work_reports (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002176, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_running_answer_adds_only_what_the_work_reports", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_state_read_that_finds_the_same_state_writes_nothing", "type": "test_start"}
running tests.test_prompt_echo.PromptEchoTest.test_a_state_read_that_finds_the_same_state_writes_nothing
passed tests.test_prompt_echo.PromptEchoTest.test_a_state_read_that_finds_the_same_state_writes_nothing (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002566, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_state_read_that_finds_the_same_state_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_typed_character_is_on_the_screen_at_the_keystroke", "type": "test_start"}
running tests.test_prompt_echo.PromptEchoTest.test_a_typed_character_is_on_the_screen_at_the_keystroke
passed tests.test_prompt_echo.PromptEchoTest.test_a_typed_character_is_on_the_screen_at_the_keystroke (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001478, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_typed_character_is_on_the_screen_at_the_keystroke", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_characters_typed_in_quick_succession_keep_their_order", "type": "test_start"}
running tests.test_prompt_echo.PromptEchoTest.test_characters_typed_in_quick_succession_keep_their_order
passed tests.test_prompt_echo.PromptEchoTest.test_characters_typed_in_quick_succession_keep_their_order (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002541, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_characters_typed_in_quick_succession_keep_their_order", "type": "test_finish"}
running tests.test_prompt_echo.PromptEchoTest.test_editing_keys_change_the_visible_input_at_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_editing_keys_change_the_visible_input_at_once", "type": "test_start"}
passed tests.test_prompt_echo.PromptEchoTest.test_editing_keys_change_the_visible_input_at_once (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004531, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_editing_keys_change_the_visible_input_at_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_every_character_of_a_sentence_is_shown_as_it_is_pressed", "type": "test_start"}
running tests.test_prompt_echo.PromptEchoTest.test_every_character_of_a_sentence_is_shown_as_it_is_pressed
passed tests.test_prompt_echo.PromptEchoTest.test_every_character_of_a_sentence_is_shown_as_it_is_pressed (0.003s)
running tests.test_prompt_echo.PromptEchoTest.test_typing_does_not_copy_the_session_state_again
FORGEL_TEST_EVENT {"duration": 0.003425, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_every_character_of_a_sentence_is_shown_as_it_is_pressed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_typing_does_not_copy_the_session_state_again", "type": "test_start"}
passed tests.test_prompt_echo.PromptEchoTest.test_typing_does_not_copy_the_session_state_again (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001989, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_typing_does_not_copy_the_session_state_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_typing_during_an_answer_is_shown_at_once", "type": "test_start"}
running tests.test_prompt_echo.PromptEchoTest.test_typing_during_an_answer_is_shown_at_once
passed tests.test_prompt_echo.PromptEchoTest.test_typing_during_an_answer_is_shown_at_once (0.002s)
running tests.test_prompt_echo.PromptEchoTest.test_typing_is_not_held_back_by_a_state_read
FORGEL_TEST_EVENT {"duration": 0.001508, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_typing_during_an_answer_is_shown_at_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_typing_is_not_held_back_by_a_state_read", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.001771, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_typing_is_not_held_back_by_a_state_read", "type": "test_finish"}
passed tests.test_prompt_echo.PromptEchoTest.test_typing_is_not_held_back_by_a_state_read (0.002s)
running tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_failing_engine_states_the_failure_and_keeps_the_keyboard
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_failing_engine_states_the_failure_and_keeps_the_keyboard", "type": "test_start"}
passed tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_failing_engine_states_the_failure_and_keeps_the_keyboard (2.116s)
running tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_sentence_typed_while_an_answer_arrives_is_sent_whole
FORGEL_TEST_EVENT {"duration": 2.116424, "status": "passed", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_failing_engine_states_the_failure_and_keeps_the_keyboard", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_sentence_typed_while_an_answer_arrives_is_sent_whole", "type": "test_start"}
passed tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_sentence_typed_while_an_answer_arrives_is_sent_whole (4.151s)
FORGEL_TEST_EVENT {"duration": 4.151422, "status": "passed", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_sentence_typed_while_an_answer_arrives_is_sent_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_an_interrupted_answer_keeps_the_typed_input", "type": "test_start"}
running tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_an_interrupted_answer_keeps_the_typed_input
passed tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_an_interrupted_answer_keeps_the_typed_input (0.129s)
FORGEL_TEST_EVENT {"duration": 0.129176, "status": "passed", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_an_interrupted_answer_keeps_the_typed_input", "type": "test_finish"}
running tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_typing_appears_at_typing_speed_while_the_engine_is_slow
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_typing_appears_at_typing_speed_while_the_engine_is_slow", "type": "test_start"}
passed tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_typing_appears_at_typing_speed_while_the_engine_is_slow (8.093s)
FORGEL_TEST_EVENT {"duration": 8.093378, "status": "passed", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_typing_appears_at_typing_speed_while_the_engine_is_slow", "type": "test_finish"}
running tests.test_startup_history.BoundedStartupTest.test_messages_and_work_after_startup_are_shown_in_full
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.BoundedStartupTest.test_messages_and_work_after_startup_are_shown_in_full", "type": "test_start"}
passed tests.test_startup_history.BoundedStartupTest.test_messages_and_work_after_startup_are_shown_in_full (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008941, "status": "passed", "test": "tests.test_startup_history.BoundedStartupTest.test_messages_and_work_after_startup_are_shown_in_full", "type": "test_finish"}
running tests.test_startup_history.BoundedStartupTest.test_older_history_stays_reachable_and_stored_history_is_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.BoundedStartupTest.test_older_history_stays_reachable_and_stored_history_is_unchanged", "type": "test_start"}
passed tests.test_startup_history.BoundedStartupTest.test_older_history_stays_reachable_and_stored_history_is_unchanged (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008693, "status": "passed", "test": "tests.test_startup_history.BoundedStartupTest.test_older_history_stays_reachable_and_stored_history_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.BoundedStartupTest.test_several_window_sizes_keep_the_regions_visible_and_whole", "type": "test_start"}
running tests.test_startup_history.BoundedStartupTest.test_several_window_sizes_keep_the_regions_visible_and_whole
passed tests.test_startup_history.BoundedStartupTest.test_several_window_sizes_keep_the_regions_visible_and_whole (0.071s)
running tests.test_startup_history.BoundedStartupTest.test_the_amount_shown_does_not_grow_with_the_stored_history
FORGEL_TEST_EVENT {"duration": 0.070982, "status": "passed", "test": "tests.test_startup_history.BoundedStartupTest.test_several_window_sizes_keep_the_regions_visible_and_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.BoundedStartupTest.test_the_amount_shown_does_not_grow_with_the_stored_history", "type": "test_start"}
passed tests.test_startup_history.BoundedStartupTest.test_the_amount_shown_does_not_grow_with_the_stored_history (0.063s)
FORGEL_TEST_EVENT {"duration": 0.063195, "status": "passed", "test": "tests.test_startup_history.BoundedStartupTest.test_the_amount_shown_does_not_grow_with_the_stored_history", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.BoundedStartupTest.test_the_first_screen_shows_a_bounded_recent_portion", "type": "test_start"}
running tests.test_startup_history.BoundedStartupTest.test_the_first_screen_shows_a_bounded_recent_portion
passed tests.test_startup_history.BoundedStartupTest.test_the_first_screen_shows_a_bounded_recent_portion (0.009s)
running tests.test_startup_history.BoundedStartupTest.test_the_opening_state_update_keeps_the_identity_on_screen
FORGEL_TEST_EVENT {"duration": 0.008942, "status": "passed", "test": "tests.test_startup_history.BoundedStartupTest.test_the_first_screen_shows_a_bounded_recent_portion", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.BoundedStartupTest.test_the_opening_state_update_keeps_the_identity_on_screen", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.008384, "status": "passed", "test": "tests.test_startup_history.BoundedStartupTest.test_the_opening_state_update_keeps_the_identity_on_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.RealTerminalStartupCase.test_a_short_narrow_window_keeps_the_regions_on_a_real_terminal", "type": "test_start"}
passed tests.test_startup_history.BoundedStartupTest.test_the_opening_state_update_keeps_the_identity_on_screen (0.008s)
running tests.test_startup_history.RealTerminalStartupCase.test_a_short_narrow_window_keeps_the_regions_on_a_real_terminal
passed tests.test_startup_history.RealTerminalStartupCase.test_a_short_narrow_window_keeps_the_regions_on_a_real_terminal (1.133s)
FORGEL_TEST_EVENT {"duration": 1.133193, "status": "passed", "test": "tests.test_startup_history.RealTerminalStartupCase.test_a_short_narrow_window_keeps_the_regions_on_a_real_terminal", "type": "test_finish"}
running tests.test_startup_history.RealTerminalStartupCase.test_long_history_opens_bounded_on_a_real_terminal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.RealTerminalStartupCase.test_long_history_opens_bounded_on_a_real_terminal", "type": "test_start"}
passed tests.test_startup_history.RealTerminalStartupCase.test_long_history_opens_bounded_on_a_real_terminal (1.746s)
FORGEL_TEST_EVENT {"duration": 1.746337, "status": "passed", "test": "tests.test_startup_history.RealTerminalStartupCase.test_long_history_opens_bounded_on_a_real_terminal", "type": "test_finish"}
running tests.test_startup_history.StartupIdentityTest.test_empty_and_short_history_are_unchanged_by_the_bound
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.StartupIdentityTest.test_empty_and_short_history_are_unchanged_by_the_bound", "type": "test_start"}
passed tests.test_startup_history.StartupIdentityTest.test_empty_and_short_history_are_unchanged_by_the_bound (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006705, "status": "passed", "test": "tests.test_startup_history.StartupIdentityTest.test_empty_and_short_history_are_unchanged_by_the_bound", "type": "test_finish"}
running tests.test_startup_history.StartupIdentityTest.test_long_history_still_shows_the_identity_and_coloured_regions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.StartupIdentityTest.test_long_history_still_shows_the_identity_and_coloured_regions", "type": "test_start"}
passed tests.test_startup_history.StartupIdentityTest.test_long_history_still_shows_the_identity_and_coloured_regions (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008609, "status": "passed", "test": "tests.test_startup_history.StartupIdentityTest.test_long_history_still_shows_the_identity_and_coloured_regions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended", "type": "test_start"}
running tests.test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended
passed tests.test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended (0.467s)
FORGEL_TEST_EVENT {"duration": 0.46655, "status": "passed", "test": "tests.test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended", "type": "test_finish"}
running tests.test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion", "type": "test_start"}
passed tests.test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion (0.476s)
FORGEL_TEST_EVENT {"duration": 0.475839, "status": "passed", "test": "tests.test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion", "type": "test_finish"}
running tests.test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands", "type": "test_start"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands (0.071s)
FORGEL_TEST_EVENT {"duration": 0.071296, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place
passed tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place (0.072s)
running tests.test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing
FORGEL_TEST_EVENT {"duration": 0.07178, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_start"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing (0.079s)
FORGEL_TEST_EVENT {"duration": 0.079202, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_finish"}
running tests.test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.070859, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work", "type": "test_finish"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work (0.071s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are
passed tests.test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are (0.071s)
FORGEL_TEST_EVENT {"duration": 0.070753, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged
passed tests.test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged (0.081s)
FORGEL_TEST_EVENT {"duration": 0.081496, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged", "type": "test_finish"}
running tests.test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown", "type": "test_start"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown (0.067s)
FORGEL_TEST_EVENT {"duration": 0.066676, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area
passed tests.test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area (0.083s)
FORGEL_TEST_EVENT {"duration": 0.08349, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window
passed tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065897, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied
passed tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied (0.076s)
FORGEL_TEST_EVENT {"duration": 0.076347, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied", "type": "test_finish"}
running tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work", "type": "test_start"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work (0.067s)
FORGEL_TEST_EVENT {"duration": 0.066713, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered
passed tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered (0.099s)
FORGEL_TEST_EVENT {"duration": 0.099468, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open", "type": "test_start"}
running tests.test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open
passed tests.test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open (1.186s)
FORGEL_TEST_EVENT {"duration": 1.185631, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns (4.081s)
FORGEL_TEST_EVENT {"duration": 4.080936, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current", "type": "test_start"}
running tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current
passed tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current (1.139s)
FORGEL_TEST_EVENT {"duration": 1.13904, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered (0.851s)
FORGEL_TEST_EVENT {"duration": 0.851431, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen (1.069s)
FORGEL_TEST_EVENT {"duration": 1.069114, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal (2.040s)
FORGEL_TEST_EVENT {"duration": 2.04027, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport (2.175s)
running tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen
FORGEL_TEST_EVENT {"duration": 2.175022, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen (2.635s)
FORGEL_TEST_EVENT {"duration": 2.63511, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal (9.406s)
FORGEL_TEST_EVENT {"duration": 9.40562, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal", "type": "test_finish"}
running tests.test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing", "type": "test_start"}
passed tests.test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000512, "status": "passed", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written", "type": "test_start"}
running tests.test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written
passed tests.test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000652, "status": "passed", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written", "type": "test_finish"}
running tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself", "type": "test_start"}
passed tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000477, "status": "passed", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself", "type": "test_finish"}
running tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room", "type": "test_start"}
passed tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000266, "status": "passed", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room", "type": "test_finish"}
running tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays", "type": "test_start"}
passed tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052969, "status": "passed", "test": "tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree", "type": "test_start"}
running tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree
passed tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree (0.103s)
FORGEL_TEST_EVENT {"duration": 0.102504, "status": "passed", "test": "tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing", "type": "test_start"}
running tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing
passed tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing (0.053s)
FORGEL_TEST_EVENT {"duration": 0.05297, "status": "passed", "test": "tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing", "type": "test_finish"}
running tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine", "type": "test_start"}
passed tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064339, "status": "passed", "test": "tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command", "type": "test_start"}
running tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command
passed tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command (0.208s)
FORGEL_TEST_EVENT {"duration": 0.208397, "status": "passed", "test": "tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command", "type": "test_finish"}
running tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window", "type": "test_start"}
passed tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065407, "status": "passed", "test": "tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window", "type": "test_finish"}
running tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all", "type": "test_start"}
passed tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000199, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again", "type": "test_start"}
running tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again
passed tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again (0.000s)
FORGEL_TEST_EVENT {"duration": 5.5e-05, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why", "type": "test_start"}
running tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why
passed tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why (0.000s)
FORGEL_TEST_EVENT {"duration": 9.4e-05, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why", "type": "test_finish"}
running tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked
passed tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.8e-05, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000121, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.5e-05, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else", "type": "test_start"}
running tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language
passed tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language (0.000s)
running tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may
passed tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may (0.000s)
running tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else
passed tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052157, "status": "passed", "test": "tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else", "type": "test_finish"}
running tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open", "type": "test_start"}
passed tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051968, "status": "passed", "test": "tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open", "type": "test_finish"}
running tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last", "type": "test_start"}
passed tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last (0.053s)
FORGEL_TEST_EVENT {"duration": 0.05272, "status": "passed", "test": "tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again", "type": "test_start"}
running tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again
passed tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again (0.000s)
FORGEL_TEST_EVENT {"duration": 7.7e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again", "type": "test_finish"}
running tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name
passed tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name (0.000s)
running tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name", "type": "test_start"}
passed tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing (0.000s)
FORGEL_TEST_EVENT {"duration": 6.1e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.7e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing", "type": "test_finish"}
running tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries
passed tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.6e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000148, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered", "type": "test_start"}
running tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards
FORGEL_TEST_EVENT {"duration": 4.9e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical", "type": "test_start"}
passed tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards (0.000s)
running tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered
passed tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered (0.000s)
running tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry
passed tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry (0.000s)
running tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical
passed tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical (0.000s)
running tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart", "type": "test_start"}
passed tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart (0.000s)
FORGEL_TEST_EVENT {"duration": 7.4e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once", "type": "test_start"}
running tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once
passed tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052975, "status": "passed", "test": "tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once", "type": "test_finish"}
running tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads", "type": "test_start"}
passed tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052249, "status": "passed", "test": "tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind", "type": "test_start"}
running tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind
passed tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052166, "status": "passed", "test": "tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind", "type": "test_finish"}
running tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing", "type": "test_start"}
passed tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing (0.071s)
FORGEL_TEST_EVENT {"duration": 0.070934, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing", "type": "test_finish"}
running tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text", "type": "test_start"}
passed tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text (0.091s)
running tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message
FORGEL_TEST_EVENT {"duration": 0.091292, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message", "type": "test_start"}
passed tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051845, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message", "type": "test_finish"}
running tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message", "type": "test_start"}
passed tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052014, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message", "type": "test_finish"}

----------------------------------------------------------------------
Ran 269 tests in 124.296s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 269, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- run: ['python3', '-m', 'unittest', 'tests.test_work_block', 'tests.test_screen', 'tests.test_regions', 'tests.test_resize_redraw', 'tests.test_work_section', 'tests.test_live_work', 'tests.test_live_activity', 'tests.test_in_flight_indicator', 'tests.test_prompt_echo', 'tests.test_startup_history', 'tests.test_work_as_it_moves', 'tests.test_slash'] — Run the declared task test command to confirm the current state is green
- run: ['grep', '-n', 'release_stage\\|task_stage\\|def feed_stage\\|def feed_progress_task\\|def stage_wording\\|def _feed_release_stage', 'forgel_code/interactive.py'] — Verify the stage-field handling is present in the client
- run: ['grep', '-n', 'def test_', 'tests/test_work_block.py'] — Check the block test coverage for the new acceptance criteria
- run: ['grep', '-rn', 'e2e\\|end-to-end', 'README.md', 'docs', 'tests', '--include=*.md', '--include=*.py'] — Check for any end-to-end declaration or reference in this repository
- read_file: tests/test_work_block.py — Confirm the in-flight test covers the task stage, release stage and count changes while the request runs
- context_page: obs-597 page 2 — Check the end of the in-flight test asserting the count change while the request runs
- read_file: tests/test_work_block.py — Read the tail of the in-flight test
- read_file: forgel_code/interactive.py — Inspect the block line construction and count computation
- run: ['grep', '-n', 'work_block(', 'forgel_code/interactive.py'] — Find where work_block is called to see count sources
- read_file: forgel_code/interactive.py — Read the block reporting path during a running request
- read_file: forgel_code/interactive.py — Read the block rows construction and count source
- run: ['grep', '-n', 'counts\\|tasks_finished\\|tasks_total\\|"finished"\\|def apply_feed_snapshot\\|def apply_feed_event\\|def feed_counts', 'forgel_code/interactive.py'] — Locate count handling in the feed state
- read_file: forgel_code/interactive.py — Read release_counts and the feed snapshot/event merge logic to design the count-change assertion
- read_file: forgel_code/interactive.py — Read apply_feed_snapshot and apply_feed_event merge logic
- read_file: forgel_code/interactive.py — Read task_stage and stage_wording to see ordinary-word stage names
- run: ['grep', '-n', 'release_stage\\|task_stage\\|progress\\|snapshot\\|finished\\|total', 'tests/fake_daemon.py'] — Inspect the fake daemon frame shapes for counts and stages
- read_file: forgel_code/interactive.py — Check RELEASE_KEYS and related field constants
- read_file: forgel_code/interactive.py — Read _count_pair and _release_record_pair and release marker parsing
- run: ['grep', '-n', 'of 3 finished\\|count\\|finished', 'tests/test_work_block.py'] — Check whether the in-flight test asserts a task count change while the request runs
- edit_file: tests/test_work_block.py — Add a count change visible while the request still runs to the in-flight test
- run: ['python3', '-m', 'unittest', 'tests.test_work_block'] — Verify the in-flight test with the count change
- run: ['grep', '-n', 'def feed_project_name', 'forgel_code/interactive.py'] — Locate feed_project_name to check why the project label became the task title
- read_file: forgel_code/interactive.py — Read feed_project_name
- read_file: tests/test_work_block.py — Check the test helper (self.open / reported) and block_rows width
- read_file: tests/fake_daemon.py — See the progress frames the fake daemon emits, including title and counts
- run: ['grep', '-n', 'progress\\|snapshot\\|title\\|project\\b', 'docs/engine-contract.md'] — Check what the documented daemon API says about progress frames and project naming
- run: ['grep', '-n', 'feed_project_name', 'forgel_code/interactive.py', 'tests/test_work_block.py'] — Find all uses of feed_project_name
- read_file: tests/fake_daemon.py — Read _event_snapshot and the frame builder to see exact fields
- run: ['grep', '-rn', 'task_stage\\|release_stage', 'tests', 'docs', '--include=*.py', '--include=*.md'] — Find all test stand-ins and docs that define the progress frame shape
- run: ['grep', '-n', 'def _work_event_frame', 'tests/fake_daemon.py'] — Locate the fake daemon work event frame builder
- read_file: tests/test_work_feed.py — Look at the feed tests to understand the documented progress frame fields including title/project
- run: ['grep', '-rn', 'work_event\\|work event\\|event.*progress\\|_work_event_frame', 'forgel_code', 'tests', 'docs', '--include=*.py', '--include=*.md'] — Find where work event frame shape is defined and consumed
- read_file: tests/fake_daemon.py — Read the fake daemon's work event frame builder
- run: ['ls', 'docs'] — List docs in the repository
- read_file: docs/engine-contract.md
- recall: from 364 — Recall what the installed engine source reports for progress event fields
- recall: from 337 — Recall the daemon API doc excerpt about progress frame fields
- bash: python3 - <<'EOF'
import glob, os
paths = glob.glob('/Users/okalistratov/.local/share/forgel/versions/*/venv/lib/*/site-packages/sdk/events.py')
print(paths)
if paths:
    src = open(paths[0]).read()
    print(src[:6000])
EOF — Inspect the SDK WorkEvent definition to confirm documented progress frame fields
- run: ['python3', '-c', "import sdk, inspect, glob, os; print(sdk.__file__); print(getattr(sdk,'WorkEvent',None)); print(inspect.getsource(sdk.WorkEvent) if hasattr(sdk,'WorkEvent') else '')"] — Inspect the SDK WorkEvent shape to confirm the documented progress frame fields
- recall: from 334 — Review earlier inspection of the SDK event fields to confirm the documented frame shape
- run: ['grep', '-rn', 'release_stage\\|task_stage', '/Users/okalistratov/.local/share/forgel/versions/0.23.0-48569/src/forgel'] — Confirm the engine's progress event frame fields for stages and titles
- run: ['grep', '-rn', '"progress"\\|\'progress\'\\|work_event\\|release_stage=', '/Users/okalistratov/.local/share/forgel/versions/0.23.0-48569/src/forgel'] — Find the engine's progress event frame builder to verify the documented fields
- run: ['grep', '-rn', 'apply_feed_event\\|"project": "acme"\\|"title":', 'tests/test_work_feed.py', 'tests/test_work_as_it_moves.py', 'tests/test_work_history_and_diffs.py', '--include=*.py'] — See how existing tests shape progress events and whether any expects title to set project label
- run: ['grep', '-rn', 'feed_project_name\\|state\\[.label.\\]\\|"label"', 'forgel_code/interactive.py'] — Inspect label handling to find safe fix for project name on progress events
- run: ['grep', '-rn', 'event.*progress\\|"event":\\s*"progress\\|event_type\\|title.*task\\|frame', '/Users/okalistratov/.local/share/forgel/versions/0.23.0-48569/src/forgel/work_state.py'] — Inspect engine work_state for the progress event field layout
- run: ['grep', '-rln', 'release_stage', '/Users/okalistratov/.local/share/forgel/versions/0.23.0-48569/src/forgel'] — Find engine modules emitting release_stage in events
- run: ['grep', '-rn', '"name":', 'tests/test_work_feed.py', 'tests/test_work_as_it_moves.py', 'tests/test_work_history_and_diffs.py', 'tests/test_work_block.py', '--include=*.py'] — Check whether any test relies on an event title or name updating the project label
- run: ['grep', '-n', 'def apply_feed_activity', 'forgel_code/interactive.py'] — Locate apply_feed_activity to see how it names the project
- run: ['grep', '-rn', 'release_stage\\|task_stage\\|"event":\\s*"progress\\|def _event\\|work_event', '/Users/okalistratov/.local/share/forgel/versions/0.23.0-48569/src/forgel'] — Locate engine work event frame emission to confirm progress payload fields
- read_file: tests/test_work_block.py — Check state helper and test event shapes
- run: ['grep', '-rn', '"title":\\s*"[A-Za-z ]*"\\s*,\\s*$', 'tests', '--include=*.py'] — Find event frames carrying title in tests
- read_file: tests/test_work_history_and_diffs.py — Inspect a progress event test to see title placement and project naming
- read_file: tests/test_work_as_it_moves.py — Inspect snapshot with title field to see whether title can be project name
- read_file: forgel_code/interactive.py — Check how activity events use project naming
- run: ['grep', '-n', 'project_label\\|\\.get("label")\\|state\\["name"\\]', 'forgel_code/interactive.py'] — Find all label and name state mutations
- run: ['grep', '-rn', '"work": "task"', 'tests', 'forgel_code', '--include=*.py'] — Find task progress event frames in tests
- run: ['grep', '-rn', 'work.*progress\\|work_events\\|event.*progress', '/Users/okalistratov/.local/share/forgel/versions/0.23.0-48569/venv/lib/python3.14/site-packages/sdk'] — Check the SDK docs/tests for progress event fields
- run: ['grep', '-rn', '"progress"', '/Users/okalistratov/.local/share/forgel/versions/0.23.0-48569/src/forgel/daemon.py', '/Users/okalistratov/.local/share/forgel/versions/0.23.0-48569/src/forgel/daemon_api.py'] — Find documented progress event fields in the engine daemon modules
- run: ['grep', '-rln', '"progress"', '/Users/okalistratov/.local/share/forgel/versions/0.23.0-48569/src/forgel'] — Locate all engine modules that produce progress frames
- run: ['grep', '-rn', 'apply_feed_event', 'tests', '--include=*.py'] — Find tests applying feed events directly
- read_file: tests/test_work_history_and_diffs.py — Inspect a task progress event test near line 184
- run: ['grep', '-rn', 'feed_project_name\\|label\\b.*project\\|project.*label', 'tests', '--include=*.py'] — Check tests that rely on event title naming a project
- run: ['grep', '-rn', '"title"', 'forgel_code/interactive.py'] — See how title is handled across interactive code
- edit_file: forgel_code/interactive.py — Stop a task or release progress event's title from replacing the project name
- run: ['python3', '-m', 'unittest', 'tests.test_work_block'] — Re-run the block tests after keeping the project name independent of progress titles
- run: ['python3', '-m', 'unittest', 'tests.test_work_block', 'tests.test_screen', 'tests.test_regions', 'tests.test_resize_redraw', 'tests.test_work_section', 'tests.test_live_work', 'tests.test_live_activity', 'tests.test_in_flight_indicator', 'tests.test_prompt_echo', 'tests.test_startup_history', 'tests.test_work_as_it_moves', 'tests.test_slash'] — Run the full declared task test command after the project-naming fix
- run: ['python3', '-m', 'unittest', 'tests.test_work_feed', 'tests.test_work_history_and_diffs', 'tests.test_live_order', 'tests.test_task_list_view', 'tests.test_idle_session', 'tests.test_localization', 'tests.test_session_stream', 'tests.test_interactive'] — Verify neighbouring feed and project-naming suites still pass after the label fix
- read_file: tests/test_work_block.py — Read the edited release-progress section to add the project-name assertion
- edit_file: tests/test_work_block.py — Cover that a task progress report's title never becomes the project name
- run: ['python3', '-m', 'unittest', 'tests.test_work_block'] — Verify the added project-name assertion passes
- run: ['python3', '-m', 'unittest', 'tests.test_work_block', 'tests.test_screen', 'tests.test_regions', 'tests.test_resize_redraw', 'tests.test_work_section', 'tests.test_live_work', 'tests.test_live_activity', 'tests.test_in_flight_indicator', 'tests.test_prompt_echo', 'tests.test_startup_history', 'tests.test_work_as_it_moves', 'tests.test_slash'] — Final run of the declared task test command after the last test edit
