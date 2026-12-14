# Agent Run: Verify the client's unfiltered no-project mode on a real terminal

- Task: `20261214132816_verify-the-client-s-unfiltered-no-projec`
- Status: `done`
- Repository: `main`
- Steps: 55
- Finished: 2026-12-14T14:29:00+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The unfiltered no-project session is judged from the daemon's project list as drawn by the client, with each project's own entry carrying its name and daemon-reported state; live work in both fixture projects with distinct states makes filtering and misattribution observable.
- Project-scoped sessions are judged across the whole visible screen so any task of another project turns the check red.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 55
- Estimated input tokens (all calls): 7624118
- Provider input/output tokens: 9588269 / 69535
- Provider cache hit/miss tokens: 9322752 / 265517
- Estimated prompt at the end: 272710 tokens
- State: not needed

## Specification (`docs/program/specs/20261214132816_verify-the-client-s-unfiltered-no-projec.md`)

# Task Spec: Verify the client's unfiltered no-project mode on a real terminal

## Document Information

| Field | Value |
|-------|-------|
| Feature | Verify the client's unfiltered no-project mode on a real terminal |
| Project | — |
| Task | `20261214132816_verify-the-client-s-unfiltered-no-projec` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-14T14:22:03+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The real-terminal verification of the installed interactive client still asserts a superseded expectation — that a session with no project set shows no task at all — and does not establish the recorded project modes: a session with no project set must show the work the daemon holds for every project, unfiltered and attributed to no project of its own, while a session whose project comes from the startup folder or from the owner's command must show only that project's work. The verification can therefore stay green while the recorded modes are broken, or turn red while the product is correct.

**Outcome:** The real-terminal verification of the installed client judges the recorded project modes as recorded: a no-project session shows every project's work unfiltered, names no project of its own and attributes each item to its real project; a project-scoped session shows only its project's work; the verification turns red when either mode stops holding; no expectation of it any longer requires a no-project session to show no task; and it still fails if the engine's project is inherited again.

## Product Intent

The owner recorded that the interactive client has exactly two project modes and that inheriting the engine's project is removed: with an explicitly set project only that project's messages are shown and everything is attributed to it; with no project every message the daemon holds is shown unfiltered. Real-terminal verification is the project's mandatory proof of the client's behaviour and must fail on regression. This task makes that proof honest for the recorded project modes, so a regression is caught and the removed behaviour is no longer demanded.

## User Experience

The owner runs the project's declared real-terminal verification of the installed client and reads, mode by mode, the expected and observed screen evidence: in a session started where neither the folder nor a command names a project, the terminal shows the work the daemon holds for every project with nothing filtered out, no project named by the session and no item labelled with a project it does not belong to; in sessions whose project comes from the startup folder or from the owner's command only that project's work appears and no task of another project; and a red outcome names the mode that stopped holding.

## Roadmap

—

## Goals

- The real-terminal verification of the installed client judges the recorded project modes truthfully.
- The superseded expectation that a session with no project set shows no task is gone from the verification.
- A regression of either project mode, or the return of inheritance of the engine's project, makes the verification red.

## Non-Goals

- Changing the client's project-mode behaviour, its rendering, its commands or its question mechanism.
- Changing the engine's session project handling, its command surface or its project modes.
- Adding real-terminal evidence for capabilities outside the project modes, such as questions, diffs, slash commands, paste, resize, interrupt or copying.
- Keeping or reintroducing inheritance of the engine's project.
- Roadmap sizing, release planning, real-time chat interaction, release versions or tags.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-047: Exactly two project modes — an explicitly set project (by command or from the folder) where only its messages are shown and everything is attributed to it, or no project where every message the daemon holds is shown unfiltered. | Owner message, item 4 of the Forgel Code remarks; docs/program/decisions.md |
| — | D-048: Inheriting the project from the engine's current project is removed. | Owner message, item 4 of the Forgel Code remarks; docs/program/decisions.md |
| — | D-052: Inheritance of the engine's project is dropped and replaces the earlier rule — when the project is set neither by the folder nor by a command, Forgel Code shows every message the daemon holds, unfiltered. | Owner: «Вариант 1. Убираем старое решение D-038 и заменяем его новым…»; docs/program/decisions.md |
| — | D-019: Verification must be a full end-to-end run in a real terminal covering the main usage scenarios. | Owner message, 2026-12-02; docs/program/decisions.md |
| — | D-020: Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | Owner message, 2026-12-02; docs/program/decisions.md |
| — | D-051: Real-terminal end-to-end verification remains mandatory and must fail on a regression. | docs/program/decisions.md |
| — | D-002 and D-013: The interactive client is a thin UI over the engine's parameterized commands and lives in the project's public second repository; the engine's parameterized command surface stays. | Owner messages, 2026-11-16; docs/program/decisions.md |

## Functional Requirements

- **FR-1**: A session of the installed interactive client started on a real terminal where neither the working folder nor a command names a project shows the work the daemon holds for every project; nothing is filtered out of that session and no project's work is withheld from it.
- **FR-2**: In that same session the screen names no project of its own, each item of work shown is attributed to the project it actually belongs to, and no project's work is ever presented under another project's name.
- **FR-3**: No expectation of the real-terminal verification requires a session with no project set to show no task at all; that expectation is removed, and a no-project session that shows the work of every project leaves the verification passing.
- **FR-4**: A session whose project is set by the startup folder and a session whose project is set by the owner's command each show only that project's work, and no task of another project appears in either.
- **FR-5**: The real-terminal verification fails when either mode stops holding: when a no-project session withholds any project's work or attributes it to a project of its own, and when a project-scoped session shows work of another project.
- **FR-6**: The real-terminal verification keeps failing, as it does today, when a session started outside every repository attached to a project inherits the project the engine is running.

## User Stories

- As the owner, I want the real-terminal verification to show me that a session with no project set displays every project's work unfiltered and misattributes nothing, so that I can trust the recorded project modes.
- As the owner, I want the same verification to prove that a project-scoped session shows only its own project's work, so that work of one project never appears under another.
- As the owner, I want the verification to turn red when either mode stops holding, so that a regression is caught before I meet it in the terminal.
- As the owner, I want the verification to stop demanding the behaviour I removed — that a session with no project set shows no task — so that a correct client is not reported as broken.
- As the owner, I want the check that the engine's project is no longer inherited to stay in place, so that the removed inheritance does not come back unnoticed.

## Acceptance Criteria

- **AC-1**: The declared real-terminal verification of the installed client passes an observation in which a session started where neither the folder nor a command names a project shows the work the daemon holds for every project, with none filtered out.
- **AC-2**: In that same observation the session names no project of its own and every item of work shown carries the name of the project it belongs to, with no item carrying another project's name.
- **AC-3**: No step of the verification requires a session with no project set to show no task at all, and such a session showing the work of every project leaves the verification passing.
- **AC-4**: The declared real-terminal verification passes observations in which a session with its project set by the startup folder and a session with its project set by the owner's command each show only that project's work, with no task of another project shown.
- **AC-5**: The declared real-terminal verification reports a failed outcome when a no-project session withholds any project's work or attributes it to a project of its own, and when a project-scoped session shows work of another project.
- **AC-6**: The declared real-terminal verification still reports a failed outcome when a session started outside every repository attached to a project inherits the project the engine is running.

## Work Packages

### 1. Unfiltered no-project mode on the real terminal
- A session of the installed interactive client started on a real terminal where neither the working folder nor a command names a project shows the work the daemon holds for every project; nothing is filtered out of that session and no project's work is withheld from it.
- In that same session the screen names no project of its own, each item of work shown is attributed to the project it actually belongs to, and no project's work is ever presented under another project's name.
- The declared real-terminal verification of the installed client passes an observation in which a session started where neither the folder nor a command names a project shows the work the daemon holds for every project, with none filtered out.
- In that same observation the session names no project of its own and every item of work shown carries the name of the project it belongs to, with no item carrying another project's name.

### 2. Removed superseded expectation and project-scoped mode
- No expectation of the real-terminal verification requires a session with no project set to show no task at all; that expectation is removed, and a no-project session that shows the work of every project leaves the verification passing.
- A session whose project is set by the startup folder and a session whose project is set by the owner's command each show only that project's work, and no task of another project appears in either.
- No step of the verification requires a session with no project set to show no task at all, and such a session showing the work of every project leaves the verification passing.
- The declared real-terminal verification passes observations in which a session with its project set by the startup folder and a session with its project set by the owner's command each show only that project's work, with no task of another project shown.

### 3. Regression failure and the retained no-inheritance check
- The real-terminal verification fails when either mode stops holding: when a no-project session withholds any project's work or attributes it to a project of its own, and when a project-scoped session shows work of another project.
- The real-terminal verification keeps failing, as it does today, when a session started outside every repository attached to a project inherits the project the engine is running.
- The declared real-terminal verification reports a failed outcome when a no-project session withholds any project's work or attributes it to a project of its own, and when a project-scoped session shows work of another project.
- The declared real-terminal verification still reports a failed outcome when a session started outside every repository attached to a project inherits the project the engine is running.

## End-to-end Scope

—

## Scope Boundaries

- The real-terminal verification of the installed interactive client's project modes: the unfiltered no-project mode, the project-scoped mode, and the retained check that the engine's project is not inherited.
- The expectations the verification asserts for those modes, including removal of the superseded expectation that a session with no project set shows no task.
- The preparation of work in more than one project that the verification needs in order to tell an unfiltered no-project session from a filtered one and to observe attribution.
- Changing the client's project-mode behaviour, its rendering, its commands or its question mechanism.
- Changing the engine's session project handling, its command surface or its project modes.
- Adding real-terminal evidence for capabilities outside the project modes, such as questions, diffs, slash commands, paste, resize, interrupt or copying.
- Keeping or reintroducing inheritance of the engine's project.
- Roadmap sizing, release planning, real-time chat interaction, release versions or tags.

## Risks

- The client may not in fact show every project's work in a no-project session; the verification then turns red for a real product defect that this task cannot fix, because the client is changed only on the client's own side.
- An earlier recorded decision said a task section with no project selected says so instead of showing tasks of other projects; it is superseded by the later project-mode decisions and by the owner's explicit instruction that the removed expectation must go, but a literal reading of the older wording could reject the change.
- Removing the old expectation can be taken for weakening verification; the replacement must keep both modes proven so the verification stays at least as strict.
- Attribution is judged from the terminal screen, so narrow windows or long project names may truncate the evidence and make the observation unreliable.
- If the prepared work exists in only one project, an unfiltered session becomes indistinguishable from a filtered one and the verification would pass for the wrong reason.

## Open Questions

- None.

## Assumptions

- The client's released version already implements the two recorded project modes; this task brings the real-terminal verification in line with that behaviour, and any client defect it uncovers is a separate client-side task.
- The verification can hold work in at least two projects, so that an unfiltered no-project session is distinguishable from a filtered one and attribution can be observed on the terminal screen.
- The unfiltered and the project-scoped expectations are expressed inside the real-terminal observations already declared for those modes, without adding a new declared observation.
- The model's answers continue to arrive from outside the stack as they do today, so the run needs no live model service.
- Attribution is judged from what the terminal draws, so the project names involved are readable at the window size the run uses.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- tests/e2e/README.md
- environment.yaml

## Revision History

- 1.0.0 — initial specification: real-terminal verification of the client's unfiltered no-project mode, the project-scoped mode and the retained no-inheritance check; the superseded expectation that a no-project session shows no task is removed.
- 1.0.1 — requirements and acceptance grouped into three titled work packages; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.


## Summary

Updated the installed-client real-terminal verification to judge the recorded project modes and removed the superseded no-task expectation.

Changes:
- Added pure helpers in tests/e2e/run_client_terminal_e2e.py to read the newest unfiltered project list by project segment, check that every daemon project appears with its own name and state and no other project's identifier, check that a no-project screen states no project is set and names no project as its own, and check that a project-scoped screen carries only its own project's work.
- Rewrote the `no_project` scenario to hold live work in both fixture projects with distinct states, start the installed client outside every attached repository with no engine session project, read the daemon's projects, and judge that every project's work is shown unfiltered, none withheld, no project is named as the session's own, and each item is attributed to its real project. The old expectation that a no-project session names no task was removed.
- Strengthened the `project_unfiltered` scenario to use the same no-own-project and attribution judgements across each work-state change.
- Tightened the `project_command` scenario to judge the whole screen for another project's work, including after another project's new work starts; the `folder_project` and `no_inheritance` checks remain in force.
- Added tests/test_client_terminal_project_modes.py proving the judgements pass correct no-project and project-scoped observations (including a no-project screen showing task work) and fail when a project is withheld, misattributed, named as the session's own, or another project's task appears in a scoped session.
- Updated tests/e2e/README.md and the gate docstring to describe the unfiltered, attributed no-project observation.

Tests run:
- python3 -m unittest tests.test_client_terminal_project_modes tests.test_client_terminal_behaviours tests.test_client_terminal_work_state tests.test_client_terminal_identity tests.test_client_terminal_resume tests.test_client_terminal_decisions (85 tests, OK)
- python3 -m py_compile tests/e2e/run_client_terminal_e2e.py tests/test_client_terminal_project_modes.py

## Files Changed

- `tests/e2e/README.md`
- `tests/e2e/run_client_terminal_e2e.py`
- `tests/test_client_terminal_project_modes.py`

## Commands

- `["ls", "-1", "docs/program"]` → exit 0
- `["ls", "-1", "docs/program/specs"]` → exit 0
- `["ls", "-1", "docs/program/specs"]` → exit 0
- `["ls", "-1", "docs/program/tasks"]` → exit 0
- `["ls", "-1", "docs/program/releases"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_project_modes", "tests.test_client_terminal_behaviours", "tests.test_client_terminal_work_state", "tests.test_client_terminal_identity", "tests.test_client_terminal_resume", "tests.test_client_terminal_decisions"]` → exit 0
- `["python3", "-m", "py_compile", "tests/e2e/run_client_terminal_e2e.py", "tests/test_client_terminal_project_modes.py"]` → exit 0
- `["grep", "-n", "names no task\\|show no task\\|no task at all\\|not rows", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["grep", "-n", "no task\\|no_task\\|no project selected", "tests/e2e/README.md"]` → exit 0
- `["grep", "-n", "unfiltered_names_no_project\\|unfiltered_attribution_ok\\|shows_only_project_work\\|daemon_projects_of", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["ls", "docs/program/agent"]` → exit 0
- `["grep", "-n", "Projects:\\|no project\\|work area\\|task", "docs/program/agent/20261213195445_forgel-code-shows-the-project-s-running-.transcript.jsonl"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_project_modes", "tests.test_client_terminal_behaviours", "tests.test_client_terminal_work_state", "tests.test_client_terminal_identity", "tests.test_client_terminal_resume", "tests.test_client_terminal_decisions"]` → exit 0
- `["python3", "-m", "py_compile", "tests/e2e/run_client_terminal_e2e.py", "tests/test_client_terminal_project_modes.py"]` → exit 0
- `["grep", "-n", "def no_project\\|def project_unfiltered\\|def project_command\\|def folder_project\\|def no_inheritance", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_project_modes"]` → exit 0

## Final Test Output

```
..........
----------------------------------------------------------------------
Ran 10 tests in 0.004s

OK

```

## Actions

- list_files — List e2e test folder to find the real-terminal verification
- search_files: real-terminal|real_terminal|xterm|Xvfb @ . tests/e2e/** — Find real-terminal verification files
- read_file: tests/e2e/README.md — Read the e2e README describing declared observations
- read_file: environment.yaml — Read the declared e2e gates
- search_files: no_project|project_unfiltered|project_command|folder_project|no_inheritance|other_project|work_state|work_movement @ tests/e2e/run_client_terminal_e2e.py — Locate the project-mode scenarios in the terminal driver
- search_files: no task|no_task|no task at all|none is set|no project|project_unfiltered|no_project @ . tests/** — Find the superseded expectation and related checks
- search_files: def |SCENARIO|scenario @ tests/e2e/run_client_terminal_e2e.py — Find scenario definitions and structure
- read_file: tests/e2e/run_client_terminal_e2e.py — Read module docstring and setup
- read_file: tests/e2e/run_client_terminal_e2e.py — Read project origin, says_no_project and work helpers
- read_file: tests/e2e/run_client_terminal_e2e.py — Read fixture preparation and seeding
- read_file: tests/e2e/run_client_terminal_e2e.py — Read work_state through no_project scenarios
- read_file: tests/e2e/run_client_terminal_e2e.py — Read no_project, folder_project, no_inheritance scenarios
- read_file: tests/e2e/run_client_terminal_e2e.py — Read project_command and project_unfiltered scenarios
- read_file: tests/e2e/run_client_terminal_e2e.py — Read Steps helpers including _hold_live_work and session setup
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the rest of unfiltered helpers
- read_file: tests/e2e/run_client_terminal_e2e.py — Re-read project names fixture
- search_files: def active_project_of|def session_project_of|def _project_of @ tests/e2e/run_client_terminal_e2e.py — Read helpers reading engine active project
- read_file: tests/e2e/run_client_terminal_e2e.py — Read engine project query helpers
- search_files: Projects: @ src — Find daemon unfiltered list rendering in engine
- search_files: gen \d+|projects.*status|def.*projects @ src/forgel — Find engine commands producing per-project state
- search_files: no_project|project_unfiltered|no_inheritance|folder_project|project_command @ tests/test_client_terminal_behaviours.py — See unit tests around terminal scenario logic
- search_files: run_client_terminal_e2e|client_terminal @ tests — Find unit tests covering the terminal scenario
- read_file: tests/test_client_terminal_behaviours.py — Read the unit tests for terminal scenario helper logic
- search_files: no project|no_project|project_unfiltered|unfiltered @ tests — Find all tests referencing unfiltered/no-project expectations
- search_files: def (active|session|projects|status|say|task|work) @ src/forgel/client_cli.py — Find engine client-facing commands used by client
- search_files: client_projects_header|active_project|session_project|def .*active|project.*none|unfiltered @ src/forgel — Find engine commands for project state and session
- read_file: src/forgel/client_cli.py — Read client CLI command list and projects handling
- search_files: active|projects|session @ src/forgel/cli.py — Find engine CLI subcommands
- read_file: src/forgel/client_cli.py — Read events, projects, session, active commands
- read_file: src/forgel/progress.py — Read progress event structure for every project's work
- read_file: src/forgel/project_resolution.py — Read how the engine resolves active project
- search_files: def project_state @ src/forgel/daemon.py — Read project_state rendering used in unfiltered projects list
- search_files: client_project_entry|client_no_projects|client_no_project_word|live_idle_all|live_progress_task @ src/forgel/locales/en.json — Read engine locale strings for project entries and progress
- search_files: run_client_terminal_e2e|e2e_scenarios|no_project @ tests/test_e2e.py — Check how declared scenarios are tested
- read_file: tests/test_client_terminal_work_state.py — Read unit tests of work-state scenario helpers
- read_file: src/forgel/daemon.py — Read project_state rendering
- read_file: tests/test_e2e.py — Read e2e test declarations driver
- read_file: tests/e2e/run_client_terminal_e2e.py — Read scenario runner and step list
- search_files: Projects: \d|no project selected @ docs/program — Look for recorded screen evidence of unfiltered mode
- search_files: client_project_entry|project entry|Projects: @ src/forgel/locales/en.json — Read exact project entry template
- search_files: def start|def startup_identity|first_frame_drawn @ tests/e2e/run_client_terminal_e2e.py — Read start and startup identity for screen state
- read_file: tests/e2e/run_client_terminal_e2e.py — Read first_frame_drawn and live_state helpers
- search_files: def open_session|AllProjectsWatch|token|unfiltered|every project|project.*empty @ src/forgel/live.py — Read live session open for all projects and event attribution
- read_file: src/forgel/live.py — Read live session project filtering and progress
- search_files: open_session|AllProjectsWatch|all_projects @ src/forgel/live.py — Locate how all-project events are emitted
- search_files: unfiltered|no project|Projects: @ docs/program/agent — Find earlier reports describing client unfiltered mode behavior
- search_files: no_project|unfiltered @ docs/program/specs — Look for related specs defining expected attribution and unfiltered behavior
- search_files: D-052|D-047|unfiltered|no project @ docs/program/decisions.md — Read exact decisions about two project modes
- list_files — List control documents
- search_files: D-052|D-047 @ docs — Find decisions records
- search_files: unfiltered|no project|Projects: @ docs — Find documented unfiltered mode behavior
- search_files: Projects:|unfiltered|project mode|no project|attribut @ docs — Search docs for unfiltered mode and attribution behavior
- search_files: Projects:|unfiltered|project mode|no project|attribut @ PLAN.md — Search product plan for client modes
- search_files: Projects:|unfiltered|no project|attribut @ CHANGELOG.md — Search changelog for client mode changes
- search_files: Projects:|no project selected|unfiltered @ tests/e2e/run_client_e2e.py — Check client e2e for unfiltered behavior
- read_file: CHANGELOG.md — Read changelog entry describing unfiltered mode verification
- read_file: docs/engine-behaviour.md — Read documented live stream all-project event contract
- search_files: \*\*Attribution|project names|no project|unfiltered @ tests/e2e/run_client_terminal_e2e.py — Find current attribution or no-project helper logic
- search_files: def create_project|def new_project_id|slug @ src/forgel/projects.py — Read project id format for fixtures
- search_files: def _work_area|WORK_AREA_ROW|_project_rows @ tests/e2e/run_client_terminal_e2e.py — Check area parsing semantics
- search_files: project_unfiltered|no_project @ tests — Find any unit tests covering these scenario methods
- read_file: src/forgel/projects.py — Read project id generation
- search_files: switch to|use project|set.*project|project command @ src/forgel/chat.py — Find owner's project command handling in engine
- search_files: switch to @ src/forgel — Locate text used by terminal scenario project command
- search_files: def _hold_live_work|_near_prompt|project by command @ tests/e2e/run_client_terminal_e2e.py — Review project command scenario context
- bash: ls -1 docs/program && ls -1 docs/program/specs 2>/dev/null | tail -20 — Inspect control document layout for related specs
- search_files: unfiltered|project mode|no project @ docs/program/specs — Search related specs for unfiltered mode details
- search_files: Projects:|no project selected|attribution|unfiltered @ docs/program/specs — Search specs for unfiltered screen expectations
- search_files: 20261214132816 @ docs — Locate current spec file in control artifacts
- run: ['ls', '-1', 'docs/program'] — List control program directory
- run: ['ls', '-1', 'docs/program/specs'] — List specification documents
- run: ['ls', '-1', 'docs/program/specs'] — List specs for related client project-mode work
- read_file: docs/program/specs/20261210103630_apply-exactly-two-project-modes-in-the-c.md — Read spec for two project modes to understand client rendering contract
- read_file: docs/program/specs/20261213195445_forgel-code-shows-the-project-s-running-.md — Read recent client work/state spec for unfiltered rendering details
- read_file: docs/program/specs/20261210103630_prove-all-new-client-behaviours-in-a-rea.md — Read spec that added project_unfiltered and no_inheritance scenarios
- search_files: FORGEL_ENGINE|engine_wrapper|def run_gate @ tests/e2e/run_client_terminal_e2e.py — Check engine wrapper passed to environment
- read_file: tests/e2e/run_client_terminal_e2e.py — Read gate fixture setup around engine wrapper
- search_files: running work|work area|no project|unfiltered|attributed @ docs/program/agent — Find reports describing client work-area no-project behavior
- search_files: 20261213195445|forgel-code-shows-the-project @ docs/program — Locate task state/report for client work area task
- search_files: in progress:|completed|queued|Projects: @ docs/program/specs/20261214132816_verify-the-client-s-unfiltered-no-projec.md — Check current spec file might include attachments not in prompt
- run: ['ls', '-1', 'docs/program/tasks'] — Check task records for client work-area task state
- run: ['ls', '-1', 'docs/program/releases'] — Check current release artifacts
- read_file: docs/program/tasks/20261213195445_forgel-code-shows-the-project-s-running-.json — Check whether client work-area task is completed in this release
- read_file: docs/program/tasks/20261214132816_verify-the-client-s-unfiltered-no-projec.json — Read current task record for context and dependencies
- read_file: tests/e2e/run_client_terminal_e2e.py — Read constants area to place new helpers
- edit_file: tests/e2e/run_client_terminal_e2e.py — Add pure helpers judging unfiltered and project-scoped observations
- edit_file: tests/e2e/run_client_terminal_e2e.py — Read every project and its state from the daemon for unfiltered checks
- edit_file: tests/e2e/run_client_terminal_e2e.py — Delegate duplicated list parsing methods to the shared pure helpers
- read_file: tests/e2e/run_client_terminal_e2e.py — Read current no_project scenario before rewriting it
- read_file: tests/e2e/run_client_terminal_e2e.py — Read remaining old no_project checks
- edit_file: tests/e2e/run_client_terminal_e2e.py — Replace the superseded no-task expectation with unfiltered verification
- read_file: tests/e2e/run_client_terminal_e2e.py — Read current project_unfiltered scenario before strengthening attribution checks
- edit_file: tests/e2e/run_client_terminal_e2e.py — Provide fixture project records for attribution checks
- edit_file: tests/e2e/run_client_terminal_e2e.py — Judge no-project visibility, attribution and the absence of an own project in the unfiltered scenario
- read_file: tests/e2e/run_client_terminal_e2e.py — Read project_command scenario before tightening scoped work check
- edit_file: tests/e2e/run_client_terminal_e2e.py — Judge the command-scoped session across the whole screen for another project's work
- edit_file: tests/e2e/README.md — Update documented terminal scenario expectations for no-project mode
- edit_file: tests/e2e/README.md — Document attribution and no-own-project expectations in README
- edit_file: tests/e2e/run_client_terminal_e2e.py — Update module docstring to describe unfiltered no-project observation
- read_file: tests/e2e/README.md — Check exact README lines for edit
- edit_file: tests/e2e/README.md — Update README no-project description to the recorded unfiltered mode
- edit_file: tests/e2e/run_client_terminal_e2e.py — Stop the unfiltered list at work-area rows outside the list
- read_file: tests/e2e/run_client_terminal_e2e.py — Read unfiltered_block exact text
- edit_file: tests/e2e/run_client_terminal_e2e.py — Stop the unfiltered list at a separate work-area row
- search_files: ^def lines|def lines\( @ tests/e2e/terminal_driver.py — Check screen_lines helper behavior for unit tests
- read_file: tests/e2e/run_client_terminal_e2e.py — Check says_no_project and project_origin for test screen wording
- read_file: tests/e2e/terminal_driver.py — Read lines helper
- write_file: tests/test_client_terminal_project_modes.py — Add unit tests proving the verification accepts and rejects the recorded project modes
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_project_modes', 'tests.test_client_terminal_behaviours', 'tests.test_client_terminal_work_state', 'tests.test_client_terminal_identity', 'tests.test_client_terminal_resume', 'tests.test_client_terminal_decisions'] — Run the new project-mode tests and related terminal gate unit tests
- run: ['python3', '-m', 'py_compile', 'tests/e2e/run_client_terminal_e2e.py', 'tests/test_client_terminal_project_modes.py'] — Check both changed Python files compile
- run: ['grep', '-n', 'names no task\\|show no task\\|no task at all\\|not rows', 'tests/e2e/run_client_terminal_e2e.py'] — Confirm no superseded no-task expectation remains
- run: ['grep', '-n', 'no task\\|no_task\\|no project selected', 'tests/e2e/README.md'] — Check README for any remaining superseded wording
- run: ['grep', '-n', 'unfiltered_names_no_project\\|unfiltered_attribution_ok\\|shows_only_project_work\\|daemon_projects_of', 'tests/e2e/run_client_terminal_e2e.py'] — Review all uses of new helpers
- run: ['ls', 'docs/program/agent'] — Check if recent client task transcript is present
- run: ['grep', '-n', 'Projects:\\|no project\\|work area\\|task', 'docs/program/agent/20261213195445_forgel-code-shows-the-project-s-running-.transcript.jsonl'] — Find client no-project screen evidence in the completed client task transcript
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_project_modes', 'tests.test_client_terminal_behaviours', 'tests.test_client_terminal_work_state', 'tests.test_client_terminal_identity', 'tests.test_client_terminal_resume', 'tests.test_client_terminal_decisions'] — Re-run terminal gate unit tests after final helper changes
- run: ['python3', '-m', 'py_compile', 'tests/e2e/run_client_terminal_e2e.py', 'tests/test_client_terminal_project_modes.py'] — Check syntax of changed files
- run: ['grep', '-n', 'def no_project\\|def project_unfiltered\\|def project_command\\|def folder_project\\|def no_inheritance', 'tests/e2e/run_client_terminal_e2e.py'] — Confirm project-mode scenario methods remain present
- read_file: tests/e2e/run_client_terminal_e2e.py — Review the new helper implementations once before finishing
