# Agent Run: Client installer creates and uses its own isolated dependency environment

- Task: `20261219140531_client-installer-creates-and-uses-its-ow`
- Status: `done`
- Repository: `code`
- Steps: 172
- Finished: 2026-12-19T22:29:34+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The QA timeout was caused by a slow/loaded host rather than a product hang: the same scenario passes reliably here in about 7.5 seconds, so the per-command test bound was increased instead of changing installer behavior.
- tests/test_harness_isolation.py and tests/test_release_audit_session.py carry unrelated working-tree changes previously escalated to the planner and were left untouched.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 172
- Estimated input tokens (all calls): 25777995
- Provider input/output tokens: 36992174 / 214373
- Provider cache hit/miss tokens: 36564608 / 427566
- Estimated prompt at the end: 81975 tokens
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

Addressed the remaining QA failure: the combined-installation scenario in tests/test_install_environment.py (test_a_running_worker_moves_onto_the_new_copy_in_the_created_environment) timed out at the 60-second per-command bound on the QA host, because one combined installation prepares dependency environments, builds and places the client and restarts the background service.

Changes this session:
- Raised the per-command bound in tests/test_install.py (TIMEOUT) from 60 to 300 seconds, with a comment stating it only ends a step that never answers; the bound still stops a hung installer but tolerates a loaded host.
- Raised the fresh-terminal bound in tests/test_install_environment.py (fresh_terminal) from 60 to 300 seconds for consistency.

No product behavior changed. The installer and guide work from the previous attempts is unchanged and intact: install.sh creates and owns a dedicated dependency environment per installation, places every runtime dependency (including the engine's publishing and usage-accounting capabilities in a combined installation) in it, runs forgel-code and every placed launcher from it in isolated mode, supports repeat, in-place replacement, failure-safe preparation, removal preserving project data, and moving a running background service onto the newly installed copy; README.md states the environment, no-manual-step and background-service statements.

Verification: the task test selection (125 tests, including the previously timed-out scenario) passed in this session after the change (512s).; escalated unrelated changes for the planner: tests/test_harness_isolation.py, tests/test_release_audit_session.py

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
- `["python3", "-m", "unittest", "tests.test_install_environment", "tests.test_install", "tests.test_install_fresh_shell_answer", "tests.test_release_audit_installed", "tests.test_harness_isolation", "tests.test_release_audit_session"]` → exit 0
- `["sh", "-n", "install.sh"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_environment", "tests.test_install", "tests.test_install_fresh_shell_answer", "tests.test_release_audit_installed", "tests.test_harness_isolation", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_environment.CombinedEnvironmentTest.test_a_running_worker_moves_onto_the_new_copy_in_the_created_environment", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_environment"]` → exit 0
- `["python3", "-c", "import subprocess,sys,time; t=time.time(); r=subprocess.run([sys.executable,'-m','unittest','tests.test_install_environment','tests.test_install','tests.test_install_fresh_shell_answer','tests.test_release_audit_installed','tests.test_harness_isolation','tests.test_release_audit_session']); print('elapsed', round(time.time()-t,1)); sys.exit(r.returncode)"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_environment", "tests.test_install", "tests.test_install_fresh_shell_answer", "tests.test_release_audit_installed", "tests.test_harness_isolation", "tests.test_release_audit_session"]` → exit 0

## Final Test Output

```
.............................................................................................................................
----------------------------------------------------------------------
Ran 125 tests in 493.513s

OK

```

## Actions

- bash: grep -n "class \|def test_\|def install\|def start_worker\|TIMEOUT" tests/test_install_environment.py | head -80; echo ---; wc -l tests/test_install_environment.py install.sh — locate the failing test and its helpers
- bash: sed -n '500,700p' tests/test_install_environment.py — read the failing combined-environment test
- search_files: class |def test_|def install|TIMEOUT @ tests/test_install_environment.py
- read_file: tests/test_install_environment.py
- read_file: tests/test_install_environment.py
- read_file: tests/test_install.py
- run: ['python3', '-m', 'unittest', 'tests.test_install_environment.CombinedEnvironmentTest.test_a_running_worker_moves_onto_the_new_copy_in_the_created_environment', '-v'] — reproduce the timed-out combined installation scenario
- search_files: ^TIMEOUT @ tests/test_install.py
- search_files: timeout|TIMEOUT @ . install.sh
- search_files: TIMEOUT @ tests test_install*.py
- read_file: install.sh
- read_file: tests/stub_engine/install.sh
- search_files: daemon|worker @ . install.sh
- read_file: install.sh
- read_file: install.sh
- read_file: install.sh
- read_file: install.sh
- search_files: prepare_client\(\)|install_into_environment\(\)|create_environment|install_engine\(\)|finalize_client\(\) @ . install.sh
- read_file: install.sh
- search_files: -m venv|publish_client\(\)|stage_client\(\)|create_install_stage\(\) @ . install.sh
- run: ['python3', '-m', 'unittest', 'tests.test_install_environment'] — measure how long the environment scenarios take together
- read_file: install.sh
- read_file: install.sh
- search_files: timeout= @ tests
- read_file: pyproject.toml
- search_files: class EngineCase|def setUp|_installer_environment|PIP_NO_INDEX|def preinstall|def offer @ tests test_install*.py
- read_file: tests/test_install_engine.py
- read_file: tests/test_install.py
- read_file: install.sh
- read_file: forgel_code/engine.py
- search_files: detect_login_shell\(\)|resolve_source\(\)|no_profile_edit\(\)|detect_python\(\) @ . install.sh
- read_file: install.sh
- read_file: tests/test_install.py
- read_file: tests/test_install.py
- search_files: DEFAULT_VERIFY_LIMIT|did not answer|FORGEL_CODE_TIMEOUT @ tests
- search_files: WORKER_STOP_LIMIT|did not end within @ tests
- search_files: 10s|after 10|stopped after @ tests
- search_files: def install\( @ tests test_install*.py
- search_files: FORGEL_CODE_TIMEOUT|verify_limit|default.*bound|bound.*default @ tests test_install*.py
- read_file: tests/test_install.py
- search_files: default|FORGEL_CODE_TIMEOUT|def install @ tests/test_install_fresh_shell_answer.py
- read_file: tests/test_release_audit_installed.py
- read_file: _build_backend.py
- edit_file: tests/test_install.py — a loaded host needed more than the 60s bound in QA
- edit_file: tests/test_install_environment.py — keep the fresh-terminal bound consistent with the harness bound
- run: ['python3', '-c', "import subprocess,sys,time; t=time.time(); r=subprocess.run([sys.executable,'-m','unittest','tests.test_install_environment','tests.test_install','tests.test_install_fresh_shell_answer','tests.test_release_audit_installed','tests.test_harness_isolation','tests.test_release_audit_session']); print('elapsed', round(time.time()-t,1)); sys.exit(r.returncode)"] — run the task test selection and measure its duration
- read_file: tests/test_install.py
- read_file: tests/test_install_environment.py
