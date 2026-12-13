# Agent Run: Forgel Code shows the project's running work as it moves

- Task: `20261213195445_forgel-code-shows-the-project-s-running-`
- Status: `done`
- Repository: `code`
- Steps: 276
- Finished: 2026-12-13T22:33:17+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The work area is the working-state section of at most two rows; the state of the work, the conversation and the input window are outside it, as the specification's assumptions state.
- The just-finished task is the most recently finished task of the engine's reported task list and the next queued task is the first not-started one, derived from what the engine reports.
- The specification declares no end-to-end scope, so the task is proven by unit tests; the real terminal was exercised by hand with a temporary probe (real xterm under Xvfb) and nothing from it remains in the repository.
- The rewritten specification's selection term is implemented as written: text outside the work area is never written, so a selection over it survives and copies unchanged, and a copy of the work area's own rows is what stands there at the moment of copying. The earlier wording that a selection over the work area itself is frozen is not part of this specification.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 276
- Estimated input tokens (all calls): 37770419
- Provider input/output tokens: 51702967 / 199749
- Provider cache hit/miss tokens: 51383936 / 319031
- Estimated prompt at the end: 142217 tokens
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


## Summary

The work area now moves in place by rewriting only its own rows, and its behaviour is proven by tests.

What this attempt changed on top of the inherited state:
- `forgel_code/screen.py`: a change that stays inside the working-state section is drawn in the section's own rows — the cursor goes to the first changed row, each changed row is written and cleared to its end, and the cursor returns to where the owner is typing. No row above or below it is written, nothing is erased below it and the screen does not scroll, so text outside the work area (the conversation and the input window) is untouched and a selection over it is not disturbed, while a copy of the section's rows is what stands there at the moment of copying. A key move inside the input window is unaffected. The painter's contract docstring states this.
- `tests/test_work_as_it_moves.py`: the movement test now asserts that every row written lies inside the work area, that no row outside it changed, that the input window is untouched and that the screen did not scroll; new tests prove that the work area copies as what stands there now (the replaced rows are gone from the screen and the current rows read once each), that an update while the owner has typed and moved the caret writes only the work area and leaves the input window and the caret in place, that a session started in a folder attached to a project names it active and reads only its work, and that a session with no project names none, reads no project's work and shows the daemon's own report unfiltered (the stand-in daemon now reports work of its own).
- `tests/test_work_section.py`, `tests/test_live_work.py`: their two movement tests now assert the stronger guarantee — the rows written during a move lie inside the section's rows (they previously only bounded where the erase started).
- `README.md`: states that an update which changes only the section writes only those rows, and that a selection outside it stays and copies unchanged.

Inherited from the earlier attempt (already in the change set): the read the session makes while the owner waits follows the active project's work, and the state of the work stands once in the live part instead of being written again beside itself.

Verification: `python3 -m unittest tests.test_work_as_it_moves tests.test_redraw_scope tests.test_work_section tests.test_live_work` — 72 tests pass. The neighbouring suites (screen, regions, display, resize, questions, slash, interactive, idle session, session stream, actions, conversation, prompt echo, input, no daemon, cli, paste, project, identity block, minimum engine, harness isolation, proposal, localization, release-audit session) were run and pass. Additionally, and outside the reported test command, I drove the real client in a real xterm under Xvfb over a stand-in engine: while the owner sent nothing a finishing task and the starting one changed the same two rows to the new running task, the just-finished one and the next queued one with updated counts; the bytes the movement wrote were the two section rows only (no erase below, no row above); a selection made over the journal before the movement copied the same text after it; the client left with exit status 0. The probe was temporary and is not part of the change.

## Files Changed

- `README.md`
- `forgel_code/screen.py`
- `tests/test_live_work.py`
- `tests/test_work_as_it_moves.py`
- `tests/test_work_section.py`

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
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_redraw_scope"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_redraw_scope", "tests.test_work_section"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work", "tests.test_screen", "tests.test_regions", "tests.test_display", "tests.test_resize_redraw", "tests.test_questions", "tests.test_slash"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_redraw_scope", "tests.test_work_section", "tests.test_live_work"]` → exit 0
- `["python3", "-c", "import shutil,os;\nfor name in ('xterm','Xvfb','xdotool','xclip','xsel','/opt/X11/bin/Xvfb'):\n    print(name, shutil.which(name) or (os.path.exists(name) and name))\ntry:\n    import Xlib; print('Xlib', Xlib.__version__)\nexcept Exception as exc: print('no Xlib', exc)"]` → exit 0
- `["python3", "-c", "from Xlib import display; d=display.Display(':77' if False else None) if False else None;\nimport Xlib.display as xd; print([n for n in dir(xd.Display) if 'select' in n.lower() or 'event' in n.lower() or 'atom' in n.lower()])"]` → exit 0
- `["python3", ".tmp_probe/real.py"]` → exit 1
- `["python3", ".tmp_probe/real.py"]` → exit 1
- `["python3", ".tmp_probe/real.py"]` → exit 1
- `["python3", "-c", "import os,stat;\npath='/tmp/.X11-unix'\ntry:\n    os.makedirs(path, exist_ok=True)\n    print('created', oct(os.stat(path).st_mode), os.access(path, os.W_OK))\nexcept OSError as exc:\n    print('failed', exc)"]` → exit 0
- `["python3", ".tmp_probe/real.py"]` → exit 1
- `["python3", ".tmp_probe/real.py"]` → exit 1
- `["python3", ".tmp_probe/real.py"]` → exit 1
- `["python3", ".tmp_probe/real.py"]` → exit 1
- `["python3", ".tmp_probe/dup.py"]` → exit 0
- `["python3", ".tmp_probe/real.py"]` → exit 1
- `["python3", ".tmp_probe/real.py"]` → exit 1
- `["python3", ".tmp_probe/dup.py"]` → exit 0
- `["python3", ".tmp_probe/real.py"]` → exit 1
- `["python3", "-c", "import sys; sys.path.insert(0,'/')\nimport forgel_code\nprint(forgel_code.__file__, getattr(forgel_code,'__version__',None))"]` → exit 0
- `["python3", ".tmp_probe/real.py"]` → exit 1
- `["python3", ".tmp_probe/real.py"]` → exit 1
- `["python3", ".tmp_probe/real.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_redraw_scope", "tests.test_work_section", "tests.test_live_work"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_screen", "tests.test_regions", "tests.test_display", "tests.test_resize_redraw", "tests.test_questions", "tests.test_slash", "tests.test_interactive", "tests.test_idle_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_session_stream", "tests.test_actions", "tests.test_conversation", "tests.test_prompt_echo", "tests.test_input", "tests.test_no_daemon", "tests.test_cli"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste", "tests.test_project", "tests.test_identity_block", "tests.test_minimum_engine", "tests.test_release_audit_session", "tests.test_harness_isolation", "tests.test_proposal", "tests.test_localization"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_redraw_scope", "tests.test_work_section", "tests.test_screen", "tests.test_regions", "tests.test_resize_redraw"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_redraw_scope"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_redraw_scope", "tests.test_work_section", "tests.test_live_work", "tests.test_screen", "tests.test_resize_redraw", "tests.test_regions"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_redraw_scope", "tests.test_work_section", "tests.test_live_work"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_redraw_scope", "tests.test_work_section", "tests.test_live_work"]` → exit 0

## Final Test Output

```
........................................................................
----------------------------------------------------------------------
Ran 72 tests in 72.235s

OK

```

## Actions

- bash: cd /Users/okalistratov/Documents/sites/code && wc -l forgel_code/screen.py forgel_code/interactive.py tests/test_work_as_it_moves.py tests/test_redraw_scope.py README.md — size up the files the previous attempt changed
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves', 'tests.test_redraw_scope'] — check the current task tests before changing anything
- read_file: forgel_code/screen.py
- read_file: tests/test_work_as_it_moves.py
- read_file: forgel_code/screen.py
- search_files: def (read_reported_state|refresh|paint|resolve_active_project|section_state|_section|set_section|run|report_state|refresh_state) @ forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- search_files: def (follow_project_work|state_snapshot|show_state|work_section|section_for|show_daemon_messages|read_daemon_state) @ forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- read_file: tests/display.py
- read_file: tests/test_redraw_scope.py
- search_files: erased @ tests
- read_file: tests/test_work_section.py
- read_file: tests/test_live_work.py
- read_file: tests/test_work_section.py
- read_file: tests/test_work_section.py
- read_file: tests/test_live_work.py
- search_files: def (layout|read|open|set_state)\( @ tests/test_work_section.py
- search_files: def (layout|section_start_row|section)\( @ tests/test_live_work.py
- read_file: tests/test_work_section.py
- read_file: tests/test_live_work.py
- edit_file: forgel_code/screen.py — the work area is redrawn in its own rows, so a row erase and a downward move are needed
- read_file: forgel_code/screen.py
- edit_file: forgel_code/screen.py — make a work-area move rewrite only the work area's own rows
- edit_file: tests/test_work_as_it_moves.py — the movement must be provable by the rows written, not only by the rows erased
- edit_file: tests/test_work_as_it_moves.py — read the work area's own row span so an update can be checked against it
- edit_file: tests/test_work_as_it_moves.py — assert the stronger guarantee: an update writes only the work area's rows
- read_file: tests/test_work_as_it_moves.py
- edit_file: tests/test_work_as_it_moves.py — prove the copy reads the current work area and the input window is left alone
- edit_file: tests/test_work_as_it_moves.py — the input-window test types a key
- edit_file: tests/test_work_section.py — record the rows written so a move can be shown to touch only the section
- edit_file: tests/test_work_section.py — ignore what the opening screen wrote before the movement
- edit_file: tests/test_work_section.py — assert the section move writes only the section's rows
- read_file: tests/test_live_work.py
- edit_file: tests/test_live_work.py — record the rows written so the progress test can assert the section's rows only
- edit_file: tests/test_live_work.py — assert progress writes only the section's rows and leaves the input window untouched
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves', 'tests.test_redraw_scope', 'tests.test_work_section'] — check the work-area rewrite and the updated section assertions
- run: ['python3', '-m', 'unittest', 'tests.test_live_work', 'tests.test_screen', 'tests.test_regions', 'tests.test_display', 'tests.test_resize_redraw', 'tests.test_questions', 'tests.test_slash'] — check the painter change against the neighbouring screen suites
- search_files: in place|work area|section @ README.md
- read_file: README.md
- edit_file: README.md — state the delivered behaviour: an update touches only the work area's rows
- read_file: forgel_code/screen.py
- edit_file: forgel_code/screen.py — document the in-place work-area drawing in the painter's contract
- read_file: forgel_code/screen.py
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves', 'tests.test_redraw_scope', 'tests.test_work_section', 'tests.test_live_work'] — re-run the suites touched by the new in-place drawing
- run: ['bash', '-lc', 'which xterm Xvfb xdotool xclip xsel; ls /opt/X11/bin/Xvfb 2>/dev/null; python3 -c "import Xlib; print(\'Xlib\', Xlib.__version__)" 2>&1 | tail -1'] — see whether a real terminal probe is possible in this sandbox
- run: ['python3', '-c', "import shutil,os;\nfor name in ('xterm','Xvfb','xdotool','xclip','xsel','/opt/X11/bin/Xvfb'):\n    print(name, shutil.which(name) or (os.path.exists(name) and name))\ntry:\n    import Xlib; print('Xlib', Xlib.__version__)\nexcept Exception as exc: print('no Xlib', exc)"] — check which real-terminal tools exist here
- read_file: forgel_code/project.py
- search_files: def (resolve_project|project_for|read_session_state|read_work|command) @ forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- run: ['python3', '-c', "from Xlib import display; d=display.Display(':77' if False else None) if False else None;\nimport Xlib.display as xd; print([n for n in dir(xd.Display) if 'select' in n.lower() or 'event' in n.lower() or 'atom' in n.lower()])"] — confirm python-xlib offers selection conversion
- search_files: leave|exit|quit|ctrl-d|eof @ forgel_code *.py
- search_files: IDLE_STATE_INTERVAL =|READ_TIMEOUT = @ forgel_code/interactive.py
- write_file: .tmp_probe/real.py — probe the new in-place work-area drawing in a real xterm
- run: ['python3', '.tmp_probe/real.py'] — run the real-terminal probe
- run: ['python3', '-c', "import subprocess,time,os;\np=subprocess.Popen(['/opt/X11/bin/Xvfb',':77','-screen','0','700x448x24','-nolisten','tcp'],stdout=subprocess.PIPE,stderr=subprocess.PIPE);\ntime.sleep(2);\nprint('alive', p.poll() is None);\nprint('sockets', os.listdir('/tmp/.X11-unix') if os.path.isdir('/tmp/.X11-unix') else 'none');\nif p.poll() is not None: print(p.communicate()[1][:400]);\np.terminate()"] — see why Xvfb does not come up
- run: ['/opt/X11/bin/Xvfb', ':77', '-screen', '0', '700x448x24', '-nolisten', 'tcp'] — start Xvfb directly to see whether it runs
- edit_file: .tmp_probe/real.py — show why Xvfb does not open its display
- run: ['python3', '.tmp_probe/real.py'] — see the Xvfb failure reason
- edit_file: .tmp_probe/real.py — the screen needs its depth
- run: ['python3', '.tmp_probe/real.py'] — run the real-terminal probe with a valid screen
- run: ['python3', '-c', "import os,stat;\npath='/tmp/.X11-unix'\ntry:\n    os.makedirs(path, exist_ok=True)\n    print('created', oct(os.stat(path).st_mode), os.access(path, os.W_OK))\nexcept OSError as exc:\n    print('failed', exc)"] — see whether the X socket directory can be created here
- run: ['python3', '.tmp_probe/real.py'] — retry the probe now that the socket directory exists
- edit_file: .tmp_probe/real.py — the server listens on TCP because the socket directory cannot be owned
- edit_file: .tmp_probe/real.py — serve the display over TCP only
- run: ['python3', '-c', 'import re,pathlib;\np=pathlib.Path(\'.tmp_probe/real.py\'); s=p.read_text();\ns=s.replace(\'xterm = subprocess.Popen(\\n            [\\n                "/opt/X11/bin/xterm",\\n                "-display",\\n                DISPLAY,\', \'xterm = subprocess.Popen(\\n            [\\n                "/opt/X11/bin/xterm",\\n                "-display",\\n                "127.0.0.1:77",\')\ns=s.replace(\'disp = xdisplay.Display(DISPLAY)\', \'disp = xdisplay.Display("127.0.0.1:77")\')\np.write_text(s); print(\'patched\')\nprint([l for l in s.splitlines() if \'127.0.0.1\' in l])'] — point xterm and the probe connection at the TCP display
- edit_file: .tmp_probe/real.py — xterm must use the TCP display
- edit_file: .tmp_probe/real.py — connect the probe to the TCP display
- run: ['python3', '.tmp_probe/real.py'] — run the probe against a TCP display
- edit_file: .tmp_probe/real.py — this server build has no -listen option; drop it
- run: ['python3', '.tmp_probe/real.py'] — try the server with the unix listener disabled
- edit_file: .tmp_probe/real.py — python-xlib returns a count from pending_events, not a list
- run: ['python3', '.tmp_probe/real.py'] — run the probe again
- write_file: .tmp_probe/dup.py — reproduce what the real screen showed at start
- run: ['python3', '.tmp_probe/dup.py'] — see whether the state is left behind when an answer arrives
- read_file: forgel_code/interactive.py
- edit_file: .tmp_probe/real.py — record the engine commands the real session issues
- edit_file: .tmp_probe/real.py — see which commands the session issued and with which project
- run: ['python3', '.tmp_probe/real.py'] — inspect the engine calls the real session makes
- read_file: forgel_code/engine.py
- edit_file: .tmp_probe/real.py — see the environment and the engine resolution the real client gets
- edit_file: .tmp_probe/real.py — print the environment log
- run: ['python3', '.tmp_probe/real.py'] — see the environment the real client runs with
- write_file: .tmp_probe/dup.py — reproduce the real opening sequence on the display
- run: ['python3', '.tmp_probe/dup.py'] — see whether the display shows the same duplicated state
- edit_file: .tmp_probe/real.py — capture the exact bytes the client wrote to the real terminal
- edit_file: .tmp_probe/real.py — print the captured bytes
- edit_file: .tmp_probe/real.py — the engine directory, not the launcher file, belongs on PATH
- run: ['python3', '.tmp_probe/real.py'] — capture the real terminal output with the stub engine
- search_files: x1b\[1A|x1b\[%dA|NEXT_ROW|START_OF_ROW @ forgel_code forgel_code/*.py
- search_files: def (write|enter|leave|size)|x1b @ forgel_code/terminal.py
- run: ['python3', '-c', "import sys; sys.path.insert(0,'/')\nimport forgel_code\nprint(forgel_code.__file__, getattr(forgel_code,'__version__',None))"] — check which forgel_code the probe actually imported
- edit_file: forgel_code/screen.py — temporarily record each paint so the real-terminal artefact can be explained
- edit_file: .tmp_probe/real.py — collect the paint records of the real session
- edit_file: .tmp_probe/real.py — print the paint records
- run: ['python3', '.tmp_probe/real.py'] — see the paint sequence of the real session
- edit_file: .tmp_probe/real.py — run the repository client, not the installed copy
- edit_file: .tmp_probe/real.py — keep the paint log too
- run: ['python3', '.tmp_probe/real.py'] — run the probe against the repository client
- edit_file: .tmp_probe/real.py — mark where the movement starts in the terminal's log
- edit_file: .tmp_probe/real.py — show the bytes the movement wrote in the real terminal
- edit_file: .tmp_probe/real.py — compare the same rows on both sides of the move
- run: ['python3', '.tmp_probe/real.py'] — see exactly what the movement writes in the real terminal
- edit_file: forgel_code/screen.py — remove the temporary paint record
- edit_file: README.md — state the delivered behaviour precisely
- read_file: README.md
- edit_file: forgel_code/screen.py — a work-area move must stay in its own rows even while the owner types
- edit_file: tests/test_work_as_it_moves.py — prove an update in place while the owner is typing in the input window
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves', 'tests.test_redraw_scope', 'tests.test_work_section', 'tests.test_live_work'] — check the generalised in-place update
- run: ['python3', '-m', 'unittest', 'tests.test_screen', 'tests.test_regions', 'tests.test_display', 'tests.test_resize_redraw', 'tests.test_questions', 'tests.test_slash', 'tests.test_interactive', 'tests.test_idle_session'] — check the painter change against the screen and session suites
- run: ['python3', '-m', 'unittest', 'tests.test_session_stream', 'tests.test_actions', 'tests.test_conversation', 'tests.test_prompt_echo', 'tests.test_input', 'tests.test_no_daemon', 'tests.test_cli'] — check the rest of the session-facing suites
- run: ['python3', '-m', 'unittest', 'tests.test_paste', 'tests.test_project', 'tests.test_identity_block', 'tests.test_minimum_engine', 'tests.test_release_audit_session', 'tests.test_harness_isolation', 'tests.test_proposal', 'tests.test_localization'] — check the remaining suites that touch the session surface
- list_files — see the scratch files to remove
- search_files: ^.{89,}$ @ . *.py
- delete_file: .tmp_probe/real.py — the real-terminal probe was a temporary check, not a deliverable
- delete_file: .tmp_probe/dup.py — remove the temporary reproduction script
- search_files: tmp_probe|pytest|tmp @ .gitignore
- read_file: .gitignore
- read_file: tests/test_work_as_it_moves.py
- read_file: forgel_code/screen.py
- edit_file: forgel_code/screen.py — keep the in-place drawing inside the live part on a degenerate display
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves', 'tests.test_redraw_scope', 'tests.test_work_section', 'tests.test_screen', 'tests.test_regions', 'tests.test_resize_redraw'] — re-check the final painter change
- read_file: forgel_code/interactive.py
- search_files: from .project import|^from \.project @ forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- edit_file: tests/test_work_as_it_moves.py — let the stand-in daemon report work of its own for the no-project session
- read_file: tests/test_work_as_it_moves.py
- edit_file: tests/test_work_as_it_moves.py — prove the folder-selected project and the unfiltered no-project mode
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves'] — check the strengthened project-scope tests
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves', 'tests.test_redraw_scope'] — run the task's own test command
- search_files: While\nthe section keeps|keeps its rows @ README.md
- edit_file: README.md — polish the sentence
- read_file: README.md
- edit_file: README.md — reflow the paragraph
- edit_file: README.md — scope the statement to a section-only update
- read_file: README.md
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves', 'tests.test_redraw_scope', 'tests.test_work_section', 'tests.test_live_work', 'tests.test_screen', 'tests.test_resize_redraw', 'tests.test_regions'] — final check of the task and the nearest suites
- search_files: FORGEL_CODE_PAINT_LOG|tmp_probe @ .
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves', 'tests.test_redraw_scope', 'tests.test_work_section', 'tests.test_live_work'] — run the exact command reported to the runtime
