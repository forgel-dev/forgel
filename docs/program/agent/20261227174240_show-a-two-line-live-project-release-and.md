# Agent Run: Show a two-line live project, release and task block below the input window

- Task: `20261227174240_show-a-two-line-live-project-release-and`
- Status: `done`
- Repository: `code`
- Steps: 321
- Finished: 2026-12-28T12:31:11+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- A task reported in state 'review' is under way and may be shown as the current task, while finished, queued, failed, blocked, paused and cancelled tasks are not.
- Release counts come from the release record the engine names as current (finished/total or tasks_finished/tasks_total), then snapshot-level tasks_finished/tasks_total, and otherwise are counted over the task listing scoped to the current release.
- A release is displayed by its readable name (name/title before version/tag before identifier), with aliases remembered so an identifier reported later by an event or status read resolves to the same readable name.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 321
- Estimated input tokens (all calls): 45582453
- Provider input/output tokens: 60081528 / 257365
- Provider cache hit/miss tokens: 59460096 / 621432
- Estimated prompt at the end: 155354 tokens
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
| Created | 2026-12-28T11:50:52+00:00 |
| Source | Plan `20261227170451_make-forgel-code-and-the-engine-report-w` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Forgel Code's screen shows the work only as a list of tasks and as a state line above the input window; there is no place that says, at a glance and truthfully, which project, release and task are being worked on and what stage each has actually reached. The release's stage, the task's concrete stage and the finished and total task counts are not visible on the screen, so the owner has to ask or read the task list to learn where the work stands.

**Outcome:** Directly below the input window the session shows a separate block of exactly two rows: the first names the current project, the current release with the concrete stage it has reached and how many of the release's tasks are finished out of the total, the second names the current task with the concrete stage it is at. The block follows what the engine reports and changes by itself as the work moves, without disturbing the dialogue already written, the typed text, the caret, the input window or the terminal's scrollback, and it states plainly when no project is selected or nothing is under way instead of showing another project's work or a stale stage. The delivered client proves this on a real terminal, and that proof fails when the block is missing, misplaced or stops following the reported work.

## Product Intent

Forgel Code is a live window into the work: the owner sees where the work really stands without asking anyone and without reading a task list — the current project, the current release with its stage and task counts, and the current task with its concrete stage — right beneath the place where the owner types (D-158, D-159).

## User Experience

The owner works in Forgel Code in a real terminal. Directly under the framed input window two rows stay on screen: the first names the current project, the current release, the stage the release has reached — from planning through audit and finalization — and how many of its tasks are finished out of the total; the second names the current task and the concrete stage it is at, such as coding, quality verification or review. When the work moves — a task finishes, the next one starts, the release enters its next stage, the active project is switched — the two rows change in place by themselves: the typed text, the caret, the output already written and the scrolled-back history stay untouched. When nothing is under way the block says so and keeps no earlier stage; when no project is selected it says that on both rows and names no other project's release, task, stage or count.

## Roadmap

—

## Goals

- The owner sees the current project, the current release with its stage and task counts, and the current task with its concrete stage in two rows directly below the input window.
- The block follows the reported work by itself in real time and never shows a value the engine did not report.
- With no project selected the block says so and never mixes in another project's work.
- The block lives in the terminal without disturbing the dialogue, the typed text, selection, scrolling, resizing or typing latency.
- The delivered client's real-terminal run proves the block and fails when it regresses.

## Non-Goals

- Changing the stages, gates, release policy or process of the work; the task makes the real state visible, it does not change how work runs.
- Changing what the engine reports; the release, its stage, the task, the task's stage and the counts are reported by the engine and the client displays them.
- Merging the block with the working-state section above the input window or with the task list, or moving those.
- The concrete actions, code diffs and release history in the main area of the window, which belong to other work of the same release.
- Adding a repository, a client surface or a messaging channel.
- Re-opening the already delivered typing-latency work; it stays in force but is not the subject of this task.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The current project, current release and current task are shown in a separate block of two lines directly below the input window, updating in real time as work on the task and release progresses. | D-158, owner message item 3 |
| — | The task line shows the task's concrete stage — every role and stage it passes through, such as coding and review — updated in real time, not only a coarse state; the release line shows every stage from planning through audit and finalization together with the total and finished task counts. | D-159, owner message item 3 |
| — | Changes concern Forgel Code mainly, and engine changes are permitted where they are needed. | D-162 |
| — | Exactly two project modes: an explicitly set project (by command or from the starting folder), or no project at all; inheriting the project from the engine is dropped. | D-047, D-048, D-052 |
| — | A dedicated screen section of at most two rows shows the current task, the last completed task and the next task in the queue, within the current project only; when no project is selected it says so instead of showing tasks of other projects. | D-032, D-033 |
| — | The screen's regions are made visibly distinct with different colours, and the input window has a border. | D-035 |
| — | The client shows real-time progress of the release and task work as the actual actions and status transitions happen, without the owner asking. | D-066 |
| — | Real-terminal end-to-end verification is mandatory and does not accept stub, fake screen, recorded transcript or simulated input as evidence. | D-019, D-020, D-051, D-071 |
| — | Every end-to-end scenario has a deterministic, reliably verifiable outcome and state is fully reset between scenarios or groups of scenarios, with a reset cost proportionate to the goal. | D-122 |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-123 |

## Functional Requirements

- **FR-1**: Directly below the input window the session shows a separate block of exactly two rows, the first for the current project and the release and the second for the current task; the block keeps its two rows at every window size the session is drawn in and is never merged into the input window, the work area or another region.
- **FR-2**: The block is a screen region of its own: where the terminal shows colour it is drawn in a colour that differs from the colours of the project, task-list, current-work and input-window regions, and where no colour is shown its two rows stay distinguishable from the other regions by their own labels.
- **FR-3**: A block row longer than the window is shortened rather than wrapped, so the block still occupies exactly two rows and no other row of the screen moves.
- **FR-4**: The first row names the current project, the current release, the concrete stage the release has reached — every stage of the work from planning through audit and finalization — and how many of the release's tasks are finished out of the total; the second row names the current task and the concrete stage it is at.
- **FR-5**: The block states only what the engine reports: a release, stage, task or count the engine did not report never appears, and a value the engine stops reporting is not left standing — when no release or no task is under way the block says so plainly and names no earlier stage, task or count.
- **FR-6**: When no project is selected the block states that on its two rows and names no other project's release, task, stage or count; when the active project could not be determined the block states that instead.
- **FR-7**: The block updates by itself as the reported project, release, release stage, task, task stage or counts change, with no action by the owner, both while the session waits at the prompt and while a request is in flight.
- **FR-8**: An update of the block replaces only the block's two rows: the output already written, the text being typed, the caret, the input window and the terminal's scrollback stay as they are, and a report that repeats what the block already says writes nothing.
- **FR-9**: The block shows the work of the active project only; switching the active project shows the block of the newly active project and leaves none of the previous project's release, task, stage or count behind.
- **FR-10**: The delivered client on a real terminal shows the block's two rows directly below the input window with nothing drawn beneath them, and that terminal run fails when the block is missing, is not directly below the input window, or stops following the reported work.
- **FR-11**: With the block present the client's other terminal behaviour stays as delivered: the framed input window, a clean screen after a window resize, scrolling, selection and copying, typing latency within the delivered bound and the bounded startup history.

## User Stories

- As the owner, I want the current project, release and task with their real stages in two rows right under the input window, so that I always know where the work stands without asking.
- As the owner, I want the block to change by itself as the release and the task move, so that I see progress without sending anything.
- As the owner, I want the block to state plainly that nothing is under way or that no project is selected, so that I am never misled by an earlier stage or another project's work.
- As the owner, I want the block to sit in the terminal without disturbing what I type or the history I scroll, so that reading the state costs me nothing.

## Acceptance Criteria

- **AC-1**: On the screen the block takes exactly two rows directly below the input window and nothing is drawn beneath them, at the window sizes the client is drawn in.
- **AC-2**: The block is told apart from the project, task-list, current-work and input-window regions by its own colour, and stays readable where no colour is shown.
- **AC-3**: A block row longer than the window is shortened and never wrapped, and the block still occupies exactly two rows at every window size tried.
- **AC-4**: The first row names the current project, the current release, the concrete stage the release has reached and the finished and total task counts; the second row names the current task and the concrete stage it is at.
- **AC-5**: A release, stage, task or count the engine did not report never appears, and a value the engine stops reporting disappears in favour of a plain statement that nothing is under way.
- **AC-6**: With no project selected the block states that and names no other project's release, task, stage or count, and a project that could not be determined is stated as such.
- **AC-7**: As the reported release or task moves, the block's release stage, task, task stage and counts change on their own, both while the session waits at the prompt and while a request is in flight.
- **AC-8**: A block update replaces only the block's two rows: the output already written, the typed text, the caret, the input window and the terminal's scrollback stay as they were, and a repeated report of the same state writes nothing.
- **AC-9**: Switching the active project shows the newly active project's block and keeps none of the previous project's release, task, stage or count.
- **AC-10**: In the delivered client on a real terminal the two rows appear directly below the input window with nothing drawn beneath them, and their content follows the reported work as it moves.
- **AC-11**: That real-terminal run fails rather than passes when the block is missing, is not directly below the input window, or stops following the reported work.
- **AC-12**: With the block present the client's other terminal behaviour still holds: the framed input window, a clean screen after a window resize, scrolling, selection and copying, typing latency within the delivered bound and the bounded startup history.

## Work Packages

### 1. The block as a region of the screen directly below the input window
- Directly below the input window the session shows a separate block of exactly two rows, the first for the current project and the release and the second for the current task; the block keeps its two rows at every window size the session is drawn in and is never merged into the input window, the work area or another region.
- The block is a screen region of its own: where the terminal shows colour it is drawn in a colour that differs from the colours of the project, task-list, current-work and input-window regions, and where no colour is shown its two rows stay distinguishable from the other regions by their own labels.
- A block row longer than the window is shortened rather than wrapped, so the block still occupies exactly two rows and no other row of the screen moves.
- On the screen the block takes exactly two rows directly below the input window and nothing is drawn beneath them, at the window sizes the client is drawn in.
- The block is told apart from the project, task-list, current-work and input-window regions by its own colour, and stays readable where no colour is shown.
- A block row longer than the window is shortened and never wrapped, and the block still occupies exactly two rows at every window size tried.

### 2. What the block states, and that it states only what is reported
- The first row names the current project, the current release, the concrete stage the release has reached — every stage of the work from planning through audit and finalization — and how many of the release's tasks are finished out of the total; the second row names the current task and the concrete stage it is at.
- The block states only what the engine reports: a release, stage, task or count the engine did not report never appears, and a value the engine stops reporting is not left standing — when no release or no task is under way the block says so plainly and names no earlier stage, task or count.
- When no project is selected the block states that on its two rows and names no other project's release, task, stage or count; when the active project could not be determined the block states that instead.
- The first row names the current project, the current release, the concrete stage the release has reached and the finished and total task counts; the second row names the current task and the concrete stage it is at.
- A release, stage, task or count the engine did not report never appears, and a value the engine stops reporting disappears in favour of a plain statement that nothing is under way.
- With no project selected the block states that and names no other project's release, task, stage or count, and a project that could not be determined is stated as such.

### 3. The block following the work by itself without disturbing the rest of the screen
- The block updates by itself as the reported project, release, release stage, task, task stage or counts change, with no action by the owner, both while the session waits at the prompt and while a request is in flight.
- An update of the block replaces only the block's two rows: the output already written, the text being typed, the caret, the input window and the terminal's scrollback stay as they are, and a report that repeats what the block already says writes nothing.
- The block shows the work of the active project only; switching the active project shows the block of the newly active project and leaves none of the previous project's release, task, stage or count behind.
- As the reported release or task moves, the block's release stage, task, task stage and counts change on their own, both while the session waits at the prompt and while a request is in flight.
- A block update replaces only the block's two rows: the output already written, the typed text, the caret, the input window and the terminal's scrollback stay as they were, and a repeated report of the same state writes nothing.
- Switching the active project shows the newly active project's block and keeps none of the previous project's release, task, stage or count.

### 4. The block proven in the delivered client on a real terminal
- The delivered client on a real terminal shows the block's two rows directly below the input window with nothing drawn beneath them, and that terminal run fails when the block is missing, is not directly below the input window, or stops following the reported work.
- With the block present the client's other terminal behaviour stays as delivered: the framed input window, a clean screen after a window resize, scrolling, selection and copying, typing latency within the delivered bound and the bounded startup history.
- In the delivered client on a real terminal the two rows appear directly below the input window with nothing drawn beneath them, and their content follows the reported work as it moves.
- That real-terminal run fails rather than passes when the block is missing, is not directly below the input window, or stops following the reported work.
- With the block present the client's other terminal behaviour still holds: the framed input window, a clean screen after a window resize, scrolling, selection and copying, typing latency within the delivered bound and the bounded startup history.

## End-to-end Scope

—

## Scope Boundaries

- A separate two-row block directly below the input window, as a screen region of its own with its own colour and its own labels.
- What the block states: the current project, the current release with its concrete stage and the finished and total task counts, and the current task with its concrete stage.
- The block following the reported work by itself in real time, and stating plainly when nothing is under way, when no project is selected or when the active project could not be determined.
- The proof of the block's placement, content and live updates in the delivered client on a real terminal, and the client's own tests of the same behaviour.
- Changing the stages, gates, release policy or process of the work; the task makes the real state visible, it does not change how work runs.
- Changing what the engine reports; the release, its stage, the task, the task's stage and the counts are reported by the engine and the client displays them.
- Merging the block with the working-state section above the input window or with the task list, or moving those.
- The concrete actions, code diffs and release history in the main area of the window, which belong to other work of the same release.
- Adding a repository, a client surface or a messaging channel.
- Re-opening the already delivered typing-latency work; it stays in force but is not the subject of this task.

## Risks

- The block takes two rows at every window size; at small heights it competes with the live area and the input window, so a layout change can drop the block or break the frame.
- A block redrawn in place can bring back the redraw and typing-latency problems that regressed the client before; updates must stay confined to the block's two rows.
- The engine's set of stages can grow; a block that knows only a fixed list would show a reported stage wrongly or not at all, so the block must show what is reported.
- The block's first row opens with the same project wording the project region uses, so reading those rows together can misreport the active project or a region's colour.
- The real-terminal verification recognises the block by the leading words of its rows; rewording the rows later can fail the run although the behaviour is right.
- The block is only as truthful as the engine's report; where the engine reports nothing the block must say so rather than keep an earlier value standing.
- Other declared real-terminal scenarios also read the screen around the block — the coloured regions, the project rows and the movement of the work — and belong to the release's real-terminal verification; a fault found there is not this task's to fix.

## Open Questions

- None.

## Assumptions

- The engine already reports, per project, the current release with its concrete stage, how many of its tasks are finished out of the total, the current task with its concrete stage, and the changes to them while work runs; the client only displays what is reported.
- The block occupies the last two rows of the screen, directly below the framed input window, so nothing is drawn beneath it.
- The stage words shown to the owner are ordinary words for the stage the engine reports, in the language of the session; the exact wording is a presentation choice of the client.
- The existing real-terminal verification already reads the area directly below the input window as the two-line block and treats any text below that block as a fault, so the scenarios covering that area agree with this task and none of them is excluded from this task's declared run.
- Should that reading of the screen below the input window change later, updating those scenarios belongs to the release's own real-terminal verification, not to this task.
- The block is a fifth coloured region; the four regions delivered earlier keep their own colours, so the block's colour never collides with theirs.
- The client's existing wording for the project, release, stage, task and counts, and its existing language handling, carry over into the block rows.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- README.md
- docs/engine-contract.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — Initial specification of the two-line live project, release and task block directly below the input window.
- 1.1.0 — Rewritten for the reported defect: the end-to-end declaration names the affected real-terminal scenarios and the structured end-to-end scope lists them, with no scenario excluded, because their current expectations already require the two-line block directly below the input window.
- 1.2.0 — Requirements and acceptance grouped into cohesive work packages of at most four acceptance criteria each, and every implementation and verification detail removed so the document states functional behaviour only.
- 1.3.0 — Work packages given their own titles; requirements and acceptance unchanged.


## Summary

Addressed the three review defects in the two-line live project/release/task block.

- Release-scoped counts: `block_lines()` now scopes the task listing to the current release with `tasks_of_current_release()` and passes the engine-reported release counts (`finished`/`total` on a release record, `tasks_finished`/`tasks_total` on a snapshot) through `work_block()`, so the first row reports only the named release's finished/total tasks instead of the project's lifetime counts.
- Current task and concrete stage: `task_in_progress()` accepts only working task states (failed, blocked and paused are no longer treated as work under way), `task_stage()` returns only a reported concrete stage and never falls back to the coarse state, and `current_task_entry()` no longer keeps a feed-named task the engine states nothing about. `review` is treated as an active task state.
- Stable release name: status, snapshot and event paths all choose the same readable release name (name/title, then version/tag, then identifier), the session remembers release aliases so an identifier resolves to the readable name across reports, and `feed_release_marker()` keeps the release record for task scoping while events follow it.

The fake daemon snapshot now carries the engine-reported task stage, per-release counts and snapshot counts; `tests/test_work_block.py` adds unit and live-session coverage for release-scoped counts, reported counts, idle tasks, coarse-state stages and stable release names across status, snapshot and event reports.

Tests: the task's declared test command (266 tests) passes, and adjacent suites `test_work_feed`, `test_work_history_and_diffs`, `test_task_list_view`, `test_interactive`, `test_idle_session` and `test_localization` (129 tests) pass.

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

## Final Test Output

```
running tests.test_work_block.BlockScreenTest.test_a_row_too_long_for_the_window_is_shortened_not_wrapped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockScreenTest.test_a_row_too_long_for_the_window_is_shortened_not_wrapped", "type": "test_start"}
passed tests.test_work_block.BlockScreenTest.test_a_row_too_long_for_the_window_is_shortened_not_wrapped (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000381, "status": "passed", "test": "tests.test_work_block.BlockScreenTest.test_a_row_too_long_for_the_window_is_shortened_not_wrapped", "type": "test_finish"}
running tests.test_work_block.BlockScreenTest.test_the_block_carries_a_colour_of_its_own
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockScreenTest.test_the_block_carries_a_colour_of_its_own", "type": "test_start"}
passed tests.test_work_block.BlockScreenTest.test_the_block_carries_a_colour_of_its_own (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000322, "status": "passed", "test": "tests.test_work_block.BlockScreenTest.test_the_block_carries_a_colour_of_its_own", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockScreenTest.test_the_block_holds_exactly_two_rows_directly_under_the_window", "type": "test_start"}
running tests.test_work_block.BlockScreenTest.test_the_block_holds_exactly_two_rows_directly_under_the_window
passed tests.test_work_block.BlockScreenTest.test_the_block_holds_exactly_two_rows_directly_under_the_window (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000187, "status": "passed", "test": "tests.test_work_block.BlockScreenTest.test_the_block_holds_exactly_two_rows_directly_under_the_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockScreenTest.test_the_block_keeps_its_two_rows_at_every_window_size", "type": "test_start"}
running tests.test_work_block.BlockScreenTest.test_the_block_keeps_its_two_rows_at_every_window_size
passed tests.test_work_block.BlockScreenTest.test_the_block_keeps_its_two_rows_at_every_window_size (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001663, "status": "passed", "test": "tests.test_work_block.BlockScreenTest.test_the_block_keeps_its_two_rows_at_every_window_size", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockScreenTest.test_without_colour_the_labels_keep_the_block_apart", "type": "test_start"}
running tests.test_work_block.BlockScreenTest.test_without_colour_the_labels_keep_the_block_apart
passed tests.test_work_block.BlockScreenTest.test_without_colour_the_labels_keep_the_block_apart (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000256, "status": "passed", "test": "tests.test_work_block.BlockScreenTest.test_without_colour_the_labels_keep_the_block_apart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_a_coarse_state_is_never_shown_as_the_task_stage", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.4e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_a_coarse_state_is_never_shown_as_the_task_stage", "type": "test_finish"}
running tests.test_work_block.BlockShapeTest.test_a_coarse_state_is_never_shown_as_the_task_stage
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_a_failed_blocked_or_paused_task_is_never_the_current_task", "type": "test_start"}
passed tests.test_work_block.BlockShapeTest.test_a_coarse_state_is_never_shown_as_the_task_stage (0.000s)
running tests.test_work_block.BlockShapeTest.test_a_failed_blocked_or_paused_task_is_never_the_current_task
passed tests.test_work_block.BlockShapeTest.test_a_failed_blocked_or_paused_task_is_never_the_current_task (0.000s)
running tests.test_work_block.BlockShapeTest.test_a_project_that_could_not_be_determined_is_stated_as_such
FORGEL_TEST_EVENT {"duration": 7.5e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_a_failed_blocked_or_paused_task_is_never_the_current_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_a_project_that_could_not_be_determined_is_stated_as_such", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_a_project_that_could_not_be_determined_is_stated_as_such", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_a_release_reads_the_same_way_from_status_and_snapshot", "type": "test_start"}
passed tests.test_work_block.BlockShapeTest.test_a_project_that_could_not_be_determined_is_stated_as_such (0.000s)
running tests.test_work_block.BlockShapeTest.test_a_release_reads_the_same_way_from_status_and_snapshot
passed tests.test_work_block.BlockShapeTest.test_a_release_reads_the_same_way_from_status_and_snapshot (0.000s)
running tests.test_work_block.BlockShapeTest.test_a_stage_and_a_count_the_engine_did_not_report_are_never_stated
passed tests.test_work_block.BlockShapeTest.test_a_stage_and_a_count_the_engine_did_not_report_are_never_stated (0.000s)
running tests.test_work_block.BlockShapeTest.test_no_project_is_stated_and_no_other_projects_work_is_named
passed tests.test_work_block.BlockShapeTest.test_no_project_is_stated_and_no_other_projects_work_is_named (0.000s)
running tests.test_work_block.BlockShapeTest.test_nothing_under_way_is_stated_plainly_and_nothing_stale_stays
FORGEL_TEST_EVENT {"duration": 7.4e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_a_release_reads_the_same_way_from_status_and_snapshot", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_a_stage_and_a_count_the_engine_did_not_report_are_never_stated", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.3e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_a_stage_and_a_count_the_engine_did_not_report_are_never_stated", "type": "test_finish"}
passed tests.test_work_block.BlockShapeTest.test_nothing_under_way_is_stated_plainly_and_nothing_stale_stays (0.000s)
running tests.test_work_block.BlockShapeTest.test_the_block_speaks_the_owners_language
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_no_project_is_stated_and_no_other_projects_work_is_named", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.8e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_no_project_is_stated_and_no_other_projects_work_is_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_nothing_under_way_is_stated_plainly_and_nothing_stale_stays", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_nothing_under_way_is_stated_plainly_and_nothing_stale_stays", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_the_block_speaks_the_owners_language", "type": "test_start"}
passed tests.test_work_block.BlockShapeTest.test_the_block_speaks_the_owners_language (0.000s)
running tests.test_work_block.BlockShapeTest.test_the_counts_are_the_named_releases_own_counts
passed tests.test_work_block.BlockShapeTest.test_the_counts_are_the_named_releases_own_counts (0.000s)
running tests.test_work_block.BlockShapeTest.test_the_same_stage_reads_the_same_way_on_both_lines
passed tests.test_work_block.BlockShapeTest.test_the_same_stage_reads_the_same_way_on_both_lines (0.000s)
running tests.test_work_block.BlockShapeTest.test_the_two_lines_name_the_project_release_and_task_with_the_counts
FORGEL_TEST_EVENT {"duration": 0.000113, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_the_block_speaks_the_owners_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_the_counts_are_the_named_releases_own_counts", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_the_counts_are_the_named_releases_own_counts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_the_same_stage_reads_the_same_way_on_both_lines", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.1e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_the_same_stage_reads_the_same_way_on_both_lines", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockShapeTest.test_the_two_lines_name_the_project_release_and_task_with_the_counts", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.6e-05, "status": "passed", "test": "tests.test_work_block.BlockShapeTest.test_the_two_lines_name_the_project_release_and_task_with_the_counts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockUpdateTest.test_a_report_that_says_the_same_writes_nothing", "type": "test_start"}
passed tests.test_work_block.BlockShapeTest.test_the_two_lines_name_the_project_release_and_task_with_the_counts (0.000s)
running tests.test_work_block.BlockUpdateTest.test_a_report_that_says_the_same_writes_nothing
passed tests.test_work_block.BlockUpdateTest.test_a_report_that_says_the_same_writes_nothing (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000807, "status": "passed", "test": "tests.test_work_block.BlockUpdateTest.test_a_report_that_says_the_same_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockUpdateTest.test_a_reported_change_replaces_the_two_rows_in_place", "type": "test_start"}
running tests.test_work_block.BlockUpdateTest.test_a_reported_change_replaces_the_two_rows_in_place
passed tests.test_work_block.BlockUpdateTest.test_a_reported_change_replaces_the_two_rows_in_place (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000989, "status": "passed", "test": "tests.test_work_block.BlockUpdateTest.test_a_reported_change_replaces_the_two_rows_in_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.BlockUpdateTest.test_the_dialogue_and_the_typed_text_stay_after_a_block_update", "type": "test_start"}
running tests.test_work_block.BlockUpdateTest.test_the_dialogue_and_the_typed_text_stay_after_a_block_update
passed tests.test_work_block.BlockUpdateTest.test_the_dialogue_and_the_typed_text_stay_after_a_block_update (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001484, "status": "passed", "test": "tests.test_work_block.BlockUpdateTest.test_the_dialogue_and_the_typed_text_stay_after_a_block_update", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_a_repeated_report_leaves_the_screen_as_it_is", "type": "test_start"}
running tests.test_work_block.LiveBlockTest.test_a_repeated_report_leaves_the_screen_as_it_is
passed tests.test_work_block.LiveBlockTest.test_a_repeated_report_leaves_the_screen_as_it_is (0.078s)
running tests.test_work_block.LiveBlockTest.test_idle_tasks_are_not_named_and_a_coarse_state_is_not_a_stage
FORGEL_TEST_EVENT {"duration": 0.078408, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_a_repeated_report_leaves_the_screen_as_it_is", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_idle_tasks_are_not_named_and_a_coarse_state_is_not_a_stage", "type": "test_start"}
passed tests.test_work_block.LiveBlockTest.test_idle_tasks_are_not_named_and_a_coarse_state_is_not_a_stage (0.067s)
FORGEL_TEST_EVENT {"duration": 0.066593, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_idle_tasks_are_not_named_and_a_coarse_state_is_not_a_stage", "type": "test_finish"}
running tests.test_work_block.LiveBlockTest.test_nothing_under_way_is_stated_and_nothing_stale_stays
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_nothing_under_way_is_stated_and_nothing_stale_stays", "type": "test_start"}
passed tests.test_work_block.LiveBlockTest.test_nothing_under_way_is_stated_and_nothing_stale_stays (0.066s)
FORGEL_TEST_EVENT {"duration": 0.066081, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_nothing_under_way_is_stated_and_nothing_stale_stays", "type": "test_finish"}
running tests.test_work_block.LiveBlockTest.test_switching_project_shows_the_new_projects_block
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_switching_project_shows_the_new_projects_block", "type": "test_start"}
passed tests.test_work_block.LiveBlockTest.test_switching_project_shows_the_new_projects_block (0.069s)
FORGEL_TEST_EVENT {"duration": 0.069384, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_switching_project_shows_the_new_projects_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_the_block_follows_the_work_with_no_action_of_the_owner", "type": "test_start"}
running tests.test_work_block.LiveBlockTest.test_the_block_follows_the_work_with_no_action_of_the_owner
passed tests.test_work_block.LiveBlockTest.test_the_block_follows_the_work_with_no_action_of_the_owner (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067043, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_the_block_follows_the_work_with_no_action_of_the_owner", "type": "test_finish"}
running tests.test_work_block.LiveBlockTest.test_the_block_names_the_project_release_stage_counts_and_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_the_block_names_the_project_release_stage_counts_and_task", "type": "test_start"}
passed tests.test_work_block.LiveBlockTest.test_the_block_names_the_project_release_stage_counts_and_task (0.062s)
FORGEL_TEST_EVENT {"duration": 0.061796, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_the_block_names_the_project_release_stage_counts_and_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_the_counts_are_counted_over_the_current_releases_tasks", "type": "test_start"}
running tests.test_work_block.LiveBlockTest.test_the_counts_are_counted_over_the_current_releases_tasks
passed tests.test_work_block.LiveBlockTest.test_the_counts_are_counted_over_the_current_releases_tasks (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061436, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_the_counts_are_counted_over_the_current_releases_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_the_release_name_and_counts_stay_stable_across_reports", "type": "test_start"}
running tests.test_work_block.LiveBlockTest.test_the_release_name_and_counts_stay_stable_across_reports
passed tests.test_work_block.LiveBlockTest.test_the_release_name_and_counts_stay_stable_across_reports (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059061, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_the_release_name_and_counts_stay_stable_across_reports", "type": "test_finish"}
running tests.test_work_block.LiveBlockTest.test_the_reported_release_counts_are_used
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_the_reported_release_counts_are_used", "type": "test_start"}
passed tests.test_work_block.LiveBlockTest.test_the_reported_release_counts_are_used (0.062s)
FORGEL_TEST_EVENT {"duration": 0.061777, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_the_reported_release_counts_are_used", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_block.LiveBlockTest.test_with_no_project_the_block_states_it_and_names_no_other_project", "type": "test_start"}
running tests.test_work_block.LiveBlockTest.test_with_no_project_the_block_states_it_and_names_no_other_project
passed tests.test_work_block.LiveBlockTest.test_with_no_project_the_block_states_it_and_names_no_other_project (0.071s)
FORGEL_TEST_EVENT {"duration": 0.071322, "status": "passed", "test": "tests.test_work_block.LiveBlockTest.test_with_no_project_the_block_states_it_and_names_no_other_project", "type": "test_finish"}
running tests.test_screen.CompositionTest.test_a_multiline_message_keeps_the_caret_in_sight
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_a_multiline_message_keeps_the_caret_in_sight", "type": "test_start"}
passed tests.test_screen.CompositionTest.test_a_multiline_message_keeps_the_caret_in_sight (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000179, "status": "passed", "test": "tests.test_screen.CompositionTest.test_a_multiline_message_keeps_the_caret_in_sight", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_an_interrupted_answer_stays_visible_and_is_marked", "type": "test_start"}
running tests.test_screen.CompositionTest.test_an_interrupted_answer_stays_visible_and_is_marked
passed tests.test_screen.CompositionTest.test_an_interrupted_answer_stays_visible_and_is_marked (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000135, "status": "passed", "test": "tests.test_screen.CompositionTest.test_an_interrupted_answer_stays_visible_and_is_marked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_moving_back_and_returning_to_the_live_tail", "type": "test_start"}
running tests.test_screen.CompositionTest.test_moving_back_and_returning_to_the_live_tail
passed tests.test_screen.CompositionTest.test_moving_back_and_returning_to_the_live_tail (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000424, "status": "passed", "test": "tests.test_screen.CompositionTest.test_moving_back_and_returning_to_the_live_tail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_the_answer_grows_without_touching_the_input", "type": "test_start"}
running tests.test_screen.CompositionTest.test_the_answer_grows_without_touching_the_input
passed tests.test_screen.CompositionTest.test_the_answer_grows_without_touching_the_input (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000147, "status": "passed", "test": "tests.test_screen.CompositionTest.test_the_answer_grows_without_touching_the_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_the_answer_is_shown_exactly_as_it_was_written", "type": "test_start"}
running tests.test_screen.CompositionTest.test_the_answer_is_shown_exactly_as_it_was_written
passed tests.test_screen.CompositionTest.test_the_answer_is_shown_exactly_as_it_was_written (0.000s)
FORGEL_TEST_EVENT {"duration": 9.8e-05, "status": "passed", "test": "tests.test_screen.CompositionTest.test_the_answer_is_shown_exactly_as_it_was_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_the_four_regions_are_separate", "type": "test_start"}
running tests.test_screen.CompositionTest.test_the_four_regions_are_separate
passed tests.test_screen.CompositionTest.test_the_four_regions_are_separate (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000166, "status": "passed", "test": "tests.test_screen.CompositionTest.test_the_four_regions_are_separate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.CompositionTest.test_the_newest_content_is_shown_at_the_live_position", "type": "test_start"}
running tests.test_screen.CompositionTest.test_the_newest_content_is_shown_at_the_live_position
passed tests.test_screen.CompositionTest.test_the_newest_content_is_shown_at_the_live_position (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000231, "status": "passed", "test": "tests.test_screen.CompositionTest.test_the_newest_content_is_shown_at_the_live_position", "type": "test_finish"}
running tests.test_screen.LogPainterTest.test_an_unchanged_state_is_not_written_twice
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.LogPainterTest.test_an_unchanged_state_is_not_written_twice", "type": "test_start"}
passed tests.test_screen.LogPainterTest.test_an_unchanged_state_is_not_written_twice (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000128, "status": "passed", "test": "tests.test_screen.LogPainterTest.test_an_unchanged_state_is_not_written_twice", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.LogPainterTest.test_it_writes_a_growing_answer_once_and_in_order", "type": "test_start"}
running tests.test_screen.LogPainterTest.test_it_writes_a_growing_answer_once_and_in_order
passed tests.test_screen.LogPainterTest.test_it_writes_a_growing_answer_once_and_in_order (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000188, "status": "passed", "test": "tests.test_screen.LogPainterTest.test_it_writes_a_growing_answer_once_and_in_order", "type": "test_finish"}
running tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_drawn_once_where_it_stands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_drawn_once_where_it_stands", "type": "test_start"}
passed tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_drawn_once_where_it_stands (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001001, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_drawn_once_where_it_stands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_written_once_as_it_arrives", "type": "test_start"}
running tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_written_once_as_it_arrives
passed tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_written_once_as_it_arrives (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000612, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_a_growing_answer_line_is_written_once_as_it_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_a_keystroke_draws_the_input_without_rewriting_the_dialog", "type": "test_start"}
running tests.test_screen.ScreenPainterTest.test_a_keystroke_draws_the_input_without_rewriting_the_dialog
passed tests.test_screen.ScreenPainterTest.test_a_keystroke_draws_the_input_without_rewriting_the_dialog (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000232, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_a_keystroke_draws_the_input_without_rewriting_the_dialog", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_a_new_entry_is_written_once_below_what_was_shown", "type": "test_start"}
running tests.test_screen.ScreenPainterTest.test_a_new_entry_is_written_once_below_what_was_shown
passed tests.test_screen.ScreenPainterTest.test_a_new_entry_is_written_once_below_what_was_shown (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000275, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_a_new_entry_is_written_once_below_what_was_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_a_resize_draws_the_live_part_without_repeating_the_journal", "type": "test_start"}
running tests.test_screen.ScreenPainterTest.test_a_resize_draws_the_live_part_without_repeating_the_journal
passed tests.test_screen.ScreenPainterTest.test_a_resize_draws_the_live_part_without_repeating_the_journal (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000395, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_a_resize_draws_the_live_part_without_repeating_the_journal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_an_unchanged_screen_is_not_drawn_again", "type": "test_start"}
running tests.test_screen.ScreenPainterTest.test_an_unchanged_screen_is_not_drawn_again
passed tests.test_screen.ScreenPainterTest.test_an_unchanged_screen_is_not_drawn_again (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000164, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_an_unchanged_screen_is_not_drawn_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_screen.ScreenPainterTest.test_answer_text_is_drawn_as_the_session_holds_it", "type": "test_start"}
running tests.test_screen.ScreenPainterTest.test_answer_text_is_drawn_as_the_session_holds_it
passed tests.test_screen.ScreenPainterTest.test_answer_text_is_drawn_as_the_session_holds_it (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000334, "status": "passed", "test": "tests.test_screen.ScreenPainterTest.test_answer_text_is_drawn_as_the_session_holds_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.FramedInputTest.test_a_display_too_short_for_the_message_still_shows_the_frame", "type": "test_start"}
running tests.test_regions.FramedInputTest.test_a_display_too_short_for_the_message_still_shows_the_frame
passed tests.test_regions.FramedInputTest.test_a_display_too_short_for_the_message_still_shows_the_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000246, "status": "passed", "test": "tests.test_regions.FramedInputTest.test_a_display_too_short_for_the_message_still_shows_the_frame", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.FramedInputTest.test_a_message_of_several_rows_stays_inside_the_frame", "type": "test_start"}
running tests.test_regions.FramedInputTest.test_a_message_of_several_rows_stays_inside_the_frame
passed tests.test_regions.FramedInputTest.test_a_message_of_several_rows_stays_inside_the_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000285, "status": "passed", "test": "tests.test_regions.FramedInputTest.test_a_message_of_several_rows_stays_inside_the_frame", "type": "test_finish"}
running tests.test_regions.FramedInputTest.test_a_narrow_window_wraps_the_text_inside_the_frame
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.FramedInputTest.test_a_narrow_window_wraps_the_text_inside_the_frame", "type": "test_start"}
passed tests.test_regions.FramedInputTest.test_a_narrow_window_wraps_the_text_inside_the_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000161, "status": "passed", "test": "tests.test_regions.FramedInputTest.test_a_narrow_window_wraps_the_text_inside_the_frame", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.FramedInputTest.test_the_frame_surrounds_the_text_being_typed", "type": "test_start"}
running tests.test_regions.FramedInputTest.test_the_frame_surrounds_the_text_being_typed
passed tests.test_regions.FramedInputTest.test_the_frame_surrounds_the_text_being_typed (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000114, "status": "passed", "test": "tests.test_regions.FramedInputTest.test_the_frame_surrounds_the_text_being_typed", "type": "test_finish"}
running tests.test_regions.FramedInputTest.test_the_input_window_is_framed_before_anything_is_typed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.FramedInputTest.test_the_input_window_is_framed_before_anything_is_typed", "type": "test_start"}
passed tests.test_regions.FramedInputTest.test_the_input_window_is_framed_before_anything_is_typed (0.000s)
FORGEL_TEST_EVENT {"duration": 9.2e-05, "status": "passed", "test": "tests.test_regions.FramedInputTest.test_the_input_window_is_framed_before_anything_is_typed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.FramedInputTest.test_the_typed_text_is_never_drawn_outside_the_frame", "type": "test_start"}
running tests.test_regions.FramedInputTest.test_the_typed_text_is_never_drawn_outside_the_frame
passed tests.test_regions.FramedInputTest.test_the_typed_text_is_never_drawn_outside_the_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000468, "status": "passed", "test": "tests.test_regions.FramedInputTest.test_the_typed_text_is_never_drawn_outside_the_frame", "type": "test_finish"}
running tests.test_regions.NoColourTest.test_nothing_the_screen_draws_carries_a_colour_escape
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.NoColourTest.test_nothing_the_screen_draws_carries_a_colour_escape", "type": "test_start"}
passed tests.test_regions.NoColourTest.test_nothing_the_screen_draws_carries_a_colour_escape (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000181, "status": "passed", "test": "tests.test_regions.NoColourTest.test_nothing_the_screen_draws_carries_a_colour_escape", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.NoColourTest.test_the_empty_states_read_as_words_with_no_marking", "type": "test_start"}
running tests.test_regions.NoColourTest.test_the_empty_states_read_as_words_with_no_marking
passed tests.test_regions.NoColourTest.test_the_empty_states_read_as_words_with_no_marking (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000145, "status": "passed", "test": "tests.test_regions.NoColourTest.test_the_empty_states_read_as_words_with_no_marking", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.NoColourTest.test_the_regions_stay_apart_by_their_labels_and_frame", "type": "test_start"}
running tests.test_regions.NoColourTest.test_the_regions_stay_apart_by_their_labels_and_frame
passed tests.test_regions.NoColourTest.test_the_regions_stay_apart_by_their_labels_and_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000127, "status": "passed", "test": "tests.test_regions.NoColourTest.test_the_regions_stay_apart_by_their_labels_and_frame", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_a_drawn_colour_takes_no_cells_of_its_own", "type": "test_start"}
running tests.test_regions.RegionColourTest.test_a_drawn_colour_takes_no_cells_of_its_own
passed tests.test_regions.RegionColourTest.test_a_drawn_colour_takes_no_cells_of_its_own (0.000s)
FORGEL_TEST_EVENT {"duration": 9.6e-05, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_a_drawn_colour_takes_no_cells_of_its_own", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_an_empty_task_list_is_drawn_in_the_task_lists_colour", "type": "test_start"}
running tests.test_regions.RegionColourTest.test_an_empty_task_list_is_drawn_in_the_task_lists_colour
passed tests.test_regions.RegionColourTest.test_an_empty_task_list_is_drawn_in_the_task_lists_colour (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000138, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_an_empty_task_list_is_drawn_in_the_task_lists_colour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_every_row_of_a_region_carries_that_regions_colour", "type": "test_start"}
running tests.test_regions.RegionColourTest.test_every_row_of_a_region_carries_that_regions_colour
passed tests.test_regions.RegionColourTest.test_every_row_of_a_region_carries_that_regions_colour (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000158, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_every_row_of_a_region_carries_that_regions_colour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_a_resize", "type": "test_start"}
running tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_a_resize
passed tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_a_resize (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000266, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_the_work_moves", "type": "test_start"}
running tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_the_work_moves
passed tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_the_work_moves (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000223, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_the_colours_are_still_there_after_the_work_moves", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_the_empty_states_are_drawn_in_their_own_regions_colour", "type": "test_start"}
running tests.test_regions.RegionColourTest.test_the_empty_states_are_drawn_in_their_own_regions_colour
passed tests.test_regions.RegionColourTest.test_the_empty_states_are_drawn_in_their_own_regions_colour (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000147, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_the_empty_states_are_drawn_in_their_own_regions_colour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.RegionColourTest.test_the_four_regions_carry_four_different_colours", "type": "test_start"}
running tests.test_regions.RegionColourTest.test_the_four_regions_carry_four_different_colours
passed tests.test_regions.RegionColourTest.test_the_four_regions_carry_four_different_colours (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000149, "status": "passed", "test": "tests.test_regions.RegionColourTest.test_the_four_regions_carry_four_different_colours", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.SurfaceTest.test_a_diff_and_a_marked_up_answer_are_drawn_whole_with_regions", "type": "test_start"}
running tests.test_regions.SurfaceTest.test_a_diff_and_a_marked_up_answer_are_drawn_whole_with_regions
passed tests.test_regions.SurfaceTest.test_a_diff_and_a_marked_up_answer_are_drawn_whole_with_regions (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000912, "status": "passed", "test": "tests.test_regions.SurfaceTest.test_a_diff_and_a_marked_up_answer_are_drawn_whole_with_regions", "type": "test_finish"}
running tests.test_regions.SurfaceTest.test_a_resize_draws_the_framed_window_at_the_new_width
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.SurfaceTest.test_a_resize_draws_the_framed_window_at_the_new_width", "type": "test_start"}
passed tests.test_regions.SurfaceTest.test_a_resize_draws_the_framed_window_at_the_new_width (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000626, "status": "passed", "test": "tests.test_regions.SurfaceTest.test_a_resize_draws_the_framed_window_at_the_new_width", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.SurfaceTest.test_a_screen_that_did_not_change_writes_nothing", "type": "test_start"}
running tests.test_regions.SurfaceTest.test_a_screen_that_did_not_change_writes_nothing
passed tests.test_regions.SurfaceTest.test_a_screen_that_did_not_change_writes_nothing (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000422, "status": "passed", "test": "tests.test_regions.SurfaceTest.test_a_screen_that_did_not_change_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.SurfaceTest.test_a_typed_character_is_drawn_at_the_keystroke_and_nothing_else_is", "type": "test_start"}
running tests.test_regions.SurfaceTest.test_a_typed_character_is_drawn_at_the_keystroke_and_nothing_else_is
passed tests.test_regions.SurfaceTest.test_a_typed_character_is_drawn_at_the_keystroke_and_nothing_else_is (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000449, "status": "passed", "test": "tests.test_regions.SurfaceTest.test_a_typed_character_is_drawn_at_the_keystroke_and_nothing_else_is", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.SurfaceTest.test_the_scripted_output_of_a_coloured_surface_is_unchanged", "type": "test_start"}
running tests.test_regions.SurfaceTest.test_the_scripted_output_of_a_coloured_surface_is_unchanged
passed tests.test_regions.SurfaceTest.test_the_scripted_output_of_a_coloured_surface_is_unchanged (0.000s)
FORGEL_TEST_EVENT {"duration": 6.1e-05, "status": "passed", "test": "tests.test_regions.SurfaceTest.test_the_scripted_output_of_a_coloured_surface_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_regions.SurfaceTest.test_the_scripted_output_stays_plain_with_no_frame", "type": "test_start"}
running tests.test_regions.SurfaceTest.test_the_scripted_output_stays_plain_with_no_frame
passed tests.test_regions.SurfaceTest.test_the_scripted_output_stays_plain_with_no_frame (0.000s)
FORGEL_TEST_EVENT {"duration": 5.5e-05, "status": "passed", "test": "tests.test_regions.SurfaceTest.test_the_scripted_output_stays_plain_with_no_frame", "type": "test_finish"}
running tests.test_resize_redraw.InteractionTest.test_an_open_question_and_an_open_list_survive_a_resize
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.InteractionTest.test_an_open_question_and_an_open_list_survive_a_resize", "type": "test_start"}
passed tests.test_resize_redraw.InteractionTest.test_an_open_question_and_an_open_list_survive_a_resize (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001648, "status": "passed", "test": "tests.test_resize_redraw.InteractionTest.test_an_open_question_and_an_open_list_survive_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.InteractionTest.test_typing_lands_in_the_window_after_a_resize", "type": "test_start"}
running tests.test_resize_redraw.InteractionTest.test_typing_lands_in_the_window_after_a_resize
passed tests.test_resize_redraw.InteractionTest.test_typing_lands_in_the_window_after_a_resize (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000895, "status": "passed", "test": "tests.test_resize_redraw.InteractionTest.test_typing_lands_in_the_window_after_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_narrower_window_is_laid_out_for_its_width", "type": "test_start"}
running tests.test_resize_redraw.NewSizeTest.test_a_narrower_window_is_laid_out_for_its_width
passed tests.test_resize_redraw.NewSizeTest.test_a_narrower_window_is_laid_out_for_its_width (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001053, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_narrower_window_is_laid_out_for_its_width", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_clears_what_a_previous_layout_left_below_the_window", "type": "test_start"}
running tests.test_resize_redraw.NewSizeTest.test_a_resize_clears_what_a_previous_layout_left_below_the_window
passed tests.test_resize_redraw.NewSizeTest.test_a_resize_clears_what_a_previous_layout_left_below_the_window (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001056, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_clears_what_a_previous_layout_left_below_the_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_draws_the_window_again_even_when_its_text_is_the_same", "type": "test_start"}
running tests.test_resize_redraw.NewSizeTest.test_a_resize_draws_the_window_again_even_when_its_text_is_the_same
passed tests.test_resize_redraw.NewSizeTest.test_a_resize_draws_the_window_again_even_when_its_text_is_the_same (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001182, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_draws_the_window_again_even_when_its_text_is_the_same", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_while_an_answer_arrives_writes_no_row_twice", "type": "test_start"}
running tests.test_resize_redraw.NewSizeTest.test_a_resize_while_an_answer_arrives_writes_no_row_twice
passed tests.test_resize_redraw.NewSizeTest.test_a_resize_while_an_answer_arrives_writes_no_row_twice (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001633, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_while_an_answer_arrives_writes_no_row_twice", "type": "test_finish"}
running tests.test_resize_redraw.NewSizeTest.test_a_resize_while_waiting_for_input_keeps_the_window_usable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_while_waiting_for_input_keeps_the_window_usable", "type": "test_start"}
passed tests.test_resize_redraw.NewSizeTest.test_a_resize_while_waiting_for_input_keeps_the_window_usable (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001924, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_resize_while_waiting_for_input_keeps_the_window_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_is_laid_out_for_its_height", "type": "test_start"}
running tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_is_laid_out_for_its_height
passed tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_is_laid_out_for_its_height (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001026, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_is_laid_out_for_its_height", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_lays_out_an_answer_that_is_still_arriving", "type": "test_start"}
running tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_lays_out_an_answer_that_is_still_arriving
passed tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_lays_out_an_answer_that_is_still_arriving (0.001s)
running tests.test_resize_redraw.NewSizeTest.test_a_taller_window_is_laid_out_for_its_height
FORGEL_TEST_EVENT {"duration": 0.00125, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_shorter_window_lays_out_an_answer_that_is_still_arriving", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_taller_window_is_laid_out_for_its_height", "type": "test_start"}
passed tests.test_resize_redraw.NewSizeTest.test_a_taller_window_is_laid_out_for_its_height (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001191, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_taller_window_is_laid_out_for_its_height", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NewSizeTest.test_a_wider_window_is_laid_out_for_its_width", "type": "test_start"}
running tests.test_resize_redraw.NewSizeTest.test_a_wider_window_is_laid_out_for_its_width
passed tests.test_resize_redraw.NewSizeTest.test_a_wider_window_is_laid_out_for_its_width (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001154, "status": "passed", "test": "tests.test_resize_redraw.NewSizeTest.test_a_wider_window_is_laid_out_for_its_width", "type": "test_finish"}
running tests.test_resize_redraw.NoResidueTest.test_no_row_of_the_previous_layout_survives_a_resize
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NoResidueTest.test_no_row_of_the_previous_layout_survives_a_resize", "type": "test_start"}
passed tests.test_resize_redraw.NoResidueTest.test_no_row_of_the_previous_layout_survives_a_resize (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001038, "status": "passed", "test": "tests.test_resize_redraw.NoResidueTest.test_no_row_of_the_previous_layout_survives_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NoResidueTest.test_the_bottom_of_the_screen_holds_the_closing_border_and_the_block", "type": "test_start"}
running tests.test_resize_redraw.NoResidueTest.test_the_bottom_of_the_screen_holds_the_closing_border_and_the_block
passed tests.test_resize_redraw.NoResidueTest.test_the_bottom_of_the_screen_holds_the_closing_border_and_the_block (0.004s)
running tests.test_resize_redraw.NoResidueTest.test_the_caret_rests_inside_the_input_window
FORGEL_TEST_EVENT {"duration": 0.003505, "status": "passed", "test": "tests.test_resize_redraw.NoResidueTest.test_the_bottom_of_the_screen_holds_the_closing_border_and_the_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.NoResidueTest.test_the_caret_rests_inside_the_input_window", "type": "test_start"}
passed tests.test_resize_redraw.NoResidueTest.test_the_caret_rests_inside_the_input_window (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001976, "status": "passed", "test": "tests.test_resize_redraw.NoResidueTest.test_the_caret_rests_inside_the_input_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.PresentationTest.test_a_screen_with_no_project_still_says_so_after_a_resize", "type": "test_start"}
running tests.test_resize_redraw.PresentationTest.test_a_screen_with_no_project_still_says_so_after_a_resize
passed tests.test_resize_redraw.PresentationTest.test_a_screen_with_no_project_still_says_so_after_a_resize (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000525, "status": "passed", "test": "tests.test_resize_redraw.PresentationTest.test_a_screen_with_no_project_still_says_so_after_a_resize", "type": "test_finish"}
running tests.test_resize_redraw.PresentationTest.test_the_completed_and_queued_counts_survive_a_resize
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.PresentationTest.test_the_completed_and_queued_counts_survive_a_resize", "type": "test_start"}
passed tests.test_resize_redraw.PresentationTest.test_the_completed_and_queued_counts_survive_a_resize (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000909, "status": "passed", "test": "tests.test_resize_redraw.PresentationTest.test_the_completed_and_queued_counts_survive_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.PresentationTest.test_the_regions_keep_their_colours_and_the_window_its_border", "type": "test_start"}
running tests.test_resize_redraw.PresentationTest.test_the_regions_keep_their_colours_and_the_window_its_border
passed tests.test_resize_redraw.PresentationTest.test_the_regions_keep_their_colours_and_the_window_its_border (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001886, "status": "passed", "test": "tests.test_resize_redraw.PresentationTest.test_the_regions_keep_their_colours_and_the_window_its_border", "type": "test_finish"}
running tests.test_resize_redraw.PresentationTest.test_the_startup_identity_is_shown_once_and_intact
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.PresentationTest.test_the_startup_identity_is_shown_once_and_intact", "type": "test_start"}
passed tests.test_resize_redraw.PresentationTest.test_the_startup_identity_is_shown_once_and_intact (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001747, "status": "passed", "test": "tests.test_resize_redraw.PresentationTest.test_the_startup_identity_is_shown_once_and_intact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.PresentationTest.test_the_working_state_section_stays_within_two_rows", "type": "test_start"}
running tests.test_resize_redraw.PresentationTest.test_the_working_state_section_stays_within_two_rows
passed tests.test_resize_redraw.PresentationTest.test_the_working_state_section_stays_within_two_rows (0.002s)
running tests.test_resize_redraw.PresentationTest.test_typed_text_and_its_caret_survive_a_resize
FORGEL_TEST_EVENT {"duration": 0.00153, "status": "passed", "test": "tests.test_resize_redraw.PresentationTest.test_the_working_state_section_stays_within_two_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.PresentationTest.test_typed_text_and_its_caret_survive_a_resize", "type": "test_start"}
passed tests.test_resize_redraw.PresentationTest.test_typed_text_and_its_caret_survive_a_resize (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002706, "status": "passed", "test": "tests.test_resize_redraw.PresentationTest.test_typed_text_and_its_caret_survive_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.RealWindowSizeTest.test_narrow_and_short_windows_keep_one_complete_frame", "type": "test_start"}
running tests.test_resize_redraw.RealWindowSizeTest.test_narrow_and_short_windows_keep_one_complete_frame
passed tests.test_resize_redraw.RealWindowSizeTest.test_narrow_and_short_windows_keep_one_complete_frame (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009595, "status": "passed", "test": "tests.test_resize_redraw.RealWindowSizeTest.test_narrow_and_short_windows_keep_one_complete_frame", "type": "test_finish"}
running tests.test_resize_redraw.RealWindowSizeTest.test_the_real_terminal_size_is_not_raised_to_a_minimum
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.RealWindowSizeTest.test_the_real_terminal_size_is_not_raised_to_a_minimum", "type": "test_start"}
passed tests.test_resize_redraw.RealWindowSizeTest.test_the_real_terminal_size_is_not_raised_to_a_minimum (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002959, "status": "passed", "test": "tests.test_resize_redraw.RealWindowSizeTest.test_the_real_terminal_size_is_not_raised_to_a_minimum", "type": "test_finish"}
running tests.test_resize_redraw.RepeatedResizesTest.test_a_long_series_of_resizes_leaves_one_correct_screen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.RepeatedResizesTest.test_a_long_series_of_resizes_leaves_one_correct_screen", "type": "test_start"}
passed tests.test_resize_redraw.RepeatedResizesTest.test_a_long_series_of_resizes_leaves_one_correct_screen (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003126, "status": "passed", "test": "tests.test_resize_redraw.RepeatedResizesTest.test_a_long_series_of_resizes_leaves_one_correct_screen", "type": "test_finish"}
running tests.test_resize_redraw.RepeatedResizesTest.test_a_resize_writes_no_finished_row_of_the_dialogue_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.RepeatedResizesTest.test_a_resize_writes_no_finished_row_of_the_dialogue_again", "type": "test_start"}
passed tests.test_resize_redraw.RepeatedResizesTest.test_a_resize_writes_no_finished_row_of_the_dialogue_again (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001016, "status": "passed", "test": "tests.test_resize_redraw.RepeatedResizesTest.test_a_resize_writes_no_finished_row_of_the_dialogue_again", "type": "test_finish"}
running tests.test_resize_redraw.RepeatedResizesTest.test_the_earlier_dialogue_stays_in_the_scrollback
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.RepeatedResizesTest.test_the_earlier_dialogue_stays_in_the_scrollback", "type": "test_start"}
passed tests.test_resize_redraw.RepeatedResizesTest.test_the_earlier_dialogue_stays_in_the_scrollback (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001401, "status": "passed", "test": "tests.test_resize_redraw.RepeatedResizesTest.test_the_earlier_dialogue_stays_in_the_scrollback", "type": "test_finish"}
running tests.test_resize_redraw.SessionResizeTest.test_a_narrow_window_keeps_the_input_usable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_a_narrow_window_keeps_the_input_usable", "type": "test_start"}
passed tests.test_resize_redraw.SessionResizeTest.test_a_narrow_window_keeps_the_input_usable (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006949, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_a_narrow_window_keeps_the_input_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_a_resize_writes_no_finished_row_of_the_dialogue", "type": "test_start"}
running tests.test_resize_redraw.SessionResizeTest.test_a_resize_writes_no_finished_row_of_the_dialogue
passed tests.test_resize_redraw.SessionResizeTest.test_a_resize_writes_no_finished_row_of_the_dialogue (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003511, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_a_resize_writes_no_finished_row_of_the_dialogue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_an_answer_that_arrives_across_a_resize_continues_in_the_journal", "type": "test_start"}
running tests.test_resize_redraw.SessionResizeTest.test_an_answer_that_arrives_across_a_resize_continues_in_the_journal
passed tests.test_resize_redraw.SessionResizeTest.test_an_answer_that_arrives_across_a_resize_continues_in_the_journal (0.003s)
running tests.test_resize_redraw.SessionResizeTest.test_enter_after_a_resize_sends_the_typed_text
FORGEL_TEST_EVENT {"duration": 0.002966, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_an_answer_that_arrives_across_a_resize_continues_in_the_journal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_enter_after_a_resize_sends_the_typed_text", "type": "test_start"}
passed tests.test_resize_redraw.SessionResizeTest.test_enter_after_a_resize_sends_the_typed_text (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003903, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_enter_after_a_resize_sends_the_typed_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_scrolling_and_redrawing_after_a_resize_write_nothing", "type": "test_start"}
running tests.test_resize_redraw.SessionResizeTest.test_scrolling_and_redrawing_after_a_resize_write_nothing
passed tests.test_resize_redraw.SessionResizeTest.test_scrolling_and_redrawing_after_a_resize_write_nothing (0.002s)
running tests.test_resize_redraw.SessionResizeTest.test_the_arrows_still_move_the_caret_inside_the_window
FORGEL_TEST_EVENT {"duration": 0.00186, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_scrolling_and_redrawing_after_a_resize_write_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_the_arrows_still_move_the_caret_inside_the_window", "type": "test_start"}
passed tests.test_resize_redraw.SessionResizeTest.test_the_arrows_still_move_the_caret_inside_the_window (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018275, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_the_arrows_still_move_the_caret_inside_the_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_typed_text_is_kept_and_unsent_across_a_resize", "type": "test_start"}
running tests.test_resize_redraw.SessionResizeTest.test_typed_text_is_kept_and_unsent_across_a_resize
passed tests.test_resize_redraw.SessionResizeTest.test_typed_text_is_kept_and_unsent_across_a_resize (0.005s)
FORGEL_TEST_EVENT {"duration": 0.00463, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_typed_text_is_kept_and_unsent_across_a_resize", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.SessionResizeTest.test_typing_after_a_resize_lands_in_the_window", "type": "test_start"}
running tests.test_resize_redraw.SessionResizeTest.test_typing_after_a_resize_lands_in_the_window
passed tests.test_resize_redraw.SessionResizeTest.test_typing_after_a_resize_lands_in_the_window (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002618, "status": "passed", "test": "tests.test_resize_redraw.SessionResizeTest.test_typing_after_a_resize_lands_in_the_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.TightWindowTest.test_a_narrow_window_keeps_the_window_inside_the_screen", "type": "test_start"}
running tests.test_resize_redraw.TightWindowTest.test_a_narrow_window_keeps_the_window_inside_the_screen
passed tests.test_resize_redraw.TightWindowTest.test_a_narrow_window_keeps_the_window_inside_the_screen (0.005s)
FORGEL_TEST_EVENT {"duration": 0.00539, "status": "passed", "test": "tests.test_resize_redraw.TightWindowTest.test_a_narrow_window_keeps_the_window_inside_the_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.TightWindowTest.test_a_screen_too_short_for_the_frame_keeps_the_live_part_inside", "type": "test_start"}
running tests.test_resize_redraw.TightWindowTest.test_a_screen_too_short_for_the_frame_keeps_the_live_part_inside
passed tests.test_resize_redraw.TightWindowTest.test_a_screen_too_short_for_the_frame_keeps_the_live_part_inside (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001778, "status": "passed", "test": "tests.test_resize_redraw.TightWindowTest.test_a_screen_too_short_for_the_frame_keeps_the_live_part_inside", "type": "test_finish"}
running tests.test_resize_redraw.TightWindowTest.test_a_short_window_keeps_the_live_part_inside_the_screen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.TightWindowTest.test_a_short_window_keeps_the_live_part_inside_the_screen", "type": "test_start"}
passed tests.test_resize_redraw.TightWindowTest.test_a_short_window_keeps_the_live_part_inside_the_screen (0.003s)
FORGEL_TEST_EVENT {"duration": 0.00349, "status": "passed", "test": "tests.test_resize_redraw.TightWindowTest.test_a_short_window_keeps_the_live_part_inside_the_screen", "type": "test_finish"}
running tests.test_resize_redraw.TightWindowTest.test_a_window_too_narrow_for_the_prompt_keeps_its_border_and_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.TightWindowTest.test_a_window_too_narrow_for_the_prompt_keeps_its_border_and_text", "type": "test_start"}
passed tests.test_resize_redraw.TightWindowTest.test_a_window_too_narrow_for_the_prompt_keeps_its_border_and_text (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001454, "status": "passed", "test": "tests.test_resize_redraw.TightWindowTest.test_a_window_too_narrow_for_the_prompt_keeps_its_border_and_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.TightWindowTest.test_resizing_between_narrow_and_wide_sizes_settles_cleanly", "type": "test_start"}
running tests.test_resize_redraw.TightWindowTest.test_resizing_between_narrow_and_wide_sizes_settles_cleanly
passed tests.test_resize_redraw.TightWindowTest.test_resizing_between_narrow_and_wide_sizes_settles_cleanly (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002416, "status": "passed", "test": "tests.test_resize_redraw.TightWindowTest.test_resizing_between_narrow_and_wide_sizes_settles_cleanly", "type": "test_finish"}
running tests.test_resize_redraw.TightWindowTest.test_the_shortest_screen_that_holds_the_frame_keeps_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resize_redraw.TightWindowTest.test_the_shortest_screen_that_holds_the_frame_keeps_it", "type": "test_start"}
passed tests.test_resize_redraw.TightWindowTest.test_the_shortest_screen_that_holds_the_frame_keeps_it (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001068, "status": "passed", "test": "tests.test_resize_redraw.TightWindowTest.test_the_shortest_screen_that_holds_the_frame_keeps_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.AnswerRenderingTest.test_a_diff_and_a_marked_up_answer_are_still_drawn_as_such", "type": "test_start"}
running tests.test_work_section.AnswerRenderingTest.test_a_diff_and_a_marked_up_answer_are_still_drawn_as_such
passed tests.test_work_section.AnswerRenderingTest.test_a_diff_and_a_marked_up_answer_are_still_drawn_as_such (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00081, "status": "passed", "test": "tests.test_work_section.AnswerRenderingTest.test_a_diff_and_a_marked_up_answer_are_still_drawn_as_such", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.AnswerRenderingTest.test_an_unchanged_section_and_input_are_not_drawn_again", "type": "test_start"}
running tests.test_work_section.AnswerRenderingTest.test_an_unchanged_section_and_input_are_not_drawn_again
passed tests.test_work_section.AnswerRenderingTest.test_an_unchanged_section_and_input_are_not_drawn_again (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000431, "status": "passed", "test": "tests.test_work_section.AnswerRenderingTest.test_an_unchanged_section_and_input_are_not_drawn_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_start"}
running tests.test_work_section.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing
passed tests.test_work_section.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing (0.072s)
FORGEL_TEST_EVENT {"duration": 0.072052, "status": "passed", "test": "tests.test_work_section.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_finish"}
running tests.test_work_section.MovingWorkTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.MovingWorkTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_start"}
passed tests.test_work_section.MovingWorkTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing (0.063s)
FORGEL_TEST_EVENT {"duration": 0.063407, "status": "passed", "test": "tests.test_work_section.MovingWorkTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.MovingWorkTest.test_typing_leaves_the_section_and_the_journal_as_they_were", "type": "test_start"}
running tests.test_work_section.MovingWorkTest.test_typing_leaves_the_section_and_the_journal_as_they_were
passed tests.test_work_section.MovingWorkTest.test_typing_leaves_the_section_and_the_journal_as_they_were (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059769, "status": "passed", "test": "tests.test_work_section.MovingWorkTest.test_typing_leaves_the_section_and_the_journal_as_they_were", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.MovingWorkTest.test_work_that_moves_changes_the_same_rows_in_place", "type": "test_start"}
running tests.test_work_section.MovingWorkTest.test_work_that_moves_changes_the_same_rows_in_place
FORGEL_TEST_EVENT {"duration": 0.068223, "status": "passed", "test": "tests.test_work_section.MovingWorkTest.test_work_that_moves_changes_the_same_rows_in_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_a_listing_built_from_the_projects_it_holds_names_each_one", "type": "test_start"}
passed tests.test_work_section.MovingWorkTest.test_work_that_moves_changes_the_same_rows_in_place (0.068s)
running tests.test_work_section.OpeningScreenTest.test_a_listing_built_from_the_projects_it_holds_names_each_one
passed tests.test_work_section.OpeningScreenTest.test_a_listing_built_from_the_projects_it_holds_names_each_one (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054266, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_a_listing_built_from_the_projects_it_holds_names_each_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_a_long_history_takes_the_same_room_as_a_short_one", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_a_long_history_takes_the_same_room_as_a_short_one
passed tests.test_work_section.OpeningScreenTest.test_a_long_history_takes_the_same_room_as_a_short_one (0.072s)
FORGEL_TEST_EVENT {"duration": 0.072406, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_a_long_history_takes_the_same_room_as_a_short_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_entry_keeps_its_state_current", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_entry_keeps_its_state_current
passed tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_entry_keeps_its_state_current (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053649, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_entry_keeps_its_state_current", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_with_indented_entries_keeps_both_identities", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_with_indented_entries_keeps_both_identities
passed tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_with_indented_entries_keeps_both_identities (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053876, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_a_one_line_listing_with_indented_entries_keeps_both_identities", "type": "test_finish"}
running tests.test_work_section.OpeningScreenTest.test_a_project_without_a_task_shows_its_own_empty_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_a_project_without_a_task_shows_its_own_empty_state", "type": "test_start"}
passed tests.test_work_section.OpeningScreenTest.test_a_project_without_a_task_shows_its_own_empty_state (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059329, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_a_project_without_a_task_shows_its_own_empty_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_a_shorter_state_replaces_the_longer_wording_it_moved_past", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_a_shorter_state_replaces_the_longer_wording_it_moved_past
passed tests.test_work_section.OpeningScreenTest.test_a_shorter_state_replaces_the_longer_wording_it_moved_past (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053613, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_a_shorter_state_replaces_the_longer_wording_it_moved_past", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_one_completed_task_and_an_empty_queue_show_no_zero", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_one_completed_task_and_an_empty_queue_show_no_zero
passed tests.test_work_section.OpeningScreenTest.test_one_completed_task_and_an_empty_queue_show_no_zero (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059699, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_one_completed_task_and_an_empty_queue_show_no_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_only_the_selected_projects_tasks_are_shown", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_only_the_selected_projects_tasks_are_shown
passed tests.test_work_section.OpeningScreenTest.test_only_the_selected_projects_tasks_are_shown (0.062s)
FORGEL_TEST_EVENT {"duration": 0.061874, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_only_the_selected_projects_tasks_are_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_switching_the_project_shows_the_new_projects_work", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_switching_the_project_shows_the_new_projects_work
passed tests.test_work_section.OpeningScreenTest.test_switching_the_project_shows_the_new_projects_work (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067232, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_switching_the_project_shows_the_new_projects_work", "type": "test_finish"}
running tests.test_work_section.OpeningScreenTest.test_the_daemon_listing_stays_beside_each_projects_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_daemon_listing_stays_beside_each_projects_work", "type": "test_start"}
passed tests.test_work_section.OpeningScreenTest.test_the_daemon_listing_stays_beside_each_projects_work (0.082s)
FORGEL_TEST_EVENT {"duration": 0.081626, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_daemon_listing_stays_beside_each_projects_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_first_screen_is_drawn_before_the_engine_is_asked_for_a_daemon", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_the_first_screen_is_drawn_before_the_engine_is_asked_for_a_daemon
passed tests.test_work_section.OpeningScreenTest.test_the_first_screen_is_drawn_before_the_engine_is_asked_for_a_daemon (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063629, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_first_screen_is_drawn_before_the_engine_is_asked_for_a_daemon", "type": "test_finish"}
running tests.test_work_section.OpeningScreenTest.test_the_first_screen_names_the_work_in_two_rows_and_no_history
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_first_screen_names_the_work_in_two_rows_and_no_history", "type": "test_start"}
passed tests.test_work_section.OpeningScreenTest.test_the_first_screen_names_the_work_in_two_rows_and_no_history (0.060s)
FORGEL_TEST_EVENT {"duration": 0.060327, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_first_screen_names_the_work_in_two_rows_and_no_history", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_listing_keeps_each_projects_state_current_and_stays", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_the_listing_keeps_each_projects_state_current_and_stays
passed tests.test_work_section.OpeningScreenTest.test_the_listing_keeps_each_projects_state_current_and_stays (0.085s)
FORGEL_TEST_EVENT {"duration": 0.084718, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_listing_keeps_each_projects_state_current_and_stays", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_section_is_masked_before_it_is_kept", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_the_section_is_masked_before_it_is_kept
passed tests.test_work_section.OpeningScreenTest.test_the_section_is_masked_before_it_is_kept (0.062s)
FORGEL_TEST_EVENT {"duration": 0.061539, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_section_is_masked_before_it_is_kept", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_selected_project_is_shown_before_its_state_arrives", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_the_selected_project_is_shown_before_its_state_arrives
passed tests.test_work_section.OpeningScreenTest.test_the_selected_project_is_shown_before_its_state_arrives (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055167, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_selected_project_is_shown_before_its_state_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_the_work_area_keeps_two_rows_before_the_state_arrives", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_the_work_area_keeps_two_rows_before_the_state_arrives
passed tests.test_work_section.OpeningScreenTest.test_the_work_area_keeps_two_rows_before_the_state_arrives (0.062s)
FORGEL_TEST_EVENT {"duration": 0.061697, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_the_work_area_keeps_two_rows_before_the_state_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_with_no_project_selected_the_section_shows_the_daemons_work", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_with_no_project_selected_the_section_shows_the_daemons_work
passed tests.test_work_section.OpeningScreenTest.test_with_no_project_selected_the_section_shows_the_daemons_work (0.063s)
FORGEL_TEST_EVENT {"duration": 0.063066, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_with_no_project_selected_the_section_shows_the_daemons_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.OpeningScreenTest.test_work_wording_stays_out_of_the_listing_block", "type": "test_start"}
running tests.test_work_section.OpeningScreenTest.test_work_wording_stays_out_of_the_listing_block
passed tests.test_work_section.OpeningScreenTest.test_work_wording_stays_out_of_the_listing_block (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052558, "status": "passed", "test": "tests.test_work_section.OpeningScreenTest.test_work_wording_stays_out_of_the_listing_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_a_line_longer_than_the_display_is_shortened_to_it", "type": "test_start"}
running tests.test_work_section.SectionShapeTest.test_a_line_longer_than_the_display_is_shortened_to_it
passed tests.test_work_section.SectionShapeTest.test_a_line_longer_than_the_display_is_shortened_to_it (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000188, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_a_line_longer_than_the_display_is_shortened_to_it", "type": "test_finish"}
running tests.test_work_section.SectionShapeTest.test_a_long_completed_history_offers_only_its_last_entry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_a_long_completed_history_offers_only_its_last_entry", "type": "test_start"}
passed tests.test_work_section.SectionShapeTest.test_a_long_completed_history_offers_only_its_last_entry (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00023, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_a_long_completed_history_offers_only_its_last_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_a_project_in_flight_names_the_three_entries_with_their_counts", "type": "test_start"}
running tests.test_work_section.SectionShapeTest.test_a_project_in_flight_names_the_three_entries_with_their_counts
passed tests.test_work_section.SectionShapeTest.test_a_project_in_flight_names_the_three_entries_with_their_counts (0.000s)
FORGEL_TEST_EVENT {"duration": 7.1e-05, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_a_project_in_flight_names_the_three_entries_with_their_counts", "type": "test_finish"}
running tests.test_work_section.SectionShapeTest.test_a_project_with_nothing_to_name_states_that_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_a_project_with_nothing_to_name_states_that_state", "type": "test_start"}
passed tests.test_work_section.SectionShapeTest.test_a_project_with_nothing_to_name_states_that_state (0.000s)
running tests.test_work_section.SectionShapeTest.test_a_task_that_is_neither_working_nor_done_nor_queued_is_not_named
FORGEL_TEST_EVENT {"duration": 4.3e-05, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_a_project_with_nothing_to_name_states_that_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_a_task_that_is_neither_working_nor_done_nor_queued_is_not_named", "type": "test_start"}
passed tests.test_work_section.SectionShapeTest.test_a_task_that_is_neither_working_nor_done_nor_queued_is_not_named (0.000s)
running tests.test_work_section.SectionShapeTest.test_an_empty_queue_leaves_out_the_queued_part_and_shows_no_zero
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_a_task_that_is_neither_working_nor_done_nor_queued_is_not_named", "type": "test_finish"}
passed tests.test_work_section.SectionShapeTest.test_an_empty_queue_leaves_out_the_queued_part_and_shows_no_zero (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_an_empty_queue_leaves_out_the_queued_part_and_shows_no_zero", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5e-05, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_an_empty_queue_leaves_out_the_queued_part_and_shows_no_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_nothing_completed_leaves_out_the_completed_part", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.8e-05, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_nothing_completed_leaves_out_the_completed_part", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_the_section_never_takes_more_than_two_rows", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.1e-05, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_the_section_never_takes_more_than_two_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.8e-05, "status": "passed", "test": "tests.test_work_section.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_finish"}
running tests.test_work_section.SectionShapeTest.test_nothing_completed_leaves_out_the_completed_part
passed tests.test_work_section.SectionShapeTest.test_nothing_completed_leaves_out_the_completed_part (0.000s)
running tests.test_work_section.SectionShapeTest.test_the_section_never_takes_more_than_two_rows
passed tests.test_work_section.SectionShapeTest.test_the_section_never_takes_more_than_two_rows (0.000s)
running tests.test_work_section.SectionShapeTest.test_the_section_speaks_the_owners_language
passed tests.test_work_section.SectionShapeTest.test_the_section_speaks_the_owners_language (0.000s)
running tests.test_work_section.UnfilteredWorkAreaTest.test_every_project_block_is_rendered_whole_at_gate_size
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_every_project_block_is_rendered_whole_at_gate_size", "type": "test_start"}
passed tests.test_work_section.UnfilteredWorkAreaTest.test_every_project_block_is_rendered_whole_at_gate_size (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000723, "status": "passed", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_every_project_block_is_rendered_whole_at_gate_size", "type": "test_finish"}
running tests.test_work_section.UnfilteredWorkAreaTest.test_the_input_window_stays_whole_when_the_display_is_short
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_input_window_stays_whole_when_the_display_is_short", "type": "test_start"}
passed tests.test_work_section.UnfilteredWorkAreaTest.test_the_input_window_stays_whole_when_the_display_is_short (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000178, "status": "passed", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_input_window_stays_whole_when_the_display_is_short", "type": "test_finish"}
running tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_closed_by_a_frame_corner
passed tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_closed_by_a_frame_corner (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_closed_by_a_frame_corner", "type": "test_start"}
running tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_drawn_above_the_work_rows_and_the_input_window
FORGEL_TEST_EVENT {"duration": 3.9e-05, "status": "passed", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_closed_by_a_frame_corner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_drawn_above_the_work_rows_and_the_input_window", "type": "test_start"}
passed tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_drawn_above_the_work_rows_and_the_input_window (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000174, "status": "passed", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_is_drawn_above_the_work_rows_and_the_input_window", "type": "test_finish"}
running tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_reads_as_its_own_block_above_the_work_rows
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_reads_as_its_own_block_above_the_work_rows", "type": "test_start"}
passed tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_reads_as_its_own_block_above_the_work_rows (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000611, "status": "passed", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_list_reads_as_its_own_block_above_the_work_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_rendered_section_keeps_its_first_rows_when_room_is_tight", "type": "test_start"}
running tests.test_work_section.UnfilteredWorkAreaTest.test_the_rendered_section_keeps_its_first_rows_when_room_is_tight
passed tests.test_work_section.UnfilteredWorkAreaTest.test_the_rendered_section_keeps_its_first_rows_when_room_is_tight (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000496, "status": "passed", "test": "tests.test_work_section.UnfilteredWorkAreaTest.test_the_rendered_section_keeps_its_first_rows_when_room_is_tight", "type": "test_finish"}
running tests.test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged", "type": "test_start"}
passed tests.test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged (2.471s)
FORGEL_TEST_EVENT {"duration": 2.470774, "status": "passed", "test": "tests.test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged", "type": "test_finish"}
running tests.test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs", "type": "test_start"}
passed tests.test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs (2.487s)
FORGEL_TEST_EVENT {"duration": 2.487036, "status": "passed", "test": "tests.test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs", "type": "test_finish"}
running tests.test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing", "type": "test_start"}
passed tests.test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing (2.480s)
FORGEL_TEST_EVENT {"duration": 2.480454, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown
passed tests.test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown (1.281s)
FORGEL_TEST_EVENT {"duration": 1.280614, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves
passed tests.test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves (2.489s)
FORGEL_TEST_EVENT {"duration": 2.489358, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves", "type": "test_finish"}
running tests.test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives", "type": "test_start"}
passed tests.test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives (2.486s)
FORGEL_TEST_EVENT {"duration": 2.485848, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it
passed tests.test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it (2.483s)
FORGEL_TEST_EVENT {"duration": 2.483115, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it", "type": "test_finish"}
running tests.test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work", "type": "test_start"}
passed tests.test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work (2.486s)
FORGEL_TEST_EVENT {"duration": 2.485664, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached
passed tests.test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached (2.485s)
FORGEL_TEST_EVENT {"duration": 2.484774, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached", "type": "test_finish"}
running tests.test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached", "type": "test_start"}
passed tests.test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached (0.000s)
FORGEL_TEST_EVENT {"duration": 7e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display", "type": "test_start"}
running tests.test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display
passed tests.test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0001, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own", "type": "test_start"}
running tests.test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own
passed tests.test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own (0.000s)
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached", "type": "test_start"}
running tests.test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached
FORGEL_TEST_EVENT {"duration": 4.2e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated", "type": "test_start"}
passed tests.test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached (0.000s)
running tests.test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated
passed tests.test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated (0.000s)
FORGEL_TEST_EVENT {"duration": 6.3e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it", "type": "test_start"}
running tests.test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it
passed tests.test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it (0.000s)
FORGEL_TEST_EVENT {"duration": 6e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_start"}
running tests.test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language
passed tests.test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000103, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work", "type": "test_start"}
running tests.test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it", "type": "test_start"}
passed tests.test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work (0.000s)
running tests.test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it
passed tests.test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it (2.501s)
FORGEL_TEST_EVENT {"duration": 2.500743, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome", "type": "test_start"}
running tests.test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome
passed tests.test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome (3.702s)
FORGEL_TEST_EVENT {"duration": 3.701863, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed", "type": "test_start"}
running tests.test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed
passed tests.test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed (1.284s)
FORGEL_TEST_EVENT {"duration": 1.28389, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted", "type": "test_start"}
running tests.test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted
passed tests.test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted (23.160s)
FORGEL_TEST_EVENT {"duration": 23.160061, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted", "type": "test_finish"}
running tests.test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back", "type": "test_start"}
passed tests.test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000495, "status": "passed", "test": "tests.test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back", "type": "test_finish"}
running tests.test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are", "type": "test_start"}
passed tests.test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are (2.478s)
FORGEL_TEST_EVENT {"duration": 2.477537, "status": "passed", "test": "tests.test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_start"}
running tests.test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing
passed tests.test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing (2.484s)
FORGEL_TEST_EVENT {"duration": 2.484064, "status": "passed", "test": "tests.test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_finish"}
running tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it", "type": "test_start"}
passed tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it (0.086s)
FORGEL_TEST_EVENT {"duration": 0.085566, "status": "passed", "test": "tests.test_live_activity.ActivityCoexistsTest.test_activity_arrives_while_a_question_waits_and_keeps_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean", "type": "test_start"}
running tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean
passed tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean (0.275s)
FORGEL_TEST_EVENT {"duration": 0.274873, "status": "passed", "test": "tests.test_live_activity.ActivityCoexistsTest.test_resize_while_activity_is_shown_leaves_the_screen_clean", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity", "type": "test_start"}
running tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity
passed tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity (0.089s)
FORGEL_TEST_EVENT {"duration": 0.089462, "status": "passed", "test": "tests.test_live_activity.ActivityCoexistsTest.test_typed_text_is_preserved_and_not_submitted_by_activity", "type": "test_finish"}
running tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry", "type": "test_start"}
passed tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry (0.102s)
FORGEL_TEST_EVENT {"duration": 0.101741, "status": "passed", "test": "tests.test_live_activity.IdleActivityTest.test_a_same_report_repeated_adds_no_entry", "type": "test_finish"}
running tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing", "type": "test_start"}
passed tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing (2.903s)
FORGEL_TEST_EVENT {"duration": 2.902792, "status": "passed", "test": "tests.test_live_activity.IdleActivityTest.test_activity_arrives_while_the_owner_is_idle_without_typing", "type": "test_finish"}
running tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay", "type": "test_start"}
passed tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay (2.508s)
FORGEL_TEST_EVENT {"duration": 2.507537, "status": "passed", "test": "tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay", "type": "test_finish"}
running tests.test_in_flight_indicator.CoexistenceTest.test_resize_while_the_indicator_is_shown_leaves_the_screen_clean
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.CoexistenceTest.test_resize_while_the_indicator_is_shown_leaves_the_screen_clean", "type": "test_start"}
passed tests.test_in_flight_indicator.CoexistenceTest.test_resize_while_the_indicator_is_shown_leaves_the_screen_clean (1.703s)
FORGEL_TEST_EVENT {"duration": 1.702789, "status": "passed", "test": "tests.test_in_flight_indicator.CoexistenceTest.test_resize_while_the_indicator_is_shown_leaves_the_screen_clean", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.CoexistenceTest.test_typing_and_submitting_while_the_indicator_is_shown", "type": "test_start"}
running tests.test_in_flight_indicator.CoexistenceTest.test_typing_and_submitting_while_the_indicator_is_shown
passed tests.test_in_flight_indicator.CoexistenceTest.test_typing_and_submitting_while_the_indicator_is_shown (4.104s)
FORGEL_TEST_EVENT {"duration": 4.103789, "status": "passed", "test": "tests.test_in_flight_indicator.CoexistenceTest.test_typing_and_submitting_while_the_indicator_is_shown", "type": "test_finish"}
running tests.test_in_flight_indicator.InPlaceTest.test_burst_updates_rewrite_only_the_indicator_row
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.InPlaceTest.test_burst_updates_rewrite_only_the_indicator_row", "type": "test_start"}
passed tests.test_in_flight_indicator.InPlaceTest.test_burst_updates_rewrite_only_the_indicator_row (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004989, "status": "passed", "test": "tests.test_in_flight_indicator.InPlaceTest.test_burst_updates_rewrite_only_the_indicator_row", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.LiveActionTest.test_a_burst_of_updates_leaves_one_indicator_with_the_newest_action", "type": "test_start"}
running tests.test_in_flight_indicator.LiveActionTest.test_a_burst_of_updates_leaves_one_indicator_with_the_newest_action
passed tests.test_in_flight_indicator.LiveActionTest.test_a_burst_of_updates_leaves_one_indicator_with_the_newest_action (0.482s)
FORGEL_TEST_EVENT {"duration": 0.482011, "status": "passed", "test": "tests.test_in_flight_indicator.LiveActionTest.test_a_burst_of_updates_leaves_one_indicator_with_the_newest_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.LiveActionTest.test_reported_actions_replace_each_other_in_place", "type": "test_start"}
running tests.test_in_flight_indicator.LiveActionTest.test_reported_actions_replace_each_other_in_place
passed tests.test_in_flight_indicator.LiveActionTest.test_reported_actions_replace_each_other_in_place (1.598s)
FORGEL_TEST_EVENT {"duration": 1.597696, "status": "passed", "test": "tests.test_in_flight_indicator.LiveActionTest.test_reported_actions_replace_each_other_in_place", "type": "test_finish"}
running tests.test_in_flight_indicator.PresenceTest.test_cancellation_removes_the_indicator
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.PresenceTest.test_cancellation_removes_the_indicator", "type": "test_start"}
passed tests.test_in_flight_indicator.PresenceTest.test_cancellation_removes_the_indicator (0.095s)
FORGEL_TEST_EVENT {"duration": 0.094629, "status": "passed", "test": "tests.test_in_flight_indicator.PresenceTest.test_cancellation_removes_the_indicator", "type": "test_finish"}
running tests.test_in_flight_indicator.PresenceTest.test_error_removes_the_indicator
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.PresenceTest.test_error_removes_the_indicator", "type": "test_start"}
passed tests.test_in_flight_indicator.PresenceTest.test_error_removes_the_indicator (0.693s)
running tests.test_in_flight_indicator.PresenceTest.test_indicator_appears_at_submission_persists_and_leaves
FORGEL_TEST_EVENT {"duration": 0.693413, "status": "passed", "test": "tests.test_in_flight_indicator.PresenceTest.test_error_removes_the_indicator", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_in_flight_indicator.PresenceTest.test_indicator_appears_at_submission_persists_and_leaves", "type": "test_start"}
passed tests.test_in_flight_indicator.PresenceTest.test_indicator_appears_at_submission_persists_and_leaves (1.084s)
FORGEL_TEST_EVENT {"duration": 1.084237, "status": "passed", "test": "tests.test_in_flight_indicator.PresenceTest.test_indicator_appears_at_submission_persists_and_leaves", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_long_line_is_accepted_whole_and_stays_in_view", "type": "test_start"}
running tests.test_prompt_echo.PromptEchoTest.test_a_long_line_is_accepted_whole_and_stays_in_view
passed tests.test_prompt_echo.PromptEchoTest.test_a_long_line_is_accepted_whole_and_stays_in_view (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005394, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_long_line_is_accepted_whole_and_stays_in_view", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_multi_line_paste_is_kept_whole_and_in_order", "type": "test_start"}
running tests.test_prompt_echo.PromptEchoTest.test_a_multi_line_paste_is_kept_whole_and_in_order
passed tests.test_prompt_echo.PromptEchoTest.test_a_multi_line_paste_is_kept_whole_and_in_order (0.003s)
running tests.test_prompt_echo.PromptEchoTest.test_a_running_answer_adds_only_what_the_work_reports
FORGEL_TEST_EVENT {"duration": 0.002996, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_multi_line_paste_is_kept_whole_and_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_running_answer_adds_only_what_the_work_reports", "type": "test_start"}
passed tests.test_prompt_echo.PromptEchoTest.test_a_running_answer_adds_only_what_the_work_reports (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002444, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_running_answer_adds_only_what_the_work_reports", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_state_read_that_finds_the_same_state_writes_nothing", "type": "test_start"}
running tests.test_prompt_echo.PromptEchoTest.test_a_state_read_that_finds_the_same_state_writes_nothing
passed tests.test_prompt_echo.PromptEchoTest.test_a_state_read_that_finds_the_same_state_writes_nothing (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002673, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_state_read_that_finds_the_same_state_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_typed_character_is_on_the_screen_at_the_keystroke", "type": "test_start"}
running tests.test_prompt_echo.PromptEchoTest.test_a_typed_character_is_on_the_screen_at_the_keystroke
passed tests.test_prompt_echo.PromptEchoTest.test_a_typed_character_is_on_the_screen_at_the_keystroke (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001914, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_a_typed_character_is_on_the_screen_at_the_keystroke", "type": "test_finish"}
running tests.test_prompt_echo.PromptEchoTest.test_characters_typed_in_quick_succession_keep_their_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_characters_typed_in_quick_succession_keep_their_order", "type": "test_start"}
passed tests.test_prompt_echo.PromptEchoTest.test_characters_typed_in_quick_succession_keep_their_order (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002467, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_characters_typed_in_quick_succession_keep_their_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_editing_keys_change_the_visible_input_at_once", "type": "test_start"}
running tests.test_prompt_echo.PromptEchoTest.test_editing_keys_change_the_visible_input_at_once
passed tests.test_prompt_echo.PromptEchoTest.test_editing_keys_change_the_visible_input_at_once (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004953, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_editing_keys_change_the_visible_input_at_once", "type": "test_finish"}
running tests.test_prompt_echo.PromptEchoTest.test_every_character_of_a_sentence_is_shown_as_it_is_pressed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_every_character_of_a_sentence_is_shown_as_it_is_pressed", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.003461, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_every_character_of_a_sentence_is_shown_as_it_is_pressed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_typing_does_not_copy_the_session_state_again", "type": "test_start"}
passed tests.test_prompt_echo.PromptEchoTest.test_every_character_of_a_sentence_is_shown_as_it_is_pressed (0.003s)
running tests.test_prompt_echo.PromptEchoTest.test_typing_does_not_copy_the_session_state_again
passed tests.test_prompt_echo.PromptEchoTest.test_typing_does_not_copy_the_session_state_again (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002384, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_typing_does_not_copy_the_session_state_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_typing_during_an_answer_is_shown_at_once", "type": "test_start"}
running tests.test_prompt_echo.PromptEchoTest.test_typing_during_an_answer_is_shown_at_once
passed tests.test_prompt_echo.PromptEchoTest.test_typing_during_an_answer_is_shown_at_once (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001628, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_typing_during_an_answer_is_shown_at_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.PromptEchoTest.test_typing_is_not_held_back_by_a_state_read", "type": "test_start"}
running tests.test_prompt_echo.PromptEchoTest.test_typing_is_not_held_back_by_a_state_read
passed tests.test_prompt_echo.PromptEchoTest.test_typing_is_not_held_back_by_a_state_read (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001686, "status": "passed", "test": "tests.test_prompt_echo.PromptEchoTest.test_typing_is_not_held_back_by_a_state_read", "type": "test_finish"}
running tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_failing_engine_states_the_failure_and_keeps_the_keyboard
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_failing_engine_states_the_failure_and_keeps_the_keyboard", "type": "test_start"}
passed tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_failing_engine_states_the_failure_and_keeps_the_keyboard (2.093s)
FORGEL_TEST_EVENT {"duration": 2.093264, "status": "passed", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_failing_engine_states_the_failure_and_keeps_the_keyboard", "type": "test_finish"}
running tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_sentence_typed_while_an_answer_arrives_is_sent_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_sentence_typed_while_an_answer_arrives_is_sent_whole", "type": "test_start"}
passed tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_sentence_typed_while_an_answer_arrives_is_sent_whole (4.094s)
FORGEL_TEST_EVENT {"duration": 4.094209, "status": "passed", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_a_sentence_typed_while_an_answer_arrives_is_sent_whole", "type": "test_finish"}
running tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_an_interrupted_answer_keeps_the_typed_input
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_an_interrupted_answer_keeps_the_typed_input", "type": "test_start"}
passed tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_an_interrupted_answer_keeps_the_typed_input (0.103s)
FORGEL_TEST_EVENT {"duration": 0.102782, "status": "passed", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_an_interrupted_answer_keeps_the_typed_input", "type": "test_finish"}
running tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_typing_appears_at_typing_speed_while_the_engine_is_slow
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_typing_appears_at_typing_speed_while_the_engine_is_slow", "type": "test_start"}
passed tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_typing_appears_at_typing_speed_while_the_engine_is_slow (8.109s)
FORGEL_TEST_EVENT {"duration": 8.108656, "status": "passed", "test": "tests.test_prompt_echo.TypingWhileTheEngineWorksTest.test_typing_appears_at_typing_speed_while_the_engine_is_slow", "type": "test_finish"}
running tests.test_startup_history.BoundedStartupTest.test_messages_and_work_after_startup_are_shown_in_full
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.BoundedStartupTest.test_messages_and_work_after_startup_are_shown_in_full", "type": "test_start"}
passed tests.test_startup_history.BoundedStartupTest.test_messages_and_work_after_startup_are_shown_in_full (0.012s)
running tests.test_startup_history.BoundedStartupTest.test_older_history_stays_reachable_and_stored_history_is_unchanged
FORGEL_TEST_EVENT {"duration": 0.01169, "status": "passed", "test": "tests.test_startup_history.BoundedStartupTest.test_messages_and_work_after_startup_are_shown_in_full", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.BoundedStartupTest.test_older_history_stays_reachable_and_stored_history_is_unchanged", "type": "test_start"}
passed tests.test_startup_history.BoundedStartupTest.test_older_history_stays_reachable_and_stored_history_is_unchanged (0.011s)
running tests.test_startup_history.BoundedStartupTest.test_several_window_sizes_keep_the_regions_visible_and_whole
FORGEL_TEST_EVENT {"duration": 0.010531, "status": "passed", "test": "tests.test_startup_history.BoundedStartupTest.test_older_history_stays_reachable_and_stored_history_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.BoundedStartupTest.test_several_window_sizes_keep_the_regions_visible_and_whole", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.073268, "status": "passed", "test": "tests.test_startup_history.BoundedStartupTest.test_several_window_sizes_keep_the_regions_visible_and_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.BoundedStartupTest.test_the_amount_shown_does_not_grow_with_the_stored_history", "type": "test_start"}
passed tests.test_startup_history.BoundedStartupTest.test_several_window_sizes_keep_the_regions_visible_and_whole (0.073s)
running tests.test_startup_history.BoundedStartupTest.test_the_amount_shown_does_not_grow_with_the_stored_history
passed tests.test_startup_history.BoundedStartupTest.test_the_amount_shown_does_not_grow_with_the_stored_history (0.071s)
running tests.test_startup_history.BoundedStartupTest.test_the_first_screen_shows_a_bounded_recent_portion
FORGEL_TEST_EVENT {"duration": 0.070531, "status": "passed", "test": "tests.test_startup_history.BoundedStartupTest.test_the_amount_shown_does_not_grow_with_the_stored_history", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.BoundedStartupTest.test_the_first_screen_shows_a_bounded_recent_portion", "type": "test_start"}
passed tests.test_startup_history.BoundedStartupTest.test_the_first_screen_shows_a_bounded_recent_portion (0.011s)
running tests.test_startup_history.BoundedStartupTest.test_the_opening_state_update_keeps_the_identity_on_screen
FORGEL_TEST_EVENT {"duration": 0.01064, "status": "passed", "test": "tests.test_startup_history.BoundedStartupTest.test_the_first_screen_shows_a_bounded_recent_portion", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.BoundedStartupTest.test_the_opening_state_update_keeps_the_identity_on_screen", "type": "test_start"}
passed tests.test_startup_history.BoundedStartupTest.test_the_opening_state_update_keeps_the_identity_on_screen (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009232, "status": "passed", "test": "tests.test_startup_history.BoundedStartupTest.test_the_opening_state_update_keeps_the_identity_on_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.RealTerminalStartupCase.test_a_short_narrow_window_keeps_the_regions_on_a_real_terminal", "type": "test_start"}
running tests.test_startup_history.RealTerminalStartupCase.test_a_short_narrow_window_keeps_the_regions_on_a_real_terminal
passed tests.test_startup_history.RealTerminalStartupCase.test_a_short_narrow_window_keeps_the_regions_on_a_real_terminal (1.171s)
FORGEL_TEST_EVENT {"duration": 1.170682, "status": "passed", "test": "tests.test_startup_history.RealTerminalStartupCase.test_a_short_narrow_window_keeps_the_regions_on_a_real_terminal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.RealTerminalStartupCase.test_long_history_opens_bounded_on_a_real_terminal", "type": "test_start"}
running tests.test_startup_history.RealTerminalStartupCase.test_long_history_opens_bounded_on_a_real_terminal
passed tests.test_startup_history.RealTerminalStartupCase.test_long_history_opens_bounded_on_a_real_terminal (1.691s)
FORGEL_TEST_EVENT {"duration": 1.690705, "status": "passed", "test": "tests.test_startup_history.RealTerminalStartupCase.test_long_history_opens_bounded_on_a_real_terminal", "type": "test_finish"}
running tests.test_startup_history.StartupIdentityTest.test_empty_and_short_history_are_unchanged_by_the_bound
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.StartupIdentityTest.test_empty_and_short_history_are_unchanged_by_the_bound", "type": "test_start"}
passed tests.test_startup_history.StartupIdentityTest.test_empty_and_short_history_are_unchanged_by_the_bound (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006684, "status": "passed", "test": "tests.test_startup_history.StartupIdentityTest.test_empty_and_short_history_are_unchanged_by_the_bound", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_startup_history.StartupIdentityTest.test_long_history_still_shows_the_identity_and_coloured_regions", "type": "test_start"}
running tests.test_startup_history.StartupIdentityTest.test_long_history_still_shows_the_identity_and_coloured_regions
passed tests.test_startup_history.StartupIdentityTest.test_long_history_still_shows_the_identity_and_coloured_regions (0.013s)
FORGEL_TEST_EVENT {"duration": 0.01273, "status": "passed", "test": "tests.test_startup_history.StartupIdentityTest.test_long_history_still_shows_the_identity_and_coloured_regions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended", "type": "test_start"}
running tests.test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended
passed tests.test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended (0.470s)
FORGEL_TEST_EVENT {"duration": 0.470104, "status": "passed", "test": "tests.test_work_as_it_moves.EndingTest.test_nothing_is_written_after_the_session_ended", "type": "test_finish"}
running tests.test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion", "type": "test_start"}
passed tests.test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion (0.454s)
FORGEL_TEST_EVENT {"duration": 0.453647, "status": "passed", "test": "tests.test_work_as_it_moves.EndingTest.test_the_session_ends_as_a_normal_completion", "type": "test_finish"}
running tests.test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands", "type": "test_start"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands (0.071s)
running tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place
FORGEL_TEST_EVENT {"duration": 0.071498, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_failed_read_leaves_the_work_area_as_it_stands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place", "type": "test_start"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place (0.072s)
FORGEL_TEST_EVENT {"duration": 0.071786, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place", "type": "test_finish"}
running tests.test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_start"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing (0.083s)
FORGEL_TEST_EVENT {"duration": 0.082899, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work
passed tests.test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work (0.070s)
FORGEL_TEST_EVENT {"duration": 0.069865, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_a_task_the_engine_reports_as_over_leaves_the_running_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are
passed tests.test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are (0.077s)
FORGEL_TEST_EVENT {"duration": 0.07714, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_an_update_leaves_the_rows_of_the_input_window_as_they_are", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged
passed tests.test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged (0.073s)
FORGEL_TEST_EVENT {"duration": 0.072668, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_another_projects_movement_leaves_the_work_area_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown
passed tests.test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown (0.067s)
FORGEL_TEST_EVENT {"duration": 0.066847, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_only_the_active_projects_work_is_read_and_shown", "type": "test_finish"}
running tests.test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area", "type": "test_start"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area (0.089s)
FORGEL_TEST_EVENT {"duration": 0.088606, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_switching_from_no_project_drops_the_daemons_work_area", "type": "test_finish"}
running tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window", "type": "test_start"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window (0.073s)
running tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied
FORGEL_TEST_EVENT {"duration": 0.073376, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied", "type": "test_start"}
passed tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied (0.078s)
FORGEL_TEST_EVENT {"duration": 0.07806, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_copies_as_what_stands_there_when_it_is_copied", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work
passed tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work (0.080s)
FORGEL_TEST_EVENT {"duration": 0.079892, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_names_the_new_running_and_completed_and_next_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered", "type": "test_start"}
running tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered
passed tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered (0.091s)
FORGEL_TEST_EVENT {"duration": 0.091471, "status": "passed", "test": "tests.test_work_as_it_moves.MovingWorkTest.test_the_work_area_of_no_project_shows_the_daemons_work_unfiltered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open", "type": "test_start"}
running tests.test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open
passed tests.test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open (1.170s)
FORGEL_TEST_EVENT {"duration": 1.169851, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalInterruptTest.test_an_interrupted_answer_is_reported_and_the_session_stays_open", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns (3.938s)
FORGEL_TEST_EVENT {"duration": 3.938147, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalNarrowScreenNoProjectTest.test_the_listing_and_both_blocks_stay_readable_at_eighty_columns", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current (1.035s)
FORGEL_TEST_EVENT {"duration": 1.03541, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_a_listing_summary_keeps_both_projects_own_state_current", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered (0.919s)
FORGEL_TEST_EVENT {"duration": 0.918973, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalNoProjectTest.test_no_project_shows_every_projects_work_unfiltered", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen (1.076s)
FORGEL_TEST_EVENT {"duration": 1.076373, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_every_task_line_sits_under_its_own_project_on_the_rendered_screen", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal (2.023s)
FORGEL_TEST_EVENT {"duration": 2.023096, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_daemon_one_line_listing_stays_on_screen_after_a_long_journal", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport (1.995s)
FORGEL_TEST_EVENT {"duration": 1.994559, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_listing_stays_visible_after_the_journal_exceeds_the_viewport", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen (2.894s)
FORGEL_TEST_EVENT {"duration": 2.893593, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest.test_the_unfiltered_listing_and_both_projects_work_stay_on_screen", "type": "test_finish"}
running tests.test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal", "type": "test_start"}
passed tests.test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal (9.345s)
FORGEL_TEST_EVENT {"duration": 9.344516, "status": "passed", "test": "tests.test_work_as_it_moves.RealTerminalWorkTest.test_ordinary_input_unchanged_state_and_moving_work_on_a_real_terminal", "type": "test_finish"}
running tests.test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing", "type": "test_start"}
passed tests.test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000685, "status": "passed", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_a_state_that_says_what_it_says_writes_nothing", "type": "test_finish"}
running tests.test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written", "type": "test_start"}
passed tests.test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000672, "status": "passed", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_only_the_state_rows_that_changed_are_written", "type": "test_finish"}
running tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself", "type": "test_start"}
passed tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000757, "status": "passed", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_is_not_written_again_beside_itself", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room", "type": "test_start"}
running tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room
passed tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000444, "status": "passed", "test": "tests.test_work_as_it_moves.StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room", "type": "test_finish"}
running tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays", "type": "test_start"}
passed tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053321, "status": "passed", "test": "tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree", "type": "test_start"}
running tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree
passed tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree (0.099s)
FORGEL_TEST_EVENT {"duration": 0.09935, "status": "passed", "test": "tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree", "type": "test_finish"}
running tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing", "type": "test_start"}
passed tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing (0.053s)
FORGEL_TEST_EVENT {"duration": 0.05331, "status": "passed", "test": "tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing", "type": "test_finish"}
running tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine", "type": "test_start"}
passed tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine (0.066s)
FORGEL_TEST_EVENT {"duration": 0.066066, "status": "passed", "test": "tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine", "type": "test_finish"}
running tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command", "type": "test_start"}
passed tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command (0.232s)
FORGEL_TEST_EVENT {"duration": 0.231921, "status": "passed", "test": "tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window", "type": "test_start"}
running tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window
passed tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067313, "status": "passed", "test": "tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all", "type": "test_start"}
running tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all
passed tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all (0.000s)
running tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again
passed tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00021, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all", "type": "test_finish"}
running tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why
passed tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why (0.000s)
running tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000124, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.00014, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000173, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000156, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may", "type": "test_start"}
passed tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked (0.000s)
running tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language
passed tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language (0.000s)
running tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may
passed tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000207, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else", "type": "test_start"}
running tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else
passed tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else (0.053s)
FORGEL_TEST_EVENT {"duration": 0.05347, "status": "passed", "test": "tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open", "type": "test_start"}
running tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open
passed tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053107, "status": "passed", "test": "tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last", "type": "test_start"}
running tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last
passed tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051857, "status": "passed", "test": "tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000111, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again", "type": "test_finish"}
running tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name", "type": "test_start"}
passed tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again (0.000s)
running tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name
passed tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name (0.000s)
running tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing
passed tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing (0.000s)
running tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries
FORGEL_TEST_EVENT {"duration": 6.7e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.8e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards", "type": "test_start"}
passed tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000118, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.4e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry", "type": "test_start"}
running tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards
passed tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards (0.000s)
running tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered
passed tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered (0.000s)
running tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry
passed tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry (0.000s)
running tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical
passed tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical (0.000s)
running tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart
FORGEL_TEST_EVENT {"duration": 5e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical", "type": "test_start"}
passed tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart (0.000s)
running tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once
FORGEL_TEST_EVENT {"duration": 3.6e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.2e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once", "type": "test_start"}
passed tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051936, "status": "passed", "test": "tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads", "type": "test_start"}
running tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads
passed tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads (0.054s)
FORGEL_TEST_EVENT {"duration": 0.05386, "status": "passed", "test": "tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind", "type": "test_start"}
running tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind
passed tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054802, "status": "passed", "test": "tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind", "type": "test_finish"}
running tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing", "type": "test_start"}
passed tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing (0.074s)
FORGEL_TEST_EVENT {"duration": 0.074444, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text", "type": "test_start"}
running tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text
passed tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text (0.097s)
FORGEL_TEST_EVENT {"duration": 0.097264, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message", "type": "test_start"}
running tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message
passed tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052156, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message", "type": "test_start"}
running tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message
passed tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054327, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message", "type": "test_finish"}

----------------------------------------------------------------------
Ran 266 tests in 119.600s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 266, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: def work_block|def block_lines|def task_in_progress|def task_stage|def release_name|def feed_release_name|def current_task_entry|def tasks_of_current_release|TASK_DONE_STATES|TASK_QUEUED_STATES @ forgel_code/interactive.py — Locate the block, task, and release helpers named by the review defects
- read_file: forgel_code/interactive.py — Read block formatting, task stage, task progress, and release name helpers
- read_file: forgel_code/interactive.py — Read tasks_of_current_release helper
- read_file: forgel_code/interactive.py — Read block_lines and work_block / follow work in session
- read_file: forgel_code/interactive.py — Read the rest of work_block and release naming helpers
- search_files: self\.release_name|self\.release_stage|self\.release_counts|tasks_finished|tasks_total|feed_release_name @ forgel_code/interactive.py — Find where release name, stage and counts are stored and set
- read_file: forgel_code/work_feed.py — Read the work feed contract for release counts and stages
- read_file: forgel_code/interactive.py — Read snapshot and event handling for the feed
- read_file: forgel_code/interactive.py — Read apply of snapshot state to session
- read_file: forgel_code/interactive.py — Read status-based release and entries handling
- search_files: tasks_finished|tasks_total|finished|total @ tests — Find release count fields used in test fixtures
- search_files: tasks_finished|tasks_total|release|snapshot|ProjectState|status @ docs/engine-contract.md — Read the engine contract for release and count fields
- search_files: RELEASE_KEYS|TASK_WORKING_STATES|TASK_DONE_STATES|TASK_QUEUED_STATES|release_present|TASK_RELEASE_FIELDS @ forgel_code/interactive.py — Check state constants and release key definitions
- bash: python3 -c "import sdk, dataclasses, inspect; print([n for n in dir(sdk) if not n.startswith('_')]); print(inspect.getsource(sdk.ProjectState))" — Inspect the SDK's ProjectState contract fields for release counts and stages
- read_file: forgel_code/interactive.py — Read state constants including working/done/queued states
- read_file: forgel_code/interactive.py — Read release_present and release-marker helpers
- run: ['python3', '-c', 'import sdk, inspect; print(inspect.getsource(sdk.ProjectState)); print(inspect.getsource(sdk.WorkEvent))'] — Inspect SDK ProjectState and WorkEvent contracts for release counts and stages
- read_file: tests/test_work_block.py — Read the block tests that need to be extended for the review defects
- read_file: tests/test_work_block.py — Read the rest of the work block tests
- search_files: tasks_finished|tasks_total|"finished"|"total"|releases|"release" @ tests/fake_daemon.py — See how the fake daemon builds snapshots and status with release counts
- search_files: tasks_finished|tasks_total|finished|total @ forgel_code — Check if any existing client code reads release-scoped counts
- read_file: tests/fake_daemon.py — Read the fake daemon snapshot construction with release fields
- read_file: tests/fake_daemon.py — Read the fake daemon stream snapshot event construction
- search_files: tasks_finished|tasks_total @ . — Find where the engine's release count fields appear anywhere in the repository
- search_files: "releases"|'releases'|"release": \{|"release": " @ tests — Find release record shapes used in tests
- search_files: def _field|def feed_stage|def feed_task_entries|def feed_event_tasks|def task_name|def task_state|def task_key|def release_stage @ forgel_code/interactive.py — Locate field and task helpers to reuse
- run: ['python3', '-c', 'import sdk, inspect, pkgutil; print(sdk.__file__); print([m.name for m in pkgutil.iter_modules(sdk.__path__)])'] — Locate the SDK modules to read the daemon API contract for release counts
- search_files: tasks_of_current_release|release_present @ forgel_code/interactive.py — See how task-list view scopes tasks to the current release
- read_file: forgel_code/interactive.py — Read field and task helpers
- read_file: forgel_code/interactive.py — Read task-list view release scoping logic
- read_file: forgel_code/interactive.py — Read feed_stage, feed_task_entries, and feed_event_tasks contracts
- search_files: def _names_of|def release_marker @ forgel_code/interactive.py — Read release marker and names helpers
- read_file: forgel_code/interactive.py — Read release marker extraction and names helpers
- read_file: tests/test_work_block.py — Read remaining work-block tests
- search_files: "state": "(blocked|paused|failed|cancelled|review|working|active)"|'state': '(blocked|paused|failed|cancelled|review)' @ tests — Find tests using non-working task states
- search_files: "stage": " @ tests — Check how tests represent a task's concrete stage
- read_file: tests/test_work_as_it_moves.py — Read paused-task tests to see expectations
- read_file: tests/test_work_block.py — Read the end of work block tests
- search_files: def state\( @ tests/test_work_section.py — Find the state helper used by SectionCase
- read_file: tests/fake_daemon.py — Read the status payload source used for the snapshot builder
- read_file: tests/test_work_section.py — Read SectionCase harness setup to understand live state injection
- search_files: "review"|'review'|TASK_WORKING_STATES @ forgel_code — Check how the client models the review state
- search_files: "state": "(pending|queued|ready|running|review|done|failed|blocked|paused|cancelled)" @ tests/test_task_list_view.py — Check task states used by the task-list view tests
- search_files: "status": "(review|blocked|paused|failed)"|"state": "(blocked|paused|cancelled)"|"status": "running" @ tests — Check task statuses in fixtures
- read_file: tests/test_work_history_and_diffs.py — See the shape of task progress events and task stages in tests
- read_file: tests/test_work_feed.py — See task progress events with stage field
- search_files: release_name\(|feed_release_name\(|release_id_of|work_block\( @ tests — Find tests that call release-name and work-block functions directly
- read_file: forgel_code/interactive.py — Read refresh status handling around release_name assignment
- read_file: forgel_code/interactive.py — Read session state fields initialization
- search_files: ACTIVITY_EVENT_KINDS|WORK_CHANGE_KINDS|def apply_feed_activity|def feed_change_data @ forgel_code/interactive.py — Find feed event kind handling
- read_file: tests/test_work_block.py — Confirm reported() helper builds state
- search_files: "stage": "(coding|requirements|quality|review|developer|planning)" @ tests — Find concrete stage values used for tasks in feed events and snapshots
- search_files: class SectionCase|def open\(|def read\(|def set_state\(|def read_until @ tests/test_work_section.py — Locate the live test harness methods
- read_file: tests/test_work_section.py — Read SectionCase harness implementation
- search_files: block_lines\(|set_block\(|sync_work\(|def refresh\(|start_work_feed\( @ forgel_code/interactive.py — Trace how the block is updated during the session
- read_file: forgel_code/interactive.py — Read sync_work to see block and section update
- read_file: forgel_code/interactive.py — Read state application and refresh handling
- read_file: forgel_code/interactive.py — Read state reset site near line 4654
- read_file: forgel_code/interactive.py — Read follow_work status update site
- read_file: forgel_code/interactive.py — Read other release state reset sites
- read_file: forgel_code/interactive.py — Read release constants area before editing
- edit_file: forgel_code/interactive.py — Add release naming and count fields to the client constants
- edit_file: forgel_code/interactive.py — Restrict the block to active tasks and reported concrete stages
- edit_file: forgel_code/interactive.py — Allow the block to take the release-scoped counts the engine reported
- edit_file: forgel_code/interactive.py — Count finished and total tasks over the named release only
- read_file: forgel_code/interactive.py — Read current work_block tail and release_name/feed_release_name after edits
- edit_file: forgel_code/interactive.py — Make release naming stable and add release-scoped count extraction
- edit_file: forgel_code/interactive.py — Add session fields for release scoping, counts, and stable names
- edit_file: forgel_code/interactive.py — Add stable release name resolution to the session
- edit_file: forgel_code/interactive.py — Scope the block's counts and task to the current release and use reported counts
- edit_file: forgel_code/interactive.py — Clear release counts and marker when the active project is resolved
- read_file: forgel_code/interactive.py — Read current state_snapshot refresh block before editing
- read_file: forgel_code/interactive.py — Read exact refresh block to edit
- edit_file: forgel_code/interactive.py — Use stable release name, marker and counts on the status read path
- search_files: def follow_project_work|def follow_work\(|self\.release_stage = release_stage\(status\)|self\.release_stage = None @ forgel_code/interactive.py — Locate remaining status and reset sites
- read_file: forgel_code/interactive.py — Read follow_project_work and follow_work exact code
- edit_file: forgel_code/interactive.py — Resolve release name, marker and counts while following project work
- edit_file: forgel_code/interactive.py — Resolve release name, marker and counts while following running work
- read_file: forgel_code/interactive.py — Read apply_feed_snapshot and apply_feed_event current code
- edit_file: forgel_code/interactive.py — Keep release counts, marker and stable name from the snapshot
- edit_file: forgel_code/interactive.py — Resolve event release names stably and follow reported counts and marker
- read_file: forgel_code/interactive.py — Read apply_feed_display current code
- edit_file: forgel_code/interactive.py — Apply snapshot release counts, marker and name to the block state
- edit_file: forgel_code/interactive.py — Clear release state in the no-project feed display
- edit_file: forgel_code/interactive.py — Keep the richer release record while following events and drop stale counts on release change
- read_file: forgel_code/interactive.py — Read read_reported_state no-project reset
- read_file: forgel_code/interactive.py — Read switch_project and clear_project reset blocks
- search_files: self\.release_stage = None|self\.release_name = None @ forgel_code/interactive.py — List reset sites for release fields
- read_file: forgel_code/interactive.py — Read read_reported_state reset block
- read_file: forgel_code/interactive.py — Read clear_project reset block
- edit_file: forgel_code/interactive.py — Clear release state when no project is selected while reading reported state
- edit_file: forgel_code/interactive.py — Clear release counts and marker when switching projects
- read_file: forgel_code/interactive.py — Verify the project switch edit did not corrupt state fields
- edit_file: forgel_code/interactive.py — Restore the switch_project action-items mapping type
- edit_file: forgel_code/interactive.py — Clear release marker and counts when clearing the project
- run: ['python3', '-m', 'unittest', 'tests.test_work_block', 'tests.test_work_section', 'tests.test_work_feed', 'tests.test_work_as_it_moves'] — Check that the core block and work tests still pass after the fixes
- search_files: ProjectState|snapshot.*tasks|to_dict\(\)|"stage" @ tests/test_work_feed.py — Check whether tests assert exact snapshot task dict shape
- search_files: ProjectState|to_dict\(\)|snapshot @ tests — Check tests asserting exact snapshot shape from fake daemon
- read_file: tests/test_work_feed.py — Check what the test asserts about item dicts
- edit_file: tests/fake_daemon.py — Pass the engine-reported concrete task stage through the fake daemon snapshot
- edit_file: tests/fake_daemon.py — Pass engine-reported release task counts through the fake daemon snapshot
- edit_file: tests/fake_daemon.py — Carry the snapshot's release-scoped task counts into the stream snapshot
- read_file: forgel_code/interactive.py — Check update_section and sync behavior
- search_files: def update_section|def show_section @ forgel_code/interactive.py — Find update_section implementation
- read_file: forgel_code/interactive.py — Read update_section to know if it syncs block
- edit_file: tests/test_work_block.py — Cover release-scoped counts, active-task filtering, concrete stage, and stable release names
- edit_file: tests/test_work_block.py — Add live session tests for release-scoped counts, active tasks and stable release names
- run: ['python3', '-m', 'unittest', 'tests.test_work_block'] — Run the new and existing work-block tests
- edit_file: tests/test_work_block.py — Keep the live row within the test terminal width
- edit_file: tests/test_work_block.py — Keep the live row within the test terminal width
- run: ['python3', '-m', 'unittest', 'tests.test_work_block'] — Re-run work block tests after test adjustment
- run: ['python3', '-m', 'unittest', 'tests.test_work_block', 'tests.test_screen', 'tests.test_regions', 'tests.test_resize_redraw', 'tests.test_work_section', 'tests.test_live_work', 'tests.test_live_activity', 'tests.test_in_flight_indicator', 'tests.test_prompt_echo', 'tests.test_startup_history', 'tests.test_work_as_it_moves', 'tests.test_slash'] — Run the task's declared test command to verify full task coverage
- run: ['python3', '-m', 'unittest', 'tests.test_work_feed', 'tests.test_work_history_and_diffs', 'tests.test_task_list_view', 'tests.test_interactive', 'tests.test_idle_session', 'tests.test_localization'] — Verify adjacent client tests affected by release naming and task state changes
- edit_file: forgel_code/interactive.py — Treat a task under review as under way while excluding failed, blocked and paused tasks
- edit_file: tests/test_work_block.py — Cover a task under review as active work
- run: ['python3', '-m', 'unittest', 'tests.test_work_block', 'tests.test_work_section', 'tests.test_task_list_view'] — Verify active-state addition keeps block and section tests green
- run: ['python3', '-m', 'unittest', 'tests.test_work_block', 'tests.test_screen', 'tests.test_regions', 'tests.test_resize_redraw', 'tests.test_work_section', 'tests.test_live_work', 'tests.test_live_activity', 'tests.test_in_flight_indicator', 'tests.test_prompt_echo', 'tests.test_startup_history', 'tests.test_work_as_it_moves', 'tests.test_slash'] — Re-run the task's declared tests after the final active-state change
