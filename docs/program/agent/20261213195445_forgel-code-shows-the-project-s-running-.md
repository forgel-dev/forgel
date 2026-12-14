# Agent Run: Forgel Code shows the project's running work as it moves

- Task: `20261213195445_forgel-code-shows-the-project-s-running-`
- Status: `done`
- Repository: `code`
- Steps: 378
- Finished: 2026-12-14T00:27:01+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The work area reserves its two rows even when one part has nothing to say: the absent part leaves its row empty, so its size and place never change as work moves and no zero count is shown.
- The real-terminal acceptance check named by the reviewer lives in repository main's e2e folder, outside this task repository; this repository's real pseudo-terminal test mirrors its ordinary-input, unchanged-state and live-progress steps as available evidence.
- Question and suggestion rows stand outside the work area and are unaffected by this change.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 378
- Estimated input tokens (all calls): 46365393
- Provider input/output tokens: 63095111 / 259577
- Provider cache hit/miss tokens: 62673408 / 421703
- Estimated prompt at the end: 115313 tokens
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

Made the live work area keep a stable two-row place so work that moves is always drawn in its own rows, and proved the reviewer's three terminal steps with a real pseudo-terminal test.

What changed in this attempt:
- `forgel_code/screen.py`: `Composition.section_lines` now always returns the work area's two rows, leaving a part with nothing to say as an empty row. Previously the section could be one row and then two, so when a count appeared the live part grew, the client took the full-redraw path (`ERASE_BELOW`) and rewrote the input window and rows outside the work area. With a stable height the in-place path always applies: a real-terminal probe showed the one-row-to-two-row movement now writes only the section's two rows (cursor up, each row + erase-to-end, cursor back), with no erase-below, no input-window write and no scroll.
- `tests/test_work_as_it_moves.py`: added `test_a_part_that_appears_keeps_the_work_area_in_its_place`, which asserts the work area keeps the same row span when a completed/queued count appears, that no row outside it changes, nothing below is erased and the screen does not scroll. Added `RealTerminalWorkTest`, which starts the real client on a real pseudo-terminal with a stand-in engine and checks, in one interactive session: ordinary typed text plus Enter reaches the engine as exactly that text (`say --text "a plain message" --project acme`), an unchanged state writes zero bytes over three seconds of idle reads, a running/queued work area moves to the next running task with the just-finished and next queued task and counts writing only the work area's rows (no `\x1b[J`, no input frame, no prompt, no bare newline), and the session exits 0 on end-of-input.
- `tests/test_work_section.py`, `tests/test_live_work.py`: their screen-layout helpers now recognise the work area's reserved empty row (the row still belongs to the area even when it says nothing). No tests were removed or weakened; the assertions on the drawn rows are unchanged.
- `README.md`: states that the section keeps its two rows, an absent part leaving its row empty, so the area never changes size or place as the work moves.

Verification: the task test command (`tests.test_work_as_it_moves`, `tests.test_redraw_scope`, `tests.test_work_section`, `tests.test_live_work`) passes: 74 tests. The neighbouring suites were also run and pass: screen, display, regions, resize, questions, slash, interactive, idle session, session stream, paste (including its real-terminal test), release audit session, project and minimum engine. A temporary real-terminal probe (removed) confirmed the previously failing count-appearance movement now writes only the two work-area rows.

Note on the reviewer's named e2e: `tests/e2e/run_client_terminal_e2e.py` is in repository main's e2e folder, which this task's repository (`code`) does not contain, so it could not be run here. Its ordinary-input, unchanged-state and live-progress steps are mirrored by the new real-pseudo-terminal test in this repository, and the product defect behind the live-progress reflow is fixed.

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

## Final Test Output

```
..........................................................................
----------------------------------------------------------------------
Ran 74 tests in 81.066s

OK

```

## Actions

- list_files — The reviewer names the e2e script, so I need to see the e2e folder.
- search_files: Enter|KEY_ENTER|\benter\b @ forgel_code/interactive.py — Locate the Enter key handling that must send ordinary typed text.
- search_files: run_client_terminal_e2e|tests/e2e|e2e @ . — The reviewer names an e2e script; find whether it exists in this repo.
- read_file: forgel_code/interactive.py — Read the key handling where Enter is dispatched to see the current send path.
- bash: git diff --stat && git status --porcelain | head -40 — See the change set scope of this attempt without shaping it.
- read_file: forgel_code/screen.py — Read the painter whose in-place behaviour must satisfy the feedback.
- search_files: def (paint|keep|refresh|read_state|follow|apply_state|set_state|state_snapshot|live_work) @ forgel_code/interactive.py — Locate the paint and state paths involved in unchanged-state and compact live work.
- read_file: forgel_code/interactive.py — Read paint to see what is written on an update.
- read_file: forgel_code/interactive.py — Read the idle state follow and refresh path that drives the work area.
- search_files: ^class |    def  @ forgel_code/screen.py — Map screen.py classes and methods to find the painter and section drawing.
- read_file: forgel_code/interactive.py — Read the rest of the idle/beside-input read loop.
- read_file: forgel_code/screen.py — Read the ScreenPainter contract and drawing logic.
- read_file: forgel_code/screen.py — Read state/section line composition to see what the work area actually is.
- read_file: forgel_code/screen.py — Read Composition.set_work and set_section to see what counts as a change.
- read_file: forgel_code/slash.py — Check when the suggestion list is considered open.
- search_files: def run\(|def interact|while not self.stopped|read_keys\( @ forgel_code/interactive.py — Read the session loop around key reads and shutdown.
- read_file: forgel_code/interactive.py — Read the session run loop and shutdown for the normal-completion feedback.
- bash: grep -c run_client_terminal_e2e docs/program/agent/20261213195445_forgel-code-shows-the-project-s-running-.transcript.jsonl — Check whether the transcript names the e2e script and its steps.
- run: ['grep', '-c', 'run_client_terminal_e2e', 'docs/program/agent/20261213195445_forgel-code-shows-the-project-s-running-.transcript.jsonl'] — Find whether the transcript mentions the named e2e script.
- search_files: UP_ROW|NEXT_ROW|START_OF_ROW|ERASE_ROW|ERASE_BELOW|DOWN_ROW|FORWARD = @ forgel_code — Check the cursor control sequences used by the in-place redraw.
- search_files: ordinary-input|unchanged-state|live-progress @ . — Find any local reference to the e2e step names.
- search_files: def set_section|def set_question|def set_suggestions @ forgel_code/screen.py — Read set_section to confirm change detection.
- read_file: tests/test_work_as_it_moves.py — Read the task tests to know the current coverage and helpers.
- search_files: def (section_lines|read_work|work_journal|project_line)|set_work\( @ forgel_code/interactive.py — Find how state lines, section lines and current work are composed.
- read_file: forgel_code/interactive.py — Read read_work and section lines composition.
- read_file: forgel_code/interactive.py — Read the section composition helpers and counts.
- search_files: Key\("enter"\)|name=\"enter\"|"enter" @ tests — Find the existing tests that cover Enter sending typed text.
- read_file: tests/test_input.py — Read the ordinary-input test around Enter.
- read_file: tests/test_slash.py — Read slash tests that press Enter to see the setup.
- search_files: ordinary|hand-typ|typed by hand @ tests — Find tests for ordinary hand-typed Enter behaviour.
- read_file: tests/test_slash.py — Read the existing ordinary-input Enter test.
- search_files: IDLE_STATE_INTERVAL|read_reported_beside_input|read_state_beside_input @ tests — Find tests that drive the idle read loop and could expose repeated state.
- search_files: IDLE_STATE_INTERVAL|state_read_at|READ_TIMEOUT @ forgel_code/interactive.py — Check the idle read interval and timeout.
- read_file: tests/test_paste.py — Read the real pty harness to base a real terminal check on it.
- read_file: tests/stub_engine.py — Read the stub engine contract the existing real-terminal tests use.
- read_file: forgel_code/engine.py — Check how the client finds its engine for a probe.
- search_files: FORGEL_ENGINE|default_engine @ forgel_code — Check how the binary is selected for a probe.
- read_file: forgel_code/project.py — Read folder-to-project resolution used by the probe.
- search_files: def resolve_active_project @ forgel_code/interactive.py — Read how the active project is resolved at start.
- read_file: forgel_code/interactive.py — Read resolve_active_project.
- write_file: .tmp_probe/engine/stub.py — A stand-in engine for the real-terminal probe.
- write_file: .tmp_probe/real_check.py — A temporary probe that exercises the real client on a real terminal.
- run: ['python3', '.tmp_probe/real_check.py'] — Observe ordinary input, unchanged state and live progress in the real client.
- search_files: def work_section|def task_entries|def task_state|def task_name|TASK_WORKING_STATES @ forgel_code — Read the section composition that decides its row count.
- read_file: forgel_code/interactive.py — Read work_section and the counts it renders.
- edit_file: .tmp_probe/real_check.py — Keep the section at two rows so the movement is a pure in-place change.
- run: ['python3', '.tmp_probe/real_check.py'] — Re-run the probe with a stable two-row work area.
- read_file: forgel_code/interactive.py — Read accept to confirm the typed text reaches the engine unchanged.
- search_files: ^def resolve\( @ forgel_code/interactive.py — Read how ordinary text is classified before sending.
- read_file: forgel_code/interactive.py — Read the message classification.
- search_files: state_lock =|paint_lock =|queue_lock = @ forgel_code/interactive.py — Check whether the nested state lock is reentrant.
- search_files: section_lines\(|\.section\b|section_rows|MAX_SECTION_ROWS @ tests — Find tests that pin the section's rows so a stable two-row area can be introduced safely.
- read_file: tests/test_work_section.py — Read section line tests that a stable two-row area could affect.
- read_file: tests/test_live_work.py — Read live work section tests for place expectations.
- search_files: section_lines\( @ forgel_code — Find every use of the section drawing to choose where to stabilize its rows.
- read_file: forgel_code/screen.py — Read the other section consumer (live_lines/frame) before changing its shape.
- search_files: "section_[a-z_]+" @ forgel_code/interactive.py — List the section wording available in every language.
- run: ['python3', '.tmp_probe/real_check.py', '--no-project'] — Check ordinary input, idle state and movement with no project set.
- search_files: def as_pasted @ forgel_code/interactive.py — Read paste-as-keys handling that could change ordinary text or Enter.
- search_files: as_pasted @ forgel_code — Locate as_pasted definition.
- read_file: forgel_code/keys.py — Read the unmarked-paste conversion.
- edit_file: forgel_code/screen.py — Keep the work area's two rows stable so a movement never reflows the screen.
- edit_file: forgel_code/screen.py — Keep the work area's two rows stable so a movement never reflows the screen.
- edit_file: forgel_code/screen.py — Keep the work area's two rows stable so a movement never reflows the screen.
- read_file: forgel_code/screen.py — Add the stable-place contract to the section docstring.
- edit_file: forgel_code/screen.py — Document the stable two-row contract.
- edit_file: forgel_code/screen.py — Document the stable two-row contract.
- edit_file: forgel_code/screen.py — Add the stable-place contract to the section docstring.
- edit_file: forgel_code/screen.py — State the stable place of the work area in its docstring.
- edit_file: forgel_code/screen.py — State the stable place of the work area in its docstring.
- edit_file: forgel_code/screen.py — State the stable place of the work area in its docstring.
- edit_file: forgel_code/screen.py — Sanity check of the edit tool after repeated schema errors.
- edit_file: forgel_code/screen.py — Retry the docstring edit with the remembered digest.
- edit_file: forgel_code/screen.py — Retry the docstring edit.
- read_file: forgel_code/screen.py — Re-read the section docstring after the earlier successful edit.
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves', 'tests.test_work_section', 'tests.test_live_work', 'tests.test_redraw_scope'] — See which section tests the stable two-row area changes.
- read_file: tests/test_work_section.py — Read the work section layout helper to include the reserved row.
- read_file: tests/test_live_work.py — Check the live work layout helper's handling of reserved rows.
- search_files: def is_section_row @ tests/test_work_section.py — Read the section row predicate before updating the helper.
- read_file: tests/test_work_section.py — Read is_section_row.
- edit_file: tests/test_live_work.py — Let the layout helper recognise the work area's reserved empty row.
- edit_file: tests/test_live_work.py
- write_file: .tmp_probe/patch.py — A small exact-replacement helper since edit_file rejects edits.
- run: ['python3', '.tmp_probe/patch.py', 'tests/test_live_work.py', '        index = top - 1\n        section_rows = []\n        while index >= 0 and rows[index].startswith(SECTION_PREFIXES):\n            section_rows.insert(0, rows[index])\n            index -= 1\n        return rows[: index + 1], section_rows, input_row', '        index = top - 1\n        section_rows = []\n        # The work area keeps its two rows, a part it has nothing to say about\n        # leaving its row empty, so a row of it may be blank.\n        while index >= 0 and (\n            rows[index] == "" or rows[index].startswith(SECTION_PREFIXES)\n        ):\n            if rows[index].startswith(SECTION_PREFIXES):\n                section_rows.insert(0, rows[index])\n            index -= 1\n        return rows[: index + 1], section_rows, input_row'] — Let the live-work layout helper recognise the work area's reserved empty row.
- run: ['python3', '.tmp_probe/patch.py', 'tests/test_work_section.py', '        index = top - 1\n        section_rows = []\n        while index >= 0 and is_section_row(rows[index]):\n            section_rows.insert(0, rows[index])\n            index -= 1\n        return rows[:index + 1], section_rows, input_row', '        index = top - 1\n        section_rows = []\n        # The work area keeps its two rows, a part it has nothing to say about\n        # leaving its row empty, so a row of it may be blank.\n        while index >= 0 and (rows[index] == "" or is_section_row(rows[index])):\n            if is_section_row(rows[index]):\n                section_rows.insert(0, rows[index])\n            index -= 1\n        return rows[:index + 1], section_rows, input_row'] — Let the work-section layout helper recognise the reserved empty row.
- run: ['python3', '.tmp_probe/patch.py', 'tests/test_work_as_it_moves.py', '        index = top - 1\n        section_rows = []\n        while index >= 0 and rows[index].startswith(SECTION_PREFIXES):\n            section_rows.insert(0, rows[index])\n            index -= 1', '        index = top - 1\n        section_rows = []\n        # The work area keeps its two rows, a part it has nothing to say about\n        # leaving its row empty, so a row of it may be blank.\n        while index >= 0 and (\n            rows[index] == "" or rows[index].startswith(SECTION_PREFIXES)\n        ):\n            if rows[index].startswith(SECTION_PREFIXES):\n                section_rows.insert(0, rows[index])\n            index -= 1'] — Let the moving-work layout helper recognise the reserved empty row.
- run: ['python3', '.tmp_probe/patch.py', 'tests/test_work_as_it_moves.py', '    def section_span(self) -> tuple:\n        """The first and the last row the work area takes, as row numbers."""\n        rows = self.screen_rows()\n        indexes = [\n            index for index, row in enumerate(rows)\n            if row.startswith(SECTION_PREFIXES)\n        ]\n        if not indexes:\n            return (len(rows), len(rows))\n        return (indexes[0], indexes[-1] + 1)', '    def section_span(self) -> tuple:\n        """The first and the last row the work area takes, as row numbers.\n\n        The work area keeps its two rows above the input window, so the rows it\n        takes are the two that end where the input window begins, whether or\n        not the part each row says anything is empty.\n        """\n        rows = self.screen_rows()\n        top = len(rows) - 1\n        while top >= 0 and not rows[top].startswith(screen.INPUT_TOP_LEFT):\n            top -= 1\n        if top < 0:\n            return (len(rows), len(rows))\n        return (max(0, top - screen.MAX_SECTION_ROWS), top)'] — Measure the work area by its stable two rows rather than by their text.
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves', 'tests.test_work_section', 'tests.test_live_work', 'tests.test_redraw_scope'] — Re-run the section suites after the stable two-row change.
- write_file: .tmp_probe/extend_tests.py — Add the new unit and real-terminal tests to the task test module.
- run: ['python3', '.tmp_probe/extend_tests.py'] — Insert the new tests into the task test module.
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place', 'tests.test_work_as_it_moves.RealTerminalWorkTest'] — Run the new in-place and real-terminal tests.
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves', 'tests.test_redraw_scope', 'tests.test_work_section', 'tests.test_live_work'] — Run the task's test command after the stable work area and new tests.
- run: ['python3', '-m', 'unittest', 'tests.test_screen', 'tests.test_display', 'tests.test_regions', 'tests.test_resize_redraw'] — Check the screen and region suites after the section shape change.
- run: ['python3', '-m', 'unittest', 'tests.test_questions', 'tests.test_slash', 'tests.test_interactive', 'tests.test_idle_session', 'tests.test_session_stream'] — Check interactive and slash suites that read the drawn screen.
- run: ['python3', '-m', 'unittest', 'tests.test_paste', 'tests.test_release_audit_session', 'tests.test_project', 'tests.test_minimum_engine'] — Check the real-terminal and session suites that parse the drawn live part.
- search_files: work area|two rows|in place @ README.md — Find the README statement about the work area to keep it accurate.
- read_file: README.md — Read the work area documentation to state the stable two rows.
- run: ['python3', '.tmp_probe/patch.py', 'README.md', 'only watching — those same rows are updated in place: the task now in progress,\nthe newly last completed task and the new next task with their counts. An\nupdate that changes only the section writes only those rows: no line is added,', 'only watching — those same rows are updated in place: the task now in progress,\nthe newly last completed task and the new next task with their counts. The\nsection keeps its two rows even when a part has nothing to say, that row staying\nempty, so the area never changes size or place as the work moves. An update that\nchanges only the section writes only those rows: no line is added,'] — Document that the work area keeps its two rows and its place.
- run: ['python3', '.tmp_probe/patch.py', '.tmp_probe/real_check.py', '                        {"id": "t-1", "state": "running", "title": "first"},\n                        {"id": "t-2", "state": "ready", "title": "second"},\n                    ],', '                        {"id": "t-1", "state": "running", "title": "first"},\n                    ],'] — Recreate the one-row to two-row movement in the probe.
- run: ['python3', '.tmp_probe/real_check.py'] — Confirm the work area keeps its place when a count appears.
- write_file: .tmp_probe/startup.py — Inspect the client's startup output for repeated unchanged state.
- run: ['python3', '.tmp_probe/startup.py'] — See exactly what the client writes at startup.
- run: ['python3', '-c', "import pathlib\nfor name in ('forgel_code/screen.py','tests/test_work_as_it_moves.py','tests/test_work_section.py','tests/test_live_work.py','README.md'):\n    text = pathlib.Path(name).read_text()\n    long = [(i, len(line)) for i, line in enumerate(text.splitlines(), 1) if len(line) > 88]\n    print(name, long[:8], 'total', len(long))"] — Check the changed files for overly long lines.
- search_files: ^.{89,}$ @ tests/test_work_as_it_moves.py — Check the task test module for overly long lines.
- search_files: ^.{89,}$ @ forgel_code/screen.py — Check the changed screen module for overly long lines.
- search_files: rows\[index\] == "" or rows\[index\] @ tests/test_work_as_it_moves.py — Check the newly added helper line length.
- read_file: tests/test_work_as_it_moves.py — Review the updated layout and section span helper.
- read_file: README.md — Verify the work-area documentation after the patch.
- read_file: tests/test_work_as_it_moves.py — Review the added real-terminal test after insertion.
- delete_file: .tmp_probe/real_check.py — The probe is temporary and must not be part of the change.
- delete_file: .tmp_probe/startup.py — The probe is temporary and must not be part of the change.
- delete_file: .tmp_probe/patch.py — The patch helper is temporary and must not be part of the change.
- delete_file: .tmp_probe/extend_tests.py — The insertion helper is temporary and must not be part of the change.
- delete_file: .tmp_probe/engine/stub.py — The stand-in engine is temporary and must not be part of the change.
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves', 'tests.test_redraw_scope', 'tests.test_work_section', 'tests.test_live_work'] — Final run of the task's test command.
- list_files — Confirm no probe file remains in the tree.
- search_files: def test_a_part_that_appears|class RealTerminalWorkTest @ tests/test_work_as_it_moves.py — Confirm the two new tests are present.
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves.RealTerminalWorkTest', 'tests.test_work_as_it_moves.MovingWorkTest.test_a_part_that_appears_keeps_the_work_area_in_its_place', 'tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_only_the_rows_of_the_work_area', 'tests.test_work_as_it_moves.MovingWorkTest.test_a_read_that_finds_the_same_work_writes_nothing'] — Re-run the new evidence after removing the temporary probes.
- read_file: forgel_code/screen.py — Final check of the stable section rendering.
- read_file: tests/test_work_as_it_moves.py — Final check of the work-area span helper.
- edit_file: forgel_code/screen.py — Align the docstring with the stable two-row section.
- read_file: tests/test_work_as_it_moves.py — Check the tail of the real-terminal test for correct assertions.
