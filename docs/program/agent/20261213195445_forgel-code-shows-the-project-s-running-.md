# Agent Run: Forgel Code shows the project's running work as it moves

- Task: `20261213195445_forgel-code-shows-the-project-s-running-`
- Status: `done`
- Repository: `code`
- Steps: 151
- Finished: 2026-12-13T22:00:21+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The state of the work (current project, release and what the session is doing) is the live part's own header: it stands once above the task section and is replaced where it stands as it changes, instead of being appended to the journal, which is what stops the reprint and the scrolling; a state taller than the room it is given keeps its last rows, and on a display too short for everything the state gives its rows up before the section and the framed input window.
- While the owner waits, the active project's task and release state are read at the same cadence as the rest of the read beside the input; a read that fails leaves the work area unchanged and no error is raised into the session.
- The just-finished task is the most recently completed task the engine reports and the next queued task is the first queued task of the active project, which is how the section already composed them.
- A session on no project reads no project's tasks at all, so nothing of another project is named in the work area while every message the daemon reports is still shown.
- A selection over the work area stays and copies unchanged because an update writes only the work area's own rows, changes no row above the live part and never scrolls the screen; this was verified with the terminal's own selection in a real xterm, and the unit tests assert the writing and scrolling invariants that make it hold.

## Test Removals

- tests/test_redraw_scope.py::RedrawScopeTest::test_the_state_of_the_work_is_written_once_per_change: replaced -> tests/test_redraw_scope.py::RedrawScopeTest::test_the_state_of_the_work_is_shown_once_and_replaced_as_it_changes

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 151
- Estimated input tokens (all calls): 24422727
- Provider input/output tokens: 32828341 / 108141
- Provider cache hit/miss tokens: 32640512 / 187829
- Estimated prompt at the end: 203242 tokens
- State: not needed

## Specification (`docs/program/specs/20261213195445_forgel-code-shows-the-project-s-running-.md`)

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
| Created | 2026-12-13T21:25:01+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The client is meant to be the owner's live window on the engine's work, but its work area does not behave as one: while a project's work moves from one task to the next the area does not keep the running task, the just-finished task and the next queued task with their counts in place, a session started inside a repository attached to a project does not reliably show that project's work and only that work, a session started with no project does not show the daemon's work without inventing a project of its own, a selection over the area does not reliably survive movement of the work, and the session does not always end as a normal completion. The owner therefore cannot read the running work from the client or trust what it shows.

**Outcome:** The client's work area is a live, in-place view of the project's moving work: it names the task in progress, the task just finished and the next queued task with the completed and remaining counts, it changes in place as one task ends and the next begins without reprinting earlier output, it shows only the active project's work when the folder or a command names a project, it names no project and hides nothing when neither does, a selection over the area stays put and its text can be copied, and the interactive session ends as a normal completion instead of a reported terminal failure.

## Product Intent

The owner wants Forgel to be an operative tool while work runs: the engine sizes the owner's requests into a living roadmap of releases and works the first release, the chat agent answers about and acts on the running work in real time, and Forgel Code is the real interactive terminal client through which the owner sees and steers that work. This task delivers the client-side half of that intent: the work area must show the project's moving work truthfully and in place, leave the terminal behaviour the owner already relies on intact, and let the session finish normally.

## User Experience

The owner starts the client inside a repository attached to a project and sees that project named as active, with a two-row work area showing the task the engine is running, the task it has just finished and the next one queued, together with how many are finished and how many remain. When that task ends and the next begins while the client stays open, the same two rows change in place to the new running task, the task just finished and the next queued one with the new counts; nothing above is reprinted and the screen does not jump. The owner selects text over that area and it stays selected and copies as chosen. Started in a folder that belongs to no attached repository and without naming a project, the client names no active project and still shows the daemon's work without filtering it. When the owner leaves the session it closes normally, and the run is reported as a normal completion rather than as a terminal failure.

## Roadmap

—

## Goals

- The client's work area shows the active project's running, just-finished and next queued task with completed and remaining counts, in place, as the work moves.
- The work area stays limited to the active project's work, with that project named when the folder or a command sets it, and no project named when neither does.
- A session with no project shows the daemon's work without filtering and without being attributed to a project of the client's own.
- A selection over the work area survives the movement of work and copies the selected text.
- The interactive session ends as a normal completion, with no terminal failure reported and with the rest of the screen undisturbed.

## Non-Goals

- Sizing a request by volume into one release or a roadmap of several, recording later releases on the roadmap and planning only the first one — that is engine behaviour outside this client.
- Giving the chat agent live state about the roadmap, the release, the task and the flow of control, and letting it cancel a task, change requirements, replan, stop a release or update the roadmap — that is engine behaviour outside this client.
- Handling an owner message on the next iteration of the main loop — that is engine behaviour outside this client.
- Changing the recorded agent question mechanism, the project modes, the command surface or the terminal behaviour already delivered.
- Changing the release version or tag policy.
- Adding new screen regions, colours, borders or an identity block; the already delivered screen layout stays as it is.
- Starting a later roadmap release automatically once the first one is published.
- Letting an agent change the roadmap without an owner decision.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Startup must not print the whole history of completed tasks as one continuous list; instead a dedicated section of at most two rows shows the current task, the last completed task with a completed count, and the next task in the queue with a remaining-queued count. | User decision log D-028 and D-032 |
| — | The task section shows only the tasks of the current project; when no project is selected it says so instead of showing tasks of other projects. | User decision log D-029 and D-033 |
| — | The active project is determined automatically from the current folder: when the folder lies inside a repository attached to a project, that project is active at start. | User decision log D-037 |
| — | The client shows current progress on the task or release in real time, rather than sending the task to the engine and printing nothing further. | User decision log D-039 |
| — | Exactly two project modes: an explicitly set project (by command or from the folder) where only its messages are shown and everything is attributed to it, or no project where every daemon message is shown unfiltered. | User decision log D-047 |
| — | Inheriting the project from the engine's current project is removed, and when the project is set neither by the folder nor by a command the client shows every daemon message unfiltered. | User decision log D-048 and D-052 |
| — | The interactive client stays a thin UI over the engine's commands: it does not call the model, read project files or run checks itself. | User decision log D-002 |
| — | The reported terminal defects — a status message reprinted on almost any terminal action such as scrolling or selection, a selection that immediately disappears so text cannot be copied, and input lag — must be fixed rather than worked around. | User decision log D-018 |
| — | Verification must be a full real-terminal end-to-end run covering the main usage scenarios, and verification on stand-ins or simulated input does not count. | User decision log D-019, D-020 and D-051 |

## Functional Requirements

- **FR-1**: While the engine works on a project, the client's work area names the task now in progress, the most recently completed task and the next queued task of that project, and states how many tasks are completed and how many remain queued whenever there are any.
- **FR-2**: The work area occupies no more than two rows of the screen and replaces what it shows in place as the work moves; it never appends a growing list of earlier tasks.
- **FR-3**: When a task finishes and the next one begins while the session stays open, the work area shows the newly running task, the just-finished task and the next queued task with the updated completed and remaining counts, at the same place on the screen.
- **FR-4**: A selection the owner makes over the work area stays in place while the work moves, and the selected text can be copied as selected.
- **FR-5**: The task information in the work area covers only the active project's work; a task of another project never appears there.
- **FR-6**: A session started inside a folder that belongs to a repository attached to a project names that project as active and shows that project's running work.
- **FR-7**: A session started where neither the folder nor a command names a project names no active project and hides nothing: everything the daemon sends is shown, and none of it is attributed to a project of the client's own.
- **FR-8**: Updates to the work area never reprint earlier output, never scroll the screen and never change text outside the area.
- **FR-9**: A session that ends closes as a normal completion, and the run is reported as a normal completion rather than as a terminal failure.

## User Stories

- As the owner, I want the client's work area to name the task the engine is running, the one it just finished and the next one queued with their counts, so that I can see where the project's work stands without reading a wall of history.
- As the owner, I want the work area to change in place when one task ends and the next begins, so that I can follow the movement of work inside an open session.
- As the owner, I want a session started inside an attached repository to show only that project's work, so that another project's tasks never masquerade as mine.
- As the owner, I want a session started outside any attached repository and without naming a project to show everything the daemon sends and name no project, so that no work is hidden from me.
- As the owner, I want to select and copy text from the work area while updates arrive, so that I can take the state of the work with me.
- As the owner, I want the session to end as a normal completion, so that a finished run is not reported as a terminal failure.

## Acceptance Criteria

- **AC-1**: When a task finishes and the next one starts while the session stays open, the work area names the new task in progress, the just-finished task and the next queued task, with the updated completed and remaining counts, at the same place on the screen.
- **AC-2**: In a real interactive terminal session, a selection made over the work area stays in place while the work moves, and the selected text is copied unchanged.
- **AC-3**: A session started inside a repository attached to a project names that project as active and shows only that project's running work.
- **AC-4**: A session started where neither the folder nor a command names a project names no active project and still shows the daemon's work.
- **AC-5**: The session ends as a normal completion, with no terminal failure reported and with no output reprinted outside the work area.

## Work Packages

### 1. The work area shows the project's work as it moves
- While the engine works on a project, the client's work area names the task now in progress, the most recently completed task and the next queued task of that project, and states how many tasks are completed and how many remain queued whenever there are any.
- The work area occupies no more than two rows of the screen and replaces what it shows in place as the work moves; it never appends a growing list of earlier tasks.
- When a task finishes and the next one begins while the session stays open, the work area shows the newly running task, the just-finished task and the next queued task with the updated completed and remaining counts, at the same place on the screen.
- When a task finishes and the next one starts while the session stays open, the work area names the new task in progress, the just-finished task and the next queued task, with the updated completed and remaining counts, at the same place on the screen.

### 2. A selection over the work area survives the movement of work
- A selection the owner makes over the work area stays in place while the work moves, and the selected text can be copied as selected.
- In a real interactive terminal session, a selection made over the work area stays in place while the work moves, and the selected text is copied unchanged.

### 3. The work area follows the active project or names none
- The task information in the work area covers only the active project's work; a task of another project never appears there.
- A session started inside a folder that belongs to a repository attached to a project names that project as active and shows that project's running work.
- A session started where neither the folder nor a command names a project names no active project and hides nothing: everything the daemon sends is shown, and none of it is attributed to a project of the client's own.
- A session started inside a repository attached to a project names that project as active and shows only that project's running work.
- A session started where neither the folder nor a command names a project names no active project and still shows the daemon's work.

### 4. The session stays intact and ends as a normal completion
- Updates to the work area never reprint earlier output, never scroll the screen and never change text outside the area.
- A session that ends closes as a normal completion, and the run is reported as a normal completion rather than as a terminal failure.
- The session ends as a normal completion, with no terminal failure reported and with no output reprinted outside the work area.

## End-to-end Scope

—

## Scope Boundaries

- The client's work area names, at the same place on screen, the task now in progress, the most recently completed task and the next queued task, with completed and remaining counts when such tasks exist.
- The work area replaces its content in place as the work moves and never appends a growing history of finished tasks.
- Movement of work while the session stays open is reflected in the work area with the new task names and counts at the same place on screen.
- The work area's task information is limited to the active project's work.
- A session started inside a folder that belongs to a repository attached to a project names that project as active and shows that project's work.
- A session started with no project from either the folder or a command names no active project and shows the daemon's work unfiltered.
- A selection made over the work area stays in place and its text can be copied.
- The interactive session ends as a normal completion, with no terminal failure reported and no output reprinted outside the work area.
- Sizing a request by volume into one release or a roadmap of several, recording later releases on the roadmap and planning only the first one — that is engine behaviour outside this client.
- Giving the chat agent live state about the roadmap, the release, the task and the flow of control, and letting it cancel a task, change requirements, replan, stop a release or update the roadmap — that is engine behaviour outside this client.
- Handling an owner message on the next iteration of the main loop — that is engine behaviour outside this client.
- Changing the recorded agent question mechanism, the project modes, the command surface or the terminal behaviour already delivered.
- Changing the release version or tag policy.
- Adding new screen regions, colours, borders or an identity block; the already delivered screen layout stays as it is.
- Starting a later roadmap release automatically once the first one is published.
- Letting an agent change the roadmap without an owner decision.

## Risks

- Live updates to the work area can reprint earlier output, scroll the screen or clear the owner's selection, which would bring back the terminal defects the owner already rejected even while the work area's content is correct.
- A work area built from a state older than the answer reports something untrue about the running work, which the owner cannot distinguish from real progress.
- Filtering by project can leak another project's task when the folder, the repository and the project are attached differently than the client assumes.
- Deciding what belongs to the active project too narrowly hides running work, and too broadly mixes two projects' tasks, contradicting the project-only rule.
- The two-row limit can crowd out the very names the owner needs on a narrow terminal, so what is shown must keep the running, just-finished and next tasks readable.
- A real interactive terminal session may not be able to hold a selection while updates arrive; that is a blocker to be reported, never a reason to verify with a stand-in screen or simulated input.
- The terminal failure at the end of a session may sit outside the client's own behaviour; it must still be reproduced in the real session and closed there rather than declared environmental.
- If the work area only updates when the owner acts in the session, movement that happens while the session is idle goes unseen and the acceptance for movement cannot be met.

## Open Questions

- None.

## Assumptions

- The completed and remaining counts appear only when there are completed tasks or queued tasks.
- The next queued task means the next task of the active project, never the next task of another project.
- The work area is the task section of the already delivered screen; this task changes what it shows and how it stays in place, not its colours, its border or the identity block.
- When no task is running, the work area shows the most recently completed task together with the completed count.
- Holding a selection means the visible text of the work area does not change under the selection while the selection exists; an update that arrives meanwhile becomes visible once the selection is released.
- A session ends when the owner leaves it, and leaving it counts as a normal completion.
- A project named by the folder is shown as active from the start of the session, even before any work for it has been observed.
- A session with no project shows the daemon's work exactly as it arrives, so the absence of a project is stated as the client's own state and is not a filter over the daemon's messages.

## Related Documents

- AGENTS.md
- FORGEL.md
- CHANGELOG.md
- docs/engine-contract.md

## Revision History

- 1.0.0 — initial specification.
- 1.0.1 — grouped requirements and acceptance into four titled work packages with integer indices and at most four acceptance criteria each; removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.0.2 — reworded the risk about the two-row limit so that no implementation wording remains in the risks.


## Summary

Forgel Code now shows the active project's work as it moves, in place, and no longer reprints the state of the work.

What was wrong (reproduced in a real Xvfb+xterm session with the real client over a stub engine):
- The work area only moved while one of the owner's own requests ran; with the owner at the prompt, a task finishing and the next one starting left the section naming the old task for ever.
- The state of the work (project, release and status) was appended to the journal every time it changed, so from the first screen on it stood twice and each change added rows and scrolled the screen — output reprinted outside the work area, which also destroys a terminal selection.

What changed:
- `forgel_code/interactive.py`: the read the session makes while the owner waits now also reads the active project's task and release state and recomposes the working-state section for it, so the section shows the task in progress, the task just completed and the next queued task with the completed and remaining counts as the engine moves the work. Only the active project is read (`tasks --project <active>`); a session on no project reads no project's work, so nothing of another project is ever named and the daemon's reports stay unfiltered; a read that fails leaves the section as it stands.
- `forgel_code/screen.py`: a surface that draws in place keeps the state of the work in its live part — the state title and rows, the section, the question and the input window — so the state is drawn where it stands and replaced as it changes instead of being written into the journal beside itself. The journal still carries the state for a run captured as text. The state title is cut to the display, and on a display too short for everything the state gives its rows up before the section and the framed input window.
- `README.md`: states that the session keeps following the project's work while the owner waits, that the section is updated in place as the work moves, and that the state of the work stands once and is replaced where it stands.

Verification:
- New tests in `tests/test_work_as_it_moves.py` (11): the work area names the new running task, the just-completed one and the next queued one with updated counts on the same rows and the same number of screen rows; the update writes only rows of the work area, leaves every row above it untouched and does not scroll; a read that finds the same work writes nothing; a session on no project names no task and reads no project; only `tasks --project acme` is read; a task the engine reports as over leaves the running work; a failed read keeps the section; the state stands once and is replaced; an idle state writes nothing; the session ends with status 0 and nothing is written after it.
- `tests/test_redraw_scope.py`: the state of the work is part of the live part now, so the helper cuts the "finished" rows there and the state test checks that the state stands once, replaces what it left and stays among live rows. The finished-row guarantees themselves are unchanged and still asserted.
- Also ran the neighbouring suites touched by the painter and the session (screen, regions, display, resize, work section, live work, questions, interactive, idle session, session stream, conversation, actions, prompt echo, input, no-daemon, cli, paste, project, slash, identity block, proposal, localization, minimum engine, harness isolation, release-audit session) — all pass.
- Real-terminal probe (not part of the test command; the specification declares no end-to-end scope): the real client in a real xterm under Xvfb, its work area read with the terminal's own selection. While the owner sent nothing, a task finishing and the next starting changed the same two rows to the new running task, the just-finished one and the next queued one with updated counts; a selection made over the work area before the movement kept the same copied text afterwards; no row above the work area changed; the state stood once; typing the leaving word ended the client with exit status 0. A second run in a folder attached to no project showed "project: none (no project is set)", "no project selected" in the work area and the daemon's report of another project's work.

## Files Changed

- `README.md`
- `forgel_code/interactive.py`
- `forgel_code/screen.py`
- `tests/test_redraw_scope.py`
- `tests/test_work_as_it_moves.py`

## Commands

- `["python3", "-m", "unittest", "tests.test_work_section", "tests.test_live_work", "tests.test_idle_session", "tests.test_project", "tests.test_session_stream"]` → exit 0
- `["which", "xterm", "Xvfb", "xclip", "xsel"]` → exit 1
- `["ls", "-la", ".tmp_probe"]` → exit 0
- `["which", "xdotool"]` → exit 1
- `["python3", "-c", "import Xlib, sys; print(Xlib.__version__)"]` → exit 0
- `["python3", ".tmp_probe/probe.py"]` → exit 1
- `["python3", ".tmp_probe/probe.py"]` → exit 1
- `["python3", ".tmp_probe/probe.py"]` → exit 1
- `["python3", ".tmp_probe/probe.py"]` → exit 0
- `["python3", ".tmp_probe/probe2.py"]` → exit 0
- `["python3", ".tmp_probe/probe3.py"]` → exit 0
- `["python3", "-m", "pytest", "--version"]` → exit 0
- `["python3", ".tmp_probe/real.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_screen", "tests.test_regions", "tests.test_display", "tests.test_slash"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_resize_redraw", "tests.test_identity_block", "tests.test_redraw_scope", "tests.test_questions"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_resize_redraw"]` → exit 1
- `["python3", ".tmp_probe/layout.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_resize_redraw", "tests.test_screen", "tests.test_regions"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_resize_redraw", "tests.test_regions", "tests.test_screen", "tests.test_identity_block"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_redraw_scope"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_section"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work"]` → exit 0
- `["python3", ".tmp_probe/real.py"]` → exit 0
- `["python3", ".tmp_probe/real.py"]` → exit 0
- `["python3", ".tmp_probe/real.py"]` → exit 0
- `["python3", ".tmp_probe/real.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_questions", "tests.test_interactive", "tests.test_idle_session", "tests.test_session_stream"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_conversation", "tests.test_actions", "tests.test_prompt_echo", "tests.test_display", "tests.test_input", "tests.test_no_daemon", "tests.test_cli"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste", "tests.test_project", "tests.test_regions", "tests.test_identity_block", "tests.test_slash"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_redraw_scope", "tests.test_resize_redraw", "tests.test_regions", "tests.test_screen"]` → exit 0
- `["python3", ".tmp_probe/real.py"]` → exit 0
- `["python3", ".tmp_probe/real.py", "--no-project"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_proposal", "tests.test_localization", "tests.test_minimum_engine", "tests.test_harness_isolation"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "py_compile", "forgel_code/screen.py", "forgel_code/interactive.py", "tests/test_work_as_it_moves.py", "tests/test_redraw_scope.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_redraw_scope", "tests.test_work_section"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_screen", "tests.test_regions", "tests.test_display", "tests.test_work_as_it_moves", "tests.test_redraw_scope", "tests.test_resize_redraw"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_redraw_scope"]` → exit 0

## Final Test Output

```
......................
----------------------------------------------------------------------
Ran 22 tests in 13.194s

OK

```

## Actions

- read_files: 3 file(s) — Understand the screen/work area, session loop and project resolution.
- list_files — List tests to see existing coverage of work area and project.
- read_file: forgel_code/interactive.py — The session loop drives the work area and project.
- read_file: tests/test_work_section.py — Existing work-section test coverage.
- search_files: def (work_section|refresh|paint|run|resolve_active_project|section_state|_section|switch_project|idle|poll) @ forgel_code/interactive.py — Locate the section and session-loop functions.
- read_file: forgel_code/terminal.py — Check terminal handling — selection, mouse, exit status.
- search_files: section|idle_read|IDLE_STATE|no project selected|section_no_project @ forgel_code/interactive.py — Find where the section is computed and refreshed.
- read_file: forgel_code/interactive.py — Read work_section implementation.
- read_file: forgel_code/interactive.py — Read section composition and live-follow logic.
- read_file: forgel_code/interactive.py — Read the idle read logic.
- read_file: forgel_code/interactive.py — Read run() and the module-level run.
- search_files: select|mouse|1000h|1002h|1006h @ forgel_code — Look for existing selection/mouse handling.
- read_file: forgel_code/interactive.py — Read resolve_active_project and session fields.
- read_file: tests/display.py — Understand the test display model, including any selection modelling.
- read_file: tests/test_retained_text.py — Look at existing retention/selection-related tests.
- read_file: releases/0.7.0/plan.md — See how this task fits the release plan.
- bash: cd /Users/okalistratov/Documents/sites/code && python3 -m unittest tests.test_work_section tests.test_live_work tests.test_idle_session tests.test_project 2>&1 | tail -30 — See the baseline of related tests.
- run: ['python3', '-m', 'unittest', 'tests.test_work_section', 'tests.test_live_work', 'tests.test_idle_session', 'tests.test_project', 'tests.test_session_stream'] — Baseline of related tests.
- search_files: interactive|def main|exit|return 1|except @ forgel_code/cli.py — See how the interactive session's exit code is reported.
- read_file: forgel_code/cli.py — Read the interactive entry and exit-code path.
- read_file: forgel_code/interactive.py — Read the session constructor state.
- read_file: forgel_code/interactive.py — Read paint and state reading helpers.
- read_file: forgel_code/keys.py — Check key decoding, including mouse or terminal-report sequences.
- search_files: xterm|Xvfb|pty|pexpect|screen\.py.*select @ . — Find any real-terminal harness in this repository.
- search_files: selection @ CHANGELOG.md — See how selection was described in delivered releases.
- read_file: README.md — Read user documentation of the work area and selection behavior.
- search_files: def (end_requests|interrupt|leave|submit|accept|stop) @ forgel_code/interactive.py — Inspect session end paths.
- read_file: tests/test_live_work.py — Check existing live-work tests for movement behavior.
- run: ['bash', '-lc', 'which xterm Xvfb xclip xsel; python3 -c "import sys; print(sys.version)"'] — Check whether a real xterm/Xvfb is available to verify terminal selection behavior.
- run: ['which', 'xterm', 'Xvfb', 'xclip', 'xsel'] — Check whether a real terminal environment exists in the sandbox.
- run: ['ls', '-la', '.tmp_probe'] — Inspect the leftover probe directory in the repo.
- run: ['which', 'xdotool'] — Check for a mouse simulation tool for the terminal experiment.
- run: ['python3', '-c', 'import Xlib, sys; print(Xlib.__version__)'] — Check whether python-xlib is already available.
- write_file: .tmp_probe/probe.py — Build a probe of xterm's real selection behavior with in-place updates.
- write_file: .tmp_probe/probe.py — Fix the probe so it starts xterm with a real writer program.
- bash: cd /Users/okalistratov/Documents/sites/code && timeout 60 python3 .tmp_probe/probe.py 2>&1 | tail -20 — Run the terminal probe to learn the real selection contract.
- run: ['python3', '.tmp_probe/probe.py'] — Run the terminal probe to learn the real selection contract.
- run: ['/opt/X11/bin/Xvfb', ':99', '-screen', '0', '900x700x24', '-nolisten', 'tcp'] — See whether Xvfb can start in this sandbox.
- run: ['python3', '-c', "import subprocess,time,os;\np=subprocess.Popen(['/opt/X11/bin/Xvfb',':98','-screen','0','900x700x24'],stdout=subprocess.PIPE,stderr=subprocess.PIPE);\ntime.sleep(3);\nprint('alive', p.poll() is None, 'code', p.returncode);\nprint(p.communicate(timeout=1)[1][:300] if p.poll() is not None else 'running');\nprint(sorted(os.listdir('/tmp/.X11-unix')) if os.path.isdir('/tmp/.X11-unix') else 'no socket dir');\np.terminate()"] — Evaluate whether an X server can run here at all.
- search_files: copy|copies|selected|selection @ CHANGELOG.md — Find how selection and copying were verified before.
- search_files: selection|copy @ tests — Find existing tests modelling selection and copying.
- edit_file: .tmp_probe/probe.py — Diagnose why Xvfb did not start.
- run: ['python3', '.tmp_probe/probe.py'] — Retry the terminal probe with diagnostics.
- bash: cd /Users/okalistratov/Documents/sites/code && echo ok — Check shell availability in the sandbox.
- edit_file: .tmp_probe/probe.py — Start the X server on TCP only, since the unix socket directory is not writable.
- edit_file: .tmp_probe/probe.py — Start the X server on TCP only, since the unix socket directory is not writable.
- run: ['python3', '.tmp_probe/probe.py'] — Retry the probe with a TCP-only X server.
- edit_file: .tmp_probe/probe.py — Try the server without the unix socket so it listens on TCP.
- edit_file: .tmp_probe/probe.py — Try the server without the unix socket so it listens on TCP.
- run: ['python3', '.tmp_probe/probe.py'] — Retry the probe with the TCP-only X server.
- write_file: .tmp_probe/probe2.py — Determine whether xterm keeps a selection when the selected row is rewritten.
- run: ['python3', '.tmp_probe/probe2.py'] — Run the second probe of real selection behavior.
- write_file: .tmp_probe/probe3.py — Probe the client's own drawing pattern against the terminal's selection.
- run: ['python3', '.tmp_probe/probe3.py'] — Run the probe of the client's own in-place drawing.
- search_files: leave_requested|\"eof\"|exit code|return 1 @ forgel_code — Trace every way the session ends and its exit status.
- search_files: eof|leave|interrupt @ forgel_code/editor.py — See how the composer ends the session.
- search_files: returncode|waitpid|exit code|status 0 @ tests — See whether exit status is already asserted end to end.
- run: ['python3', '-m', 'pytest', '--version'] — Check test runner availability.
- read_file: forgel_code/compat.py — Read the minimum engine version and confirmation contract for the probe stub.
- read_file: forgel_code/__init__.py — Read the client version and minimum engine version for the probe.
- write_file: .tmp_probe/engine/stub.py — Stub engine for a real-terminal probe of the work area.
- write_file: .tmp_probe/engine/forgel — Launcher the client runs as its engine.
- write_file: .tmp_probe/real.py — Drive the real client in a real xterm to observe the work area as the work moves.
- run: ['python3', '.tmp_probe/real.py'] — Observe the real client's work area in a real terminal.
- read_file: forgel_code/screen.py — Re-read the state drawing helpers before changing them.
- edit_file: forgel_code/screen.py — Give the drawn surface the state area as part of its in-place live part.
- edit_file: forgel_code/screen.py — Stop a drawn surface from appending the state to the journal.
- edit_file: forgel_code/screen.py — Stop a drawn surface from appending the state to the journal.
- read_file: forgel_code/screen.py — Re-read ScreenPainter.paint before editing it.
- edit_file: forgel_code/screen.py — Draw the state area in the live part that is replaced in place.
- edit_file: forgel_code/screen.py — Keep the class documentation true of what is drawn in place.
- edit_file: forgel_code/interactive.py — Read and follow the active project's work while the owner waits.
- edit_file: forgel_code/interactive.py — Describe the idle read as it now behaves.
- edit_file: forgel_code/interactive.py — Follow the active project's work in the idle read.
- run: ['python3', '-m', 'unittest', 'tests.test_screen', 'tests.test_regions', 'tests.test_display', 'tests.test_slash'] — Check the screen tests against the new live state rows.
- run: ['python3', '-m', 'unittest', 'tests.test_resize_redraw', 'tests.test_identity_block', 'tests.test_redraw_scope', 'tests.test_questions'] — Check resize, identity and question drawing with the state in the live part.
- read_file: tests/test_redraw_scope.py — Understand the redraw-scope tests whose premise my change touches.
- edit_file: forgel_code/screen.py — Keep the input window whole before the state area takes rows.
- run: ['python3', '-m', 'unittest', 'tests.test_resize_redraw'] — Re-check the resize tests with the new budget.
- read_file: tests/test_resize_redraw.py — Read the narrow-window test to see the layout expectation.
- write_file: .tmp_probe/layout.py — Reproduce the tight-window layout to see where the input text is cut.
- run: ['python3', '.tmp_probe/layout.py'] — Inspect the tight-window layout.
- search_files: def no_residue @ tests/test_resize_redraw.py — Read how the tight-window test finds the input window.
- read_file: tests/test_resize_redraw.py — Read no_residue and its row reading.
- edit_file: forgel_code/screen.py — Keep the state title from wrapping in a narrow live part.
- run: ['python3', '-m', 'unittest', 'tests.test_resize_redraw', 'tests.test_screen', 'tests.test_regions'] — Re-check the layout tests after cutting the state title.
- read_file: tests/test_resize_redraw.py — Read the composition and paint helpers of the resize tests.
- edit_file: forgel_code/screen.py — Give the input window its room before the state area takes any.
- edit_file: forgel_code/screen.py — Give the input window its room before the state area takes any.
- run: ['python3', '-m', 'unittest', 'tests.test_resize_redraw', 'tests.test_regions', 'tests.test_screen', 'tests.test_identity_block'] — Re-run the layout tests with the new priority.
- read_file: tests/test_redraw_scope.py — Read the remaining redraw-scope expectations.
- read_file: tests/test_redraw_scope.py — Read the module docstring and labels before adapting the helper.
- edit_file: tests/test_redraw_scope.py — State what the test module now checks as the live part.
- edit_file: tests/test_redraw_scope.py — Treat the state area as live, and keep the finished-row guarantee for the journal.
- bash: cd /Users/okalistratov/Documents/sites/code && grep -n "input_top()" tests/test_redraw_scope.py — List the places that use the input top as the finished-row boundary.
- search_files: input_top\(\) @ tests/test_redraw_scope.py — Locate the finished-row boundaries in the tests.
- read_file: tests/test_redraw_scope.py — Read the exact lines around each boundary use.
- edit_file: tests/test_redraw_scope.py — Bound the rewrite check at the live part, which now opens with the state.
- read_file: tests/test_redraw_scope.py — Read the next boundary uses.
- edit_file: tests/test_redraw_scope.py — Bound the rewrite check at the live part.
- edit_file: tests/test_redraw_scope.py — Bound the growing-answer check at the live part.
- read_file: tests/test_redraw_scope.py — Read the state and resize tests to update their premise.
- edit_file: tests/test_redraw_scope.py — State is replaced in place now; assert it is shown once, never among finished rows.
- edit_file: tests/test_redraw_scope.py — A resize redraws the live part, never a finished row.
- edit_file: tests/test_redraw_scope.py — Bound the session-level typing check at the live part.
- run: ['python3', '-m', 'unittest', 'tests.test_redraw_scope'] — Check the adapted redraw-scope tests.
- run: ['python3', '-m', 'unittest', 'tests.test_work_section'] — Check the work-section tests with the state in the live part.
- run: ['python3', '-m', 'unittest', 'tests.test_live_work'] — Check the live-work tests with the state in the live part.
- run: ['python3', '.tmp_probe/real.py'] — Verify the work area in a real terminal after the change.
- edit_file: .tmp_probe/real.py — Drive the real keyboard to end the session in the terminal.
- edit_file: .tmp_probe/real.py — Placeholder to add the ending check.
- edit_file: .tmp_probe/real.py — Check how the real session ends.
- run: ['python3', '.tmp_probe/real.py'] — Check the real session's ending and exit status.
- edit_file: .tmp_probe/real.py — Focus the terminal before typing the leaving word.
- run: ['python3', '.tmp_probe/real.py'] — Check the real session's ending after focusing the terminal.
- edit_file: .tmp_probe/real.py — Give the terminal the keyboard before typing.
- run: ['python3', '.tmp_probe/real.py'] — Check the real session's ending with the keyboard focused.
- write_file: tests/test_work_as_it_moves.py — Add the tests for the work area following the work in place.
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves'] — Run the new tests.
- edit_file: tests/test_work_as_it_moves.py — Give the screen room for the whole section row.
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves'] — Re-run the new tests on a wider screen.
- edit_file: tests/test_work_as_it_moves.py — Exercise a real engine failure instead of a disabled engine.
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves'] — Re-run the new tests with the real failed-read case.
- run: ['python3', '-m', 'unittest', 'tests.test_questions', 'tests.test_interactive', 'tests.test_idle_session', 'tests.test_session_stream'] — Check the session-level tests against the state drawn in the live part.
- run: ['python3', '-m', 'unittest', 'tests.test_conversation', 'tests.test_actions', 'tests.test_prompt_echo', 'tests.test_display', 'tests.test_input', 'tests.test_no_daemon', 'tests.test_cli'] — Check the remaining session and command tests for regressions.
- run: ['python3', '-m', 'unittest', 'tests.test_paste', 'tests.test_project', 'tests.test_regions', 'tests.test_identity_block', 'tests.test_slash'] — Check paste, project and region tests against the change.
- read_file: forgel_code/screen.py — Review the new state helper.
- read_file: forgel_code/screen.py — Review the new live-part composition.
- edit_file: forgel_code/screen.py — Simplify the state room calculation.
- edit_file: forgel_code/screen.py — Keep the drawing documentation true of the live part.
- read_file: forgel_code/screen.py — Check the edited docstring reads correctly.
- edit_file: forgel_code/screen.py — Keep the paragraph properly flowed.
- read_file: README.md — Update the documented behaviour of the work area and the idle session.
- edit_file: README.md — Document that the session follows the project's work while the owner waits.
- edit_file: README.md — Document the in-place work area and state area.
- edit_file: tests/test_work_as_it_moves.py — Keep the live-row test to the live part only.
- edit_file: tests/test_work_as_it_moves.py — Drop a constant the tests never use.
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves', 'tests.test_redraw_scope', 'tests.test_resize_redraw', 'tests.test_regions', 'tests.test_screen'] — Re-run the affected test modules after the cleanup.
- run: ['python3', '.tmp_probe/real.py'] — Re-verify the real terminal after the cleanup.
- edit_file: .tmp_probe/engine/stub.py — Let the stub report another project while the session is on none.
- edit_file: .tmp_probe/real.py — Add a real check of a session started on no project.
- edit_file: .tmp_probe/real.py — Add a real check of a session started on no project.
- run: ['python3', '.tmp_probe/real.py', '--no-project'] — Check a real session started on no project.
- list_files — List the probe files to remove before finishing.
- delete_file: .tmp_probe/real.py — Remove the temporary probe script.
- delete_file: .tmp_probe/probe.py — Remove the temporary probe script.
- delete_file: .tmp_probe/probe2.py — Remove the temporary probe script.
- delete_file: .tmp_probe/probe3.py — Remove the temporary probe script.
- delete_file: .tmp_probe/layout.py — Remove the temporary layout probe.
- delete_file: .tmp_probe/writer.py — Remove the temporary writer script.
- delete_file: .tmp_probe/engine/stub.py — Remove the temporary stub engine.
- delete_file: .tmp_probe/engine/forgel — Remove the temporary engine launcher.
- delete_file: .tmp_probe/state.json — Remove the temporary probe state.
- delete_file: .tmp_probe/home/session/conversations/965ef2aaa465b1997b53f2597bec6ea3.jsonl — Remove the conversation the probe session kept.
- read_file: forgel_code/interactive.py — Review the new idle following method.
- read_file: forgel_code/interactive.py — Review the idle read wiring.
- search_files: ^### `forgel (tasks|status|session|projects) @ docs/engine-contract.md — Check whether one engine command reports both tasks and the release.
- search_files: tasks|status @ docs/engine-contract.md — Find the documented task and status commands.
- read_file: docs/engine-contract.md — Read the documented tasks and status answers.
- run: ['python3', '-m', 'unittest', 'tests.test_proposal', 'tests.test_localization', 'tests.test_minimum_engine', 'tests.test_harness_isolation'] — Check further session-level modules for regressions.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session'] — Check the installed client driven on a real terminal over a pty.
- run: ['python3', '-m', 'py_compile', 'forgel_code/screen.py', 'forgel_code/interactive.py', 'tests/test_work_as_it_moves.py', 'tests/test_redraw_scope.py'] — Check the changed files compile.
- search_files: line-length|flake8|black|ruff @ pyproject.toml — Check the repository's formatting rules.
- search_files: ^.{89,}$ @ tests/test_work_as_it_moves.py — Find over-long lines in the new test module.
- search_files: ^.{89,}$ @ forgel_code/screen.py — Find over-long lines in the painter.
- edit_file: tests/test_work_as_it_moves.py — Wrap a long line.
- edit_file: tests/test_work_as_it_moves.py — Wrap a long line.
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves', 'tests.test_redraw_scope', 'tests.test_work_section'] — Final run of the tests this change touches most.
- read_file: forgel_code/screen.py — Final review of the live-part composition.
- read_file: forgel_code/screen.py — Final review of the journal state guard.
- search_files: def _work @ forgel_code/screen.py — Confirm the journal no longer writes the state on a drawn surface.
- read_file: forgel_code/screen.py — Read the guarded journal state write.
- read_file: forgel_code/screen.py — Keep the journal painter's documentation true.
- read_file: forgel_code/screen.py — Read the journal painter class docstring.
- edit_file: forgel_code/screen.py — Describe the two surfaces' handling of the state honestly.
- run: ['python3', '-m', 'unittest', 'tests.test_screen', 'tests.test_regions', 'tests.test_display', 'tests.test_work_as_it_moves', 'tests.test_redraw_scope', 'tests.test_resize_redraw'] — Final check of the painter tests after the documentation edit.
- list_files — Confirm the probe files are gone.
- edit_file: tests/test_work_as_it_moves.py — Let the session open in the test's own place.
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves'] — Re-run the new tests after the constructor change.
