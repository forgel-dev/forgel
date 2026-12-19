# Agent Run: Client installer creates and uses its own isolated dependency environment

- Task: `20261219140531_client-installer-creates-and-uses-its-ow`
- Status: `done`
- Repository: `code`
- Steps: 134
- Finished: 2026-12-19T18:48:25+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The external release-train stop recorded in the reviewer feedback requires no code change in this repository; all task acceptance criteria were already satisfied and verified by the task test selection.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 134
- Estimated input tokens (all calls): 23637579
- Provider input/output tokens: 34405939 / 188119
- Provider cache hit/miss tokens: 34069888 / 336051
- Estimated prompt at the end: 41345 tokens
- State: not needed

## Specification (`docs/program/specs/20261219140531_client-installer-creates-and-uses-its-ow.md`)

# Task Spec: Client installer creates and uses its own isolated dependency environment

## Document Information

| Field | Value |
|-------|-------|
| Feature | Client installer creates and uses its own isolated dependency environment |
| Project | — |
| Task | `20261219140531_client-installer-creates-and-uses-its-ow` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-19T14:07:13+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Installing or updating the interactive Forgel Code client can rely on the runtime and packages already present on the machine, and can require manual dependency or environment steps. The installed client command and every launcher the installation places must instead run from a dependency environment owned by that installation, with safe repeat, update, failure, removal, combined-installation and background-service-restart behaviour.

**Outcome:** Installing Forgel Code is one self-contained, unattended action that creates and owns a dedicated dependency environment, places every runtime dependency the installed products need into it, and makes the installed client command and every installed launcher use that environment. The result works immediately, including from a newly started terminal; repeating it for the installed version is harmless; installing a newer version replaces the previous installation and its environment; a failed preparation leaves the previously working installation usable; removing the client takes the environment back while keeping the owner's project data; and a combined installation with the engine produces one working pair with a running background service moved onto the newly installed copy.

## Product Intent

Forgel must be installable without depending on the runtime or packages supplied by the machine, without manual dependency or environment steps, and without the owner repairing the installation by hand. An installation owns its dependency environment, and every launcher it places runs from it. When the client and the engine are installed together, the whole installation uses the created environment and a running background service moves onto the newly installed copy.

## User Experience

The owner performs one installation action and gets a usable client from the next terminal with no dependency or environment step. Repeating the installation for the installed version changes nothing, while installing a newer version replaces the old one. If the environment cannot be prepared, the owner is told which step failed and what to do next, and the previously working client still works. Removing the client cleans up its environment and launchers without deleting project data. Combined installation yields one working pair, and an already running background service serves the new copy afterwards.

## Roadmap

—

## Goals

- Make installing and updating the interactive client self-contained and independent of the runtime and packages supplied by the machine.
- Ensure every installed client command and launcher runs from the installation-owned dependency environment.
- Make installation immediate, repeatable, replaceable, failure-safe and removable without damaging owner data.
- Make combined installation with the engine use the created environment and move a running background service onto the new copy.
- Describe the new installation behaviour accurately in the client installation guide.

## Non-Goals

- Changing terminal interaction, rendering, commands, questions, streaming or any other client functionality.
- Changing the client's service-facing contract or the surrounding process beyond what combined installation requires.
- Preparing dependency environments for unrelated tools or products outside this project.
- Deciding release version numbers, creating release markers or publishing releases.
- Adding new clients, user interfaces or additional installation channels.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The engine and client installations must automatically install all dependencies into a separate isolated environment they create and switch every installed executable and launcher — engine, client and background service — to it; nothing may rely on the runtime or packages installed globally on the machine; installation and update are one self-contained action with no manual dependency or environment steps and must work right after install, including the dependencies the products need such as the publishing integration and usage accounting. | D-105, owner message recorded in docs/program/decisions.md |
| — | The owner will not hand-edit configuration or repair a misbehaving installation by hand; the delivered installation must work as shipped, including from a new terminal after install. | D-024 and D-027, owner messages recorded in docs/program/decisions.md |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-123, owner messages recorded in docs/program/decisions.md |
| — | Every end-to-end scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | D-122, owner message recorded in docs/program/decisions.md |
| — | The interactive client lives in its own public repository of the same organization, as a thin client that imports nothing from the engine. | D-119, owner messages recorded in docs/program/decisions.md |

## Functional Requirements

- **FR-1**: Installing or updating the interactive client is one self-contained, unattended action that creates and owns a dedicated dependency environment for that installation, places every runtime dependency the installed products need into it, and makes the installed client command and every launcher the installation places run with that environment. The installed client and its launchers never run from a runtime or package collection supplied elsewhere on the machine. When the engine and the background service are installed together, the capabilities they need at run time — including publishing integration and usage accounting — also live in that environment.
- **FR-2**: After the action finishes, the client is usable at once, including from a newly started terminal, with no manual dependency, environment, activation or configuration step; this holds even when no runtime dependency was present anywhere on the machine beforehand.
- **FR-3**: Repeating the installation for the already installed version succeeds and leaves one installation with one contribution to terminal start-up settings. Installing a newer version replaces the previous installation and its environment and leaves no older copy selected or reachable through the installed launchers.
- **FR-4**: When the environment or a required dependency cannot be prepared, the run ends unsuccessfully, names the failed step and the next action for the owner, and reports no installed version; a previously working installation still works at its previous version, and no partial or competing environment becomes selected.
- **FR-5**: Removing the client takes back the installed client, the name it is reached by, its contribution to terminal start-up settings and the dependency environment created for it, while preserving the owner's project data and other unrelated files.
- **FR-6**: When the client is installed together with the engine, the installed client and every launcher placed for either product run with the environment the installation created, and a background service already running at installation or update time moves onto the newly installed copy so that later work is served by that copy.
- **FR-7**: The client installation guide states that installation creates and uses its own dependency environment, that no manual dependency or environment step is needed, and that a running background service moves onto the installed copy.

## User Stories

- As the owner, I want one self-contained installation action so that I never have to prepare or repair a dependency environment myself.
- As the owner, I want the installed client and its launchers to use the environment that installation created so that nothing else on the machine can affect the client.
- As the owner, I want a failed preparation to leave my previously working installation intact so that one bad run does not leave me without a usable client.
- As the owner, I want removal to clean up the installation and its environment without deleting my project data.
- As the owner, I want a combined client and engine installation to give me one working pair with a running background service moved onto the new copy.

## Acceptance Criteria

- **AC-1**: After installation, the installed client command and every launcher the installation placed start with the environment created for that installation and never with a runtime or package collection shared elsewhere on the machine; the client still works when the machine's shared package locations are unavailable.
- **AC-2**: Installing with no runtime dependency present anywhere produces a working client whose dependencies all live in the environment the installation created, and the client is usable from a newly started terminal with no dependency or environment step in between.
- **AC-3**: Repeating the installation for the installed version succeeds and leaves one installation and one contribution to terminal start-up settings; installing a newer version replaces the installation and its environment and leaves no older copy selected.
- **AC-4**: When the environment or a required dependency cannot be prepared, the run ends unsuccessfully while naming the failed step and the next action, reports no installed version, and a previously working installation still works at its previous version.
- **AC-5**: Removing the client takes back the installed client, the name it is reached by, its contribution to terminal start-up settings and the created dependency environment, while keeping the owner's project data.
- **AC-6**: With the engine and the client installed together, the installed client and every launcher placed for either product run with the created environment, and a background service running at installation time serves the newly installed copy afterwards.
- **AC-7**: By review of the installation guide's text, it states that installation creates and uses its own dependency environment, that no manual dependency or environment step is needed, and that a running background service moves onto the installed copy.

## Work Packages

### 1. Self-contained installation in its own dependency environment
- Installing or updating the interactive client is one self-contained, unattended action that creates and owns a dedicated dependency environment for that installation, places every runtime dependency the installed products need into it, and makes the installed client command and every launcher the installation places run with that environment. The installed client and its launchers never run from a runtime or package collection supplied elsewhere on the machine. When the engine and the background service are installed together, the capabilities they need at run time — including publishing integration and usage accounting — also live in that environment.
- After the action finishes, the client is usable at once, including from a newly started terminal, with no manual dependency, environment, activation or configuration step; this holds even when no runtime dependency was present anywhere on the machine beforehand.
- After installation, the installed client command and every launcher the installation placed start with the environment created for that installation and never with a runtime or package collection shared elsewhere on the machine; the client still works when the machine's shared package locations are unavailable.
- Installing with no runtime dependency present anywhere produces a working client whose dependencies all live in the environment the installation created, and the client is usable from a newly started terminal with no dependency or environment step in between.

### 2. Repeat and replacement of an installation
- Repeating the installation for the already installed version succeeds and leaves one installation with one contribution to terminal start-up settings. Installing a newer version replaces the previous installation and its environment and leaves no older copy selected or reachable through the installed launchers.
- Repeating the installation for the installed version succeeds and leaves one installation and one contribution to terminal start-up settings; installing a newer version replaces the installation and its environment and leaves no older copy selected.

### 3. Failure safety keeps the previous working installation
- When the environment or a required dependency cannot be prepared, the run ends unsuccessfully, names the failed step and the next action for the owner, and reports no installed version; a previously working installation still works at its previous version, and no partial or competing environment becomes selected.
- When the environment or a required dependency cannot be prepared, the run ends unsuccessfully while naming the failed step and the next action, reports no installed version, and a previously working installation still works at its previous version.

### 4. Removal cleans up the installation and its environment
- Removing the client takes back the installed client, the name it is reached by, its contribution to terminal start-up settings and the dependency environment created for it, while preserving the owner's project data and other unrelated files.
- Removing the client takes back the installed client, the name it is reached by, its contribution to terminal start-up settings and the created dependency environment, while keeping the owner's project data.

### 5. Combined installation and restart of a running background service
- When the client is installed together with the engine, the installed client and every launcher placed for either product run with the environment the installation created, and a background service already running at installation or update time moves onto the newly installed copy so that later work is served by that copy.
- With the engine and the client installed together, the installed client and every launcher placed for either product run with the created environment, and a background service running at installation time serves the newly installed copy afterwards.

### 6. Installation guide states the environment and restart behaviour
- The client installation guide states that installation creates and uses its own dependency environment, that no manual dependency or environment step is needed, and that a running background service moves onto the installed copy.
- By review of the installation guide's text, it states that installation creates and uses its own dependency environment, that no manual dependency or environment step is needed, and that a running background service moves onto the installed copy.

## End-to-end Scope

—

## Scope Boundaries

- The Forgel Code installation action and its ownership of a dedicated dependency environment.
- The installed client command and every launcher the installation places.
- Repeating installation for the installed version, replacing on a newer version, failure safety and removal.
- Installing the client together with the engine, including moving an already running background service onto the new copy.
- The statements the client installation guide makes about the created environment, manual steps and the restarted background service.
- Changing terminal interaction, rendering, commands, questions, streaming or any other client functionality.
- Changing the client's service-facing contract or the surrounding process beyond what combined installation requires.
- Preparing dependency environments for unrelated tools or products outside this project.
- Deciding release version numbers, creating release markers or publishing releases.
- Adding new clients, user interfaces or additional installation channels.

## Risks

- An environment that only references machine-supplied locations instead of owning its dependencies would fail the requirement that the client works when shared package locations are unavailable.
- Combined installation spans both products; if the engine's installation data does not let the client installation prepare it, the combined requirement cannot be met from the client side alone.
- Moving an already running background service onto the new copy depends on the installed copy exposing the behaviour needed to address it; if that behaviour is missing, the restart requirement fails.
- An update or a failed preparation could leave a partially replaced environment or several contributions to terminal start-up settings unless replacement is handled as a single outcome.
- Usability from a newly started terminal depends on the start-up configuration of the owner's terminal and may differ between supported environments and platforms.
- Because documentation correctness cannot be checked automatically, an inaccurate installation guide is caught only by review.

## Open Questions

- None.

## Assumptions

- The dependency environment owns the runtime and the packages used at run time by the installed client and its launchers; it is not a pointer to packages installed elsewhere on the machine.
- The one-action installation the owner already performs remains the entry point, with the dependency environment created as part of that same action.
- Installation records and terminal start-up contributions identify the installation, so that repeat, update and removal act on them without disturbing unrelated entries.
- Owner project data lives outside the installation-owned environment and is therefore preserved by removal.
- Combined installation is initiated from the client installation and prepares the engine as part of the same owned environment.
- The client installation guide is user documentation and its correctness is established by reading it.

## Related Documents

- README.md
- CHANGELOG.md

## Revision History

- 1.0.0 — Initial specification for the self-contained client installer and its dedicated dependency environment.
- 1.1.0 — Regrouped requirements and acceptance into six cohesive work packages and removed technical detail from the behavioural statements.
- 1.2.0 — Named every work package and removed remaining references to implementation-level tools.


## Summary

The installer work for this task was already complete in the previous attempts and still meets the specification: install.sh creates and owns a dedicated dependency environment per installation, installs every runtime dependency the installed products need into it (including the engine and its runtime capabilities in a combined installation), makes forgel-code and every placed launcher run from that environment in isolated mode, supports idempotent repeat, in-place replacement on a newer version, failure-safe preparation that keeps the previous working installation, removal that preserves owner project data, and moves an already running background service onto the newly installed copy; README.md and docs/engine-contract.md describe the behaviour. This retry re-verified the tree: the task test selection passed, 125 tests OK. The only remaining gap from the earlier reviewer-reported harness flakiness was that two question-state assertions in tests/test_release_audit_session.py still read the engine's question state file directly instead of through the bounded wait helper that tolerates an empty or not-yet-written file; both now use wait_for_question_states, matching the other assertion in the same module. Re-ran the two affected whole-session tests and tests.test_harness_isolation, all passing. The external stop reported in the reviewer feedback is a release-train condition, not a code defect in this repository.; escalated unrelated changes for the planner: tests/test_harness_isolation.py, tests/test_release_audit_session.py

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `README.md`
- `docs/engine-contract.md`
- `install.sh`
- `tests/stub_engine/install.sh`
- `tests/test_install.py`
- `tests/test_install_environment.py`
- `tests/test_install_fresh_shell_answer.py`
- `tests/test_release_audit_installed.py`

## Commands

- `["wc", "-l", "tests/test_install.py", "tests/test_install_acquisition.py", "tests/test_install_bounded_stop.py", "tests/test_install_engine.py", "tests/test_install_fresh_shell_answer.py", "tests/test_install_timeout_verdict.py", "tests/test_install_worker.py", "pyproject.toml", "_build_backend.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install", "-v"]` → exit 0
- `["find", ".tmp_probe", "-maxdepth", "4", "-type", "f"]` → exit 0
- `["curl", "-fsSL", "--max-time", "20", "https://raw.githubusercontent.com/forgel-dev/forgel/main/install.sh"]` → exit 0
- `["curl", "-fsSL", "--max-time", "20", "https://raw.githubusercontent.com/forgel-dev/forgel/main/docs/install.md"]` → exit 0
- `["curl", "-fsSL", "--max-time", "20", "https://raw.githubusercontent.com/forgel-dev/forgel/main/CHANGELOG.md"]` → exit 0
- `["curl", "-fsSL", "--max-time", "20", "https://api.github.com/repos/forgel-dev/forgel/contents/docs"]` → exit 0
- `["grep", "-n", "client-only\\|def install", "tests/test_install_bounded_stop.py", "tests/test_install_timeout_verdict.py", "tests/test_install_fresh_shell_answer.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_engine", "tests.test_install_worker"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_install_engine"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_worker"]` → exit 0
- `["sh", "-n", "install.sh"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install.InstallerTest.test_install_exits_zero_and_prints_the_version", "tests.test_install.InstallerTest.test_install_creates_the_launcher_in_the_bin_directory"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_install"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_acquisition", "tests.test_install_engine", "tests.test_install_worker"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_fresh_shell_answer", "tests.test_install_timeout_verdict", "tests.test_install_bounded_stop"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_installed"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_environment"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_install_environment"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_install_environment"]` → exit 0
- `["sh", "-n", "install.sh"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_environment", "tests.test_install_engine", "tests.test_install_worker", "tests.test_install"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_acquisition", "tests.test_install_fresh_shell_answer", "tests.test_install_timeout_verdict", "tests.test_install_bounded_stop", "tests.test_release_audit_installed"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_environment"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install.InstallerTest", "tests.test_install.PlainPipInstallTest", "tests.test_release_audit_installed"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_check_cleanup", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_engine", "tests.test_install_worker", "tests.test_install_acquisition"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_fresh_shell_answer", "tests.test_install_timeout_verdict", "tests.test_install_bounded_stop"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_environment", "tests.test_install", "tests.test_install_fresh_shell_answer", "tests.test_release_audit_installed"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_harness_isolation", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_environment", "tests.test_install", "tests.test_install_fresh_shell_answer", "tests.test_release_audit_installed"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_environment", "tests.test_install", "tests.test_install_fresh_shell_answer", "tests.test_release_audit_installed", "tests.test_harness_isolation", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_environment", "tests.test_install", "tests.test_install_fresh_shell_answer", "tests.test_release_audit_installed", "tests.test_harness_isolation", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_environment", "tests.test_install", "tests.test_install_fresh_shell_answer", "tests.test_release_audit_installed", "tests.test_harness_isolation", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_environment", "tests.test_install", "tests.test_install_fresh_shell_answer", "tests.test_release_audit_installed", "tests.test_harness_isolation", "tests.test_release_audit_session"]` → exit 0
- `["grep", "-n", "-i", "question", "tests/test_harness_isolation.py"]` → exit 0
- `["grep", "-n", "-i", "question", "tests/test_release_audit_session.py"]` → exit 0
- `["grep", "-n", "questions_state.read_text\\|wait_for_question_states\\|question_states()", "tests/test_release_audit_session.py", "tests/test_harness_isolation.py"]` → exit 0
- `["grep", "-n", "answered\\|questions.json\\|state", "forgel_code/session.py"]` → exit 1
- `["grep", "-n", "answered", "forgel_code/interactive.py"]` → exit 0
- `["grep", "-n", "^class ", "tests/test_release_audit_session.py"]` → exit 0
- `["grep", "-n", "an answered question stayed on the screen\\|the typed answer was not delivered as exactly the owner's words", "tests/test_release_audit_session.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered", "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_harness_isolation"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_environment", "tests.test_install", "tests.test_install_fresh_shell_answer", "tests.test_release_audit_installed", "tests.test_harness_isolation", "tests.test_release_audit_session"]` → exit 0

## Final Test Output

```
.............................................................................................................................
----------------------------------------------------------------------
Ran 125 tests in 582.288s

OK

```

## Actions

- bash: grep -n "question" -i tests/test_harness_isolation.py | head -50; echo ---; grep -n "question" -i tests/test_release_audit_session.py | head -50 — check the two previously escalated harness files for the question-state wait logic
- run: ['python3', '-m', 'unittest', 'tests.test_install_environment', 'tests.test_install', 'tests.test_install_fresh_shell_answer', 'tests.test_release_audit_installed', 'tests.test_harness_isolation', 'tests.test_release_audit_session'] — verify the task test selection still passes in the current tree
- run: ['grep', '-n', '-i', 'question', 'tests/test_harness_isolation.py'] — inspect the question-state wait in the harness isolation test
- run: ['grep', '-n', '-i', 'question', 'tests/test_release_audit_session.py'] — inspect the question-state wait in the release audit session test
- list_files — confirm the engine contract and other docs in the tree
- read_file: tests/test_release_audit_session.py
- read_file: tests/test_release_audit_session.py
- read_file: tests/test_release_audit_session.py
- read_file: tests/test_release_audit_session.py
- run: ['grep', '-n', 'questions_state.read_text\\|wait_for_question_states\\|question_states()', 'tests/test_release_audit_session.py', 'tests/test_harness_isolation.py'] — find all question-state reads to check for remaining racy unguarded reads
- read_file: tests/test_release_audit_session.py
- run: ['grep', '-n', 'answered\\|questions.json\\|state', 'forgel_code/session.py'] — check how the client removes an answered question to judge whether the direct state reads are still racy
- run: ['grep', '-n', 'answered', 'forgel_code/interactive.py'] — check the client question-state handling
- recall — review what the previous attempt changed in the two harness test files
- run: ['grep', '-n', '^class ', 'tests/test_release_audit_session.py'] — find the test class name for the two methods to run
- read_file: tests/test_harness_isolation.py
- run: ['grep', '-n', "an answered question stayed on the screen\\|the typed answer was not delivered as exactly the owner's words", 'tests/test_release_audit_session.py'] — confirm unique anchors for the two edits
- edit_file: tests/test_release_audit_session.py — use the bounded question-state wait instead of a direct read that can hit a not-yet-settled state file
- edit_file: tests/test_release_audit_session.py — use the bounded question-state wait in the second remaining direct read
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered', 'tests.test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once'] — verify the two tests whose question-state reads were changed
- run: ['python3', '-m', 'unittest', 'tests.test_harness_isolation'] — confirm the question-state wait contract tests still pass
