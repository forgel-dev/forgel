# Agent Run: Move this project's own test environment onto the wrapper adapter

- Task: `20261219004119_move-this-project-s-own-test-environment`
- Status: `done`
- Repository: `main`
- Steps: 68
- Finished: 2026-12-20T04:49:38+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The project's own e2e scenarios report their native progress lines while they run; the project adapter in the wrapper is the single translator of those reports into the internal structured events.
- For the release session gate each scenario execution, including its repeated-order replay, is reported with the same scenario identity so progress stays live during the replay.
- The project-specific e2e adapter is registered in the shared wrapper's adapter registry and is bound to this repository's declared e2e script names; no generic preset is added.
- tests/test_test_progress.py's adapter-name expectation was updated from the fallback adapter to the project e2e adapter to match the required reconfiguration; no test was removed or weakened.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 68
- Estimated input tokens (all calls): 11416060
- Provider input/output tokens: 14885435 / 90345
- Provider cache hit/miss tokens: 14674048 / 211387
- Estimated prompt at the end: 223746 tokens
- State: not needed

## Specification (`docs/program/specs/20261219004119_move-this-project-s-own-test-environment.md`)

# Task Spec: Move this project's own test environment onto the wrapper adapter

## Document Information

| Field | Value |
|-------|-------|
| Feature | Move this project's own test environment onto the wrapper adapter |
| Project | — |
| Task | `20261219004119_move-this-project-s-own-test-environment` |
| Plan | `20261218232316_daemon-api-contract-in-the-engine-and-re` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-19T00:41:19+00:00 |
| Source | Plan `20261218232316_daemon-api-contract-in-the-engine-and-re` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Forgel's own test environment is not yet connected to the shared test-running mechanism: its unit tests, quality assurance, release audit and declared end-to-end runs do not stream structured per-test progress to the liveness monitor.

**Outcome:** Forgel's own test environment has a project-specific translation for the shared test-running mechanism, and every stage that runs its tests and declared end-to-end runs uses that mechanism, so structured per-test progress reaches the liveness monitor in real time while existing tests and end-to-end behavior remain intact.

## Product Intent

Every test at every stage is run only through a single shared test-running mechanism with a structured internal progress format and a liveness monitor; this project adopts that mechanism for its own test environment.

## User Experience

The owner and the runtime see live per-test progress from Forgel's own tests, quality assurance, release audit and end-to-end runs in the liveness monitor; stalls and failures are visible while the run is in progress, while the test outcomes and scenarios themselves do not change.

## Roadmap

—

## Goals

- Deliver a project-specific translation for Forgel's own test environment on the shared test-running mechanism.
- Make task verification, quality assurance, release audit and declared end-to-end runs execute through that mechanism.
- Produce structured per-test progress for the liveness monitor while tests run.
- Preserve every existing test and declared end-to-end scenario and outcome.
- Respect the prohibition on automated tests that read documentation.

## Non-Goals

- Defining or changing the shared test-running mechanism, internal progress format, liveness monitor or shared process rule; those are delivered by earlier work.
- Adding reusable test-environment presets for other projects.
- Adding, removing, renaming or changing declared end-to-end scenarios or their expected outcomes.
- Changing product behavior outside the project's test execution path.
- Adding automated tests that read documentation files.
- Implementing the daemon API contract, removing the built-in Telegram bot, delivering the SDK, rewriting Forgel Code or creating the new Telegram bot.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-122: Binding end-to-end rules require every scenario to have a deterministic verifiable outcome and state to reset fully between scenarios or groups, with reset cost proportionate to the goal. | docs/program/decisions.md (D-122); owner message introducing the binding e2e rules. |
| — | D-123: Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | docs/program/decisions.md (D-123); owner messages on the rule prohibiting documentation tests. |

## Functional Requirements

- **FR-1**: R1 - The project's own test environment is connected to the shared test-running mechanism through a project-specific translation that converts native test progress into the internal structured progress format.
- **FR-2**: R2 - While tests run, structured progress events are produced in real time for each test start and each test finish; each event identifies the test, reports its status and duration, and is delivered to the liveness monitor before the run ends.
- **FR-3**: R3 - Human-readable progress is produced continuously as tests execute, in the same live run as the structured events and without accumulating the whole output first; both views reflect the same test execution.
- **FR-4**: R4 - A failing test produces a failed progress event and a failing result for the run while preserving failure detail; when tests stop producing progress, no new events appear so the liveness monitor can detect the stall.
- **FR-5**: R5 - Every test execution in this project - task verification, quality assurance, release audit and declared end-to-end runs - is started through the shared test-running mechanism, and no stage starts the project's raw test environment directly.
- **FR-6**: R6 - The shared test-running mechanism is the sole component that starts tests and passes progress to the liveness monitor; the project-specific translation only converts this project's test progress and starts no tests on its own.
- **FR-7**: R7 - No reusable preset for other projects is introduced; the project-specific translation is specific to this project's own test environment and does not depend on a pre-existing preset.
- **FR-8**: R8 - The project's declared end-to-end runs are reconfigured to execute through the shared test-running mechanism and its project-specific translation without changing their declared scenarios, expected outcomes, exit semantics or state-reset behavior.
- **FR-9**: R9 - All existing project tests and declared end-to-end scenarios remain present and unweakened, and no automated test that reads a documentation file is added.
- **FR-10**: R10 - When this project's tests run through their normal stages, structured progress reaches the liveness monitor in real time; a direct unwrapped test invocation is not a supported stage path.

## User Stories

- As the owner, I want Forgel's own tests, quality assurance, release audit and declared end-to-end runs to report structured per-test progress to the liveness monitor in real time, so I can see that work is progressing and detect stalls while it is happening.
- As the release auditor, I want the project's tests and declared end-to-end runs to go through one shared test-running mechanism without changing their scenarios or outcomes, so the evidence stays trustworthy and comparable.

## Acceptance Criteria

- **AC-1**: A1 - When the project's unit tests run through the shared test-running mechanism, the liveness monitor receives a structured start event and a structured finish event for every test, each identifying the test and giving its status and duration, and the events arrive during the run rather than only after it ends.
- **AC-2**: A2 - While an individual test is still running, human-readable progress for it has already appeared and the corresponding structured event is already available; no progress waits for the whole run to finish or for a full output buffer.
- **AC-3**: A3 - A deliberately failing test yields a failed event and a failing run outcome while its failure detail remains available, and a test that produces no progress leaves the liveness monitor without new events so the stall is detectable.
- **AC-4**: A4 - The project-specific translation works with the shared test-running mechanism for this project's test environment without a pre-existing preset and starts no test execution by itself.
- **AC-5**: A5 - Task verification, quality assurance, release audit and declared end-to-end runs all reach test execution through the shared test-running mechanism; no stage has a path that directly starts the project's raw test environment.
- **AC-6**: A6 - The shared test-running mechanism is the only component that starts tests and passes progress to the liveness monitor; the project-specific translation only translates the project's test progress and has no independent test-launch path.
- **AC-7**: A7 - The change adds no reusable preset for other projects and keeps the project-specific translation bound to this project's test environment.
- **AC-8**: A8 - Every declared end-to-end run keeps its declared scenarios, expected outcomes, exit semantics and state-reset behavior, and now emits structured per-test progress to the liveness monitor during the run through the shared test-running mechanism.
- **AC-9**: A9 - Every existing project test and declared end-to-end scenario remains present and unweakened, the existing suite still passes, and no automated test reads a documentation file.
- **AC-10**: A10 - A normal staged run of the project's own tests and declared end-to-end runs shows live structured progress reaching the liveness monitor, and no stage falls back to an unwrapped test invocation.

## Work Packages

### 1. Project translation and live per-test progress
- R1 - The project's own test environment is connected to the shared test-running mechanism through a project-specific translation that converts native test progress into the internal structured progress format.
- R2 - While tests run, structured progress events are produced in real time for each test start and each test finish; each event identifies the test, reports its status and duration, and is delivered to the liveness monitor before the run ends.
- R3 - Human-readable progress is produced continuously as tests execute, in the same live run as the structured events and without accumulating the whole output first; both views reflect the same test execution.
- R4 - A failing test produces a failed progress event and a failing result for the run while preserving failure detail; when tests stop producing progress, no new events appear so the liveness monitor can detect the stall.
- A1 - When the project's unit tests run through the shared test-running mechanism, the liveness monitor receives a structured start event and a structured finish event for every test, each identifying the test and giving its status and duration, and the events arrive during the run rather than only after it ends.
- A2 - While an individual test is still running, human-readable progress for it has already appeared and the corresponding structured event is already available; no progress waits for the whole run to finish or for a full output buffer.
- A3 - A deliberately failing test yields a failed event and a failing run outcome while its failure detail remains available, and a test that produces no progress leaves the liveness monitor without new events so the stall is detectable.
- A4 - The project-specific translation works with the shared test-running mechanism for this project's test environment without a pre-existing preset and starts no test execution by itself.

### 2. Single shared test-running path across all stages
- R5 - Every test execution in this project - task verification, quality assurance, release audit and declared end-to-end runs - is started through the shared test-running mechanism, and no stage starts the project's raw test environment directly.
- R6 - The shared test-running mechanism is the sole component that starts tests and passes progress to the liveness monitor; the project-specific translation only converts this project's test progress and starts no tests on its own.
- R7 - No reusable preset for other projects is introduced; the project-specific translation is specific to this project's own test environment and does not depend on a pre-existing preset.
- A5 - Task verification, quality assurance, release audit and declared end-to-end runs all reach test execution through the shared test-running mechanism; no stage has a path that directly starts the project's raw test environment.
- A6 - The shared test-running mechanism is the only component that starts tests and passes progress to the liveness monitor; the project-specific translation only translates the project's test progress and has no independent test-launch path.
- A7 - The change adds no reusable preset for other projects and keeps the project-specific translation bound to this project's test environment.

### 3. End-to-end reconfiguration and preservation
- R8 - The project's declared end-to-end runs are reconfigured to execute through the shared test-running mechanism and its project-specific translation without changing their declared scenarios, expected outcomes, exit semantics or state-reset behavior.
- R9 - All existing project tests and declared end-to-end scenarios remain present and unweakened, and no automated test that reads a documentation file is added.
- R10 - When this project's tests run through their normal stages, structured progress reaches the liveness monitor in real time; a direct unwrapped test invocation is not a supported stage path.
- A8 - Every declared end-to-end run keeps its declared scenarios, expected outcomes, exit semantics and state-reset behavior, and now emits structured per-test progress to the liveness monitor during the run through the shared test-running mechanism.
- A9 - Every existing project test and declared end-to-end scenario remains present and unweakened, the existing suite still passes, and no automated test reads a documentation file.
- A10 - A normal staged run of the project's own tests and declared end-to-end runs shows live structured progress reaching the liveness monitor, and no stage falls back to an unwrapped test invocation.

## End-to-end Scope

—

## Scope Boundaries

- A project-specific translation for Forgel's own test environment that converts its native test progress into the internal structured progress format.
- Real-time structured progress events for test start and finish, with test identity, status and duration, delivered to the liveness monitor while tests run.
- Human-readable progress output produced continuously during test execution rather than after buffering the whole run.
- Reconfiguration of task verification, quality assurance, release audit and declared end-to-end runs so that every test execution goes through the shared test-running mechanism and this project's translation.
- Preservation of all existing tests, declared end-to-end scenarios, expected outcomes, exit semantics and state-reset behavior.
- No reusable test-environment preset and no automated test that reads documentation.
- Defining or changing the shared test-running mechanism, internal progress format, liveness monitor or shared process rule; those are delivered by earlier work.
- Adding reusable test-environment presets for other projects.
- Adding, removing, renaming or changing declared end-to-end scenarios or their expected outcomes.
- Changing product behavior outside the project's test execution path.
- Adding automated tests that read documentation files.
- Implementing the daemon API contract, removing the built-in Telegram bot, delivering the SDK, rewriting Forgel Code or creating the new Telegram bot.

## Risks

- The shared test-running mechanism, progress format, liveness monitor and process rule are owned by earlier tasks; if their contract is missing or unstable, the project-specific translation cannot integrate cleanly.
- The underlying test environment can delay progress output until tests finish, causing false stall detection.
- Adding a shared layer around declared end-to-end runs can change ordering, timing or state reset; any such change would violate deterministic, isolated scenario outcomes.
- High test volume could delay or lose progress events, causing the liveness monitor to misjudge liveness.
- The project-specific translation could accidentally become a reusable preset or duplicate shared responsibility, violating the no-preset and single-mechanism decisions.
- Existing tests or end-to-end scenarios could be weakened while reconfiguring; preservation checks and the release audit must catch this.
- Documentation correctness must be established by review because no automated test may read documentation files.

## Open Questions

- None.

## Assumptions

- The shared test-running mechanism, internal structured progress format, liveness monitor and process rule are delivered before this task and expose a supported way for a project-specific translation to publish live progress.
- Forgel's own test environment in this task is the repository's unit-test suite and the project's declared end-to-end runs; no other test framework or repository is in scope.
- The shared test-running mechanism, not the project-specific translation, owns launching tests, collecting output and delivering progress to the liveness monitor; the translation converts this project's environment into the common format.
- Declared end-to-end runs and scenarios stay as they are; only the way they are executed and reported changes.
- The liveness monitor consumes structured progress while tests run and uses absence of progress to judge liveness.
- No pre-existing test-environment preset exists for this project and none is created for other projects.
- Documentation changes, if any, are judged by review, not by automated checks.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md
- environment.yaml

## Revision History

- 1.0.0 - Initial specification for moving Forgel's own test environment onto the shared test-running mechanism and its project translation.


## Summary

Connected Forgel's own test environments to the shared test wrapper through project-specific translations and made both views live per test.

- The project's unit-suite adapter now writes a readable progress line (`running <test>`, then `<status> <test> (<duration>)`) at each test start and finish and emits the matching structured start/finish events; the runner bypasses the standard runner's buffered stream text so readable progress is flushed immediately while a test is still running, and failure tracebacks remain in the output.
- Added a project-specific adapter for this repository's own end-to-end scenario scripts (`forgel-e2e`) that translates the native `FORGEL_SCENARIO_START` / `FORGEL_SCENARIO_FINISH` scenario reports into structured events with identity, status and duration; it runs the wrapped command unchanged and starts no test on its own. Commands invoking this project's e2e scripts are detected for this adapter.
- Added `tests/e2e/scenario_progress.py`, which prints readable scenario progress and the native reports, and wired every declared e2e driver (self-hosting, client, session, control, release session, client terminal) to report each scenario's start and outcome while it runs, including the release session's repeated-order replay. Declared scenarios, checks, exit codes and state-reset behaviour are unchanged.
- Switched the declared e2e and e2e_scenarios commands in `environment.yaml` from the fallback adapter to the project adapter and updated the matching documentation examples and the existing environment-switch assertion.
- Added `tests/test_project_test_environment.py` covering live readable and structured progress for unit tests and e2e scenarios, failing tests keeping failure detail, silent scenarios producing no new events, no tests started by the adapter alone, adapter detection, liveness-judgement delivery and the real scenario loops.

Tests run: `python3 -m unittest tests.test_project_test_environment tests.test_test_progress` (25 tests, pass); `tests.test_e2e`, `tests.test_environment`, `tests.test_release_selection_gate`, `tests.test_confined_replan_gate`, `tests.test_daemon_command_surface_gate`, `tests.test_client_terminal_gate`, `tests.test_client_terminal_decisions`, `tests.test_qa_env_command`, `tests.test_environment_env_prefix` (pass); compileall; and a smoke run of the declared `acceptance_e2e` scenario through the wrapper showing live scenario events and readable progress.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `environment.yaml`
- `src/forgel/test_wrapper.py`
- `tests/e2e/README.md`
- `tests/e2e/run_client_e2e.py`
- `tests/e2e/run_client_terminal_e2e.py`
- `tests/e2e/run_control_e2e.py`
- `tests/e2e/run_release_session_e2e.py`
- `tests/e2e/run_self_hosting_e2e.py`
- `tests/e2e/run_session_e2e.py`
- `tests/e2e/scenario_progress.py`
- `tests/test_project_test_environment.py`
- `tests/test_test_progress.py`

## Commands

- `["ls", "src/forgel"]` → exit 0
- `["git", "log", "--oneline", "-15"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["git", "show", "--stat", "d6a1572"]` → exit 0
- `["ls", "docs/program/agent"]` → exit 0
- `["ls", "tests/e2e"]` → exit 0
- `["wc", "-l", "docs/program/agent/20261219004119_move-this-project-s-own-test-environment.transcript.jsonl"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_test_progress.ProjectEnvironmentSwitchTest", "-v"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_project_test_environment", "-v"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_test_progress", "-v"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_e2e", "tests.test_environment", "-v"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_project_test_environment", "-v"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_release_selection_gate", "tests.test_confined_replan_gate", "tests.test_daemon_command_surface_gate", "tests.test_client_terminal_gate", "tests.test_client_terminal_decisions", "tests.test_qa_env_command", "tests.test_environment_env_prefix", "-v"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=acceptance_e2e", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project_test_environment"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project_test_environment", "tests.test_test_progress"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["git", "diff", "--", "src/forgel/test_wrapper.py"]` → exit 0
- `["git", "diff", "--", "tests/e2e/run_client_e2e.py", "tests/e2e/run_client_terminal_e2e.py", "tests/e2e/run_control_e2e.py", "tests/e2e/run_release_session_e2e.py", "tests/e2e/run_self_hosting_e2e.py", "tests/e2e/run_session_e2e.py", "tests/test_test_progress.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=acceptance_e2e", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project_test_environment", "tests.test_test_progress"]` → exit 0

## Final Test Output

```
.........................
----------------------------------------------------------------------
Ran 25 tests in 15.934s

OK

```

## Actions

- read_file: environment.yaml — Need the project's declared gates and test commands.
- read_file: Makefile — See how tests and e2e run.
- list_files — Locate the shared test wrapper mechanism.
- list_files — Locate test suite and e2e folder.
- search_files: test_wrapper @ . — Find the shared test-running mechanism and all its usages.
- bash: ls -la src/forgel | head -80; echo ---; ls tests | head -80; echo ---; ls tests/e2e 2>/dev/null — List source and test directories.
- run: ['ls', 'src/forgel'] — List the core module files.
- read_file: src/forgel/test_wrapper.py — Read the shared test-running mechanism to integrate the project adapter.
- run: ['git', 'log', '--oneline', '-15'] — See recent task commits to know what the earlier tasks delivered.
- run: ['git', 'status', '--short'] — See which files the previous attempt may have changed.
- read_file: tests/test_test_progress.py — Read existing tests of the shared test wrapper.
- read_file: docs/program/tasks/20261219004119_move-this-project-s-own-test-environment.json — Read the task record for prior attempt results and feedback.
- run: ['git', 'show', '--stat', 'd6a1572'] — See what the earlier shared-wrapper task changed.
- run: ['ls', 'docs/program/agent'] — Find reports belonging to this task.
- run: ['ls', 'tests/e2e'] — List declared end-to-end scripts.
- read_file: docs/program/specs/20261219004119_add-a-structured-test-progress-stream-on.md — Understand what the earlier task already covered.
- read_file: docs/program/agent/20261219004119_add-a-structured-test-progress-stream-on.review.md — Check the earlier task's review for context on the split.
- search_files: def run_|scenario|::|FORGEL_TEST_EVENT|print\( @ tests/e2e/run_control_e2e.py — See how an e2e script selects and reports scenarios.
- search_files: e2e_scenarios|e2e_manifest|scenario @ src/forgel/environment.py — See how declared e2e commands and scenarios are parsed.
- read_file: tests/e2e/run_control_e2e.py — Read the e2e harness entry to find its scenario loop.
- read_file: tests/e2e/run_control_e2e.py — Read the scenario dispatch and reporting of an e2e script.
- search_files: def main|scenario_selection|SCENARIOS|PASS|FAIL @ tests/e2e/run_release_session_e2e.py — Inspect scenario reporting in another e2e script.
- read_file: docs/liveness.md — Read documented liveness/progress contract.
- run: ['wc', '-l', 'docs/program/agent/20261219004119_move-this-project-s-own-test-environment.transcript.jsonl'] — Check the previous attempt transcript size.
- run: ['python3', '-m', 'unittest', 'tests.test_test_progress.ProjectEnvironmentSwitchTest', '-v'] — See current test state of the project environment switch tests.
- read_file: docs/program/agent/20261219004119_move-this-project-s-own-test-environment.transcript.jsonl — Read the previous attempt transcript to see its findings and stopping point.
- read_file: tests/e2e/gate_report.py — Read the shared e2e reporting helper.
- search_files: def main|def report|checks\b|PASS |FAIL  @ tests/e2e — Survey how every e2e script reports results.
- read_file: tests/e2e/run_release_session_e2e.py — Read release session scenario dispatch and reporting.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read terminal e2e scenario loop and reporting.
- search_files: def main|SCENARIO|PASS |FAIL |flush @ tests/e2e/run_self_hosting_e2e.py — See reporting in the self-hosting e2e script.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the terminal e2e scenario selection and reconfiguration.
- read_file: tests/e2e/run_release_session_e2e.py — Read the release session scenario runner loop.
- read_file: tests/e2e/run_self_hosting_e2e.py — Read the self-hosting e2e main and report function.
- search_files: FORGEL_E2E_SCENARIOS @ tests/e2e — See which e2e scripts support scenario selection.
- search_files: run_self_hosting_e2e|run_client_e2e|run_session_e2e|run_control_e2e|run_release_session_e2e|run_client_terminal_e2e @ tests — Find unit tests that exercise or assert the e2e scripts.
- search_files: overall|ADAPTER_|adapter_for|UnittestAdapter|ADAPTERS @ tests — Find tests depending on adapter names.
- read_file: tests/test_e2e.py — Read the e2e declaration test.
- read_file: tests/test_client_terminal_decisions.py — Check how a unit test rewrites the e2e command.
- read_file: tests/test_environment.py — Check environment tests touching e2e commands.
- search_files: FORGEL_E2E_SCENARIOS @ src — See how the engine selects e2e scenarios when running a command.
- read_file: tests/test_e2e.py — Check how e2e drivers are called and whether output is asserted.
- search_files: SCENARIO|run_scenario|print\(|report\( @ tests/e2e/run_session_e2e.py — Check the session e2e script structure.
- read_file: src/forgel/task_qa.py — See how declared e2e commands and selected scenarios are launched.
- search_files: def command_argv|def scenario_command|FORGEL_E2E_SCENARIOS|:: @ src/forgel — Find the helper that materializes a scenario selection into an e2e command.
- read_file: tests/e2e/run_self_hosting_e2e.py — Read the self-hosting e2e main.
- read_file: tests/e2e/run_client_e2e.py — Read the client e2e main.
- read_file: tests/e2e/run_session_e2e.py — Read the session e2e main.
- search_files: \.main\(\)|report\( @ tests — Check whether tests call the e2e mains directly.
- read_file: src/forgel/orchestrator.py — See how e2e and QA commands are wrapped before execution.
- read_file: src/forgel/sandbox.py — See how sandbox commands handle already-wrapped test commands.
- search_files: wrap_local|sandbox_argv|_run_program_e2e|_run_program_units @ src/forgel/release_train.py — See how the release audit runs unit and e2e commands.
- read_file: src/forgel/release_train.py — Read how the release audit runs program unit and e2e commands.
- read_file: src/forgel/task_qa.py — Read the QA local runner and its wrapping.
- search_files: _run_scenario|_run_scenarios|run_gate|scenario_selection @ tests — Check unit tests calling scenario drivers that will gain progress output.
- search_files: scenario_progress|SCENARIOS\b|SCENARIO_RUNNERS @ tests/e2e — Find where scenario lists are defined in all e2e drivers.
- read_file: tests/test_e2e.py — See how e2e drivers are imported by unit tests.
- read_file: tests/test_release_selection_gate.py — See imports used for e2e drivers in gate tests.
- read_file: tests/e2e/run_release_session_e2e.py — Check imports and path setup of the release session driver.
- read_file: tests/e2e/run_self_hosting_e2e.py — Check imports and path setup of the self-hosting driver.
- read_file: tests/e2e/run_client_terminal_e2e.py — Check imports and path setup of the terminal driver.
- read_file: tests/e2e/run_client_e2e.py — Check imports and path setup of the client e2e driver.
- read_file: tests/e2e/run_session_e2e.py — Check imports and path setup of the session e2e driver.
- search_files: result\.stderr|\.stderr,|assertIn\("FAILED"|"Ran \d|\.\.\. ok @ tests — Find unit tests that depend on unittest runner output text.
- search_files: --adapter|overall @ tests/e2e/README.md — Find documentation snippets naming the wrapper adapter.
- search_files: def run_command|stderr=subprocess|STDOUT @ src/forgel/watchdog.py — Confirm how wrapped command output is captured for the liveness judge.
- read_file: src/forgel/watchdog.py — Read how run_command captures output and test progress.
- edit_file: src/forgel/test_wrapper.py — Document the project-specific e2e adapter alongside the existing project adapter.
- edit_file: src/forgel/test_wrapper.py — Document the project-specific e2e adapter alongside the existing project adapter.
- edit_file: src/forgel/test_wrapper.py — Register the project-specific end-to-end adapter name.
- edit_file: src/forgel/test_wrapper.py — Emit human-readable per-test progress as tests start and finish, live and unbuffered.
- read_file: src/forgel/test_wrapper.py — Read the exact current runner source before replacing it.
- edit_file: src/forgel/test_wrapper.py — Make the unit-test runner report human-readable start and finish lines as each test runs.
- read_file: src/forgel/test_wrapper.py — Read the adapter registry region to add the project e2e adapter.
- read_file: src/forgel/test_wrapper.py — Read the OverallAdapter block for an exact insertion point.
- edit_file: src/forgel/test_wrapper.py — Add the project's end-to-end scenario translation to the wrapper adapter registry and detection.
- edit_file: src/forgel/test_wrapper.py — Describe the human-readable progress the project's unit-test adapter now emits.
- write_file: tests/e2e/scenario_progress.py — Add the native scenario progress reporting used by this project's end-to-end scripts.
- edit_file: src/forgel/test_wrapper.py — Describe the human-readable progress the project's unit-test adapter now emits.
- edit_file: tests/e2e/run_control_e2e.py — Make the sibling scenario progress module importable when the driver is loaded in-process.
- edit_file: tests/e2e/run_control_e2e.py — Import the native scenario progress reporting helper.
- edit_file: tests/e2e/run_control_e2e.py — Report each declared control scenario's start and outcome as it runs.
- read_file: tests/e2e/run_release_session_e2e.py — Find the end of the release session driver imports.
- edit_file: tests/e2e/run_release_session_e2e.py — Make the sibling scenario progress module importable in-process.
- edit_file: tests/e2e/run_release_session_e2e.py — Import the native scenario progress reporting helper.
- edit_file: tests/e2e/run_release_session_e2e.py — Report each release session scenario's start and outcome as it runs, including its repeated-order check.
- search_files: gate_report|^import |^from  @ tests/e2e/run_client_terminal_e2e.py — Find the import section of the terminal driver.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the terminal driver imports around its sibling module import.
- edit_file: tests/e2e/run_client_terminal_e2e.py — Import the native scenario progress reporting helper.
- edit_file: tests/e2e/run_client_terminal_e2e.py — Report each terminal scenario's start before its state reset and execution.
- edit_file: tests/e2e/run_client_terminal_e2e.py — Report each terminal scenario's outcome and duration when it ends.
- edit_file: tests/e2e/run_self_hosting_e2e.py — Make the sibling scenario progress module importable in-process.
- edit_file: tests/e2e/run_self_hosting_e2e.py — Import the native scenario progress reporting helper.
- edit_file: tests/e2e/run_self_hosting_e2e.py — Report the self-hosting gate's start and outcome while it runs.
- edit_file: tests/e2e/run_client_e2e.py — Make the sibling scenario progress module importable in-process.
- edit_file: tests/e2e/run_client_e2e.py — Import the native scenario progress reporting helper.
- edit_file: tests/e2e/run_client_e2e.py — Report the client gate's start and outcome while it runs.
- edit_file: tests/e2e/run_session_e2e.py — Make the sibling scenario progress module importable in-process.
- edit_file: tests/e2e/run_session_e2e.py — Import the native scenario progress reporting helper.
- edit_file: tests/e2e/run_session_e2e.py — Report both session transports' start and outcome while they run.
- edit_file: environment.yaml — Route the declared end-to-end runs through the project's own scenario adapter.
- read_file: environment.yaml — Verify the declared e2e commands carry the project adapter name.
- edit_file: tests/test_test_progress.py — Keep the environment switch test asserting the declared e2e runs use the project's own translation.
- read_file: tests/e2e/README.md — Read the documented e2e invocations before updating the adapter name.
- read_file: tests/e2e/README.md — Read more documented e2e invocations.
- read_file: tests/e2e/README.md — Read the release session gate invocation in docs.
- read_file: tests/e2e/README.md — Read the terminal gate invocation in docs.
- run: ['python3', '-c', "from pathlib import Path; p=Path('tests/e2e/README.md'); t=p.read_text(); print(t.count('--adapter overall'), t.count('run_control_e2e.py'), t.count('forgel.test_wrapper'))"] — Count the exact documented wrapper occurrences before editing.
- edit_file: tests/e2e/README.md — Update the documented self-hosting gate invocation to the project adapter.
- edit_file: tests/e2e/README.md — Update the documented client gate invocation to the project adapter.
- edit_file: tests/e2e/README.md — Update the documented session gate invocation to the project adapter.
- edit_file: tests/e2e/README.md — Update the documented release session gate invocation to the project adapter.
- edit_file: tests/e2e/README.md — Update the documented terminal gate invocation to the project adapter.
- write_file: tests/test_project_test_environment.py — Add tests for the project's unit and end-to-end progress translation.
- edit_file: tests/test_project_test_environment.py — Import the helpers the scenario-loop tests need.
- edit_file: tests/test_project_test_environment.py — Make the end-to-end drivers importable in-process.
- edit_file: tests/test_project_test_environment.py — Give the silent window enough margin under slow machines.
- edit_file: tests/test_project_test_environment.py — Verify the real scenario loop reports each scenario and its replay.
- edit_file: tests/test_project_test_environment.py — Assert the patched scenarios' judged checks all passed.
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_project_test_environment', '-v'] — Run the new tests for the project test environment translation.
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_test_progress', '-v'] — Run the earlier wrapper tests to confirm no regression.
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_e2e', 'tests.test_environment', '-v'] — Run the e2e declaration and environment tests affected by the adapter switch.
- search_files: adapter overall|overall adapter|ADAPTER_OVERALL @ . — Find stale references to the previous fallback adapter for the project e2e runs.
- search_files: run_control_e2e.py|run_self_hosting_e2e.py|run_session_e2e.py @ docs — Check documentation references to the project e2e commands for accuracy.
- search_files: def run\(|collected|checks\.extend|checks\.append @ tests/e2e/run_session_e2e.py — Verify the session driver appends its checks to the passed list during each run.
- read_file: tests/e2e/run_session_e2e.py — Read the session run function signature and its reported checks handling.
- read_file: tests/e2e/run_session_e2e.py — Read how the session run records its judged checks.
- read_file: tests/e2e/run_session_e2e.py — Read the end of the session run and its collected checks.
- edit_file: tests/test_project_test_environment.py — Close the child pipe after the unit-suite progress test.
- edit_file: tests/test_project_test_environment.py — Close the child pipe after the e2e scenario progress test.
- edit_file: tests/test_project_test_environment.py — Close the child pipe after the silent-scenario test.
- edit_file: tests/test_project_test_environment.py — Provide one place to close the captured child pipe.
- edit_file: tests/test_project_test_environment.py — Reuse the child pipe cleanup in the e2e translation tests.
- edit_file: tests/test_project_test_environment.py — Prove the project's e2e scenario progress reaches the liveness judgement during the run.
- read_file: tests/test_project_test_environment.py — Read the unit progress test tail for a unique close insertion.
- read_file: tests/test_project_test_environment.py — Read the remaining lines of the unit progress test.
- edit_file: tests/test_project_test_environment.py — Close the unit-suite child pipe after the run.
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_project_test_environment', '-v'] — Run the complete project environment test module after adding the liveness test.
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_release_selection_gate', 'tests.test_confined_replan_gate', 'tests.test_daemon_command_surface_gate', 'tests.test_client_terminal_gate', 'tests.test_client_terminal_decisions', 'tests.test_qa_env_command', 'tests.test_environment_env_prefix', '-v'] — Run the gate and environment tests touching the modified e2e drivers.
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Check that the changed sources and tests compile.
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=acceptance_e2e', 'python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_control_e2e.py'] — Smoke-run one real declared e2e scenario through the project adapter.
- run: ['python3', '-m', 'unittest', 'tests.test_project_test_environment'] — Confirm the new test module runs with the repository's plain test command.
- run: ['python3', '-m', 'unittest', 'tests.test_project_test_environment', 'tests.test_test_progress'] — Run the exact test command reported for this task.
- run: ['git', 'diff', '--stat'] — Review the size and files of the change.
- run: ['git', 'diff', '--', 'src/forgel/test_wrapper.py'] — Review the wrapper changes for correctness.
- run: ['git', 'diff', '--', 'tests/e2e/run_client_e2e.py', 'tests/e2e/run_client_terminal_e2e.py', 'tests/e2e/run_control_e2e.py', 'tests/e2e/run_release_session_e2e.py', 'tests/e2e/run_self_hosting_e2e.py', 'tests/e2e/run_session_e2e.py', 'tests/test_test_progress.py'] — Review the e2e driver instrumentation and the updated test assertion.
- run: ['env', 'FORGEL_E2E_SCENARIOS=acceptance_e2e', 'python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_control_e2e.py'] — Verify the engine-styled scenario selection command streams scenario progress.
