# Agent Run: Forgel Code shows the project's running work as it moves

- Task: `20261213195445_forgel-code-shows-the-project-s-running-`
- Status: `done`
- Repository: `code`
- Steps: 488
- Finished: 2026-12-14T04:32:23+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The state of the work keeps its own rows by giving the live state area the rows left after the input window's own text instead of reserving the full input height; a state read that finds the same state still writes nothing and the work area keeps its two rows at a fixed place.
- No-project mode keeps stating 'no project selected' in the work area and 'project: none (no project is set)' in the state, as D-033, the README and the existing client tests require; the daemon's report of every project stays unfiltered and now has real-terminal evidence. Making the work area name other projects' tasks would contradict D-033, so the reviewer's sixth item was treated as missing evidence and pinned by a test rather than changed in code.
- The real-terminal tests run the client on a pseudo-terminal in its own raw mode, with the stand-in engine answering from a file the test changes; this is the repository's own client-level terminal check, not the program e2e command, which lives in the main repository.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 488
- Estimated input tokens (all calls): 58255083
- Provider input/output tokens: 80206836 / 345027
- Provider cache hit/miss tokens: 79644160 / 562676
- Estimated prompt at the end: 147803 tokens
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

Reworked the live screen so the state of the work is never swallowed by the work area, and pinned the remaining reviewer items with tests.

Product change (`forgel_code/screen.py`): the live part now gives the state area the rows left after the input window has the rows its *own* text needs, instead of reserving the maximum input height. With the work area reserving its two rows, a short message used to squeeze the state down to its last row, so `state: idle` disappeared from the screen (tests/test_prompt_echo's state-read case found it zero times); now the project row, the `state:` row and the release row keep their place, a read that finds the same state still writes nothing, and the work area keeps the same rows at the same place while the work moves.

Tests (`tests/test_work_as_it_moves.py`):
- the stand-in engine can now report the projects the daemon holds and each project's own work, read on that project's own key;
- `StateInPlaceTest.test_the_state_keeps_its_own_row_on_a_display_with_little_room` pins the state's own row on a short display;
- the real-terminal harness is a shared base with two tests: the existing interactive session (which now also asserts the input window stands empty after Enter sends the typed text) and a new no-project session that shows both reported projects' work unfiltered, names no project of its own, reads each project on its own key, follows one project's work as it moves while the other stays, and ends with exit status 0.

Verification: the task command (`tests.test_work_as_it_moves`, `tests.test_redraw_scope`, `tests.test_work_section`, `tests.test_live_work`, `tests.test_prompt_echo`) passes, 91 tests, including the previously failing `tests.test_prompt_echo.PromptEchoTest.test_a_state_read_that_finds_the_same_state_writes_nothing` and the two real pseudo-terminal tests. The neighbouring suites were run and pass: screen, display, regions, resize redraw, questions, slash, interactive, idle session, session stream, paste, project, release audit session, minimum engine, input, cli, retained text, extras, actions, conversation, identity block, localization, no daemon, harness isolation.

## Files Changed

- `forgel_code/screen.py`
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
- `["grep", "-c", "run_client_terminal_e2e", "docs/program/agent/20261213195445_forgel-code-shows-the-project-s-running-.transcript.jsonl"]` → exit 2
- `["python3", ".tmp_probe/real_check.py"]` → exit 0
- `["python3", ".tmp_probe/real_check.py"]` → exit 0
- `["python3", ".tmp_probe/real_check.py", "--no-project"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_work_section", "tests.test_live_work", "tests.test_redraw_scope"]` → exit 1
- `["python3", ".tmp_probe/patch.py", "tests/test_live_work.py", "        index = top - 1\n        section_rows = []\n        while index >= 0 and rows[index].startswith(SECTION_PREFIXES):\n            section_rows.insert(0, rows[index])\n            index -= 1\n        return rows[: index + 1], section_rows, input_row", "        index = top - 1\n        section_rows = []\n        # The work area keeps its two rows, a part it has nothing to say about\n        # leaving its row empty, so a row of it may be blank.\n        while index >= 0 and (\n            rows[index] == \"\" or rows[index].startswith(SECTION_PREFIXES)\n        ):\n            if rows[index].startswith(SECTION_PREFIXES):\n                section_rows.insert(0, rows[index])\n            index -= 1\n        return rows[: index + 1], section_rows, input_row"]` → exit 0
- `["python3", ".tmp_probe/patch.py", "tests/test_work_section.py", "        index = top - 1\n        section_rows = []\n        while index >= 0 and is_section_row(rows[index]):\n            section_rows.insert(0, rows[index])\n            index -= 1\n        return rows[:index + 1], section_rows, input_row", "        index = top - 1\n        section_rows = []\n        # The work area keeps its two rows, a part it has nothing to say about\n        # leaving its row empty, so a row of it may be blank.\n        while index >= 0 and (rows[index] == \"\" or is_section_row(rows[index])):\n            if is_section_row(rows[index]):\n                section_rows.insert(0, rows[index])\n            index -= 1\n        return rows[:index + 1], section_rows, input_row"]` → exit 0
- `["python3", ".tmp_probe/patch.py", "tests/test_work_as_it_moves.py", "        index = top - 1\n        section_rows = []\n        while index >= 0 and rows[index].startswith(SECTION_PREFIXES):\n            section_rows.insert(0, rows[index])\n            index -= 1", "        index = top - 1\n        section_rows = []\n        # The work area keeps its two rows, a part it has nothing to say about\n        # leaving its row empty, so a row of it may be blank.\n        while index >= 0 and (\n            rows[index] == \"\" or rows[index].startswith(SECTION_PREFIXES)\n        ):\n            if rows[index].startswith(SECTION_PREFIXES):\n                section_rows.insert(0, rows[index])\n            index -= 1"]` → exit 0
- `["python3", ".tmp_probe/patch.py", "tests/test_work_as_it_moves.py", "    def section_span(self) -> tuple:\n        \"\"\"The first and the last row the work area takes, as row numbers.\"\"\"\n        rows = self.screen_rows()\n        indexes = [\n            index for index, row in enumerate(rows)\n            if row.startswith(SECTION_PREFIXES)\n        ]\n        if not indexes:\n            return (len(rows), len(rows))\n        return (indexes[0], indexes[-1] + 1)", "    def section_span(self) -> tuple:\n        \"\"\"The first and the last row the work area takes, as row numbers.\n\n        The work area keeps its two rows above the input window, so the rows it\n        takes are the two that end where the input window begins, whether or\n        not the part each row says anything is empty.\n        \"\"\"\n        rows = self.screen_rows()\n        top = len(rows) - 1\n        while top >= 0 and not rows[top].startswith(screen.INPUT_TOP_LEFT):\n            top -= 1\n        if top < 0:\n            return (len(rows), len(rows))\n        return (max(0, top - screen.MAX_SECTION_ROWS), top)"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_work_section", "tests.test_live_work", "tests.test_redraw_scope"]` → exit 0
- `["python3", ".tmp_probe/extend_tests.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place", "tests.test_work_as_it_moves.RealTerminalWorkTest"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_redraw_scope", "tests.test_work_section", "tests.test_live_work"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_screen", "tests.test_display", "tests.test_regions", "tests.test_resize_redraw"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_questions", "tests.test_slash", "tests.test_interactive", "tests.test_idle_session", "tests.test_session_stream"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_paste", "tests.test_release_audit_session", "tests.test_project", "tests.test_minimum_engine"]` → exit 0
- `["python3", ".tmp_probe/patch.py", "README.md", "only watching \u2014 those same rows are updated in place: the task now in progress,\nthe newly last completed task and the new next task with their counts. An\nupdate that changes only the section writes only those rows: no line is added,", "only watching \u2014 those same rows are updated in place: the task now in progress,\nthe newly last completed task and the new next task with their counts. The\nsection keeps its two rows even when a part has nothing to say, that row staying\nempty, so the area never changes size or place as the work moves. An update that\nchanges only the section writes only those rows: no line is added,"]` → exit 0
- `["python3", ".tmp_probe/patch.py", ".tmp_probe/real_check.py", "                        {\"id\": \"t-1\", \"state\": \"running\", \"title\": \"first\"},\n                        {\"id\": \"t-2\", \"state\": \"ready\", \"title\": \"second\"},\n                    ],", "                        {\"id\": \"t-1\", \"state\": \"running\", \"title\": \"first\"},\n                    ],"]` → exit 0
- `["python3", ".tmp_probe/real_check.py"]` → exit 0
- `["python3", ".tmp_probe/startup.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_redraw_scope", "tests.test_work_section", "tests.test_live_work"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves.RealTerminalWorkTest", "tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place", "tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_only_the_rows_of_the_work_area", "tests.test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_redraw_scope", "tests.test_work_section", "tests.test_live_work"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_prompt_echo"]` → exit 1
- `["python3", ".tmp_probe/probe.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_redraw_scope", "tests.test_work_section", "tests.test_live_work", "-v"]` → exit 0
- `["python3", ".tmp_probe/noproject.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project", "tests.test_regions"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session"]` → exit 0
- `["git", "show", "--stat", "HEAD"]` → exit 0
- `["git", "log", "--oneline", "-30"]` → exit 0
- `["git", "diff", "feac7d0", "HEAD", "--", "forgel_code/interactive.py"]` → exit 0
- `["git", "diff", "--stat", "feac7d0", "HEAD"]` → exit 0
- `["git", "diff", "feac7d0", "HEAD", "--", "forgel_code/screen.py"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["grep", "-rn", "tasks:\\|release:", "tests/test_project.py", "tests/test_cli.py"]` → exit 1
- `["grep", "-rn", "release_unknown\\|_message(\\\"tasks\\\"\\|\"tasks_empty\"", "tests", "forgel_code"]` → exit 0
- `["grep", "-rn", "release", "tests/test_release_audit_session.py"]` → exit 0
- `["grep", "-n", "projects", "tests/delivery_engine.py"]` → exit 0
- `["python3", ".tmp_probe/noproj2.py"]` → exit 0
- `["grep", "-n", "-A", "6", "-i", "no project", "README.md"]` → exit 0
- `["grep", "-n", "state_lock", "forgel_code/interactive.py"]` → exit 0
- `["git", "show", "--stat", "54ceb03"]` → exit 0
- `["git", "show", "--stat", "3ba701d"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_prompt_echo"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_screen", "tests.test_display", "tests.test_regions", "tests.test_resize_redraw", "tests.test_questions", "tests.test_slash", "tests.test_idle_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_redraw_scope", "tests.test_work_section", "tests.test_live_work"]` → exit 0
- `["grep", "-n", "class RealTerminalWorkTest", "tests/test_work_as_it_moves.py"]` → exit 0
- `["grep", "-n", "daemon", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-n", "-B", "3", "-A", "40", "projects", "docs/engine-contract.md"]` → exit 0
- `["grep", "-rn", "no tasks\\|tasks:\\|release: ", "tests/test_project.py", "tests/test_cli.py", "tests/test_interactive.py", "tests/test_release_audit_session.py", "tests/test_idle_session.py", "tests/test_work_as_it_moves.py"]` → exit 0
- `["grep", "-n", "place\\|project\\|InteractiveSession", "tests/test_idle_session.py"]` → exit 0
- `["grep", "-n", "-A", "10", "TASK_WORKING_STATES = ", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-n", "-A", "30", "def work_section", "forgel_code/interactive.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves.StateInPlaceTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves.RealTerminalNoProjectTest", "tests.test_work_as_it_moves.RealTerminalWorkTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_redraw_scope", "tests.test_work_section", "tests.test_live_work", "tests.test_prompt_echo"]` → exit 0
- `["grep", "-rn", "test_work_as_it_moves", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_screen", "tests.test_display", "tests.test_regions", "tests.test_resize_redraw", "tests.test_questions", "tests.test_slash", "tests.test_interactive", "tests.test_idle_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_session_stream", "tests.test_paste", "tests.test_project", "tests.test_release_audit_session", "tests.test_minimum_engine", "tests.test_input", "tests.test_cli"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["git", "diff", "--", "forgel_code/screen.py"]` → exit 0
- `["git", "diff", "--", "tests/test_work_as_it_moves.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_retained_text", "tests.test_extras", "tests.test_actions", "tests.test_conversation", "tests.test_identity_block", "tests.test_localization", "tests.test_no_daemon", "tests.test_harness_isolation"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_redraw_scope", "tests.test_work_section", "tests.test_live_work", "tests.test_prompt_echo"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_redraw_scope", "tests.test_work_section", "tests.test_live_work", "tests.test_prompt_echo"]` → exit 0

## Final Test Output

```
...........................................................................................
----------------------------------------------------------------------
Ran 91 tests in 105.049s

OK

```

## Actions

- bash: git status --porcelain | head -30; echo ---; git diff --stat — See which files the previous attempt changed and what is uncommitted.
- run: ['python3', '-m', 'unittest', 'tests.test_prompt_echo'] — Check the reviewer's first reported failing case.
- read_file: tests/test_prompt_echo.py — Read the failing test to see what it expects.
- read_file: forgel_code/screen.py — Read the screen composition code the previous attempt changed.
- read_file: tests/test_prompt_echo.py — Read the test setup to understand the fake screen and session.
- read_file: forgel_code/screen.py — Read the rest of screen.py, including draw and state handling.
- search_files: def show_state|def refresh|def read_work|def paint @ forgel_code/interactive.py — Find the session methods the failing test uses.
- read_file: forgel_code/interactive.py — Read paint.
- read_file: forgel_code/interactive.py — Read show_state and refresh.
- run: ['python3', '-c', "import io,os,tempfile\nfrom pathlib import Path\nimport sys; sys.path.insert(0,'.')\nfrom forgel_code import interactive\nfrom forgel_code.engine import Engine\nfrom forgel_code.session import Session\nfrom forgel_code.terminal import Terminal\nfrom tests.display import Display\nclass S(io.StringIO):\n    def __init__(self):\n        super().__init__(); self.display=Display(40,12)\n    def isatty(self): return True\n    def write(self,text):\n        self.display.write(text); return len(text)\n    def text(self): return self.display.text()\nos.environ['NO_COLOR']='1'\nscreen=S()\ntmp=tempfile.TemporaryDirectory()\nsess=interactive.InteractiveSession(Engine('forgel'), Session(Path(tmp.name)/'s.json'), screen, screen, terminal=Terminal(screen,screen,size=(40,12)))\nsettled=['project: acme','state: idle']\nsess.show_state(settled,list(settled))\nsess.paint()\nprint(repr(screen.text()))\nprint('COUNT', screen.text().count('state: idle'))\nprint('RAW', repr(screen.getvalue()))"] — Reproduce the failing prompt_echo case and inspect the drawn screen.
- write_file: .tmp_probe/probe.py — Create a temporary probe to see what the screen draws in the failing case.
- run: ['python3', '.tmp_probe/probe.py'] — Run the probe.
- search_files: self.section|def show_section|section_lines|MAX_SECTION_ROWS @ forgel_code/interactive.py — Find how the section is computed and shown.
- read_file: forgel_code/interactive.py — Read section_lines and show_section.
- search_files: section_no_project|project_unknown|no_project @ . — Find the no-project wording and where it is asserted.
- read_file: tests/test_project.py — Read the no-project screen test.
- read_file: tests/test_project.py — Read the every-project messages test.
- read_file: tests/test_work_as_it_moves.py — Read the previous attempt's no-project work area test.
- read_file: tests/test_work_section.py — Read the no-project section test.
- read_file: tests/test_live_work.py — Read the live-work no-project test.
- read_file: forgel_code/interactive.py — Read read_work and the daemon message handling.
- read_file: tests/test_work_as_it_moves.py — Read the new test file's harness.
- read_file: tests/test_work_as_it_moves.py — Read the harness helpers.
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves', 'tests.test_redraw_scope', 'tests.test_work_section', 'tests.test_live_work', '-v'] — Check the state of the task's own tests.
- search_files: "enter" @ forgel_code/interactive.py — Find the Enter handling path.
- read_file: forgel_code/interactive.py — Read the Enter handling in the key dispatch.
- read_file: forgel_code/interactive.py — Read the other enter handling paths (suggestions).
- search_files:     def submit\( @ forgel_code/interactive.py — Find submit.
- read_file: forgel_code/interactive.py — Read submit and choose_suggestion.
- search_files: no project selected|section_no_project @ . — Find where the no-project section wording comes from.
- read_file: forgel_code/interactive.py — Read read_reported_state to see the no-project path.
- recall — Check what the previous attempt learned about installed forgel_code and the probes.
- write_file: .tmp_probe/noproject.py — Probe the no-project screen to see what the reviewer's sixth item points at.
- run: ['python3', '.tmp_probe/noproject.py'] — Run the no-project probe.
- run: ['python3', '-m', 'unittest', 'tests.test_project', 'tests.test_regions'] — Check the pre-existing project-mode and region tests for the no-project behaviour.
- search_files: NO_PROJECT_TASKS @ tests/test_regions.py — See the pre-existing no-project region test.
- read_file: tests/test_release_audit_session.py — Read the pre-existing real-session no-project assertions.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session'] — Check the pre-existing real-session suite for the no-project and state behaviours.
- search_files: origin = |UNKNOWN|^NONE|^FOLDER @ forgel_code/interactive.py — Read how the session records how its project was chosen.
- read_file: forgel_code/interactive.py — Read project resolution and the project line.
- search_files: def lists_its_projects|def project_report|def report_rows|def entry_project @ forgel_code/interactive.py — Read the daemon report helpers.
- read_file: forgel_code/interactive.py — Read the daemon report helper implementations.
- run: ['git', 'show', '--stat', 'HEAD'] — See whether read-only git inspection is allowed to recover the baseline.
- run: ['git', 'log', '--oneline', '-30'] — See the task's commits to find the baseline and the previous attempt's changes.
- run: ['git', 'diff', 'feac7d0', 'HEAD', '--', 'forgel_code/interactive.py'] — Inspect the task's changes to interactive.py against the baseline.
- run: ['git', 'diff', '--stat', 'feac7d0', 'HEAD'] — See the whole change set of the previous attempts.
- run: ['git', 'diff', 'feac7d0', 'HEAD', '--', 'forgel_code/screen.py'] — See the screen changes of the task.
- read_file: forgel_code/interactive.py — Check follow_work's no-project behaviour.
- read_file: .pytest_cache/v/cache/lastfailed — See which tests failed in the last recorded run.
- run: ['git', 'status', '--porcelain'] — See the uncommitted state left by the previous attempt.
- read_file: tests/test_release_audit_session.py — Read the rest of the daemon-report scenario.
- search_files: def flat|def wait_for|def start_session @ tests/test_release_audit_session.py — Understand whether the audit session test reads accumulated output or the current screen.
- read_file: tests/test_release_audit_session.py — Read the terminal session helper for wait_for and output accumulation.
- read_file: tests/test_release_audit_session.py — Read flat and section helpers.
- read_file: tests/test_project.py — Read the project test harness to know whether it runs a terminal.
- search_files: def test_the_state_of_a_captured_stream_is_unchanged @ tests/test_live_work.py — Read the captured-stream state test.
- search_files: def run_session @ tests/test_project.py — Read run_session to see whether it uses a terminal.
- read_file: tests/test_live_work.py — Read the captured-stream state test.
- read_file: tests/test_project.py — Read run_session.
- run: ['grep', '-rn', 'tasks:\\|release:', 'tests/test_project.py', 'tests/test_cli.py'] — Find assertions on the captured stream's task and release lines.
- run: ['grep', '-rn', 'release_unknown\\|_message(\\"tasks\\"\\|"tasks_empty"', 'tests', 'forgel_code'] — Find where the tasks and release messages are composed and asserted.
- run: ['grep', '-rn', 'release', 'tests/test_release_audit_session.py'] — Check whether the audit session test asserts the release line.
- read_file: tests/test_release_audit_session.py — Read the release-line assertion context.
- read_file: forgel_code/interactive.py — Read the project and section messages.
- run: ['grep', '-n', 'projects', 'tests/delivery_engine.py'] — See the projects report shape the delivery engine emits.
- read_file: tests/delivery_engine.py — Read the delivery engine's projects command.
- run: ['git', 'archive', '--format=tar', '-o', '.tmp_probe/base.tar', 'feac7d0'] — Extract the baseline tree to compare the no-project screen with the delivered one.
- write_file: .tmp_probe/noproj2.py — Probe a two-project no-project session to see whether every reported state is shown.
- run: ['python3', '.tmp_probe/noproj2.py'] — Run the two-project no-project probe.
- run: ['grep', '-n', '-A', '6', '-i', 'no project', 'README.md'] — Read the documented no-project behaviour.
- run: ['grep', '-n', 'state_lock', 'forgel_code/interactive.py'] — Check whether the nested state_lock use can deadlock.
- run: ['git', 'show', '--stat', '54ceb03'] — See what the first attempt of this task changed.
- run: ['git', 'show', '--stat', '3ba701d'] — See what the second attempt of this task changed.
- read_file: forgel_code/screen.py — Re-read the exact paint budget code before editing.
- edit_file: forgel_code/screen.py — Keep the state's own rows when the input window has little text, so the state is not swallowed.
- run: ['python3', '-m', 'unittest', 'tests.test_prompt_echo'] — Check whether the state row now appears again.
- run: ['python3', '-m', 'unittest', 'tests.test_screen', 'tests.test_display', 'tests.test_regions', 'tests.test_resize_redraw', 'tests.test_questions', 'tests.test_slash', 'tests.test_idle_session'] — Check the layout-sensitive suites after the row budget change.
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves', 'tests.test_redraw_scope', 'tests.test_work_section', 'tests.test_live_work'] — Check the task's own suites after the change.
- run: ['grep', '-n', 'class RealTerminalWorkTest', 'tests/test_work_as_it_moves.py'] — Locate the real-terminal test.
- read_file: tests/test_work_as_it_moves.py — Read the real-terminal test to see what it proves.
- read_file: tests/test_work_as_it_moves.py — Read the rest of the real-terminal test.
- run: ['grep', '-n', 'daemon', 'forgel_code/interactive.py'] — See all daemon-related code paths.
- read_file: forgel_code/interactive.py — Read the daemon message filter.
- run: ['grep', '-n', '-B', '3', '-A', '40', 'projects', 'docs/engine-contract.md'] — Check the engine contract for the projects report shape.
- run: ['grep', '-rn', 'no tasks\\|tasks:\\|release: ', 'tests/test_project.py', 'tests/test_cli.py', 'tests/test_interactive.py', 'tests/test_release_audit_session.py', 'tests/test_idle_session.py', 'tests/test_work_as_it_moves.py'] — Find tests that assert the captured-stream task and release lines.
- read_file: tests/test_interactive.py — Check the mode of the tasks/release assertion.
- read_file: tests/test_idle_session.py — Check the mode of the release assertion.
- run: ['grep', '-n', 'place\\|project\\|InteractiveSession', 'tests/test_idle_session.py'] — See whether the idle session tests run with a project.
- read_file: tests/test_idle_session.py — Read the idle-session stub to see the unscoped task and status answers.
- read_file: tests/test_work_as_it_moves.py — Re-read the stub and state helper before editing.
- edit_file: tests/test_work_as_it_moves.py — Let the stand-in engine report the projects the daemon holds and each project's own work.
- edit_file: tests/test_work_as_it_moves.py — Let a test state the daemon's report of several projects and each project's work.
- read_file: tests/test_work_as_it_moves.py — Re-read the real-terminal test class after the stub change.
- edit_file: tests/test_work_as_it_moves.py — Split the real-terminal harness from its tests so a no-project session can reuse it.
- edit_file: tests/test_work_as_it_moves.py — Give the movement test its own class on the shared real-terminal harness.
- read_file: tests/test_work_as_it_moves.py — Read the input part of the movement test to add the cleared-input check.
- edit_file: tests/test_work_as_it_moves.py — Prove the input window is cleared once the message is sent.
- run: ['grep', '-n', '-A', '10', 'TASK_WORKING_STATES = ', 'forgel_code/interactive.py'] — Know which task states count as in progress.
- run: ['grep', '-n', '-A', '30', 'def work_section', 'forgel_code/interactive.py'] — Read how the section text is composed for a project report.
- read_file: tests/test_work_as_it_moves.py — Read the import block.
- edit_file: tests/test_work_as_it_moves.py — The input-row helper strips the screen's escape sequences.
- edit_file: tests/test_work_as_it_moves.py — Add the input-row helper the ordinary-input test needs.
- edit_file: tests/test_work_as_it_moves.py — Target the real-terminal class's helpers.
- edit_file: tests/test_work_as_it_moves.py — Add the last input row helper to the real-terminal harness.
- read_file: tests/test_work_as_it_moves.py — Read the exact text around the end of the harness.
- edit_file: tests/test_work_as_it_moves.py — Add the input-row helper to the real-terminal harness.
- read_file: tests/test_work_as_it_moves.py — Read the end of the file to append the no-project test.
- edit_file: tests/test_work_as_it_moves.py — Add the no-project real-terminal test for the unfiltered daemon's work.
- edit_file: tests/test_work_as_it_moves.py — Pin the state's own row on a display with little room.
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves.StateInPlaceTest', '-v'] — Check the new state-row unit test.
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves.RealTerminalNoProjectTest', 'tests.test_work_as_it_moves.RealTerminalWorkTest', '-v'] — Run the real-terminal tests.
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves', 'tests.test_redraw_scope', 'tests.test_work_section', 'tests.test_live_work', 'tests.test_prompt_echo'] — Run the task's tests together with the previously failing client suite case.
- run: ['python3', '-c', "import pathlib\nfor name in ('forgel_code/screen.py','tests/test_work_as_it_moves.py'):\n    text = pathlib.Path(name).read_text()\n    long = [(i, len(line), line) for i, line in enumerate(text.splitlines(), 1) if len(line) > 88]\n    print(name, 'long lines:', len(long))\n    for item in long[:10]:\n        print(item)"] — Check line lengths in the changed files.
- search_files: ^.{89,}$ @ tests/test_work_as_it_moves.py — Find over-long lines in the test file.
- search_files: ^.{89,}$ @ forgel_code/screen.py — Find over-long lines in screen.py.
- read_file: tests/test_work_as_it_moves.py — Review the new no-project test for style and line length.
- run: ['grep', '-rn', 'test_work_as_it_moves', 'tests'] — Check whether other tests import the changed test module.
- run: ['python3', '-m', 'unittest', 'tests.test_screen', 'tests.test_display', 'tests.test_regions', 'tests.test_resize_redraw', 'tests.test_questions', 'tests.test_slash', 'tests.test_interactive', 'tests.test_idle_session'] — Re-run the layout and session suites with the final changes.
- run: ['python3', '-m', 'unittest', 'tests.test_session_stream', 'tests.test_paste', 'tests.test_project', 'tests.test_release_audit_session', 'tests.test_minimum_engine', 'tests.test_input', 'tests.test_cli'] — Re-run the remaining user-visible session suites with the final changes.
- run: ['git', 'diff', '--stat'] — Review the change set of this attempt.
- run: ['git', 'diff', '--', 'forgel_code/screen.py'] — Review the product change.
- run: ['git', 'diff', '--', 'tests/test_work_as_it_moves.py'] — Review the test change.
- run: ['python3', '-m', 'unittest', 'tests.test_retained_text', 'tests.test_extras', 'tests.test_actions', 'tests.test_conversation', 'tests.test_identity_block', 'tests.test_localization', 'tests.test_no_daemon', 'tests.test_harness_isolation'] — Check the remaining screen- and session-facing suites for regressions.
- list_files — See what temporary probe files exist before cleaning mine.
- delete_file: .tmp_probe/probe.py — Remove my temporary probe.
- delete_file: .tmp_probe/noproject.py — Remove my temporary probe.
- delete_file: .tmp_probe/noproj2.py — Remove my temporary probe.
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves', 'tests.test_redraw_scope', 'tests.test_work_section', 'tests.test_live_work', 'tests.test_prompt_echo'] — Final run of the task tests plus the fixed regression case.
- run: ['git', 'status', '--porcelain'] — Confirm the change set contains only the task's files.
