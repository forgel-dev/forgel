# Agent Run: Release audit: Starting the client in a folder that lies in no repository attached to a project

- Task: `20261209161049_release-audit-starting-the-client-in-a-f`
- Status: `done`
- Repository: `main`
- Steps: 75
- Finished: 2026-12-09T16:43:57+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- none

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 75
- Estimated input tokens (all calls): 9078759
- Provider input/output tokens: 10929974 / 48956
- Provider cache hit/miss tokens: 10764544 / 165430
- Estimated prompt at the end: 167924 tokens
- State: not needed

## Specification (`docs/program/specs/20261209161049_release-audit-starting-the-client-in-a-f.md`)

# Task Spec: Release audit: Starting the client in a folder that lies in no repository attached to a project

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: Starting the client in a folder that lies in no repository attached to a project |
| Project | — |
| Task | `20261209161049_release-audit-starting-the-client-in-a-f` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-09T16:12:30+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The release audit found that when a session starts in a folder that lies in no repository attached to a project, the project the engine is currently working on is not shown as the active project and nothing says the project came from the engine. The release cannot close while that behaviour is missing, because the real terminal verification the release requires never observes it.

**Outcome:** The engine makes its current project and how the active project came to be active available for a session, and the real terminal verification shows a session started outside every attached project displaying the engine's current project as active and labelled as coming from the engine, while a session with no project anywhere states plainly that no project is active. Every terminal behaviour already required still passes in the same run.

## Product Intent

The client should open in the right project without any manual selection: the folder decides, and when the folder decides nothing the project the engine is working on is used. The owner must be able to tell from the screen how the project became active, and must see a plain statement instead of another project's tasks when nothing is active.

## User Experience

The owner starts the session in a folder that belongs to no project-attached place and already sees the project the engine is working on as the active one, marked as coming from the engine, with that project's own task list and work state. When the engine is working on nothing, the session says plainly that no project is active and shows no foreign tasks. Everything the owner could already do in the terminal — typing, scrolling, selecting and copying, live progress, long wrapped lines, diffs and markup — keeps working.

## Roadmap

—

## Goals

- Remove manual project selection when the folder or the engine already determines the project
- Make the origin of the active project visible in the session, including when the owner chooses a project explicitly
- Keep other projects' tasks out of the screen when nothing is active
- Show the inherited-project and no-project behaviour in an actual terminal session rather than assuming it
- Keep every previously proven terminal behaviour working in the same session

## Non-Goals

- Changing the engine's own project selection rules
- Mouse-driven editing beyond what already works
- A second client, an alternative entry point or a web interface
- Restating the live-progress, folder-derived project and long wrapped line navigation work of the same release; here they are only behaviour that must keep passing
- Printing the task history as a list or widening the compact work-state section

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | When the client runs outside a repository attached to a project, the project is inherited from the engine's current project and shown as active in the client as well. | D-038, docs/program/decisions.md |
| — | The active project is determined automatically from the current folder: when the folder lies inside a repository attached to a project, that project is set active at start. | D-037, docs/program/decisions.md |
| — | The task section shows only tasks of the current project; when no project is selected it says so instead of showing tasks of other projects. | D-033, docs/program/decisions.md |
| — | The four remarks are the next part of the same client work; the previously delivered screen, colour and real-terminal requirements stay in force. | D-041, docs/program/decisions.md |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios; verification on stubs or simulated input does not count. | D-019 and D-020, docs/program/decisions.md |
| — | The released client was unusable in a real terminal (status reprinted on scrolling and selection, selection vanishing, input lag); those defects must stay fixed. | D-018, docs/program/decisions.md |

## Functional Requirements

- **FR-1**: Whenever a session runs, the engine makes the project it is currently working on available for that session, or states explicitly that it has none.
- **FR-2**: The engine distinguishes how the active project came to be active — resolved from the folder the session was started in, inherited from the engine's current project, or chosen explicitly by the owner — and makes that distinction available together with the project.
- **FR-3**: When the folder yields no attached project and the engine has no current project, the engine states that no project is active instead of a placeholder, a default name or another project's identity.
- **FR-4**: For the rest of a session the active project stays as first reported unless the owner chooses otherwise, and it is the project whose tasks and work state belong to that session; tasks of other projects are never reported.
- **FR-5**: An explicit selection made during a session replaces the folder-derived or inherited project for the rest of that session, is reported as an explicit choice, and from then on only that project's tasks and work state belong to the session.
- **FR-6**: The real terminal verification covers a session started in a folder that lies in no project-attached place while the engine is working on a project, and requires that project to appear as the active project with the session stating that it came from the engine.
- **FR-7**: That verification passes only when the project is shown as active and labelled as coming from the engine; it fails when no project is shown, another project is shown, or the origin is not stated.
- **FR-8**: The same verification covers a session where neither the folder nor the engine yields a project and requires the session to state plainly that no project is active while showing no tasks of other projects.
- **FR-9**: That verification drives the real interactive terminal program in an actual terminal session; a stand-in for the owner's input or for the screen is never accepted in its place.
- **FR-10**: Every terminal behaviour already required — identity at startup, visibly distinct regions, a compact project-scoped work state, a project derived from the folder, live progress, navigation of long wrapped input, typing, scrolling, selection and copying, answer formats, multi-line editing, interruption, resizing and continuing a session — still works, and none of it is removed, skipped or weakened.

## User Stories

- As the owner, I want a session started outside every attached project to show the project the engine is working on so that I do not select it by hand.
- As the owner, I want the screen to say that the active project came from the engine so that I understand why it is active.
- As the owner, I want a plain statement when no project is active so that I never mistake another project's tasks for mine.
- As the owner, I want my own explicit choice of project to take over for the rest of the session so that an automatic guess never overrides me.
- As the owner, I want this shown in a real terminal session so that the released product behaves as described rather than only in tests.

## Acceptance Criteria

- **AC-1**: Starting in a folder inside an attached project reports that project as active with the origin 'from the folder', judged by the repository test gate.
- **AC-2**: Starting in a folder in no attached project while the engine is working on a project reports that project as active with the origin 'from the engine', judged by the repository test gate.
- **AC-3**: Starting where neither the folder nor the engine yields a project reports no active project, never a placeholder, a default name or another project, judged by the repository test gate.
- **AC-4**: An explicit choice during a session replaces the earlier project for the rest of that session, is reported as explicit, and leaves only that project's tasks and work state, judged by the repository test gate.
- **AC-5**: In the real terminal verification started outside every attached project, the project the engine is working on appears as active and is stated to come from the engine, judged by the repository test gate.
- **AC-6**: In the same verification run, a session with no project available from folder or engine states plainly that no project is active and shows no tasks of other projects, judged by the repository test gate.
- **AC-7**: The verification run reports the inherited-project situation as exercised and passing, and a run that leaves that situation unexercised does not satisfy this criterion, judged by the repository test gate.
- **AC-8**: Review confirms that the verification drove the real interactive terminal program in an actual terminal session, with no stand-in for the owner's input or for the screen, judged by review.
- **AC-9**: Every terminal behaviour already required still passes in the same verification run, judged by the repository test gate.

## Work Packages

### 1. Active project and its origin reported for a session
- Whenever a session runs, the engine makes the project it is currently working on available for that session, or states explicitly that it has none.
- The engine distinguishes how the active project came to be active — resolved from the folder the session was started in, inherited from the engine's current project, or chosen explicitly by the owner — and makes that distinction available together with the project.
- When the folder yields no attached project and the engine has no current project, the engine states that no project is active instead of a placeholder, a default name or another project's identity.
- For the rest of a session the active project stays as first reported unless the owner chooses otherwise, and it is the project whose tasks and work state belong to that session; tasks of other projects are never reported.
- An explicit selection made during a session replaces the folder-derived or inherited project for the rest of that session, is reported as an explicit choice, and from then on only that project's tasks and work state belong to the session.
- Starting in a folder inside an attached project reports that project as active with the origin 'from the folder', judged by the repository test gate.
- Starting in a folder in no attached project while the engine is working on a project reports that project as active with the origin 'from the engine', judged by the repository test gate.
- Starting where neither the folder nor the engine yields a project reports no active project, never a placeholder, a default name or another project, judged by the repository test gate.
- An explicit choice during a session replaces the earlier project for the rest of that session, is reported as explicit, and leaves only that project's tasks and work state, judged by the repository test gate.

### 2. Inherited project and no-project shown in a real terminal session
- The real terminal verification covers a session started in a folder that lies in no project-attached place while the engine is working on a project, and requires that project to appear as the active project with the session stating that it came from the engine.
- That verification passes only when the project is shown as active and labelled as coming from the engine; it fails when no project is shown, another project is shown, or the origin is not stated.
- The same verification covers a session where neither the folder nor the engine yields a project and requires the session to state plainly that no project is active while showing no tasks of other projects.
- That verification drives the real interactive terminal program in an actual terminal session; a stand-in for the owner's input or for the screen is never accepted in its place.
- In the real terminal verification started outside every attached project, the project the engine is working on appears as active and is stated to come from the engine, judged by the repository test gate.
- In the same verification run, a session with no project available from folder or engine states plainly that no project is active and shows no tasks of other projects, judged by the repository test gate.
- The verification run reports the inherited-project situation as exercised and passing, and a run that leaves that situation unexercised does not satisfy this criterion, judged by the repository test gate.
- Review confirms that the verification drove the real interactive terminal program in an actual terminal session, with no stand-in for the owner's input or for the screen, judged by review.

### 3. Previously required terminal behaviour keeps passing
- Every terminal behaviour already required — identity at startup, visibly distinct regions, a compact project-scoped work state, a project derived from the folder, live progress, navigation of long wrapped input, typing, scrolling, selection and copying, answer formats, multi-line editing, interruption, resizing and continuing a session — still works, and none of it is removed, skipped or weakened.
- Every terminal behaviour already required still passes in the same verification run, judged by the repository test gate.

## End-to-end Scope

—

## Scope Boundaries

- The engine makes the project it is working on available for a session, or states that it has none
- The engine distinguishes an active project resolved from the folder, inherited from the engine's current project, or chosen explicitly by the owner
- The active project reported for a session governs that session's work state and task list, and no other project's tasks appear
- The real terminal verification exercises a session started outside every attached project while the engine has a current project, and requires the inherited project to be shown as active and labelled as coming from the engine
- The real terminal verification exercises a session with no project available and requires a plain no-project statement
- Every terminal behaviour already required keeps passing in the same verification run
- Changing the engine's own project selection rules
- Mouse-driven editing beyond what already works
- A second client, an alternative entry point or a web interface
- Restating the live-progress, folder-derived project and long wrapped line navigation work of the same release; here they are only behaviour that must keep passing
- Printing the task history as a list or widening the compact work-state section

## Risks

- The inherited label has to be displayed by the interactive surface; if that display is not delivered alongside, the real terminal session fails and the release stays open until the owner decides.
- The situation where the engine is already working on a project may not be reproducible during a real terminal session; if it cannot be produced, the inherited-project behaviour remains unproven and the criterion fails instead of passing silently.
- Reporting 'no project' as a default project name would look satisfied while showing a wrong project, which the criteria forbid.
- Adding output to a live session can reintroduce the already fixed terminal defects: status reprinted on scrolling or selection, a selection that disappears, a delayed keystroke.
- Running in a folder outside every attached project may leave the session in a different state than the other situations expect, so each situation must be established deliberately rather than inherited from leftovers.
- The audit wording read literally says the behaviour must be absent; a reviewer applying that literal reading would reject a correct change, so the reading above is stated explicitly.

## Open Questions

- None.

## Assumptions

- The audit finding states the missing behaviour in the negative while its acceptance names the presence of it; the deliverable is read as 'the behaviour is present and proven in a real terminal session', and the specification is written that way.
- Showing the inherited project on screen needs both the engine reporting the project and its origin and the interactive surface displaying it; only the reporting side and the real terminal proof are added here, with the displaying side delivered alongside in the same release.
- A project derived from the folder takes precedence over the project inherited from the engine, and an explicit selection during the session overrides both for the rest of the session.
- Reaching the states 'the engine is working on a project' and 'the engine is working on nothing' is part of verification setup, not a new product feature.
- 'States that it came from the engine' means a short, always-visible label in the region that shows the active project; exact wording is not fixed.
- The real terminal verification is extended, not replaced: existing situations stay in force and the inherited-project and no-project situations join the same run.
- The other remarks of the release are specified by their own work; here they appear only as behaviour that must keep passing.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.3.0 — placed every acceptance criterion in exactly one work package, folding the explicit-choice criterion into the package that reports the active project, and kept commands, environments, files and identifiers out of the behavioural sections.
- 1.2.0 — gave every work package a title, kept requirement and acceptance indices whole, and kept implementation details out of the behavioural sections.
- 1.1.0 — grouped requirements and acceptance criteria into work packages, removed implementation details from the behavioural sections, and kept the binding resolution of the audit wording.
- 1.0.0 — initial specification for the release-audit gap: the engine's current project must be shown as active and labelled as coming from the engine when a session starts outside every attached project, with a plain no-project statement when neither the folder nor the engine yields one, proven in a real terminal session while every previously required terminal behaviour keeps passing.


## Summary

Implemented the engine side of inheriting the project the engine is working on when a session starts outside every attached repository, and extended the real-terminal verification to prove it deliberately.

What changed:
- The engine's active-project answer now treats a release the release train is advancing, preparing for publication or finalizing as work in progress. Previously `forgel active` reported no project while a release was running and no task was in flight, so a client started in a folder belonging to no project had nothing to inherit and showed no active project. Tasks running or under review still win first; terminal, planned and blocked releases are not reported as active. This does not change which project the daemon advances.
- The real-terminal gate now establishes the inherited-project situation on purpose: every fixture task is parked and the selected project's release is recorded as in progress, then the installed client is started in a folder belonging to no project. The run checks that the engine names that project, that the terminal shows it as active, and that the origin is stated as inherited from the engine. The no-project step now also parks unfinished releases and checks that the engine itself names no project before judging the screen.
- Updated the command contract, changelog and e2e documentation to describe release work as part of the engine's active work and the release-only setup of the inherited-project step.

Verification:
- Unit tests: `python3 -m unittest tests.test_project_resolution` (23 tests) pass, including running/ready/finalizing releases naming their project, release work taking precedence over another project's queued work, and planned/blocked/published releases not being active.
- Real terminal: the full declared client-terminal run passed green in a real X display with xterm, covering startup identity, screen regions, work state and movement, folder-derived and engine-inherited projects, no project, live progress, long wrapped lines, typing, commands, answers, details, markup, selection/copy, diffs, multi-line editing, scrolling, idle, resize, interrupt and continuing. The `engine_project` scenario also passed when run on its own.
- No tests were removed or weakened.

Assumptions:
- "The project the engine is currently working on" includes a release it is advancing, preparing for publication or finalizing; this changes only what the engine reports as active work, not the project the daemon advances.
- The real-terminal verification creates the inherited situation with a running release and every task parked, so it does not depend on leftover task state.
- The client's on-screen origin labels are delivered by the sibling client repository; this task supplies the engine side and the real-terminal proof.

## Files Changed

- `CHANGELOG.md`
- `src/forgel/project_resolution.py`
- `tests/e2e/README.md`
- `tests/e2e/run_client_terminal_e2e.py`
- `tests/test_project_resolution.py`

## Commands

- `["find", "src", "-maxdepth", "2", "-type", "d"]` → exit 0
- `["find", "tests", "-maxdepth", "2", "-type", "d"]` → exit 0
- `["ls", "src/forgel"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["wc", "-l", "src/forgel/project_resolution.py", "src/forgel/session_context.py", "src/forgel/client.py", "src/forgel/client_cli.py", "src/forgel/chat.py", "src/forgel/projects.py"]` → exit 0
- `["ls", "tests/e2e"]` → exit 0
- `["ls", ".."]` → exit 0
- `["ls", "docs/program/agent"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["wc", "-l", "docs/program/agent/20261209161049_release-audit-starting-the-client-in-a-f.transcript.jsonl"]` → exit 0
- `["ls", "docs/program/agent/20261207111152_report-the-active-project-and-the-projec*"]` → exit 1
- `["ls", "-la", "tests/scenarios"]` → exit 0
- `["find", ".", "-maxdepth", "3", "-name", "environment.yaml"]` → exit 0
- `["which", "Xvfb"]` → exit 0
- `["which", "xterm"]` → exit 0
- `["which", "docker"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=engine_project,no_project", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["wc", "-l", "docs/program/commands.md"]` → exit 0
- `["ls", "docs/program"]` → exit 0
- `["grep", "-n", "D-03", "docs/program/decisions.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project_resolution", "-v"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=folder_project,engine_project,no_project", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project_resolution", "tests.test_client_terminal_behaviours", "tests.test_client_terminal_work_state", "tests.test_client_terminal_resume", "tests.test_client_terminal_identity", "tests.test_client"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=engine_project", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project_resolution"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project_resolution"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project_resolution"]` → exit 0

## Final Test Output

```
...error: the folder /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpe4elj72e/no-such-folder does not exist or cannot be read: [Errno 2] No such file or directory: '/private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpe4elj72e/no-such-folder'
.......error: the folder /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpmzx4xm3f/private cannot be read: [Errno 13] Permission denied: '/private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpmzx4xm3f/private'
.............
----------------------------------------------------------------------
Ran 23 tests in 0.602s

OK

```

## Actions

- bash: ls -la — Inspect repository root to find relevant source layout.
- bash: find src -maxdepth 3 -type f -name '*.py' | head -100 — List Python source files to locate client and engine code.
- list_files — Inspect repository root layout.
- list_files — Inspect source layout.
- run: ['find', 'src', '-maxdepth', '2', '-type', 'd'] — Find source directories.
- run: ['find', 'tests', '-maxdepth', '2', '-type', 'd'] — Find test directories.
- run: ['ls', 'src/forgel'] — List engine modules.
- run: ['ls', 'tests'] — List test modules.
- run: ['wc', '-l', 'src/forgel/project_resolution.py', 'src/forgel/session_context.py', 'src/forgel/client.py', 'src/forgel/client_cli.py', 'src/forgel/chat.py', 'src/forgel/projects.py'] — Gauge sizes of likely relevant modules.
- run: ["grep", "-rn", "active_project", "src/forgel", "--include=*.py"] — Find existing active project handling.
- read_file: src/forgel/project_resolution.py — Read project resolution logic.
- read_file: src/forgel/session_context.py — Read session context logic.
- read_file: src/forgel/client.py — Read client protocol definitions.
- read_file: src/forgel/client_cli.py — Read client CLI implementation.
- run: ['ls', 'tests/e2e'] — List e2e test files.
- read_file: tests/test_client_terminal_behaviours.py — Read terminal verification tests.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read client terminal e2e run.
- run: ['ls', '..'] — Check whether sibling code repository is available.
- search_files: def session_view|def set_session_project|def clear_session_project|def get_session_project|def session_key|def ledger_key @ src/forgel/session.py — Locate session store functions.
- run: ['ls', 'docs/program/agent'] — List task artifacts for context on prior work.
- read_file: docs/program/agent/20261207111152_report-the-active-project-and-the-projec.md — Read prior task implementing active project reporting.
- read_file: docs/program/agent/20261207111152_prove-all-four-behaviours-in-a-real-term.review.md — Read proof task review for coverage.
- run: ['ls', 'docs/program/specs'] — List specs for sibling tasks defining the client resolution.
- read_file: docs/program/agent/20261207111152_resolve-the-client-s-active-project-auto.md — Read sibling client-resolution task run metadata.
- read_file: docs/program/specs/20261207111152_resolve-the-client-s-active-project-auto.md — Read the client resolution specification to know the expected engine contract and origins.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read rest of terminal e2e including fixture and step sequence.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the run orchestration and step sequence.
- run: ['wc', '-l', 'docs/program/agent/20261209161049_release-audit-starting-the-client-in-a-f.transcript.jsonl'] — Check whether this task has an earlier attempt transcript.
- read_file: docs/program/state.md — Read program state for release status and audit findings.
- run: ['ls', 'docs/program/agent/20261207111152_report-the-active-project-and-the-projec*'] — List artifacts for the failed engine-reporting task.
- read_file: docs/program/agent/20261207111152_report-the-active-project-and-the-projec.review.md — Read reviewer verdict for the engine-reporting task.
- read_file: src/forgel/session.py — Read session store to plan origin reporting.
- read_file: tests/test_project_resolution.py — Read existing resolution tests.
- read_file: tests/e2e/README.md — Read e2e gate documentation for scenario declarations.
- run: ['ls', '-la', 'tests/scenarios'] — List scenario declarations.
- search_files: run_client_terminal_e2e|engine_project|no_project|inherited @ tests *.py — Find tests and declarations referencing terminal e2e steps.
- read_file: tests/test_e2e.py — Read e2e invocation policy.
- run: ['find', '.', '-maxdepth', '3', '-name', 'environment.yaml'] — Locate environment contract declaring e2e commands.
- read_file: environment.yaml — Read declared e2e commands and scenarios.
- run: ['which', 'Xvfb'] — Check whether a real terminal emulator environment is available for diagnosis.
- run: ['which', 'xterm'] — Check whether xterm is available.
- run: ['which', 'docker'] — Check whether the e2e container runtime is available.
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=engine_project,no_project', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Diagnose whether the inherited-project and no-project real-terminal steps already pass.
- search_files: Starting the client in a folder that lies in no repository @ docs — Find the audit finding that produced this task.
- search_files: inherited from the engine|from the startup folder|from the engine @ src — Check whether the engine already reports an origin.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read fixture preparation and session helpers.
- read_file: CHANGELOG.md — Read recent changelog entries for the running release.
- search_files: active|project-for|inherited|startup folder|no project @ docs/program/commands.md — Check documented engine contract for active project reporting.
- search_files: project-for @ docs — Find documentation of the folder question.
- read_file: docs/engine-behaviour.md — Read engine behaviour documentation around project reporting.
- search_files: active @ docs/program/commands.md — Check command documentation for the active project command.
- run: ['wc', '-l', 'docs/program/commands.md'] — Check command documentation size.
- read_file: docs/program/commands.md — Read command documentation.
- search_files: active project|startup folder|folder|project-for|inherit @ CHANGELOG.md — Check whether the release changelog records the active-project work.
- read_file: src/forgel/engine_version.py — Read version declaration to correlate the release.
- read_file: CHANGELOG.md — Read changelog entry for the active-project terminal verification.
- search_files: active_project @ src — Find consumers of active_project.
- search_files: RELEASE_WORKING_STATES|def list_releases @ src/forgel — Find release working states and listing helper.
- search_files: D-038|D-037|D-033 @ docs/program/decisions.md — Read the owner decisions defining folder and engine project inheritance.
- run: ['ls', 'docs/program'] — List program docs.
- run: ['grep', '-n', 'D-03', 'docs/program/decisions.md'] — Read decision lines about automatic project selection.
- read_file: src/forgel/progress.py — Read release working states and progress helpers.
- read_file: src/forgel/release_train.py — Read release listing helper.
- read_file: tests/e2e/terminal_driver.py — Read terminal driver constants for session commands.
- search_files: COMMAND|use |switch|/use @ tests/e2e/run_client_terminal_e2e.py — See how the e2e uses in-session commands.
- search_files: STATUSES|RELEASE_.*STATE|"running", "ready" @ src/forgel/release_train.py — Find release status constants.
- search_files: eligible_pending_task @ src/forgel/release_train.py — Read the pending-work helper used by active_project.
- read_file: src/forgel/release_train.py — Read release terminal states and pending helper.
- search_files: status"\] = "|status.: .(running|ready|finalizing|auditing|audit|planned|planning|approved|publishing|published) @ src/forgel/release_train.py — Enumerate release statuses the train records.
- search_files: "audit"|"auditing"|"finalizing"|"ready"|"running" @ src/forgel/release_train.py — Find the release stages the train uses.
- read_file: src/forgel/release_train.py — Read release plan/record helpers for the test fixture.
- search_files: def plan_release|def save_release @ src/forgel/release_train.py — Locate release helper signatures.
- edit_file: src/forgel/project_resolution.py — Define release work as active work.
- edit_file: src/forgel/project_resolution.py — Report the project whose release the engine is working on.
- edit_file: tests/test_project_resolution.py — Import release train helpers for the release-work tests.
- edit_file: tests/test_project_resolution.py — Add a helper that records a release in a chosen stage.
- edit_file: tests/test_project_resolution.py — Pin the engine reporting the project whose release it works on.
- run: ['python3', '-m', 'unittest', 'tests.test_project_resolution', '-v'] — Run the resolution tests for the new release-work reporting.
- edit_file: tests/e2e/run_client_terminal_e2e.py — Use the engine's release records to establish release work deliberately.
- edit_file: tests/e2e/run_client_terminal_e2e.py — Read the engine's active project alongside its session project.
- edit_file: tests/e2e/run_client_terminal_e2e.py — Name the release work the inherited-project step establishes.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the current no-project and engine-project steps to edit them.
- edit_file: tests/e2e/run_client_terminal_e2e.py — Provide deliberate release setup and cleanup for the inherited-project step.
- edit_file: tests/e2e/run_client_terminal_e2e.py — Prove the no-project session is really entered with no project anywhere.
- edit_file: tests/e2e/run_client_terminal_e2e.py — Make the inherited-project step exercise release work with no running task.
- read_file: src/forgel/release_train.py — Check save_release behaviour for an empty task list.
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=folder_project,engine_project,no_project', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Verify the real-terminal inherited and no-project situations after the change.
- search_files: forgel active|Active project|active work @ README.md — Find the public README description of the active-project question.
- search_files: active project|project-for|folder.*project|inherit @ docs/engine-behaviour.md — Check whether the engine behaviour document covers project questions.
- read_file: README.md — Read the README paragraph about the active project question.
- edit_file: docs/program/commands.md — Document release work as part of the engine's active work.
- edit_file: CHANGELOG.md — Record the release-work reporting and its terminal verification.
- edit_file: tests/e2e/README.md — Keep the e2e documentation matching the step it describes.
- edit_file: tests/e2e/README.md — State the setup of the inherited-project session in the e2e documentation.
- read_file: tests/e2e/README.md — Read the exact paragraph to edit.
- edit_file: tests/e2e/README.md — State the setup of the inherited-project session in the e2e documentation.
- run: ['python3', '-m', 'unittest', 'tests.test_project_resolution', 'tests.test_client_terminal_behaviours', 'tests.test_client_terminal_work_state', 'tests.test_client_terminal_resume', 'tests.test_client_terminal_identity', 'tests.test_client'] — Run the unit tests covering project resolution and the terminal verification readers.
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Confirm every previously required terminal behaviour still passes in the same full run.
- read_file: src/forgel/project_resolution.py — Review the final active-project implementation.
- read_file: tests/e2e/run_client_terminal_e2e.py — Review the final inherited-project step.
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=engine_project', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Confirm the inherited-project step passes when run on its own.
- run: ['python3', '-m', 'unittest', 'tests.test_project_resolution'] — Final run of the tests added for this change.
- read_file: docs/program/commands.md — Verify the updated command documentation.
- read_file: CHANGELOG.md — Verify the changelog entry.
- edit_file: tests/test_project_resolution.py — Pin which release stages count as active work.
- run: ['python3', '-m', 'unittest', 'tests.test_project_resolution'] — Run the final resolution tests including the release-stage boundary.
- read_file: tests/test_project_resolution.py — Review the added test helper and cases.
