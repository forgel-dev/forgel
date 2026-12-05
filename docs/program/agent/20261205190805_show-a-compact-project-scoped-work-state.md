# Agent Run: Show a compact project-scoped work state instead of the task history

- Task: `20261205190805_show-a-compact-project-scoped-work-state`
- Status: `done`
- Repository: `code`
- Steps: 83
- Finished: 2026-12-05T21:46:08+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The work-state section code and its tests from the earlier attempts are kept as they were committed; this attempt only changed the order of the session's first paint versus the engine's daemon request and added one test for it.
- The environment-project suite that the previous check stopped on is outside this repository: its output shows the engine reporting a missing scripted-model path and then going idle, so the hang is not a defect of this change; the repository gate here passes in full, including the pty-driven real-terminal gate.
- Drawing the first screen before the engine is asked anything does not change the scripted/non-interactive output, because that path writes the same lines in the same order.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 83
- Estimated input tokens (all calls): 6773087
- Provider input/output tokens: 8692191 / 75006
- Provider cache hit/miss tokens: 8492544 / 199647
- Estimated prompt at the end: 97584 tokens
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

Kept the work-state section delivered by the earlier attempts (the interactive first screen carries one section of at most two rows for the selected project — task in progress, last completed task with the completed count, next queued task with the still-queued count, no zero placeholders, a plain "no project selected" statement, no completed-task history, and the same rows updated in place while work moves) and addressed the remaining failure in this attempt. The session used to ask the engine to ensure its daemon before it drew anything, so a slow or stalled daemon left the first screen — section and input line — unpainted and the client unresponsive. The session now draws its first screen first and asks the engine for the daemon afterwards, and a new test asserts that the input line is already on screen at the moment the engine is asked, with the section present once the state has been read. No other behaviour changed: the engine is still asked for the daemon before work, the scripted/non-interactive output keeps its sentences and order, and the section's drawing, masking and in-place refresh are untouched. Verification: the task's own suite (25 tests in tests/test_work_section.py, including the new one) passes, and the full repository gate passes with 685 tests in about 473 s, including the pty-driven real-terminal client gate. The environment-project gate that failed the previous check could not be reproduced from this repository: its log shows the engine reporting a missing scripted-model path and then an idle child, and no code path here reaches that state; the repository gate, including every session-start test, is green.

## Files Changed

- `forgel_code/interactive.py`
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
- `["python3", "-c", "import unittest,subprocess,sys\nloader=unittest.TestLoader()\nsuite=loader.discover('tests')\nnames=[]\ndef walk(s):\n    for t in s:\n        if isinstance(t, unittest.TestSuite): walk(t)\n        else: names.append(t.id())\nwalk(suite)\nmods=sorted({n.rsplit('.',2)[0] for n in names})\nprint(len(names),'tests in',len(mods),'modules')\nfor m in mods:\n    try:\n        r=subprocess.run([sys.executable,'-m','unittest',m],capture_output=True,text=True,timeout=120)\n        ok = r.returncode==0\n        print(('PASS' if ok else 'FAIL'), m, '' if ok else r.stderr[-3000:])\n    except subprocess.TimeoutExpired:\n        print('HANG', m, flush=True)\n"]` → exit 0
- `["python3", "-c", "import os,subprocess,sys\nmods=sorted(f[:-3] for f in os.listdir('tests') if f.startswith('test_') and f.endswith('.py'))\nenv=dict(os.environ, PYTHONPATH=os.path.abspath('tests'))\nfails=[]\nfor m in mods:\n    try:\n        r=subprocess.run([sys.executable,'-m','unittest',m],capture_output=True,text=True,timeout=180,env=env)\n        ok=r.returncode==0\n        print(('PASS' if ok else 'FAIL'), m, flush=True)\n        if not ok: fails.append((m,r.stderr[-1500:]))\n    except subprocess.TimeoutExpired:\n        print('HANG', m, flush=True); fails.append((m,'timeout'))\nprint('---')\nfor m,e in fails: print(m); print(e)\n"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "diff", "-U3", "--", "forgel_code/interactive.py"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["git", "diff", "HEAD", "--stat"]` → exit 0
- `["git", "log", "--oneline", "-6"]` → exit 0
- `["git", "show", "--stat", "2bd023a"]` → exit 0
- `["git", "show", "2bd023a"]` → exit 0
- `["git", "log", "--format=%h %ad %an %s", "--date=iso", "-4"]` → exit 0
- `["grep", "-rn", "pty\\|openpty\\|forkpty", "--include=*.py", "tests/"]` → exit 0
- `["grep", "-n", "def test_\\|wait\\|expect\\|read_until\\|timeout", "tests/test_release_audit_session.py"]` → exit 0
- `["grep", "-rn", "env\\[\\|env=\\|environ", "--include=*.py", "tests/test_release_audit_installed.py", "tests/test_release_audit_session.py", "tests/test_install.py", "tests/test_install_engine.py"]` → exit 0
- `["git", "show", "--stat", "3da80f6"]` → exit 0
- `["git", "show", "3da80f6", "--", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-rn", "daemon", "--include=*.py", "--include=*.sh", "--include=*.md", "."]` → exit 0
- `["grep", "-n", "def enter\\|def leave\\|def is_tty\\|def read_keys\\|def eof\\|def size", "forgel_code/terminal.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_section", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_idle_session", "tests.test_interactive", "tests.test_no_daemon", "tests.test_cli", "tests.test_engine_confirmation", "tests.test_prompt_echo", "tests.test_minimum_engine", "tests.test_screen", "tests.test_input", "tests.test_redraw_scope"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "diff", "HEAD", "--stat"]` → exit 0
- `["git", "diff", "HEAD"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
.............................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 685 tests in 475.894s

OK

```

## Actions

- bash: cd /Users/okalistratov/Documents/sites/code && git status --porcelain && echo --- && git log --oneline -3 — see current working tree state and recent commits
- bash: cd /Users/okalistratov/Documents/sites/code && timeout 300 python3 -m unittest discover -s tests -v 2>&1 | tail -40 — find which test hangs by watching verbose output
- run: ['python3', '-c', "import unittest,subprocess,sys\nloader=unittest.TestLoader()\nsuite=loader.discover('tests')\nnames=[]\ndef walk(s):\n    for t in s:\n        if isinstance(t, unittest.TestSuite): walk(t)\n        else: names.append(t.id())\nwalk(suite)\nmods=sorted({n.rsplit('.',2)[0] for n in names})\nprint(len(names),'tests in',len(mods),'modules')\nfor m in mods:\n    try:\n        r=subprocess.run([sys.executable,'-m','unittest',m],capture_output=True,text=True,timeout=120)\n        ok = r.returncode==0\n        print(('PASS' if ok else 'FAIL'), m, '' if ok else r.stderr[-3000:])\n    except subprocess.TimeoutExpired:\n        print('HANG', m, flush=True)\n"] — identify which test module hangs in the repository gate
- run: ['python3', '-c', "import os,subprocess,sys\nmods=sorted(f[:-3] for f in os.listdir('tests') if f.startswith('test_') and f.endswith('.py'))\nenv=dict(os.environ, PYTHONPATH=os.path.abspath('tests'))\nfails=[]\nfor m in mods:\n    try:\n        r=subprocess.run([sys.executable,'-m','unittest',m],capture_output=True,text=True,timeout=180,env=env)\n        ok=r.returncode==0\n        print(('PASS' if ok else 'FAIL'), m, flush=True)\n        if not ok: fails.append((m,r.stderr[-1500:]))\n    except subprocess.TimeoutExpired:\n        print('HANG', m, flush=True); fails.append((m,'timeout'))\nprint('---')\nfor m,e in fails: print(m); print(e)\n"] — run each test module separately to find hangs or failures
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — reproduce the full repository gate run
- search_files: daemon|ensure_daemon|engine_ready|startup_failure @ forgel_code — check how the client starts the engine daemon and which guards exist
- search_files: missing-project|script mode @ . — locate the strings seen in the hung QA run to identify the test
- run: ['git', 'diff', '-U3', '--', 'forgel_code/interactive.py'] — see the exact current diff of the session module
- read_file: forgel_code/interactive.py — inspect the session start path around daemon handling
- run: ['git', 'status', '--porcelain'] — see which files are modified and staged
- run: ['git', 'diff', 'HEAD', '--stat'] — see the full change set against HEAD
- run: ['git', 'log', '--oneline', '-6'] — confirm recent commits contain the carried-over work
- search_files: def work_section|MAX_SECTION_ROWS|def read_work @ forgel_code — confirm the work-state section code is present in the tree
- run: ['git', 'show', '--stat', '2bd023a'] — see what the daemon-opt-out commit changed
- run: ['git', 'show', '2bd023a'] — read the daemon-opt-out change in detail
- recall — see what the previous attempt concluded at its end
- search_files: FORGEL_CODE_NO_DAEMON|NO_DAEMON @ . — check where the daemon opt-out is used or set
- run: ['git', 'log', '--format=%h %ad %an %s', '--date=iso', '-4'] — see commit authors and dates to judge provenance
- read_file: forgel_code/engine.py — read how the client runs the engine and starts the daemon
- read_file: README.md — read the documented daemon and test-environment behaviour
- run: ['grep', '-rn', 'pty\\|openpty\\|forkpty', '--include=*.py', 'tests/'] — find existing real-terminal harness code in the repository
- read_file: tests/test_release_audit_installed.py — see how the installed-client gate drives the client
- run: ['grep', '-n', 'def test_\\|wait\\|expect\\|read_until\\|timeout', 'tests/test_release_audit_session.py'] — see the pty gate's scenarios and how it waits for screen content
- run: ['ps', '-Ao', 'pid,ppid,etime,command'] — check for leftover engine daemons holding pipes after the gate run
- search_files: metaharness|environment test @ docs — find how the environment project's tests relate to this repository
- run: ['grep', '-rn', 'env\\[\\|env=\\|environ', '--include=*.py', 'tests/test_release_audit_installed.py', 'tests/test_release_audit_session.py', 'tests/test_install.py', 'tests/test_install_engine.py'] — find where the gates build the child environment for the launched client
- run: ['git', 'show', '--stat', '3da80f6'] — see the exact files of the agent commit
- run: ['git', 'show', '3da80f6', '--', 'forgel_code/interactive.py'] — check whether the daemon guard is part of the agent commit
- read_file: tests/test_work_section.py — see how the section tests drive the session and screen
- read_file: tests/test_work_section.py — see how the tests open the session and render the screen
- search_files: watchdog|environment @ docs — look for a recorded environment gate definition or log
- list_files — see what program artifacts exist in the repository
- search_files: daemon @ docs/engine-contract.md — read the contracted behaviour of the engine daemon
- run: ['grep', '-rn', 'daemon', '--include=*.py', '--include=*.sh', '--include=*.md', '.'] — find every place the client and stubs handle the daemon command
- read_file: tests/test_work_section.py — read the session test helpers to add a focused test
- read_file: tests/test_idle_session.py — see how a session's run loop is driven in tests
- search_files:     def paint\( @ forgel_code/interactive.py — check what paint writes, to keep stream output unchanged
- read_file: forgel_code/interactive.py — read paint to confirm what it writes per surface
- edit_file: forgel_code/interactive.py — draw the first screen before the engine is asked for a daemon
- run: ['grep', '-n', 'def enter\\|def leave\\|def is_tty\\|def read_keys\\|def eof\\|def size', 'forgel_code/terminal.py'] — check the terminal API used when a session starts and ends
- read_file: forgel_code/terminal.py — read the terminal start, end and key-reading behaviour
- read_file: forgel_code/terminal.py — read the raw/cooked handling for a fake tty
- search_files:     def read_keys\( @ forgel_code/interactive.py — check the key-reading loop used by a session
- read_file: forgel_code/interactive.py — read how a session collects keys so the test can end it
- read_file: tests/test_work_section.py — find the right place for the session-start test
- search_files: def test_the_selected_project_is_shown_before_its_state_arrives|def test_the_section_is_masked_before_it_is_kept @ tests/test_work_section.py — locate the neighbouring test to insert the new one
- read_file: tests/test_work_section.py — read the exact text around the insertion point
- edit_file: tests/test_work_section.py — add a test that the first screen is drawn before the engine is asked for a daemon
- run: ['python3', '-m', 'unittest', 'tests.test_work_section', '-v'] — run the task's own tests after the change
- run: ['python3', '-m', 'unittest', 'tests.test_idle_session', 'tests.test_interactive', 'tests.test_no_daemon', 'tests.test_cli', 'tests.test_engine_confirmation', 'tests.test_prompt_echo', 'tests.test_minimum_engine', 'tests.test_screen', 'tests.test_input', 'tests.test_redraw_scope'] — check the session start path across the affected suites
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — run the full repository gate
- run: ['git', 'diff', 'HEAD', '--stat'] — confirm the change set of this attempt
- run: ['git', 'diff', 'HEAD'] — review the final diff before finishing
