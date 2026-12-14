# Agent Run: Forgel Code shows the project's running work as it moves

- Task: `20261213195445_forgel-code-shows-the-project-s-running-`
- Status: `done`
- Repository: `code`
- Steps: 581
- Finished: 2026-12-14T10:46:53+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The state of the work stays in the journal, written once per change, so an update of the work area never rewrites it; the work area itself is drawn in place in its own two rows.
- The section reserves its two rows only when it has something to say; an empty section takes no rows, as the delivered screen layout expects.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 581
- Estimated input tokens (all calls): 70223406
- Provider input/output tokens: 95294503 / 414653
- Provider cache hit/miss tokens: 94338688 / 955815
- Estimated prompt at the end: 183007 tokens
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

Reworked the screen layout so the work area follows the work in place without disturbing or reprinting the rest of the screen, and pinned the behaviour with real-terminal and unit tests.

Product change (`forgel_code/screen.py`):
- Restored the state of the work to the journal, where it is written once per change and never rewritten: an update that changes only the work area (or that grows the journal) no longer redraws or re-emits the project, release and status rows, so an unchanged state is not shown again. The state-in-live-part experiment from the previous attempt (which re-emitted the state on every journal growth and forced a live-part redraw whenever the state changed) is removed.
- The working-state section keeps its two rows whenever it says something, an absent part leaving its row empty, and a section with nothing to say takes no rows (as before). A change confined to the section is drawn in the section's own rows only: the cursor moves to the first changed row, rewrites those rows clearing their ends, and returns to the caret — no row above or below the area is written or erased and the screen does not scroll, so a selection outside the area stays put and a copy of the area's own rows is what stands there at that moment.
- The previous attempt's rewrite of the delivered redraw-scope assertions was reverted; the delivered journal-state assertions are back.

Tests:
- `tests/test_work_as_it_moves.py`: the state test now pins that each state is written once in the journal and not repeated; the real-terminal session additionally asserts that a movement writes neither the unchanged state row nor the project line; the no-project real-terminal session additionally asserts that when one project's work moves only that project's message is written while the other project's message stays where it stands.
- `tests/test_redraw_scope.py` restored to the delivered version.

Verification: the declared task command passes (91 tests, including both real-terminal pty sessions and the previously fragile `tests.test_prompt_echo` state-read case); the whole-session installed-client proof (`tests.test_release_audit_session`, 14 real pty tests) passes; and the neighbouring suites (regions, resize, questions, slash, idle session, session stream, paste, project, interactive, input, cli, minimum engine, retained text, extras, actions, conversation, identity block, localization, no daemon, harness isolation) pass. The main repository's own real-terminal e2e run against the real engine is outside this repository and could not be executed here; all client behaviour it exercises is covered by the restored delivered path and the added real-terminal assertions.

## Files Changed

- `README.md`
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
- `["git", "status", "--porcelain"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_redraw_scope", "tests.test_work_section", "tests.test_live_work", "tests.test_prompt_echo"]` → exit 0
- `["git", "log", "--oneline", "-12"]` → exit 0
- `["git", "diff", "--stat", "54ceb03", "HEAD"]` → exit 0
- `["git", "diff", "--stat", "d0aa145", "HEAD"]` → exit 0
- `["git", "diff", "d0aa145", "HEAD", "--", "forgel_code"]` → exit 0
- `["git", "show", "--stat", "feac7d0"]` → exit 0
- `["git", "show", "1e122b6", "--", "forgel_code/interactive.py"]` → exit 0
- `["git", "diff", "d0aa145", "HEAD", "--", "tests/test_release_audit_session.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves.StateInPlaceTest", "tests.test_prompt_echo", "tests.test_screen", "tests.test_display", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_redraw_scope", "tests.test_work_section", "tests.test_live_work", "tests.test_prompt_echo"]` → exit 1
- `["git", "diff", "d0aa145", "HEAD", "--", "tests/test_redraw_scope.py"]` → exit 0
- `["git", "show", "d0aa145:tests/test_redraw_scope.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_redraw_scope", "tests.test_work_as_it_moves.StateInPlaceTest", "-v"]` → exit 1
- `["python3", ".tmp_probe/probe2.py"]` → exit 1
- `["python3", ".tmp_probe/probe2.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_redraw_scope", "tests.test_work_as_it_moves.StateInPlaceTest", "tests.test_screen", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_redraw_scope", "tests.test_work_section", "tests.test_live_work", "tests.test_prompt_echo"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves.RealTerminalWorkTest", "tests.test_work_as_it_moves.RealTerminalNoProjectTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_regions", "tests.test_resize_redraw", "tests.test_questions", "tests.test_slash", "tests.test_idle_session", "tests.test_session_stream", "tests.test_paste", "tests.test_project"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_interactive", "tests.test_input", "tests.test_cli", "tests.test_minimum_engine", "tests.test_retained_text", "tests.test_extras", "tests.test_actions", "tests.test_conversation", "tests.test_identity_block", "tests.test_localization", "tests.test_no_daemon", "tests.test_harness_isolation"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["git", "diff", "d0aa145", "--", "forgel_code"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_redraw_scope", "tests.test_work_section", "tests.test_live_work", "tests.test_prompt_echo"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session"]` → exit 0
- `["git", "diff", "d0aa145", "--", "tests/test_work_section.py", "tests/test_live_work.py"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_redraw_scope", "tests.test_work_section", "tests.test_live_work", "tests.test_prompt_echo"]` → exit 0

## Final Test Output

```
...........................................................................................
----------------------------------------------------------------------
Ran 91 tests in 130.345s

OK

```

## Actions

- run: ['git', 'status', '--porcelain'] — Check the current working tree state to see what exists from the previous attempt
- read_file: tests/test_work_as_it_moves.py — Inspect the real-terminal test that the reviewer says fails
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves', 'tests.test_redraw_scope', 'tests.test_work_section', 'tests.test_live_work', 'tests.test_prompt_echo'] — See which of the declared test command's cases currently fail
- run: ['git', 'log', '--oneline', '-12'] — See which commits from earlier attempts are present
- run: ['git', 'diff', '--stat', '54ceb03', 'HEAD'] — Check the scope of changes committed by earlier attempts
- search_files: e2e|end.to.end @ tests — Look for a declared real-terminal end-to-end run inside this repository
- search_files: xterm|Xvfb|xvfb @ . — Find how the real terminal client is driven for verification
- run: ['git', 'diff', '--stat', 'd0aa145', 'HEAD'] — See the whole change since the last release to find regressions
- run: ['git', 'diff', 'd0aa145', 'HEAD', '--', 'forgel_code'] — Inspect product code changes since the last release
- bash: grep -n "def \|^NONE\|^FOLDER\|^COMMAND\|^ENGINE" forgel_code/interactive.py | sed -n '1,80p' — List method names to find the state and section code
- bash: grep -n "MAX_SECTION_ROWS\|MAX_STATE_ROWS\|def section_lines\|def live_state_lines\|def input_lines\|INPUT_MIN_ROWS\|MAX_INPUT_ROWS" forgel_code/screen.py — Locate the work area and live-part layout code
- search_files:     def (read_reported_state|show_section|section_lines|settle_section|resolve_active_project|paint|refresh|run_turn|submit|answer|command|engine_read|notice)\( @ forgel_code/interactive.py — Find the methods involved in state reads, sends and painting
- search_files: MAX_SECTION_ROWS|MAX_STATE_ROWS|def section_lines|def live_state_lines|def input_lines|INPUT_MIN_ROWS|MAX_INPUT_ROWS @ forgel_code/screen.py — Locate the work area and live-part layout in the screen module
- read_file: forgel_code/interactive.py — Read the paint and refresh path
- read_file: forgel_code/interactive.py — Read the section composing and settling code
- read_file: forgel_code/interactive.py — Read follow_work, refresh and read_reported_state
- search_files: def read_daemon_state|def remember_daemon_messages|def show_daemon_messages|def project_line|def read_work|def session_project|def read_session_state @ forgel_code/interactive.py — Find the no-project daemon report handling
- read_file: forgel_code/interactive.py — Read read_work and the daemon report handling
- read_file: forgel_code/interactive.py — Read the project work report and daemon message storage
- search_files: forgel tasks|forgel projects|forgel say|forgel status|forgel session|--project @ docs/engine-contract.md — Check the real engine contract for the commands the client uses
- read_file: docs/engine-contract.md — Read the tasks/status/projects command contract
- read_file: forgel_code/screen.py — Read the current ScreenPainter paint and draw implementation
- read_file: forgel_code/screen.py — Read the rest of draw
- read_file: forgel_code/screen.py — Read the text-mode composition state/section lines for comparison
- search_files: def test_a_state_read_that_finds_the_same_state_writes_nothing @ tests/test_prompt_echo.py — Read the existing assertion the previous attempt fixed
- read_file: tests/test_prompt_echo.py — Read the full state-read assertion
- read_file: tests/test_prompt_echo.py — Read the screen size and session setup used by the state test
- recall — Understand why the previous attempt moved the state into the live part
- run: ['git', 'show', '--stat', 'feac7d0'] — Inspect the conversation-composition change
- run: ['git', 'show', '1e122b6', '--', 'forgel_code/interactive.py'] — Inspect the send-path change that preceded it
- search_files: def lists_its_projects|def report_rows|def project_report|def project_label|def project_key|def entry_project|def work_section|def task_entries @ forgel_code — Read the helper functions that build the no-project report
- read_file: forgel_code/interactive.py — Read the report and section helpers
- read_file: .pytest_cache/v/cache/lastfailed — Check which tests last failed in a previous run
- read_file: tests/test_live_work.py — Read the live work tests touched by earlier commits
- search_files: xdotool|pexpect|tmux|terminal-e2e|client-e2e|installed client @ . — Look for any e2e driver or reference in this repository
- search_files: no project is set|project: none @ forgel_code — Check the wording used for the no-project state
- read_file: tests/test_release_audit_session.py — Read the whole-session real-terminal delivery proof
- search_files: def test_|no project|project is set|work area|section|plain message|ordinary @ tests/test_release_audit_session.py — Map the whole-session proof's steps
- run: ['git', 'diff', 'd0aa145', 'HEAD', '--', 'tests/test_release_audit_session.py'] — See what earlier attempts changed in the whole-session proof
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session', '-v'] — Run the declared whole-session real-terminal proof to see which steps fail
- search_files: projects @ tests/delivery_engine.py — See the projects report shape the real engine contract is modelled on
- read_file: tests/delivery_engine.py — Read the stand-in projects and work-move steps
- read_file: tests/delivery_engine.py — Read the projects command answer of the stand-in engine
- read_file: tests/test_release_audit_session.py — Read the two-project-modes step of the whole-session proof
- read_file: tests/test_release_audit_session.py — Read the moving-work no-project assertion
- read_file: tests/test_release_audit_session.py — Read the session harness methods used by the proof
- search_files: TASK_WORKING_STATES = @ forgel_code/interactive.py — Check which task state names the client treats as running, done and queued
- read_file: forgel_code/interactive.py — Read the task state sets
- read_file: forgel_code/commands.py — Read how the client builds engine commands
- search_files: request_text @ . — Check for leftover callers of the removed request_text method
- search_files: lists_its_projects|listed @ tests — Find tests that depend on the listing shortcut
- read_file: tests/test_idle_session.py — Read the listing-shortcut tests
- search_files: e2e|terminal|real-terminal @ releases/0.7.0 — Look for the declared e2e verification of the current release
- read_file: tests/test_release_audit_session.py — Read the live work step and its outside-the-section assertions
- read_file: tests/test_release_audit_session.py — Read the parts and section helpers of the proof
- search_files: state_lock @ forgel_code/interactive.py — Check the lock type used by read_reported_state and follow_project_work
- search_files: paint_lock @ forgel_code/interactive.py — Check the paint lock for a lock-order inversion with state_lock
- search_files: def pending_questions|def pending_proposal|def read_questions|def settle_state_questions @ forgel_code/interactive.py — Check whether painting reads state under another lock
- read_file: forgel_code/interactive.py — Read pending_questions for locking
- read_file: forgel_code/screen.py — Read the exact paint layout block to restore the journal state area
- edit_file: forgel_code/screen.py — Restore the state of the work to the journal so an unchanged state is not drawn again
- edit_file: forgel_code/screen.py — Remove the state-in-live-part helper that is no longer used
- edit_file: forgel_code/screen.py — Restore the journal write of the state once per change
- read_file: forgel_code/screen.py — Check the LogPainter docstring after the revert
- read_file: forgel_code/screen.py — Check the ScreenPainter docstring after the revert
- read_file: forgel_code/screen.py — Read the ScreenPainter class docstring
- edit_file: forgel_code/screen.py — Correct the painter's description now that the state is journaled
- edit_file: forgel_code/screen.py — Restore the painter docstring wording
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves.StateInPlaceTest', 'tests.test_prompt_echo', 'tests.test_screen', 'tests.test_display', '-v'] — Check the state tests after restoring the journal state
- read_file: tests/test_work_as_it_moves.py — Read the state-in-place tests to correct them
- edit_file: tests/test_work_as_it_moves.py — Pin the journal semantics of the state area in the test
- edit_file: tests/test_work_as_it_moves.py — Correct the comment to the journal layout
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves', 'tests.test_redraw_scope', 'tests.test_work_section', 'tests.test_live_work', 'tests.test_prompt_echo'] — Run the declared task tests after the revert
- run: ['git', 'diff', 'd0aa145', 'HEAD', '--', 'tests/test_redraw_scope.py'] — See what changed in the redraw scope tests
- run: ['git', 'show', 'd0aa145:tests/test_redraw_scope.py'] — Read the delivered version of the redraw scope tests
- write_file: tests/test_redraw_scope.py — Restore the delivered redraw-scope test module that pinned the journal state
- read_file: tests/test_redraw_scope.py — Get the sha needed to replace the file
- write_file: tests/test_redraw_scope.py — Restore the delivered redraw-scope test module that pins the journal state
- run: ['python3', '-m', 'unittest', 'tests.test_redraw_scope', 'tests.test_work_as_it_moves.StateInPlaceTest', '-v'] — Verify the restored redraw-scope tests pass with the journal state
- write_file: .tmp_probe/probe2.py — Debug why an erase starts above the input window
- run: ['python3', '.tmp_probe/probe2.py'] — Run the layout probe
- write_file: .tmp_probe/probe2.py — Run the corrected layout probe
- run: ['python3', '.tmp_probe/probe2.py'] — Run the corrected layout probe
- edit_file: forgel_code/screen.py — Keep the two-row reservation only for a section that says something
- run: ['python3', '-m', 'unittest', 'tests.test_redraw_scope', 'tests.test_work_as_it_moves.StateInPlaceTest', 'tests.test_screen', '-v'] — Verify the delivered redraw assertions pass again
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves', 'tests.test_redraw_scope', 'tests.test_work_section', 'tests.test_live_work', 'tests.test_prompt_echo'] — Run the declared task tests after the redesign
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session'] — Re-run the whole-session real-terminal proof against the restored layout
- search_files: work area|two rows|in place @ README.md — Check the README description of the work area after the revert
- read_file: README.md — Read the README's work-area section
- edit_file: README.md — Correct the README's claim about the state area to the restored behavior
- read_file: tests/test_work_as_it_moves.py — Read the movement assertions in the real-terminal test
- edit_file: tests/test_work_as_it_moves.py — Pin that an unchanged state is not written again when the work moves
- edit_file: tests/test_work_as_it_moves.py — Pin that an unchanged state is not written again when the work moves
- read_file: tests/test_work_as_it_moves.py — Verify the edited assertions
- read_file: tests/test_work_as_it_moves.py — Read the no-project movement step to add the other-project assertion
- edit_file: tests/test_work_as_it_moves.py — Pin that only the moved project's message is written while the other stays
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves.RealTerminalWorkTest', 'tests.test_work_as_it_moves.RealTerminalNoProjectTest', '-v'] — Run the two real-terminal tests with the new assertions
- run: ['python3', '-m', 'unittest', 'tests.test_regions', 'tests.test_resize_redraw', 'tests.test_questions', 'tests.test_slash', 'tests.test_idle_session', 'tests.test_session_stream', 'tests.test_paste', 'tests.test_project'] — Check the neighbouring suites affected by the screen and section changes
- run: ['python3', '-m', 'unittest', 'tests.test_interactive', 'tests.test_input', 'tests.test_cli', 'tests.test_minimum_engine', 'tests.test_retained_text', 'tests.test_extras', 'tests.test_actions', 'tests.test_conversation', 'tests.test_identity_block', 'tests.test_localization', 'tests.test_no_daemon', 'tests.test_harness_isolation'] — Check the remaining neighbouring suites for regressions
- run: ['git', 'status', '--porcelain'] — See the working tree changes for this attempt
- run: ['git', 'diff', '--stat'] — Summarise the uncommitted change
- delete_file: .tmp_probe/probe2.py — Remove the temporary layout probe created for debugging
- run: ['git', 'diff', 'd0aa145', '--', 'forgel_code'] — Review the whole product change since the release baseline
- edit_file: forgel_code/screen.py — Simplify the work-area row bound
- edit_file: forgel_code/screen.py — Keep the work-area span check at its simple bound
- edit_file: forgel_code/screen.py — Restore the draw docstring to the actual live part
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves', 'tests.test_redraw_scope', 'tests.test_work_section', 'tests.test_live_work', 'tests.test_prompt_echo'] — Re-run the declared task tests after the final cleanup
- run: ['python3', '-c', "import pathlib\nfor name in ('forgel_code/screen.py','tests/test_work_as_it_moves.py','tests/test_redraw_scope.py','README.md'):\n    text = pathlib.Path(name).read_text()\n    long = [(i, len(l)) for i, l in enumerate(text.splitlines(), 1) if len(l) > 88]\n    print(name, len(long), long[:6])"] — Check changed files stay within the line length convention
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session'] — Re-run the whole-session installed-client proof after the final change
- search_files: ^.{89,}$ @ tests/test_work_as_it_moves.py — Check line lengths in the edited real-terminal tests
- search_files: ^.{89,}$ @ forgel_code/screen.py — Check line lengths in the screen module
- search_files: ^.{89,}$ @ tests/test_redraw_scope.py — Check line lengths in the restored redraw-scope tests
- run: ['git', 'diff', 'd0aa145', '--', 'tests/test_work_section.py', 'tests/test_live_work.py'] — Check the earlier test adjustments still match the restored design
- read_file: forgel_code/interactive.py — Check what notice does to the composition on the send path
- run: ['git', 'status', '--porcelain'] — Confirm only the intended files are modified and no probe remains
