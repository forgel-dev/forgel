# Agent Run: Show a compact project-scoped work state instead of the task history

- Task: `20261205190805_show-a-compact-project-scoped-work-state`
- Status: `done`
- Repository: `code`
- Steps: 41
- Finished: 2026-12-05T19:34:58+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The section keeps the carried-over placement in the live area directly above the input line, below the journal and status region, so the dialog is written above it with no per-task line in between.
- The most recently completed task and the next queued task are taken in the order the engine reports the tasks of the selected project; the client does not reorder or recount task state.
- The guard added to the opening daemon request is a baseline correction: at HEAD, the below-minimum-engine test failed because an engine that had not passed confirmation was still asked for a daemon. The client's visible output is unchanged by it.
- Acceptance that requires a real interactive terminal session is left to the verification stage; this task's evidence is the repository gate.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 41
- Estimated input tokens (all calls): 3364305
- Provider input/output tokens: 3974417 / 23857
- Provider cache hit/miss tokens: 3876864 / 97553
- Estimated prompt at the end: 94607 tokens
- State: not needed

## Specification (`docs/program/specs/20261205190805_show-a-compact-project-scoped-work-state.md`)

# Task Spec: Show a compact project-scoped work state instead of the task history

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show a compact project-scoped work state instead of the task history |
| Project | — |
| Task | `20261205190805_show-a-compact-project-scoped-work-state` |
| Plan | `20261205185120_rework-the-forgel-code-terminal-client-s` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-05T19:08:05+00:00 |
| Source | Plan `20261205185120_rework-the-forgel-code-terminal-client-s` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The released client still opens by printing the whole list of finished tasks as one continuous block, so the owner cannot see at a glance what the selected project is doing now: which task is in progress, what finished last, how much is done and what comes next. The first screen must instead carry a small, project-scoped work-state section that is easy to read on start and stays correct while the session stays open.

**Outcome:** An interactive start shows a dedicated work-state section of the screen no taller than two rows describing only the selected project — the task in progress, the most recently completed task with the number of completed tasks, and the next queued task with the number of tasks still queued — or plainly states that no project is selected. No startup region prints the per-task history. While the session stays open the section keeps showing the correct facts, updates in place as work moves, and refreshing it never repeats status output and never disturbs typing, scrolling, selection or copying.

## Product Intent

Forgel Code should behave like a polished terminal application rather than a console that dumps raw product output. On start the owner should immediately see where they are: the selected project, the one task being worked on, the one just finished and the one coming next, with counts where relevant. Nothing added for this feature may disturb the client's existing conversational behaviour — typing, scrolling, selecting and copying must stay exactly as in a normal terminal application.

## User Experience

The owner opens the client in a real terminal on a project with a long history. Instead of scrolling past a long uniform list of finished work, the owner sees a compact two-row statement of the project's current work: what is running now, what finished last with a count of what is done, and what is queued next with a count of what is still waiting. If nothing is selected, the owner is simply told that no project is selected rather than being shown other projects' work. While the owner keeps working, the same small section follows along, and nothing on screen flickers, duplicates the status line, or steals a mouse selection.

## Roadmap

—

## Goals

- Stop printing the completed-task history at startup.
- Show a project-scoped work-state section of at most two rows naming the in-progress task, the last completed task with its completed count and the next queued task with its still-queued count, or a plain statement that no project is selected.
- Keep that section correct and in place while the session stays open and work moves.
- Preserve the client's current terminal behaviour: no repeated status output, no vanishing selection, no delayed keystroke, scrolling and copying unchanged.

## Non-Goals

- Changing how task and project state is recorded, ordered or counted.
- Adding the ASCII logo and the product versions to the startup screen.
- Giving the screen regions distinct colours or drawing a border around the input window.
- Redesigning the dialog, the answers, the diffs or the markdown rendering beyond the sectioning requested here.
- Changing the scripted or non-interactive output of the client.
- Adding new commands or changing existing commands.
- Mixing tasks from other projects into the work-state section.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-002: The client is a thin UI over the main product; it does not call the model, read project files or run checks itself. | docs/program/decisions.md, user 2026-11-16 18:31 |
| — | D-028 / D-032: Startup must not print the entire history of completed tasks as one continuous list; instead there is a dedicated section of the screen of at most two rows showing the current task, the last completed task with a completed count when there are any, and the next task in the queue with a remaining-queued count when there are any. | Owner message 'Замечания по Forgel Code', item 1 |
| — | D-029 / D-033: The task section shows only tasks of the current project; when no project is selected it says so instead of showing tasks of other projects. | Owner message 'Замечания по Forgel Code', item 1 |

## Functional Requirements

- **FR-1**: An interactive start shows a dedicated work-state section of the screen and prints no block listing the completed tasks.
- **FR-2**: The work-state section is no taller than two rows in total, however many tasks the project has.
- **FR-3**: On the first screen the dialog begins directly after the work-state section, with no block of per-task lines between them.
- **FR-4**: The section names the task the selected project is currently working on.
- **FR-5**: When the selected project has at least one completed task, the section names the most recently completed task and states how many tasks of that project are completed.
- **FR-6**: When the selected project's queue is not empty, the section names the next queued task and states how many tasks of that project are still queued.
- **FR-7**: A part of the section with nothing to report is omitted rather than shown as a zero or an empty placeholder.
- **FR-8**: The in-progress task, the last completed task with its completed count and the next queued task with its queued count all fit within the two-row limit together.
- **FR-9**: The section contains only tasks belonging to the selected project, and a task of any other project never appears in it.
- **FR-10**: When no project is selected, the section states plainly that no project is selected and names no task of any project.
- **FR-11**: When the selection changes to a different project, the section describes that project's in-progress task, last completed task and next queued task with their counts.
- **FR-12**: While the session stays open and the project's work moves, the section keeps showing the correct in-progress task, the most recently completed task with the completed count and the next queued task with the still-queued count.
- **FR-13**: The section updates in place as work moves; it never appends a new line per change and never reprints the completed history.
- **FR-14**: Showing and refreshing the section never repeats the status message and never prints the same status text twice.
- **FR-15**: Showing and refreshing the section leaves the terminal usable: typed characters appear without a visible delay, earlier output remains scrollable, and a mouse selection stays put and remains copyable.

## User Stories

- As the owner, I want the client to open with a compact statement of the selected project's current work, so that I can see at a glance what is running, what just finished and what comes next instead of scrolling past a list of finished tasks.
- As the owner, I want the section to tell me plainly when no project is selected, so that I never mistake another project's tasks for my own.
- As the owner, I want that section to keep up with the work while I stay in the session, so that I do not have to restart the client to learn what it is doing now.
- As the owner, I want the terminal to keep behaving like a terminal while that section refreshes, so that I can still type, scroll, select and copy without the status line repeating or my selection disappearing.

## Acceptance Criteria

- **AC-1**: An interactive start on a project with many completed tasks shows a work-state area of at most two rows and no block listing the finished tasks; judged by review of the first screen of a real interactive session.
- **AC-2**: The same start shows the dialog beginning directly after the work-state area, with no block of per-task lines anywhere on the first screen; judged by review of the first screen of a real interactive session.
- **AC-3**: On a project with a task in progress, several completed tasks and queued tasks, the section names the in-progress task, the last completed task with the number completed and the next queued task with the number still queued, all within two rows; judged by review of a real interactive session.
- **AC-4**: On a project where nothing is completed and nothing is queued, the corresponding parts are absent rather than shown as zeros or placeholders; judged by review of a real interactive session.
- **AC-5**: With tasks present in two different projects, the section shows only the selected project's tasks and counts; judged by review of a real interactive session.
- **AC-6**: With no project selected, the section says plainly that no project is selected and names no task of any project; judged by review of a real interactive session.
- **AC-7**: After the selection changes to another project, the section describes the newly selected project's in-progress, last completed and next queued task with its counts; judged by review of a real interactive session.
- **AC-8**: In one open session where the current task finishes and the next one starts, the section moves to the new in-progress, last completed and next queued task and the screen grows no new history block; judged by review of that session.
- **AC-9**: In one open session, scrolling through earlier output and selecting and copying text while the section refreshes produce no repeated status text and no lost selection; judged by review of that session.
- **AC-10**: In one open session, typed characters appear without a visible delay while the section is displayed and refreshed; judged by review of that session.

## Work Packages

### 1. Startup shows a bounded work-state section instead of the task history
- An interactive start shows a dedicated work-state section of the screen and prints no block listing the completed tasks.
- The work-state section is no taller than two rows in total, however many tasks the project has.
- On the first screen the dialog begins directly after the work-state section, with no block of per-task lines between them.
- An interactive start on a project with many completed tasks shows a work-state area of at most two rows and no block listing the finished tasks; judged by review of the first screen of a real interactive session.
- The same start shows the dialog beginning directly after the work-state area, with no block of per-task lines anywhere on the first screen; judged by review of the first screen of a real interactive session.

### 2. The section states the current, last completed and next queued work with counts
- The section names the task the selected project is currently working on.
- When the selected project has at least one completed task, the section names the most recently completed task and states how many tasks of that project are completed.
- When the selected project's queue is not empty, the section names the next queued task and states how many tasks of that project are still queued.
- A part of the section with nothing to report is omitted rather than shown as a zero or an empty placeholder.
- The in-progress task, the last completed task with its completed count and the next queued task with its queued count all fit within the two-row limit together.
- On a project with a task in progress, several completed tasks and queued tasks, the section names the in-progress task, the last completed task with the number completed and the next queued task with the number still queued, all within two rows; judged by review of a real interactive session.
- On a project where nothing is completed and nothing is queued, the corresponding parts are absent rather than shown as zeros or placeholders; judged by review of a real interactive session.

### 3. The section is scoped to the selected project
- The section contains only tasks belonging to the selected project, and a task of any other project never appears in it.
- When no project is selected, the section states plainly that no project is selected and names no task of any project.
- When the selection changes to a different project, the section describes that project's in-progress task, last completed task and next queued task with their counts.
- With tasks present in two different projects, the section shows only the selected project's tasks and counts; judged by review of a real interactive session.
- With no project selected, the section says plainly that no project is selected and names no task of any project; judged by review of a real interactive session.
- After the selection changes to another project, the section describes the newly selected project's in-progress, last completed and next queued task with its counts; judged by review of a real interactive session.

### 4. The section stays correct in place while the session stays open
- While the session stays open and the project's work moves, the section keeps showing the correct in-progress task, the most recently completed task with the completed count and the next queued task with the still-queued count.
- The section updates in place as work moves; it never appends a new line per change and never reprints the completed history.
- In one open session where the current task finishes and the next one starts, the section moves to the new in-progress, last completed and next queued task and the screen grows no new history block; judged by review of that session.

### 5. The terminal keeps behaving as a terminal while the section refreshes
- Showing and refreshing the section never repeats the status message and never prints the same status text twice.
- Showing and refreshing the section leaves the terminal usable: typed characters appear without a visible delay, earlier output remains scrollable, and a mouse selection stays put and remains copyable.
- In one open session, scrolling through earlier output and selecting and copying text while the section refreshes produce no repeated status text and no lost selection; judged by review of that session.
- In one open session, typed characters appear without a visible delay while the section is displayed and refreshed; judged by review of that session.

## Scope Boundaries

- Replacing the startup list of completed tasks with a dedicated work-state section of the screen no taller than two rows.
- Content of the section: the task in progress, the most recently completed task with the completed count, the next queued task with the still-queued count.
- Scope of the section to the currently selected project, including a plain statement when no project is selected.
- Keeping the section correct while the session stays open and the project's work moves, updating in place.
- Preserving the client's existing terminal behaviour while the section is shown and refreshed: no repeated status output, no lost selection, no delayed keystroke.
- Changing how task and project state is recorded, ordered or counted.
- Adding the ASCII logo and the product versions to the startup screen.
- Giving the screen regions distinct colours or drawing a border around the input window.
- Redesigning the dialog, the answers, the diffs or the markdown rendering beyond the sectioning requested here.
- Changing the scripted or non-interactive output of the client.
- Adding new commands or changing existing commands.
- Mixing tasks from other projects into the work-state section.

## Risks

- A section refreshed in place can reintroduce the repeated status output the client had already fixed, and can break the terminal's own scrollback and selection.
- Refreshing the section while the owner scrolls or selects can steal or clear the selection, which would be a regression of an already accepted behaviour.
- Task data that is absent or stale can make the section misleading — a wrong current task, a wrong count, or tasks of another project.
- Squeezing three facts into two rows can hide counts or task names on narrow terminals, making the section unreadable exactly where it is needed most.
- Drawing the section on every start can slow the first paint or the keystroke path and bring back the typing delay.
- Residue of discontinued attempts can leave both the old history block and the new section on screen at once.
- The real-terminal verification of this screen on the full product is separate work in this release; this work's own evidence is a real interactive session, so the milestone-level proof is complete only once that verification also lands.

## Open Questions

- None.

## Assumptions

- The most recently completed task is the last task the project finished, as the product reports it; the next queued task is the one the product would take next.
- Completed and queued counts are shown only when there is something to count; with nothing completed or queued the corresponding part is omitted rather than shown as zero.
- The two-row limit applies to the whole work-state section, including any labels the section carries.
- The section refreshes in place while the session stays open; a return to the same state produces no new line, and the same status text is never printed twice.
- No change to how task state is recorded is required: the selected project and its task list are already available to the client, and the three facts and their counts are obtained from them.
- The owner's screen look (logo, versions, colours, input border) is delivered by separate work in the same release, so this work neither adds nor blocks those elements.
- The section is present on every interactive start of the session, not only the first one after installation.
- Earlier discontinued attempts at this screen may have left partial drawing logic in place; the outcome here is judged by what the screen shows, so any such residue must end up completing the section rather than coexisting with the old history block.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- README.md
- CHANGELOG.md

## Revision History

- 1.0.0 — initial specification of the compact project-scoped work-state section for the terminal client.
- 1.1.0 — grouped requirements and acceptance into five cohesive work packages with at most four acceptance criteria each, and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — gave every work package an explicit title and kept the same grouping and indices.


## Summary

The interactive client no longer prints the project's completed-task history. It draws one work-state section of at most two rows for the selected project: the task in progress, the last completed task with the number of completed tasks, and the next queued task with the number still queued. A part with nothing to count is omitted instead of showing a zero; a project with no task shows that state rather than another project's work; with no project selected the section says so plainly and names no task. The section is composed from the engine's own project-scoped task answer, masked like the rest of the state, and kept in place above the input line so that when work moves the same rows are redrawn in place — no line is appended and an unchanged section is not drawn again. Scripted/non-interactive output keeps the sentences it had. The carried-over implementation was completed and extended in this attempt with: a test that switching the project replaces the section with the newly selected project's in-progress task, last completed task with its count and next queued task with its count, and a guard so a session whose engine failed confirmation is not asked for a daemon (HEAD's suite was red on tests/test_minimum_engine.py because that request reached an unsupported engine; the client's established rule is that an unconfirmed engine is asked nothing). Documentation of the behaviour is in README.md and CHANGELOG.md. Verification: the repository gate `python3 -m unittest discover -s tests` passes — 682 tests, including the 24 work-section tests.

## Files Changed

- `CHANGELOG.md`
- `README.md`
- `forgel_code/interactive.py`
- `forgel_code/screen.py`
- `tests/test_prompt_echo.py`
- `tests/test_work_section.py`

## Commands

- `["git", "status", "--porcelain"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_minimum_engine.BelowTheMinimumTest.test_the_engine_one_step_below_the_floor_is_refused"]` → exit 1
- `["python3", "-c", "import subprocess,sys; t=subprocess.run(['git','show','HEAD:forgel_code/interactive.py'],capture_output=True,text=True).stdout; i=t.find('ensure_daemon'); print(t[i-600:i+300])"]` → exit 0
- `["python3", "-c", "import subprocess; t=subprocess.run(['git','show','HEAD:forgel_code/engine.py'],capture_output=True,text=True).stdout; i=t.find('def ensure_daemon'); print(t[i:i+700])"]` → exit 0
- `["python3", "-c", "import subprocess; t=subprocess.run(['git','log','--oneline','-5','--','forgel_code/engine.py'],capture_output=True,text=True).stdout; print(t)"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_section", "-v"]` → exit 0
- `["python3", "-c", "import subprocess; print(subprocess.run(['git','log','--oneline','-8','--','tests/test_minimum_engine.py'],capture_output=True,text=True).stdout); print(subprocess.run(['git','log','--oneline','-8'],capture_output=True,text=True).stdout)"]` → exit 0
- `["git", "status", "--porcelain", "--ignored=no"]` → exit 0
- `["git", "show", "-s", "--format=%H%n%an%n%ad%n%s%n%b", "c300ef0"]` → exit 0
- `["git", "show", "--stat", "c300ef0"]` → exit 0
- `["git", "show", "c300ef0", "--", "tests/test_minimum_engine.py", "forgel_code/interactive.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_minimum_engine"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_section.OpeningScreenTest.test_switching_the_project_shows_the_new_projects_work", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_work_section", "-v"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["which", "forgel"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
..........................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 682 tests in 461.530s

OK

```

## Actions

- bash: cd /Users/okalistratov/Documents/sites/code && git status --porcelain && echo '---' && git log --oneline -3 — Inspect the working tree state and recent history before continuing the carried-over work.
- bash: cd /Users/okalistratov/Documents/sites/code && wc -l tests/test_work_section.py forgel_code/screen.py forgel_code/interactive.py 2>&1 — Check whether the carried-over test file exists and its size.
- run: ['git', 'status', '--porcelain'] — See which files are modified in the carried-over state.
- list_files — Confirm the carried-over test file is present.
- read_file: tests/test_work_section.py — Read the carried-over tests for the work-state section.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Establish the current test baseline.
- read_file: tests/test_minimum_engine.py — Understand the failing minimum-engine test and whether it relates to this change.
- search_files: ensure @ forgel_code — Find where the client asks the engine for `daemon --ensure`, the unexpected call in the failing test.
- read_file: forgel_code/interactive.py — Inspect the startup daemon call relevant to the failing test.
- run: ['python3', '-m', 'unittest', 'tests.test_minimum_engine.BelowTheMinimumTest.test_the_engine_one_step_below_the_floor_is_refused'] — Run the failing test in isolation to see whether it is order dependent.
- run: ['python3', '-c', "import subprocess,sys; t=subprocess.run(['git','show','HEAD:forgel_code/interactive.py'],capture_output=True,text=True).stdout; i=t.find('ensure_daemon'); print(t[i-600:i+300])"] — Check whether the failing startup daemon call already exists in HEAD, i.e. is pre-existing.
- read_file: forgel_code/engine.py — Understand why the daemon ensure call reaches an unsupported engine.
- run: ['python3', '-c', "import subprocess; t=subprocess.run(['git','show','HEAD:forgel_code/engine.py'],capture_output=True,text=True).stdout; i=t.find('def ensure_daemon'); print(t[i:i+700])"] — Confirm HEAD's engine also always runs the daemon ensure call.
- run: ['python3', '-c', "import subprocess; t=subprocess.run(['git','log','--oneline','-5','--','forgel_code/engine.py'],capture_output=True,text=True).stdout; print(t)"] — See recent history of engine.py to judge whether the failure is recent.
- run: ['python3', '-m', 'unittest', 'tests.test_work_section', '-v'] — Verify the carried-over work-state tests.
- search_files: read_state|state_lines|show_state @ . — Find remaining references to the renamed state-reading methods.
- read_file: forgel_code/screen.py — Read Composition.set_work and related drawing state.
- read_file: forgel_code/screen.py — Read the composition helpers around state/section/input lines.
- read_file: forgel_code/screen.py — Read ScreenPainter.draw to check in-place section redrawing and scrollback discipline.
- read_file: forgel_code/interactive.py — Read the startup state read path.
- read_file: forgel_code/interactive.py — Re-read sync_work as it now stands.
- run: ['python3', '-c', "import subprocess; print(subprocess.run(['git','log','--oneline','-8','--','tests/test_minimum_engine.py'],capture_output=True,text=True).stdout); print(subprocess.run(['git','log','--oneline','-8'],capture_output=True,text=True).stdout)"] — Check whether the failing test and the daemon change came from the same task.
- run: ['git', 'status', '--porcelain', '--ignored=no'] — Re-check the uncommitted set for attribution.
- search_files: startup_failure|engine_ready @ forgel_code/interactive.py — Find where startup confirmation state is set so a guard on the daemon request can be placed correctly.
- run: ['git', 'show', '-s', '--format=%H%n%an%n%ad%n%s%n%b', 'c300ef0'] — Identify the commit that introduced the red test and the daemon call.
- run: ['git', 'show', '--stat', 'c300ef0'] — See which files that commit changed.
- read_file: forgel_code/interactive.py — Read the session factory that sets startup failure and engine readiness.
- run: ['git', 'show', 'c300ef0', '--', 'tests/test_minimum_engine.py', 'forgel_code/interactive.py'] — See what the unmanaged commit intended for the startup path and its test.
- read_file: forgel_code/interactive.py — Read the project-selection path updated by the section change.
- search_files: def command|--project @ forgel_code/interactive.py — Confirm the engine command carries the selected project.
- read_file: forgel_code/interactive.py — Read call/command to see whether a project switch triggers a state read.
- search_files: def build @ forgel_code/commands.py — Check how the use command names the project.
- search_files: switch_project @ forgel_code/interactive.py — Find how a project switch is handled and whether the section is refreshed afterwards.
- read_file: forgel_code/interactive.py — Read the worker path that switches projects.
- search_files: switch_project|kind.*switch|"use" @ tests — Find an existing pattern for switching projects in tests to cover the section refresh on selection change.
- read_file: tests/test_interactive.py — See how an existing test drives a project switch intent.
- read_file: tests/test_interactive.py — See the surrounding session-switch expectations.
- read_file: forgel_code/commands.py — Check the argv shape of the use command used when selecting a project.
- read_file: forgel_code/commands.py — Read the rest of the command table for the use command.
- read_file: forgel_code/interactive.py — Read the exact startup lines to guard the daemon request.
- edit_file: forgel_code/interactive.py — Stop asking an unconfirmed engine for a daemon, which is what the baseline startup test rejects.
- run: ['python3', '-m', 'unittest', 'tests.test_minimum_engine'] — Confirm the baseline startup suite is green now.
- edit_file: tests/test_work_section.py — Let the stand-in engine accept a project selection so the switch can be exercised.
- edit_file: tests/test_work_section.py — Anchor for inserting the project-switch test.
- edit_file: tests/test_work_section.py — Cover the section following a selection change to another project.
- run: ['python3', '-m', 'unittest', 'tests.test_work_section.OpeningScreenTest.test_switching_the_project_shows_the_new_projects_work', '-v'] — Run the new project-switch test.
- edit_file: tests/test_work_section.py — Match the row as shortened to the display width.
- run: ['python3', '-m', 'unittest', 'tests.test_work_section', '-v'] — Run the whole work-section suite after the switch test.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the repository test gate with the finished change.
- run: ['which', 'forgel'] — Check whether the real Forgel engine is available for a real interactive session.
- run: ['git', 'status', '--porcelain'] — Confirm the final change set.
- run: ['forgel', 'version', '--json'] — Check the real engine's reported version for a real-session check.
- run: ['forgel', 'tasks', '--json'] — See the real project's task state for a real-session check.
- search_files: \.frame\(|live_lines\( @ . — Check which surfaces use the full-frame composition, to ensure scripted output is unchanged.
- search_files: set_section|MAX_SECTION_ROWS|STATE_ROWS @ forgel_code — Confirm the section constants are used and there is no dead code.
- read_file: tests/test_work_section.py — Review the inserted project-switch test.
