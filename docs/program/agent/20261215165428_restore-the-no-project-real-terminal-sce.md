# Agent Run: Restore the no-project real-terminal scenarios in the client

- Task: `20261215165428_restore-the-no-project-real-terminal-sce`
- Status: `done`
- Repository: `code`
- Steps: 275
- Finished: 2026-12-15T20:00:37+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The unfiltered list of projects is the daemon's own projects listing text, kept verbatim with the rows the engine wrote so each project's identity and engine-worded state stay whole.
- The live work area wraps the listing and per-project blocks instead of shortening them; with the two-project scenario at 100x24 both presentations fit and remain visible.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 275
- Estimated input tokens (all calls): 50647621
- Provider input/output tokens: 64976249 / 306493
- Provider cache hit/miss tokens: 64187904 / 788345
- Estimated prompt at the end: 288564 tokens
- State: not needed

## Specification (`docs/program/specs/20261215165428_restore-the-no-project-real-terminal-sce.md`)

# Task Spec: Restore the no-project real-terminal scenarios in the client

## Document Information

| Field | Value |
|-------|-------|
| Feature | Restore the no-project real-terminal scenarios in the client |
| Project | — |
| Task | `20261215165428_restore-the-no-project-real-terminal-sce` |
| Plan | `20261215162516_fix-immediate-forgel-code-and-release-au` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-15T16:54:28+00:00 |
| Source | Plan `20261215162516_fix-immediate-forgel-code-and-release-au` |
| Author | Forgel requirements writer |

## Research

—

## Overview

In Forgel Code's no-project mode — no project set from the startup folder and none set by the owner during the session — the session does not present the state the owner requires: it does not state plainly that no project is set, can show a project of its own or the engine's active project, and does not keep every project's own state visible and current when another project's work changes. Three real-terminal scenarios of that behaviour failed in the audit of release 20261214184720470682.

**Outcome:** When no project is set from the startup folder or by the owner, the client states plainly that no project is set, names no project as its own, inherits none from the engine, shows every project's own state unfiltered and keeps that state current as work in any project changes; the three owner-named no-project scenarios pass again in the real-terminal run of the client.

## Product Intent

Forgel Code keeps exactly two project modes: an explicitly set project (from the startup folder or set by the owner) where only that project's messages are shown and everything is attributed to it, or no project at all where every engine message is shown unfiltered; the no-project mode must read correctly and stay live, and must be proven in a real terminal rather than by stand-in checks.

## User Experience

Starting Forgel Code outside any project-attached folder and without setting a project, the owner sees the session say plainly that no project is set, sees no project presented as its own, and sees every project's own state unfiltered and kept current as work in any project changes. The three named no-project scenarios of the real-terminal run pass again, and setting a project explicitly still filters to it.

## Roadmap

—

## Goals

- The no-project session states plainly that no project is set and names no project of its own.
- No project is inherited from the engine in that mode.
- Every project's own state appears unfiltered and stays current as work in any project changes.
- The three owner-named no-project real-terminal scenarios pass again without being weakened.
- The explicit-project mode and the rest of the client's behaviour are unchanged.

## Non-Goals

- Changing the two project modes, the owner's command input behaviour, sending on Enter, clean redrawing after a window resize, bounded startup history, task list views, question rendering, live progress or any other Forgel Code behaviour beyond the no-project mode.
- Reintroducing inheritance of the engine's active project.
- Weakening, skipping or deleting the failing scenarios instead of fixing what they check.
- Changing engine behaviour or the engine's message stream; the client stays a thin client.
- Adding product functionality beyond what the no-project mode needs to behave as decided.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The three named no-project terminal end-to-end scenarios that failed in the audit of release 20261214184720470682 must be fixed. | D-075, owner's message 'Новые замечания в работу', item 3 |
| — | Exactly two project modes: an explicitly set project (by folder or by the owner) where only its messages are shown and everything is attributed to it, or no project where every engine message is shown unfiltered. | D-047, owner's message item 4 |
| — | Inheriting the project from the engine's current project is removed. | D-048, owner's message item 4 |
| — | When the project is set neither by the folder nor explicitly, Forgel Code shows every engine message unfiltered; project inheritance from the engine is dropped. This supersedes the earlier inheritance rule. | D-052, owner's option 1 message |
| — | The task section shows only tasks of the current project; when no project is selected it says so instead of showing tasks of other projects. | D-029 and D-033, owner's screen remarks |
| — | The client must show current progress in real time without the owner asking. | D-039 and D-066 |
| — | Real-terminal end-to-end verification remains mandatory and must fail on a regression. | D-051, also D-019 and D-020 |
| — | Real-terminal end-to-end verification is mandatory and does not accept stub or simulated input as evidence. | D-071 |
| — | The client is a thin interface over the engine: it does not call the model, read project files or run checks itself. | D-002 |

## Functional Requirements

- **FR-1**: When the client starts outside any repository attached to a project and no project is set by the owner during the session, the session states plainly that no project is set.
- **FR-2**: In that mode the client names no project as its own — no placeholder, default or derived label — wherever it shows the current project, and it does not present the engine's active project as the client's project.
- **FR-3**: An incoming message or work update does not attach a project to the session, and the plainly stated no-project condition stays in force.
- **FR-4**: In that mode the client shows every project's own state unfiltered: state and messages from all projects reach the session and none is hidden or dropped by filtering.
- **FR-5**: When work in one project changes, that project's own change appears in place and the other project's displayed state stays as it was.
- **FR-6**: When work in the other project changes, that project's own change appears as well, so no project's message or state is hidden or dropped.
- **FR-7**: While no project is set, the displayed state of every project stays current as work moves — task status changes, activity and stage transitions appear without the owner asking.
- **FR-8**: With a project set explicitly, from the startup folder or by the owner in the session, the client keeps showing only that project's messages and attributes everything sent to it; with no project set it applies no filtering and attributes nothing to a project the session does not have.
- **FR-9**: The no-project behaviour is exercised in a real interactive terminal session of the client with real input, and the three owner-named no-project scenarios pass there; stand-in, simulated or recorded verification is never evidence.

## User Stories

- As the owner, I want Forgel Code started outside any project to say plainly that no project is set, so I know the session is not attached to a project.
- As the owner, I want the no-project session never to present some project as its own or the engine's, so I am not misled about what I am looking at.
- As the owner, I want every project's own state shown unfiltered and kept current, so I can see all work and not miss a project's change.
- As the owner, I want the three no-project real-terminal scenarios to pass again against the real client, so the unfiltered mode is proven in a real terminal.
- As the owner, I want the explicit-project mode unchanged, so setting a project explicitly still filters to it.

## Acceptance Criteria

- **AC-1**: In a real interactive terminal session started outside any project-attached folder with no project set, the client states plainly that no project is set.
- **AC-2**: In the same session the current-project area names no project as the client's own and does not present the engine's active project as the client's project.
- **AC-3**: No placeholder or default project label appears as the current project in that session.
- **AC-4**: Incoming work updates do not turn the stated no-project condition into a named project.
- **AC-5**: In that session every project's own state is shown unfiltered and no project's message is hidden or dropped.
- **AC-6**: A change of one project's work appears for that project and leaves the other project's displayed state in place.
- **AC-7**: The other project's own change also appears, so no project's message is hidden or dropped.
- **AC-8**: While no project is set, the displayed state of each project updates as work moves, without a new request from the owner.
- **AC-9**: With a project set explicitly, only that project's messages are shown and everything sent is attributed to it.
- **AC-10**: No message or update in the no-project session is attributed to a project the session does not have.
- **AC-11**: The three owner-named no-project scenarios pass again in the real-terminal run of the client, exercised in a real interactive terminal with real input.
- **AC-12**: The named scenarios' checks are not skipped, weakened or removed, and the client's behaviour outside the no-project mode is unchanged.

## Work Packages

### 1. The no-project session states plainly that no project is set and names none
- When the client starts outside any repository attached to a project and no project is set by the owner during the session, the session states plainly that no project is set.
- In that mode the client names no project as its own — no placeholder, default or derived label — wherever it shows the current project, and it does not present the engine's active project as the client's project.
- An incoming message or work update does not attach a project to the session, and the plainly stated no-project condition stays in force.
- In a real interactive terminal session started outside any project-attached folder with no project set, the client states plainly that no project is set.
- In the same session the current-project area names no project as the client's own and does not present the engine's active project as the client's project.
- No placeholder or default project label appears as the current project in that session.
- Incoming work updates do not turn the stated no-project condition into a named project.

### 2. Every project's own state is shown unfiltered and kept current
- In that mode the client shows every project's own state unfiltered: state and messages from all projects reach the session and none is hidden or dropped by filtering.
- When work in one project changes, that project's own change appears in place and the other project's displayed state stays as it was.
- When work in the other project changes, that project's own change appears as well, so no project's message or state is hidden or dropped.
- While no project is set, the displayed state of every project stays current as work moves — task status changes, activity and stage transitions appear without the owner asking.
- In that session every project's own state is shown unfiltered and no project's message is hidden or dropped.
- A change of one project's work appears for that project and leaves the other project's displayed state in place.
- The other project's own change also appears, so no project's message is hidden or dropped.
- While no project is set, the displayed state of each project updates as work moves, without a new request from the owner.

### 3. Mode boundaries hold and the real-terminal no-project scenarios pass again
- With a project set explicitly, from the startup folder or by the owner in the session, the client keeps showing only that project's messages and attributes everything sent to it; with no project set it applies no filtering and attributes nothing to a project the session does not have.
- The no-project behaviour is exercised in a real interactive terminal session of the client with real input, and the three owner-named no-project scenarios pass there; stand-in, simulated or recorded verification is never evidence.
- With a project set explicitly, only that project's messages are shown and everything sent is attributed to it.
- No message or update in the no-project session is attributed to a project the session does not have.
- The three owner-named no-project scenarios pass again in the real-terminal run of the client, exercised in a real interactive terminal with real input.
- The named scenarios' checks are not skipped, weakened or removed, and the client's behaviour outside the no-project mode is unchanged.

## End-to-end Scope

—

## Scope Boundaries

- How the no-project session states that no project is set.
- How the no-project session names or does not name a project, and its refusal to present the engine's active project as its own.
- How the no-project session presents every project's state and keeps it current as work changes in any project.
- The three owner-named no-project scenarios of the client's real-terminal run passing again.
- Keeping the explicit-project mode and the removal of engine-inherited project intact.
- Changing the two project modes, the owner's command input behaviour, sending on Enter, clean redrawing after a window resize, bounded startup history, task list views, question rendering, live progress or any other Forgel Code behaviour beyond the no-project mode.
- Reintroducing inheritance of the engine's active project.
- Weakening, skipping or deleting the failing scenarios instead of fixing what they check.
- Changing engine behaviour or the engine's message stream; the client stays a thin client.
- Adding product functionality beyond what the no-project mode needs to behave as decided.

## Risks

- A fix for the no-project statement could accidentally reintroduce inheritance of the engine's active project or attribute messages to a default project.
- Making the view unfiltered could leak other projects' messages into the explicit-project mode; the two modes must stay separate.
- The real-terminal scenarios may expose a broader client rendering or streaming defect than the three named symptoms; the fix must address the underlying behaviour rather than tailoring the display to the scenarios.
- The real-terminal verification drives the installed client from the engine side; if it cannot exercise this task's client build, the behaviour risks being reported without a real run, so the full set must be run once during the release audit.
- Client and engine are versioned independently; the client exercised by the real-terminal run must be the one produced by this change.

## Open Questions

- None.

## Assumptions

- The three owner-named scenarios are the no-project, work-movement and other-project scenarios of the client's real-terminal run; the no-inheritance scenario belongs to the same behaviour because the same change governs the client's refusal to show the engine's active project.
- The failures are treated as a genuine client-side defect or a wrong premise in the client's own handling, never as a reason to weaken the scenarios.
- No-project means neither the startup folder lies inside a repository attached to a project nor the owner set one during the session.
- Every project's own state means the state each project has on its own as reported by the engine, shown side by side without filtering, with each project's work clearly belonging to that project.
- The client obtains project state only through the engine's parameterized interface and the engine's message stream.
- The real-terminal verification drives the installed client from the engine side as an integral part of the product; this task's client must therefore behave correctly when so driven.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- docs/engine-contract.md

## Revision History

- 1.0.0 — 2026-12-15 — Initial specification for restoring the no-project real-terminal scenarios in the client.
- 1.1.0 — 2026-12-15 — Grouped requirements and acceptance into three work packages of at most four acceptance criteria each, and stated behaviour only.
- 1.2.0 — 2026-12-15 — Added titles to the work packages.


## Summary

Restored the no-project real-terminal presentation so the daemon's unfiltered listing of every project stays visible on the rendered screen beside the attributed per-project work rows.

- The no-project work area now carries the daemon's newest own project listing verbatim (one line per engine row, including each project's identity and engine-worded state) above the per-project task blocks, and updates it in place as state reads and work-follow reads return new data. The listing stays in the live area above the input window instead of being pushed out of the viewport by journal growth or taller per-project blocks.
- The daemon listing is no longer written a second time into the terminal journal while it is already shown in the live work area; captured-stream output keeps its existing listing messages. Explicit-project mode still shows only that project and keeps the two modes separate.
- Per-project blocks remain attributed under each project's own name with its own in-progress, completed/last and queued/next rows; a change in one project updates only that project's listing entry and block.
- Added a unit test and a real-terminal screen test that render the terminal at 100x24, grow the journal with a request, change one project's work then the other's, and assert the listing rows and both project blocks remain readable and current on the rendered screen.
- Updated the README description of the no-project work area.

Tests run and passing: the exact task command (103 tests), plus neighboring `tests.test_project` and `tests.test_live_activity` modules (62 tests).

## Files Changed

- `README.md`
- `forgel_code/interactive.py`
- `tests/test_work_as_it_moves.py`
- `tests/test_work_section.py`

## Commands

- `["git", "status", "--short"]` → exit 0
- `["git", "log", "--oneline", "-8"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project", "tests.test_work_as_it_moves", "tests.test_live_work", "tests.test_idle_session", "-q"]` → exit 0
- `["git", "log", "--oneline", "-30"]` → exit 0
- `["git", "log", "--oneline", "--all", "--grep=project"]` → exit 0
- `["git", "diff", "--stat", "v0.9.0", "v0.10.0"]` → exit 0
- `["git", "show", "--stat", "4fc46eb", "94c6a66", "66776fb", "b3f83da", "2dbe64e"]` → exit 0
- `["git", "diff", "v0.9.0", "v0.10.0", "--", "forgel_code/interactive.py"]` → exit 0
- `["git", "diff", "v0.9.0", "v0.10.0", "--", "forgel_code/screen.py"]` → exit 0
- `["git", "log", "--format=%h %ci %s", "-15"]` → exit 0
- `["git", "show", "2dbe64e"]` → exit 0
- `["git", "show", "da12415"]` → exit 0
- `["git", "log", "--oneline", "--all", "--", "forgel_code/interactive.py"]` → exit 0
- `["git", "show", "--stat", "3134631", "04513be", "254e835", "e5ecd77", "f5c2c60", "b1fea31", "3ba701d", "54ceb03"]` → exit 0
- `["find", ".", "-maxdepth", "3", "-type", "f", "-name", "*"]` → exit 0
- `["ls", "-la", ".tmp_probe"]` → exit 0
- `["find", ".tmp_probe", "-type", "f"]` → exit 0
- `["git", "status", "--ignored", "--short"]` → exit 0
- `["python3", "-c", "import shutil; print(shutil.which('forgel'))"]` → exit 0
- `["python3", "-c", "import subprocess; print(subprocess.run(['/Users/okalistratov/.local/bin/forgel','version','--json'],capture_output=True,text=True).stdout)"]` → exit 0
- `["python3", "-c", "import subprocess; print(subprocess.run(['/Users/okalistratov/.local/bin/forgel','--help'],capture_output=True,text=True).stdout)"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message", "-v"]` → exit 0
- `["git", "diff", "v0.9.0", "v0.10.0", "--", "docs/engine-contract.md"]` → exit 0
- `["git", "diff", "v0.9.0", "v0.10.0", "--", "tests/test_work_as_it_moves.py"]` → exit 0
- `["git", "branch", "-a"]` → exit 0
- `["git", "log", "--oneline", "-S", "Show every project's own work when no project is set, as the engine actually reports it", "--", "CHANGELOG.md"]` → exit 0
- `["git", "log", "--oneline", "-S", "Keep every project's work and every waiting question on screen", "--", "CHANGELOG.md"]` → exit 0
- `["git", "log", "--format=%h %ci %s", "-3", "4d81922"]` → exit 0
- `["git", "show", "--stat", "613c469"]` → exit 0
- `["git", "show", "94c6a66", "--", "forgel_code/interactive.py"]` → exit 0
- `["python3", "-c", "import unittest; from tests import test_release_audit_session as m; m.WholeSessionProofTest.start_session.__defaults__ = (None, (24, 80)); suite = unittest.TestSuite([m.WholeSessionProofTest('test_the_project_modes_show_one_projects_messages_or_every_message')]); result = unittest.TextTestRunner(verbosity=2).run(suite); raise SystemExit(0 if result.wasSuccessful() else 1)"]` → exit 0
- `["git", "show", "v0.9.0:forgel_code/interactive.py"]` → exit 0
- `["git", "log", "--oneline", "-S", "test_a_listing_that_states_every_project_is_shown_once", "--", "tests/test_idle_session.py"]` → exit 0
- `["git", "log", "--format=%h %ci %s", "-1", "613c469"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_idle_session", "tests.test_work_as_it_moves", "tests.test_project", "tests.test_work_section", "-q"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live_work", "tests.test_live_activity", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_idle_session.IdleSessionTest.test_a_report_that_states_a_projects_work_is_shown_as_it_gave_it", "tests.test_idle_session.IdleSessionTest.test_a_change_of_one_projects_work_keeps_the_other_projects_message", "tests.test_idle_session.IdleSessionTest.test_a_listing_that_only_names_its_projects_shows_their_work", "tests.test_idle_session.IdleSessionTest.test_work_that_moved_past_the_reports_text_still_appears", "tests.test_idle_session.IdleSessionTest.test_a_project_that_states_its_work_in_its_own_words_is_shown", "tests.test_idle_session.IdleSessionTest.test_a_listing_that_states_every_project_is_shown_once", "-q"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves.RealTerminalNoProjectTest", "tests.test_work_as_it_moves.MovingWorkTest", "tests.test_work_section", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_idle_session.IdleSessionTest.test_a_listing_summary_keeps_every_projects_own_work_and_changes", "tests.test_idle_session.IdleSessionTest.test_each_projects_stage_transition_reaches_a_no_project_session", "tests.test_idle_session.IdleSessionTest.test_a_listing_that_states_every_project_is_shown_once", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves.RealTerminalNoProjectTest", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves.RealTerminalNoProjectTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_idle_session", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves.RealTerminalNoProjectTest", "tests.test_work_section", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project", "tests.test_live_work", "tests.test_live_activity", "-q"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live_activity", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_interactive", "tests.test_regions", "tests.test_startup_history", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work", "tests.test_enter_send", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_idle_session", "tests.test_work_as_it_moves", "tests.test_work_section", "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["git", "log", "--oneline", "-5"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["git", "show", "c3a6160", "--stat"]` → exit 0
- `["python3", "-c", "import sys, json, time\nsys.path.insert(0, '.')\nfrom tests import test_work_as_it_moves as m\n\nclass Repro(m.RealTerminalCase):\n    size = (120, 40)\n    project = None\n\ncase = Repro('setUp')\ncase.setUp()\ntry:\n    projects = [\n        {'id': 'terminal-e2e-2d6d2b3d', 'name': 'terminal e2e'},\n        {'id': 'terminal-e2e-1111111111', 'name': 'terminal e2e second'},\n    ]\n    done1 = [\n        {'id': '20260101000101_one-task one', 'state': 'done', 'title': 'one'},\n        {'id': '20260101000102_two-task two', 'state': 'done', 'title': 'two'},\n        {'id': '20260101000103_three-task three', 'state': 'done', 'title': 'three'},\n        {'id': '20260101000105_kite-task kite', 'state': 'done', 'title': 'kite'},\n    ]\n    work2 = [\n        {'id': '20260101000201_plover-task plover', 'state': 'running', 'title': 'plover'},\n        {'id': '20260101000202_other-task other', 'state': 'done', 'title': 'other'},\n    ]\n    text = 'Projects: 2\\n* terminal-e2e-2d6d2b3d  terminal e2e\\n* terminal-e2e-1111111111  terminal e2e second'\n    case.set_state(m.state([], projects=projects, projects_text=text, work={'terminal-e2e-2d6d2b3d': done1, 'terminal-e2e-1111111111': work2}))\n    import re\n    shown = case.read_until(lambda s: 'terminal e2e second' in s and 'plover' in s, 'never showed')\n    case.read_for(1.0)\n    plain = re.sub(r'\\x1b\\[[0-9;?$]*[A-Za-z]', '', case.buffer).replace('\\r', '\\n')\n    print(plain[-3000:])\nfinally:\n    case.close()"]` → exit 0
- `["git", "show", "c3a6160", "--", "forgel_code/interactive.py"]` → exit 0
- `["git", "show", "v0.9.0:forgel_code/interactive.py"]` → exit 0
- `["python3", "-c", "import pyte; print('pyte', pyte.__version__)"]` → exit 1
- `["python3", ".tmp_probe/repro.py"]` → exit 0
- `["python3", ".tmp_probe/repro.py"]` → exit 0
- `["git", "grep", "-n", "set_section", "--", "tests", "forgel_code"]` → exit 0
- `["git", "grep", "-n", "assert_compact", "--", "tests/test_release_audit_session.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_idle_session", "tests.test_work_section", "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message", "-q"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves.MovingWorkTest", "tests.test_work_section.OpeningScreenTest", "-q"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves.MovingWorkTest", "tests.test_work_section.OpeningScreenTest", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves.RealTerminalNoProjectTest", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message", "-q"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves.RealTerminalNoProjectTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_idle_session", "tests.test_work_as_it_moves", "tests.test_work_section", "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_regions", "tests.test_live_work", "tests.test_resize_redraw", "tests.test_startup_history", "tests.test_live_activity", "tests.test_interactive", "tests.test_screen", "-q"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live_work", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session", "tests.test_project", "tests.test_redraw_scope", "tests.test_in_flight_indicator", "-q"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["git", "diff", "--", "forgel_code/interactive.py", "forgel_code/screen.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest", "tests.test_work_section.SectionShapeTest", "tests.test_live_work.SectionShapeTest", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_idle_session", "tests.test_work_as_it_moves", "tests.test_work_section", "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_idle_session", "tests.test_work_as_it_moves", "tests.test_work_section", "tests.test_live_work", "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["git", "log", "--oneline", "-10"]` → exit 0
- `["git", "show", "--stat", "HEAD"]` → exit 0
- `["ls", "-la"]` → exit 0
- `["git", "show", "c3a6160:forgel_code/interactive.py"]` → exit 0
- `["git", "diff", "c3a6160", "7af0173", "--", "forgel_code/interactive.py"]` → exit 0
- `["git", "log", "--oneline", "-8", "--", "forgel_code/interactive.py"]` → exit 0
- `["git", "show", "v0.10.0:forgel_code/interactive.py"]` → exit 0
- `["git", "show", "c3a6160", "--", "forgel_code/interactive.py"]` → exit 0
- `["python3", ".tmp_probe/probe2.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_work_section", "tests.test_idle_session", "tests.test_live_work", "tests.test_live_activity", "tests.test_project", "-q"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message", "-q"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message", "-q"]` → exit 0
- `["python3", ".tmp_probe/probe2.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves.RealTerminalNoProjectTest", "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest", "tests.test_work_section", "-q"]` → exit 0
- `["python3", ".tmp_probe/probe2.py"]` → exit 0
- `["python3", ".tmp_probe/probe2.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_section.SectionCase.test_the_daemon_listing_stays_beside_each_projects_work", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_section.OpeningScreenTest.test_the_daemon_listing_stays_beside_each_projects_work", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_section", "tests.test_work_as_it_moves", "tests.test_idle_session", "tests.test_live_work", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_idle_session", "tests.test_work_as_it_moves", "tests.test_work_section", "tests.test_live_work", "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project", "tests.test_live_activity", "-q"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["git", "diff", "--", "forgel_code/interactive.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_idle_session", "tests.test_work_as_it_moves", "tests.test_work_section", "tests.test_live_work", "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message"]` → exit 0

## Final Test Output

```
.......................................................................................................
----------------------------------------------------------------------
Ran 103 tests in 225.785s

OK

```

## Actions

- run: ['git', 'diff', '--stat'] — Inspect the current change set from earlier attempts.
- run: ['git', 'status', '--short'] — See changed files in the working tree.
- run: ['git', 'log', '--oneline', '-10'] — Check whether earlier work was committed.
- run: ['git', 'show', '--stat', 'HEAD'] — Inspect the latest commit contents.
- bash: grep -n "no project\|Projects:\|project_work\|work_entries\|unfiltered" forgel_code/interactive.py forgel_code/screen.py | head -120 — Locate work-section and project-list rendering code.
- bash: grep -rn "no project:" . --include=*.py --include=*.md | head -40 — Find references to the failing scenario checks in this repository.
- search_files: no project: @ . — Find references to the failing scenario checks.
- search_files: def work_entries|def report_rows|def read_daemon_work|def sync_work|set_section|work_section @ forgel_code — Locate the work section and daemon work handling.
- read_file: forgel_code/interactive.py — Read the report rows and work section formatting helpers.
- read_file: forgel_code/interactive.py — Read the no-project daemon work and section update logic.
- read_file: forgel_code/screen.py — Read how the section is laid out in the screen.
- run: ['ls', '-la'] — Check repository layout and any temporary probe directory.
- search_files: unfiltered|Projects:|no_project|no project|withheld|attributed @ tests — Find tests covering the no-project listing and attribution.
- read_file: tests/delivery_engine.py — Read the delivery engine's projects/work stream behavior used by scenario tests.
- read_file: tests/test_work_as_it_moves.py — Read the real-terminal no-project tests from the previous attempt.
- run: ['git', 'show', 'c3a6160:forgel_code/interactive.py'] — Inspect the pre-change file for the earlier no-project presentation (will be filtered).
- run: ['git', 'diff', 'c3a6160', '7af0173', '--', 'forgel_code/interactive.py'] — Review the previous attempt's changes to the client session.
- search_files: projects|status|tasks|unfiltered|project @ docs/engine-contract.md — Read the documented engine contract for the projects listing and project state.
- read_file: docs/engine-contract.md — Read the engine contract documentation for project commands and responses.
- recall — Review the earlier real-terminal reproduction output to see the rendered screen.
- recall — Review the earlier screen probe output showing the no-project layout.
- list_files — Inspect engine fixtures in this repository.
- list_files — Inspect the stub engine used by tests and e2e.
- search_files: projects|Projects|unfiltered|terminal-e2e|no_project|work_movement|other_project|no_inheritance @ tests — Locate any e2e-related fixtures for the no-project scenarios.
- run: ['git', 'log', '--oneline', '-8', '--', 'forgel_code/interactive.py'] — Find the recent history of no-project work rendering.
- run: ['git', 'show', 'v0.10.0:forgel_code/interactive.py'] — Inspect v0.10.0 behavior baseline for the no-project section.
- run: ["git", "diff", "99433c4", "c3a6160", "--stat"] — See the first attempt's scope.
- run: ['git', 'show', 'c3a6160', '--', 'forgel_code/interactive.py'] — Review the first attempt's changes to the no-project rendering.
- search_files: withheld|unfiltered list|newest unfiltered|no project: each|no project: the session @ . — Search the repository for wording from the failing e2e checks.
- search_files: terminal-e2e|no_project|work_movement|other_project|no_inheritance|Projects: @ docs — Check docs for the scenario and listing format details.
- search_files: Projects:|projects --json|forgel projects|\* .*project @ . — Look for the engine's projects listing format in docs and changelog.
- search_files: project section|per project|each project|unfiltered @ README.md — Read documented no-project behavior.
- read_file: README.md — Read documented no-project composition behavior.
- read_file: README.md — Read documented no-project daemon message behavior.
- read_file: tests/test_work_as_it_moves.py — Read the real-terminal no-project screen test in the current tree.
- read_file: tests/test_work_section.py — Read the work section unit tests for expected no-project presentation.
- read_file: tests/test_work_section.py — Read the no-project work section tests.
- read_file: tests/test_idle_session.py — Read no-project idle session tests for unfiltered project state behavior.
- read_file: forgel_code/screen.py — Read section layout and wrapping in the screen painter.
- search_files: def section_lines|self\.section|section_wrap|section_limit @ forgel_code/screen.py — Locate section rendering code in screen.py.
- read_file: forgel_code/screen.py — Read section wrapping and row hint logic.
- search_files: forgel projects|List projects|project.*state|Projects: @ CHANGELOG.md — Look for the engine projects listing format in changelog history.
- search_files: task paused|gen 1|generation|projects.*text|no project @ releases — Look for release notes describing the no-project scenarios and listing format.
- read_file: CHANGELOG.md — Read the release entries around the no-project listing behavior.
- search_files: Projects: 2|shown once|not repeated|count\("Projects|unfiltered @ tests/test_idle_session.py — Check assertions about listing duplication and ordering in tests.
- search_files: Projects:|daemon_messages|project_section_lines|section_lines @ tests — Find tests asserting where no-project listing and section rows appear.
- write_file: .tmp_probe/probe2.py — Create a temporary reproduction of the no-project real-terminal scenario.
- run: ['python3', '.tmp_probe/probe2.py'] — Run the reproduction and inspect the rendered screen.
- search_files: read_daemon_state|project_section_lines|project_work|daemon_messages|daemon_shown @ . — Find all call sites and tests depending on daemon state internals.
- search_files: MAX_INPUT_ROWS|MAX_SECTION_ROWS|MAX_STATE_ROWS|INPUT_MIN_ROWS @ forgel_code/screen.py — Check screen row budgets for the no-project live area.
- read_file: tests/test_work_as_it_moves.py — Read the real-terminal test harness methods and scenario setup.
- search_files: def plain_lines @ forgel_code — Check row wrapping behavior for the unfiltered listing.
- read_file: forgel_code/screen.py — Read plain_lines wrapping implementation.
- read_file: forgel_code/screen.py — Read plain_lines implementation.
- read_file: tests/test_live_work.py — Read the live work no-project screen expectations.
- search_files: projects_text=|"text": "Projects|Projects: 2 @ tests — Find tests that use a non-empty daemon listing on a terminal screen.
- read_file: tests/test_live_work.py — Read the live work stub engine's projects response.
- search_files: def paint\(|def _section|def _live|write\(.*\\n|def _rows|def _draw @ forgel_code/screen.py — Check how the screen painter writes live rows to the terminal.
- read_file: forgel_code/screen.py — Read the screen painter's row writing and repaint behavior.
- read_file: forgel_code/screen.py — Read the screen painter's painting of section and input rows.
- read_file: forgel_code/interactive.py — Read daemon state fields in the session constructor.
- read_file: forgel_code/interactive.py — Read project resolution reset logic.
- read_file: forgel_code/interactive.py — Read read_daemon_state around the listing construction.
- read_file: forgel_code/interactive.py — Read read_daemon_work, forget_daemon_messages and project_section_lines.
- edit_file: forgel_code/interactive.py — Track the daemon's latest project listing for the persistent no-project work area.
- edit_file: forgel_code/interactive.py — Reset the listing when the session decides its project.
- edit_file: forgel_code/interactive.py — Let the no-project work area wrap the daemon listing and the per-project blocks whole.
- edit_file: forgel_code/interactive.py — Keep the daemon's newest unfiltered project listing for the work area.
- edit_file: forgel_code/interactive.py — Keep the listing current when the work is followed while a request runs.
- edit_file: forgel_code/interactive.py — Forget the unfiltered listing when a project is set.
- edit_file: forgel_code/interactive.py — Show the unfiltered listing even when no per-project work rows exist.
- edit_file: forgel_code/interactive.py — Keep the daemon's listing beside the per-project blocks.
- edit_file: forgel_code/interactive.py — Use the full no-project work area whenever the listing or any project work is present.
- read_file: forgel_code/interactive.py — Check the current section helpers after partial edits.
- read_file: forgel_code/interactive.py — Check the resolve reset block.
- read_file: forgel_code/interactive.py — Check the switch and clear reset blocks.
- edit_file: forgel_code/interactive.py — Use the no-project work area whenever the daemon listing or project work exists.
- edit_file: forgel_code/interactive.py — Render the daemon's unfiltered project listing beside the attributed per-project work rows.
- edit_file: forgel_code/interactive.py — Reset the listing when the startup folder decides the project.
- edit_file: forgel_code/interactive.py — Reset the listing when the owner switches project.
- edit_file: forgel_code/interactive.py — Reset the listing when the owner clears the project.
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves', 'tests.test_work_section', 'tests.test_idle_session', 'tests.test_live_work', 'tests.test_live_activity', 'tests.test_project', '-q'] — Run the affected unit tests after adding the persistent listing.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message', '-q'] — Run the project modes proof test.
- read_file: tests/test_live_activity.py — Inspect the failing live activity ordering assertion.
- edit_file: forgel_code/interactive.py — Keep the empty no-project work area stating that no task is in progress.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message', '-q'] — Verify the empty no-project screen still states no task in progress.
- run: ['python3', '.tmp_probe/probe2.py'] — Inspect the rendered screen with the listing in the live work area.
- run: ['python3', '-m', 'unittest', 'tests.test_live_activity.LiveActivityTest.test_status_stage_and_tool_activity_appear_in_order_and_stay', '-q'] — Re-check the live activity ordering test in isolation.
- edit_file: forgel_code/interactive.py — Keep a single unfiltered listing visible in the terminal work area.
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves.RealTerminalNoProjectTest', 'tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest', 'tests.test_work_section', '-q'] — Verify no-project terminal and screen tests after the listing change.
- run: ['python3', '.tmp_probe/probe2.py'] — Confirm the rendered screen shows one live listing alongside the per-project blocks.
- search_files: class RealTerminalCase|def read_until|def read_for|def setUp|def close @ tests/test_work_as_it_moves.py — Read the real-terminal test harness methods used by screen tests.
- read_file: tests/test_work_as_it_moves.py — Read RealTerminalCase setup and read helpers.
- write_file: .tmp_probe/probe2.py — Reproduce the realistic engine listing at 100x24 with journal growth and a work change.
- run: ['python3', '.tmp_probe/probe2.py'] — Check the rendered screen keeps the listing and both project blocks visible.
- edit_file: tests/test_work_section.py — Test that the unfiltered daemon listing stays beside and follows each project's work.
- edit_file: tests/test_work_as_it_moves.py — Add a real-terminal screen test proving the listing and per-project blocks stay visible and current.
- run: ['python3', '-m', 'unittest', 'tests.test_work_section.SectionCase.test_the_daemon_listing_stays_beside_each_projects_work', '-v'] — Run the new unit test for the listing beside per-project work.
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves.RealTerminalScreenNoProjectTest', '-v'] — Run the real-terminal screen tests with the new listing coverage.
- run: ['python3', '-m', 'unittest', 'tests.test_work_section.OpeningScreenTest.test_the_daemon_listing_stays_beside_each_projects_work', '-v'] — Run the new unit test in its actual class.
- edit_file: README.md — Document that the unfiltered listing and per-project work stay visible together.
- edit_file: README.md — Document the persistent listing beside the per-project messages.
- edit_file: README.md — Document the no-project section carrying the unfiltered listing and attributed work.
- read_file: README.md — Read the exact README wording for the daemon report paragraph.
- edit_file: README.md — Document that the daemon listing stays in the work area beside per-project messages.
- edit_file: forgel_code/interactive.py — Avoid duplicating the listing while keeping it present even without project work rows.
- edit_file: forgel_code/interactive.py — Keep the unfiltered listing in the no-project work area whenever the daemon reports one.
- edit_file: forgel_code/interactive.py — Keep the empty no-project section stating that no task is in progress beside the listing.
- run: ['python3', '-m', 'unittest', 'tests.test_work_section', 'tests.test_work_as_it_moves', 'tests.test_idle_session', 'tests.test_live_work', '-q'] — Run the affected unit test modules again.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message', '-q'] — Verify the project modes proof still passes with the listing change.
- run: ['python3', '-m', 'unittest', 'tests.test_idle_session', 'tests.test_work_as_it_moves', 'tests.test_work_section', 'tests.test_live_work', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message', '-q'] — Run the exact task test command after the final changes.
- run: ['python3', '-m', 'unittest', 'tests.test_project', 'tests.test_live_activity', '-q'] — Check neighboring project-mode and live-activity tests.
- delete_file: .tmp_probe/probe2.py — Remove the temporary reproduction script after verification.
- run: ['git', 'status', '--short'] — Review the change set for the task report.
- run: ['git', 'diff', '--stat'] — Summarize changed files for the task report.
- run: ['git', 'diff', '--', 'forgel_code/interactive.py'] — Review the final client change for consistency.
