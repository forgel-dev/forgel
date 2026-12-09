# Agent Run: Release audit: the program e2e command 'env PYTHONPATH=src python tests/e2e/run_client_terminal

- Task: `20261209161049_release-audit-the-program-e2e-command-en`
- Status: `done`
- Repository: `main`
- Steps: 38
- Finished: 2026-12-09T17:15:46+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The source of an active project is already expressed by which engine answer reports it (active-work answer, recorded session answer, or no project), so no new field or command was added.
- The real-terminal gate was already green from the earlier fix of this audit cycle; this task adds the unit checks the acceptance criteria require and reports the terminal evidence.
- 'The engine is working on nothing' keeps the documented meaning: no in-progress work and no queued work waiting to be advanced.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 38
- Estimated input tokens (all calls): 2997585
- Provider input/output tokens: 3511073 / 25497
- Provider cache hit/miss tokens: 3389184 / 121889
- Estimated prompt at the end: 122155 tokens
- State: not needed

## Specification (`docs/program/specs/20261209161049_release-audit-the-program-e2e-command-en.md`)

# Task Spec: Release audit: the program e2e command 'env PYTHONPATH=src python tests/e2e/run_client_terminal

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: the program e2e command 'env PYTHONPATH=src python tests/e2e/run_client_terminal |
| Project | — |
| Task | `20261209161049_release-audit-the-program-e2e-command-en` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-09T16:48:15+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The real-terminal program check of the working client is red on two steps about the engine's own project: a session started in a folder that lies in no repository attached to a project does not show the project the engine is working on, and the screen does not say that the active project was inherited from the engine. The engine does not make its own current project known together with how that project was determined — in particular when what it is working on is a running release rather than a task — and a state it cannot report reaches the owner as an unknown state. A session started anywhere can therefore learn only about the folder or about an explicit choice, never about the work the engine is doing right now.

**Outcome:** The engine truthfully makes known the project it is itself working on — whether it is working on a task of that project or running a release of it — and says how that project was determined: by the owner's explicit choice, by the engine's own current work, or nothing at all. A session started in a folder that lies in no attached repository therefore shows the engine's project as active and states on screen that it was inherited from the engine, and a session where nothing yields a project says plainly that no project is active. Both real-terminal steps pass, and the steps that already passed keep passing.

## Product Intent

Forgel Code should feel like a normal session in the right project without any manual selection: the folder decides, and when the folder decides nothing the engine's own current project is used. While work runs the owner must see it progressing rather than a silent wait, and navigating input with the keyboard must behave like a normal text editor, including on long wrapped lines.

## User Experience

The owner opens the client in a folder that belongs to no attached repository and the header already shows the project the engine is working on as active, together with a plain statement that this project was inherited from the engine, so the owner knows why it is there. When the engine is working on nothing, the client says plainly that no project is active instead of showing a project from nowhere or an unreadable state. The owner never has to select the project by hand to work in the right one.

## Roadmap

—

## Goals

- Give the engine a truthful account of the project it is itself working on, and of how that project was determined.
- Let a session started in a folder that belongs to no attached repository show that project as active and say that it was inherited from the engine.
- Turn the inherited-project and absent-project steps of the real-terminal program check from red to green without losing the steps that already pass.

## Non-Goals

- Changing the rules by which a single request's project is chosen
- Changing how a project derived from the startup folder is shown, or how an explicit choice inside a session is shown
- The live progress display of running work while it happens
- Keyboard navigation across long wrapped input lines
- Introducing mouse-driven editing beyond what already works
- Adding a second client, a second entry point or a web interface

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine's parameterized command surface; it does not call the model, read project files or run checks itself, and model access, the sandbox, independent QA, review and release approval stay in the engine. | D-002, D-012 (user decisions log) |
| — | Changing the engine itself is permitted in this line of work when it is required to reach the agreed experience, and such changes must be justified in the task report. | D-017, D-022, D-026 (user decisions log) |
| — | When the client runs outside a repository attached to a project, the project is inherited from the engine's current project and shown as active in the client as well. | D-038 (user decisions log) |
| — | The active project is determined automatically from the current folder, and how it was determined — from the folder or inherited from the engine — is understandable to the owner from the client's own screen. | D-037, D-041 (user decisions log) |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios, and verification on stand-ins or simulated input does not count. | D-019, D-020 (user decisions log) |
| — | Status must never be reprinted on scrolling, selection or idle: the client keeps the terminal's own scrollback, selection and clipboard. | D-018, D-028, D-036 (user decisions log) |

## Functional Requirements

- **FR-1**: While the engine is working on a project — because it is working on a task of that project, or because it is running a release of that project — a client that asks the engine which project it is working on is given that project.
- **FR-2**: That answer also says how the project was determined: chosen explicitly by the owner, taken from the engine's own current work, or nothing at all; one statement never stands for two different sources, so an inherited project is always distinguishable from one the owner chose.
- **FR-3**: A running release is enough on its own: with a project's release running and no task of any project running, that project is the one the engine is working on.
- **FR-4**: When the engine is working on nothing, the answer is plainly that there is no current project; it names no project, and not the last project the engine worked on.
- **FR-5**: When the engine's work moves to another project, from that moment the answer names the new project and no longer presents the previous one as the one being worked on.
- **FR-6**: A request that names a project is still served for that project, and it neither changes nor is confused with the project the engine reports as its own current one.
- **FR-7**: A client that shows the active project needs nothing beyond that answer to show the inherited project and to state on screen that it was inherited from the engine.

## User Stories

- As the owner, I want a session started in a folder that belongs to no attached repository to show the project the engine is working on, so that I do not have to select it by hand.
- As the owner, I want the screen to tell me that the active project was inherited from the engine, so that I know why that project is active.
- As the owner, I want the engine to say plainly when it is working on no project, so that the client never shows a stale or unrelated project in its place.

## Acceptance Criteria

- **AC-1**: With the engine working on a task of a project, the project reported as the one being worked on is that project, and its source is stated as the engine's own current work rather than a folder or the owner's choice — judged by the repository's own unit checks.
- **AC-2**: With a project's release running and no task of any project running, the project reported as the one being worked on is that project — judged by the repository's own unit checks.
- **AC-3**: A project the owner chose explicitly is reported as that explicit choice and never as inherited from the engine — judged by the repository's own unit checks.
- **AC-4**: With the engine working on nothing, the answer states that no project is current and names no project — judged by the repository's own unit checks.
- **AC-5**: After the engine's work moves to another project, the answer names the new project and no longer presents the previous one as the one being worked on — judged by the repository's own unit checks.
- **AC-6**: A request naming another project is still served for that project, and the project reported as the engine's own current one is unchanged by it — judged by the repository's own unit checks.
- **AC-7**: In a real interactive terminal with the installed working client, a session started in a folder that lies in no repository attached to a project shows the project the engine is working on as the active project, and the screen states that the active project was inherited from the engine — judged on what the terminal displays while the inherited-project step of the real-terminal program check runs.
- **AC-8**: In the same real interactive terminal session set, a session in which neither the folder nor the engine yields a project states plainly that no project is active — judged on what the terminal displays while the absent-project step of the real-terminal program check runs.

## Work Packages

### 1. The engine's own current project and how it was determined
- While the engine is working on a project — because it is working on a task of that project, or because it is running a release of that project — a client that asks the engine which project it is working on is given that project.
- That answer also says how the project was determined: chosen explicitly by the owner, taken from the engine's own current work, or nothing at all; one statement never stands for two different sources, so an inherited project is always distinguishable from one the owner chose.
- A running release is enough on its own: with a project's release running and no task of any project running, that project is the one the engine is working on.
- With the engine working on a task of a project, the project reported as the one being worked on is that project, and its source is stated as the engine's own current work rather than a folder or the owner's choice — judged by the repository's own unit checks.
- With a project's release running and no task of any project running, the project reported as the one being worked on is that project — judged by the repository's own unit checks.
- A project the owner chose explicitly is reported as that explicit choice and never as inherited from the engine — judged by the repository's own unit checks.

### 2. Truthful answer when nothing is worked on, when work moves, and when another project is requested
- When the engine is working on nothing, the answer is plainly that there is no current project; it names no project, and not the last project the engine worked on.
- When the engine's work moves to another project, from that moment the answer names the new project and no longer presents the previous one as the one being worked on.
- A request that names a project is still served for that project, and it neither changes nor is confused with the project the engine reports as its own current one.
- With the engine working on nothing, the answer states that no project is current and names no project — judged by the repository's own unit checks.
- After the engine's work moves to another project, the answer names the new project and no longer presents the previous one as the one being worked on — judged by the repository's own unit checks.
- A request naming another project is still served for that project, and the project reported as the engine's own current one is unchanged by it — judged by the repository's own unit checks.

### 3. Inherited and absent project shown in a real interactive terminal
- A client that shows the active project needs nothing beyond that answer to show the inherited project and to state on screen that it was inherited from the engine.
- In a real interactive terminal with the installed working client, a session started in a folder that lies in no repository attached to a project shows the project the engine is working on as the active project, and the screen states that the active project was inherited from the engine — judged on what the terminal displays while the inherited-project step of the real-terminal program check runs.
- In the same real interactive terminal session set, a session in which neither the folder nor the engine yields a project states plainly that no project is active — judged on what the terminal displays while the absent-project step of the real-terminal program check runs.

## End-to-end Scope

—

## Scope Boundaries

- What the engine makes known about the project it is itself working on, and how that project was determined
- Counting a project's running release, and not only its running task, as work the engine is doing
- Answering plainly that no project is current when the engine is working on nothing
- Keeping that answer truthful as work moves between projects and while requests naming other projects are served
- Making an inherited project and its source readable on the client's own screen
- Proving the inherited-project and absent-project behaviour in a real interactive terminal
- Changing the rules by which a single request's project is chosen
- Changing how a project derived from the startup folder is shown, or how an explicit choice inside a session is shown
- The live progress display of running work while it happens
- Keyboard navigation across long wrapped input lines
- Introducing mouse-driven editing beyond what already works
- Adding a second client, a second entry point or a web interface

## Risks

- If the engine's current project is taken from the project of its own working session alone, the case where only a release is running stays unserved and the inherited-project step stays red.
- If a client already receives the engine's project and merely fails to show it as inherited, an engine-side change alone cannot make that step pass, and the client side of the gap has to be owned separately.
- A project that is correct in substance but shown without saying where it came from leaves the owner unable to tell an inherited project from a chosen one, and keeps the step unmet.
- Naming the last worked-on project as current would make the project appear at the cost of turning the absent-project answer into something untrue.
- Making the project visible in a way that redraws while idle or on scroll would bring back the repeated status output the same real-terminal check already judges against.

## Open Questions

- None.

## Assumptions

- The two red steps are the inherited-project case and the stated source of the active project; the folder-derived case already shows a project together with where it came from, so what is missing is the engine's own project and how it was determined.
- 'The project the engine is working on' covers a project whose task is running and a project whose release is running while no task of it runs.
- The project the engine reports as its own and the project a single request names are different things; the second is chosen by the caller and does not move the first.
- The wording in which the client states the source is its own choice; what matters is that an inherited project is told apart from a folder-derived or explicitly chosen one and is readable on screen.
- When nothing is being worked on, saying that no project is current is the truthful answer rather than naming the last project worked on.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification for the audit gap on the engine-inherited active project in the real-terminal check
- 1.1.0 — regrouped into cohesive work packages, removed implementation detail from requirements, acceptance, constraints, goals, stories, risks and assumptions
- 1.2.0 — gave every work package a title


## Summary

The engine's active-project behaviour required by this audit finding is already present in the repository, and the declared real-terminal program check is green; I verified both and added the missing unit checks the acceptance criteria name.

What I found:
- The engine's `active` answer already treats a project whose task is running/under review, and a project whose release is running, ready or finalizing, as the project the engine is working on; with none it answers plainly that no project is active and names none. A release-only project is therefore enough on its own.
- The three ways a project is determined are already separate statements of the command surface, so one statement never stands for two sources: the active-work answer (`kind` "active") names a project taken from the engine's own current work, the recorded session answer (`kind` "session") names the owner's explicit choice, and an answer with no project states that nothing is current. A folder-derived project is a distinct folder answer.
- The real-terminal check already exercises the inherited-project and absent-project situations deliberately (every fixture task parked, a release of the selected project running, the session started in a folder that belongs to no attached repository) and reads the terminal's own screen.

What I changed (tests only, no product or documentation edit):
- tests/test_project_resolution.py: added a shared task-creation helper reusable for a second project, a helper that records a second attached project, and three unit checks that close the acceptance gaps: the active answer states the engine's own current work as its source and is a different statement from the owner's explicit choice; work moving to another project moves the answer so the previous project is no longer presented as the one being worked on; a request naming another project is served for that project and leaves the engine's own current project unchanged. The existing `_task` helper now delegates to the shared one; no test was removed or weakened.

Verification:
- `python3 -m unittest tests.test_project_resolution` — 26 tests pass, including the three added checks and the pre-existing release-work checks.
- The declared real-terminal program check `env PYTHONPATH=src python3 tests/e2e/run_client_terminal_e2e.py` exited 0 with "PASS client terminal e2e is green"; its inherited-project rows show the project presented as "(inherited from the engine)" and its absent-project row shows "project: none (neither the startup folder nor the engine names a project)". A focused run of the folder, engine and absent project steps was also green.

Recorded assumptions:
- "How the project was determined" is read as what the answers already express: the active-work answer is the engine's own current work, the session answer is the owner's explicit choice, an answer with no project is nothing, and a folder answer is the folder. No new field, command or entry point was added, because the requirements name no interface and the installed client already shows each source from these answers.
- `forgel active` keeps its documented meaning of active work, including a project whose queued work the engine would advance next; "working on nothing" therefore means no in-progress work and no queued work, which is the state the terminal check establishes.

## Files Changed

- `tests/test_project_resolution.py`

## Commands

- `["ls", "tests/e2e"]` → exit 0
- `["ls", "src/forgel"]` → exit 0
- `["grep", "-rn", "active_project", "src/forgel", "tests", "--include=*.py"]` → exit 0
- `["ls", "-la", ".."]` → exit 0
- `["grep", "-rn", "client_active", "src/forgel/locales/en.json"]` → exit 0
- `["grep", "-rn", "source", "src/forgel/client_cli.py"]` → exit 1
- `["grep", "-rn", "def \\|add_parser", "src/forgel/client.py"]` → exit 0
- `["grep", "-rn", "add_parser", "src/forgel/client_cli.py"]` → exit 1
- `["grep", "-rn", "inherited\\|inherit", "docs", "PLAN.md", "CHANGELOG.md", "README.md"]` → exit 0
- `["grep", "-rn", "project-for\\|active", "docs/program/state.md"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_project_resolution", "-v"]` → exit 0
- `["grep", "-rn", "def list_releases", "-A", "30", "src/forgel/release_train.py"]` → exit 0
- `["grep", "-rn", "from the startup folder", "."]` → exit 0
- `["grep", "-rln", "origin", "src", "docs", "tests"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=folder_project,engine_project,no_project", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["grep", "-n", "source\\|origin\\|FR-", "docs/program/specs/20261207111152_resolve-the-client-s-active-project-auto.md"]` → exit 0
- `["grep", "-n", "active\\|project-for\\|session", "docs/program/commands.md"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["grep", "-rn", "active\\|project_for\\|session", "docs/program/specs/20261207111152_resolve-the-client-s-active-project-auto.md"]` → exit 0
- `["ls", "docs/program/agent"]` → exit 0
- `["grep", "-c", "", "docs/program/agent/20261209161049_release-audit-the-program-e2e-command-en.transcript.jsonl"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["grep", "-n", "def target", "-A", "40", "src/forgel/client_cli.py"]` → exit 0
- `["grep", "-n", "def status", "-A", "45", "src/forgel/client_cli.py"]` → exit 0
- `["grep", "-n", "def project_view", "-A", "25", "src/forgel/client_cli.py"]` → exit 0
- `["grep", "-n", "def envelope", "-A", "30", "src/forgel/client_cli.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project_resolution", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project_resolution"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project_resolution"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project_resolution"]` → exit 0

## Final Test Output

```
...error: the folder /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpq91spdaj/no-such-folder does not exist or cannot be read: [Errno 2] No such file or directory: '/private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpq91spdaj/no-such-folder'
........error: the folder /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp5m96wnet/private cannot be read: [Errno 13] Permission denied: '/private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp5m96wnet/private'
...............
----------------------------------------------------------------------
Ran 26 tests in 0.715s

OK

```

## Actions

- bash: ls tests/e2e/ && ls src/forgel/ | head -50 — Find the e2e checks and engine modules
- search_files: current_project|active_project|inherited @ src — Locate the engine's project resolution code
- read_files: 1 file(s) — Read the project resolution module
- bash: ls tests/e2e/ src/forgel/ — List e2e checks and engine modules
- list_files — List the e2e checks
- list_files — List engine modules
- run: ['ls', 'tests/e2e'] — List e2e test files
- run: ['ls', 'src/forgel'] — List engine modules
- search_files: project_resolution @ . — Find all usages of project resolution
- run: ['grep', '-rn', 'active_project', 'src/forgel', 'tests', '--include=*.py'] — Find active project usages
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the real terminal check
- read_file: src/forgel/client_cli.py — Read active and project client commands
- read_file: tests/test_project_resolution.py — Read existing project resolution tests
- run: ['ls', '-la', '..'] — Check for sibling code repository
- run: ['grep', '-rn', 'client_active', 'src/forgel/locales/en.json'] — Find active project locale strings
- run: ['grep', '-rn', 'source', 'src/forgel/client_cli.py'] — Check for existing source reporting
- read_file: tests/e2e/run_client_terminal_e2e.py — Read fixture and session setup in the e2e check
- run: ['grep', '-rn', 'def \\|add_parser', 'src/forgel/client.py'] — List client command surface
- run: ['grep', '-rn', 'add_parser', 'src/forgel/client_cli.py'] — List client CLI commands
- read_file: src/forgel/client.py
- run: ['grep', '-rn', 'inherited\\|inherit', 'docs', 'PLAN.md', 'CHANGELOG.md', 'README.md'] — Find documented inherited-project behavior
- run: ['grep', '-rn', 'project-for\\|active', 'docs/program/state.md'] — Check program state for active project contract
- run: ['python3', '-m', 'unittest', 'tests.test_project_resolution', '-v'] — Check current project resolution behavior
- run: ['grep', '-rn', 'def list_releases', '-A', '30', 'src/forgel/release_train.py'] — Inspect release listing used by active project
- run: ['grep', '-rn', 'from the startup folder', '.'] — Find the origin wording source
- run: ['grep', '-rln', 'origin', 'src', 'docs', 'tests'] — Find origin handling
- read_file: docs/program/agent/20261209161049_release-audit-starting-the-client-in-a-f.review.md — Read the review of the earlier attempt at this fix
- read_file: docs/program/specs/20261209161049_release-audit-starting-the-client-in-a-f.md — Read the earlier related spec
- read_file: docs/program/agent/20261209161049_release-audit-starting-the-client-in-a-f.md — Read what the earlier attempt changed
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=folder_project,engine_project,no_project', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Reproduce the red inherited/absent project steps
- run: ['grep', '-n', 'source\\|origin\\|FR-', 'docs/program/specs/20261207111152_resolve-the-client-s-active-project-auto.md'] — Check the original client resolution spec for the source contract
- run: ['grep', '-n', 'active\\|project-for\\|session', 'docs/program/commands.md'] — Check documented command contract
- run: ['ls', 'docs/program/specs'] — List specs to find the active-project reporting one
- read_file: docs/program/commands.md — Read the documented active project contract
- read_file: docs/program/specs/20261207111152_report-the-active-project-and-the-projec.md — Read the engine active-project reporting spec
- read_file: src/forgel/client_cli.py — Read use() and surrounding command implementations
- run: ['grep', '-rn', 'active\\|project_for\\|session', 'docs/program/specs/20261207111152_resolve-the-client-s-active-project-auto.md'] — See which engine commands the client spec names
- run: ['ls', 'docs/program/agent'] — List agent artifacts
- run: ['grep', '-c', '', 'docs/program/agent/20261209161049_release-audit-the-program-e2e-command-en.transcript.jsonl'] — Check transcript size
- recall — Read earlier attempts of this same task
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Run the full real-terminal check to see whether it is still red
- run: ['grep', '-n', 'def target', '-A', '40', 'src/forgel/client_cli.py'] — Check how a request naming a project is served
- run: ['grep', '-n', 'def status', '-A', '45', 'src/forgel/client_cli.py'] — Check the status command for a named project
- run: ['grep', '-n', 'def project_view', '-A', '25', 'src/forgel/client_cli.py'] — Check the status answer shape
- run: ['grep', '-n', 'def envelope', '-A', '30', 'src/forgel/client_cli.py'] — Check the answer envelope fields
- read_file: src/forgel/client_cli.py — Read the project view fields
- edit_file: tests/test_project_resolution.py — Add helpers for a second project and its tasks
- edit_file: tests/test_project_resolution.py — Pin the source, movement and explicit-request acceptance criteria
- run: ['python3', '-m', 'unittest', 'tests.test_project_resolution', '-v'] — Run the resolution tests including the new ones
- edit_file: tests/test_project_resolution.py — Reuse the shared task helper instead of duplicating it
- run: ['python3', '-m', 'unittest', 'tests.test_project_resolution'] — Re-run the tests after the helper refactor
- read_file: tests/test_project_resolution.py — Review the added helpers and tests
- read_file: tests/test_project_resolution.py — Review the new acceptance tests
- edit_file: tests/test_project_resolution.py — Remove an unused helper value
- run: ['python3', '-m', 'unittest', 'tests.test_project_resolution'] — Final run of the changed test module
