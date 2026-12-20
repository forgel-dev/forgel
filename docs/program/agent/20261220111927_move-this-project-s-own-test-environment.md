# Agent Run: Move this project's own test environment onto the wrapper adapter

- Task: `20261220111927_move-this-project-s-own-test-environment`
- Status: `done`
- Repository: `main`
- Steps: 127
- Finished: 2026-12-20T14:23:05+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The daemon command surface scenario supplies the engine's runtime dependencies from a local wheel directory using the existing test package-index helper, keeping the scenario deterministic and offline without changing its checks or the declared scenario set.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 127
- Estimated input tokens (all calls): 22382853
- Provider input/output tokens: 25909634 / 139147
- Provider cache hit/miss tokens: 25159936 / 749698
- Estimated prompt at the end: 235458 tokens
- State: not needed

## Specification (`docs/program/specs/20261220111927_move-this-project-s-own-test-environment.md`)

# Task Spec: Move this project's own test environment onto the wrapper adapter

## Document Information

| Field | Value |
|-------|-------|
| Feature | Move this project's own test environment onto the wrapper adapter |
| Project | — |
| Task | `20261220111927_move-this-project-s-own-test-environment` |
| Plan | `20261220104242_daemon-api-contract-in-the-engine-and-re` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-20T11:34:57+00:00 |
| Source | Plan `20261220104242_daemon-api-contract-in-the-engine-and-re` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The project's own test environments — its unit suite and its declared end-to-end scenario runs — predate the single test-progress wrapper and do not report through it. A run therefore exposes its result only as a finished summary: nothing about an individual test or scenario is visible while it runs, and the runtime's watchdog cannot follow the run as it happens. The wrapper and its structured progress contract exist; what is missing is that this project's own test environments are actually brought onto them, at both the unit and the declared end-to-end level.

**Outcome:** The project's own unit suite and every declared end-to-end run report through the single test-progress wrapper using an adapter for their environment. Each test and each named scenario announces itself as it starts and reports its outcome and duration as it finishes, while the run is still in progress, alongside a readable line in the same run output; the run closes with a summary that agrees with those reports. Live progress taken from a run that is still going reflects the tests and scenarios already completed, so the watchdog follows progress as it happens instead of waiting for the end. Each environment's reports come from its own adapter, every invocation of these environments goes through the single wrapper, and no test, scenario or assertion is removed, skipped or loosened by the move.

## Product Intent

Forgel needs one uniform way to observe test execution at every stage: tests at any stage run through a single wrapper that streams structured progress in real time to the watchdog instead of accumulating buffered output. This task delivers that for Forgel's own repository: the project's test environments are brought onto the wrapper by their own adapters and the project's own test environment is reconfigured to use them.

## User Experience

A developer or the owner running the project's tests sees each test and each named end-to-end scenario named as it starts and reported with its outcome and duration as it finishes, in the same run output, instead of waiting for a final block of results. The runtime's watchdog, following the same run while it proceeds, can tell that the run is advancing rather than stalled, and the closing summary of the run matches the individual reports. Nothing that was tested before stops being tested, and no test or scenario is skipped to make the move easier.

## Roadmap

—

## Goals

- The project's own unit suite and every declared end-to-end run report through the single test-progress wrapper's adapter for their environment.
- Individual tests and named scenarios announce their start and their finish with outcome and duration as they happen, so progress is visible during the run and reaches the watchdog as it is produced.
- The closing summary of every wrapped run agrees with its individual reports, and failures stay visible on both.
- The declared runs, their named scenarios and the unit suite keep their full coverage, and every invocation of these environments goes through the single wrapper.

## Non-Goals

- Changing the wrapper's progress contract, its event shape or the way the watchdog consumes progress; that belongs to the preceding work in this release and is treated here as fixed.
- Offering ready-made adapters or presets for test environments other than this project's own; a missing environment is adapted when it is needed, never shipped as a preset.
- Altering the set of declared end-to-end runs, their named scenarios, their deterministic outcomes or their state-reset isolation.
- Changing product behaviour of the engine, its client-facing protocol or any deployment surface.
- Removing, skipping, loosening or rewriting existing tests or scenarios to make progress reporting easier.
- Adding any automated check that reads documentation text; documentation correctness is established by review of the text.
- Introducing hard limits, repeat counters or backoffs that interrupt the development loop.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-129: any test at any stage — inside a task, in quality checks, in audit or in end-to-end verification — runs only through one internal test-progress wrapper that emits structured real-time progress events suitable for the watchdog. | Owner message, replan request item 1 |
| — | D-130: test environment setup rule — the first step is an adapter for the wrapper; tests stream progress in real time without buffered accumulation and are converted into the internal format simultaneously; no presets, and a missing test environment is created in the required form. | Owner message, replan request item 2 |
| — | D-131: a single wrapper invokes any tests at any stage, and the project's own test environment is reconfigured to an adapter for it. | Owner message, replan request items 3 and 4 |
| — | D-122: every exercised end-to-end scenario has a deterministic, reliably verifiable outcome, and state is fully reset between scenarios or related groups with a reset cost proportionate to the goal. | Earlier owner message introducing the binding end-to-end rules |
| — | D-123: automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | Earlier owner messages on the rule prohibiting documentation tests |
| — | D-019 and D-020: end-to-end verification must be a real run of the real product, and verification on stubs or simulated input does not count. | Owner messages, 2026-12-02 |

## Functional Requirements

- **FR-1**: R1 — The project's own unit test suite runs through the single test-progress wrapper using an adapter written for that environment and reports through it as the suite proceeds, not only once the whole run has ended.
- **FR-2**: R2 — For every unit test that runs, the run produces a progress report at the moment the test starts, naming the test and its running status, and a report at the moment it finishes, naming the test, its outcome status and its duration; both are produced as they happen.
- **FR-3**: R3 — Readable progress accompanies the structured reports in the same run output: a human-readable line naming each test and its outcome is produced as the test starts and as it finishes, so a reader follows the suite test by test.
- **FR-4**: R4 — The run ends with a closing summary whose outcome and counts agree with the individual reports for tests that passed, failed and were skipped.
- **FR-5**: R5 — Every declared end-to-end run reports through the project's adapter for that environment, so each named scenario the run exercises produces a start report and a finish report carrying the scenario's identity, its outcome and its duration while the run is still in progress.
- **FR-6**: R6 — A declared end-to-end run closes with a summary that agrees with its per-scenario reports, and a scenario that fails is reported as failed and makes that run's overall outcome failing.
- **FR-7**: R7 — The set of declared end-to-end runs and the named scenarios inside them is unchanged by this move: the same runs and the same named scenarios are declared and exercised, none is removed, skipped or weakened, and each declared run still reaches its declared outcome.
- **FR-8**: R8 — Output collected while a wrapped run is still going carries the progress reports as they were produced, so live progress derived from it lists the tests or scenarios already started and finished before the run has ended, and shows the run as finished only after its closing summary appears.
- **FR-9**: R9 — A liveness judgement following a wrapped test run sees its ongoing progress reports, so a run that keeps producing progress is distinguished from one that has produced none, and no progress report is held back until the end of the run.
- **FR-10**: R10 — The project's unit suite and every declared end-to-end run are started only through the single test-progress wrapper, each environment through its own adapter, and no stage, gate or scenario of the project invokes these test environments outside it.
- **FR-11**: R11 — No existing test or scenario is deleted, skipped, loosened or replaced by a weaker check as part of this move; coverage of the unit suite and of the declared scenarios is not reduced, and no hard limit or repeat counter that interrupts the development loop is introduced.

## User Stories

- As the owner, I want every test and every declared scenario to announce itself as it runs, so that a long suite shows progress instead of staying silent until the end.
- As the runtime's watchdog, I want test progress to reach me as it is produced, so that I can tell a run that is still advancing from one that has stopped producing anything.
- As a developer, I want the project's own tests to report through the same wrapper the process uses, so that what I see locally matches what the runtime observes.

## Acceptance Criteria

- **AC-1**: AC-1 — A run of the project's unit suite through the wrapper produces, for every test it executes, a start report and a finish report naming the test, the outcome and the duration; the set of tests reported as finished equals the set the run actually executed, and the executed set is not smaller than before the move.
- **AC-2**: AC-2 — Those reports are present in the output collected while the suite is still executing, showing tests started and finished before the suite ended; the run does not rely on a closing summary alone.
- **AC-3**: AC-3 — The closing summary agrees with the individual reports in counts of passed, failed and skipped tests, and human-readable lines announcing each test's start and finish appear in the same run output next to the structured reports.
- **AC-4**: AC-4 — Each declared end-to-end run produces a start report and a finish report for every named scenario it exercises, naming the scenario with its outcome and duration, while that run is still in progress.
- **AC-5**: AC-5 — Each declared end-to-end run closes with a summary consistent with its per-scenario reports, and a scenario that fails is reported as failed and makes that run's outcome failing, observed without altering the declared runs.
- **AC-6**: AC-6 — The declared end-to-end runs and their named scenarios are exactly the set declared before this move, and every declared run completes with all of its named scenarios passing.
- **AC-7**: AC-7 — Live progress derived from the output collected while a wrapped run is still going lists the tests or scenarios already started and finished when no closing summary is present yet, and reports the run as finished only once the summary is present.
- **AC-8**: AC-8 — A liveness check over a wrapped run that keeps reporting progress does not treat the run as silent, and progress reports appear in the collected run output before the run completes rather than at its end.
- **AC-9**: AC-9 — Review of how this project starts its tests shows that the unit suite and every declared end-to-end run are started only through the single test-progress wrapper, each environment reporting through its own adapter.
- **AC-10**: AC-10 — No test or scenario was removed, skipped or loosened by the move: the unit suite executes at least as many tests as before, the declared scenario set is unchanged, and the change introduces no hard limit or repeat counter that interrupts the development loop.

## Work Packages

### 1. Unit suite streams per-test progress
- R1 — The project's own unit test suite runs through the single test-progress wrapper using an adapter written for that environment and reports through it as the suite proceeds, not only once the whole run has ended.
- R2 — For every unit test that runs, the run produces a progress report at the moment the test starts, naming the test and its running status, and a report at the moment it finishes, naming the test, its outcome status and its duration; both are produced as they happen.
- R3 — Readable progress accompanies the structured reports in the same run output: a human-readable line naming each test and its outcome is produced as the test starts and as it finishes, so a reader follows the suite test by test.
- R4 — The run ends with a closing summary whose outcome and counts agree with the individual reports for tests that passed, failed and were skipped.
- AC-1 — A run of the project's unit suite through the wrapper produces, for every test it executes, a start report and a finish report naming the test, the outcome and the duration; the set of tests reported as finished equals the set the run actually executed, and the executed set is not smaller than before the move.
- AC-2 — Those reports are present in the output collected while the suite is still executing, showing tests started and finished before the suite ended; the run does not rely on a closing summary alone.
- AC-3 — The closing summary agrees with the individual reports in counts of passed, failed and skipped tests, and human-readable lines announcing each test's start and finish appear in the same run output next to the structured reports.

### 2. Declared end-to-end runs stream per-scenario progress
- R5 — Every declared end-to-end run reports through the project's adapter for that environment, so each named scenario the run exercises produces a start report and a finish report carrying the scenario's identity, its outcome and its duration while the run is still in progress.
- R6 — A declared end-to-end run closes with a summary that agrees with its per-scenario reports, and a scenario that fails is reported as failed and makes that run's overall outcome failing.
- R7 — The set of declared end-to-end runs and the named scenarios inside them is unchanged by this move: the same runs and the same named scenarios are declared and exercised, none is removed, skipped or weakened, and each declared run still reaches its declared outcome.
- AC-4 — Each declared end-to-end run produces a start report and a finish report for every named scenario it exercises, naming the scenario with its outcome and duration, while that run is still in progress.
- AC-5 — Each declared end-to-end run closes with a summary consistent with its per-scenario reports, and a scenario that fails is reported as failed and makes that run's outcome failing, observed without altering the declared runs.
- AC-6 — The declared end-to-end runs and their named scenarios are exactly the set declared before this move, and every declared run completes with all of its named scenarios passing.

### 3. Live progress reaches the watchdog during the run
- R8 — Output collected while a wrapped run is still going carries the progress reports as they were produced, so live progress derived from it lists the tests or scenarios already started and finished before the run has ended, and shows the run as finished only after its closing summary appears.
- R9 — A liveness judgement following a wrapped test run sees its ongoing progress reports, so a run that keeps producing progress is distinguished from one that has produced none, and no progress report is held back until the end of the run.
- AC-7 — Live progress derived from the output collected while a wrapped run is still going lists the tests or scenarios already started and finished when no closing summary is present yet, and reports the run as finished only once the summary is present.
- AC-8 — A liveness check over a wrapped run that keeps reporting progress does not treat the run as silent, and progress reports appear in the collected run output before the run completes rather than at its end.

### 4. One wrapper path with coverage preserved
- R10 — The project's unit suite and every declared end-to-end run are started only through the single test-progress wrapper, each environment through its own adapter, and no stage, gate or scenario of the project invokes these test environments outside it.
- R11 — No existing test or scenario is deleted, skipped, loosened or replaced by a weaker check as part of this move; coverage of the unit suite and of the declared scenarios is not reduced, and no hard limit or repeat counter that interrupts the development loop is introduced.
- AC-9 — Review of how this project starts its tests shows that the unit suite and every declared end-to-end run are started only through the single test-progress wrapper, each environment reporting through its own adapter.
- AC-10 — No test or scenario was removed, skipped or loosened by the move: the unit suite executes at least as many tests as before, the declared scenario set is unchanged, and the change introduces no hard limit or repeat counter that interrupts the development loop.

## End-to-end Scope

—

## Scope Boundaries

- Bringing the project's own unit test suite onto the single test-progress wrapper through an adapter for that environment, with per-test start and finish progress reported as it happens.
- Bringing the project's declared end-to-end scenario runs onto the same wrapper through an adapter for that environment, with per-scenario start and finish progress reported as it happens, including runs that select named scenarios.
- Making the per-test and per-scenario progress visible in the output captured during a run so that live progress and the watchdog observe it while the run is still going, not only after it finishes.
- Closing summary of every wrapped run consistent with its individual progress reports, with failing outcomes reflected on the individual report and on the run.
- Keeping the declared end-to-end runs, their named scenarios and the unit suite unchanged in coverage, and routing every invocation of these environments through the single wrapper.
- Changing the wrapper's progress contract, its event shape or the way the watchdog consumes progress; that belongs to the preceding work in this release and is treated here as fixed.
- Offering ready-made adapters or presets for test environments other than this project's own; a missing environment is adapted when it is needed, never shipped as a preset.
- Altering the set of declared end-to-end runs, their named scenarios, their deterministic outcomes or their state-reset isolation.
- Changing product behaviour of the engine, its client-facing protocol or any deployment surface.
- Removing, skipping, loosening or rewriting existing tests or scenarios to make progress reporting easier.
- Adding any automated check that reads documentation text; documentation correctness is established by review of the text.
- Introducing hard limits, repeat counters or backoffs that interrupt the development loop.

## Risks

- The move is cross-cutting: it touches the unit suite and every declared end-to-end run at once, so an incomplete migration can leave one environment reporting only a closing summary while the others stream progress.
- Streaming per-test and per-scenario progress without buffering may require the environments to emit progress incrementally, and a very large suite can produce a large volume of output that the runtime must handle without losing the closing summary.
- The declared end-to-end runs include slow real-terminal scenarios; adding progress reporting must not introduce non-determinism into scenarios that must keep deterministic outcomes.
- The change overlaps with the test-progress wrapper work in the same release; if how the wrapper selects an adapter or shapes its events is still settling, this project's own adaptation may need to be aligned with it.
- Reporting through the adapter must preserve failure visibility: a failure reported only in the closing summary would defeat the purpose for the watchdog.
- Bringing the environments onto the wrapper may tempt a narrower scenario selection or a skipped slow suite to keep runs short; the declared coverage must stay exactly as before.

## Open Questions

- None.

## Assumptions

- The single test-progress wrapper and its structured progress contract, including the rule that each test environment is brought onto it by its own adapter, already exist from the earlier work of this release; this task consumes that contract rather than defining it.
- The project's unit environment is its existing unit test suite and its end-to-end environment is its declared scenario runs, which already support exercising a chosen subset of named scenarios.
- Progress reports appear in the same run output that the runtime captures, which is also what live progress and the liveness judgement read, so no separate channel is required.
- The readable progress lines and the structured reports come from one and the same execution of the run, not from two runs.
- An adapter for this project's environments is the single place where an environment's own reporting is translated into the wrapper's progress reports.

## Related Documents

- AGENTS.md
- FORGEL.md
- PLAN.md

## Revision History

- 1.0.0 — initial specification: move the project's own unit suite and declared end-to-end scenario runs onto the single test-progress wrapper's adapter, reporting per test and per scenario as they run.
- 1.0.1 — clarified that per-scenario progress is reported as it happens in declared end-to-end runs and that live progress reaching the watchdog during the run is a required outcome, not only a closing summary.
- 1.0.2 — stated the end-to-end verification scope explicitly, naming the declared runs and the named scenarios this task touches, so the verification scope matches the per-scenario progress requirement and the acceptance criteria.
- 1.0.3 — grouped requirements and acceptance into four cohesive work packages of at most four acceptance criteria each, gave each package a title, and restated requirements, acceptance, constraints, goals, stories, risks, open questions and assumptions as observable behaviour only.


## Summary

Fixed the failing daemon command surface scenario and verified the declared release-session end-to-end run and the task tests through the wrapper.

Changes:
- Imported the `tail` diagnostic helper from `gate_report` in `tests/e2e/run_release_session_e2e.py` so installer failure paths raise their real diagnostic instead of `NameError`.
- Made the daemon command surface scenario deterministic and offline: it now serves the engine's runtime dependencies from the local wheel directory of the existing test package-index helper (`tests.install_channel.DistributionChannel`) and pins `PIP_NO_INDEX`, `PIP_FIND_LINKS` and `PIP_CONFIG_FILE`, while filtering host `PIP_*` variables. This removes the intermittent PyPI dependency that caused the first run to fail and the repeated run to pass.
- Added regression tests in `tests/test_project_test_environment.py` covering the offline dependency environment and the installer failure diagnostic.

Verification:
- Ran `daemon_command_surface` through the wrapper in both first and repeated order: passed in 29.56s and 28.82s with matching signatures.
- Ran the full declared release-session end-to-end command through the wrapper: green, 41 passed / 0 failed, including `daemon_command_surface` on both orders.
- Ran the task test command through the wrapper: 38 passed, 0 failed.; escalated unrelated changes for the planner: tests/e2e/run_release_session_e2e.py, tests/test_project_test_environment.py

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `src/forgel/test_wrapper.py`
- `tests/test_project_test_environment.py`

## Commands

- `["wc", "-l", "docs/program/agent/20261220111927_move-this-project-s-own-test-environment.transcript.jsonl"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project_test_environment", "tests.test_test_progress", "-v"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["ls", "docs/program/agent"]` → exit 0
- `["ls", "-la", "docs/program"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project_test_environment", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_test_progress", "-v"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=acceptance_e2e", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python", "tests/e2e/run_control_e2e.py"]` → exit 127
- `["env", "FORGEL_E2E_SCENARIOS=acceptance_e2e", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project_test_environment", "-v"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=acceptance_e2e", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project_test_environment", "tests.test_test_progress", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project_test_environment", "tests.test_test_progress"]` → exit 0
- `["python3", "-m", "compileall", "-q", "src/forgel/test_wrapper.py", "tests/test_project_test_environment.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project_test_environment", "tests.test_test_progress"]` → exit 0
- `["grep", "-rn", "-E", "forgel\\.test_wrapper|python3? -m unittest|unittest discover|pytest|run_blog_e2e", "--exclude-dir=.git", "--exclude-dir=docs", "--exclude-dir=__pycache__", "--exclude-dir=.pytest_cache", "."]` → exit 0
- `["grep", "-rn", "-E", "forgel\\.test_wrapper|python3? -m unittest|unittest discover", "Makefile", "program.yaml", "environment.yaml", "tests/e2e", "src/forgel", "--exclude-dir=__pycache__"]` → exit 0
- `["ls", "tests/e2e"]` → exit 0
- `["grep", "-rn", "scenario_progress", "tests/e2e"]` → exit 0
- `["ls", "sandbox_tests"]` → exit 0
- `["grep", "-rn", "-E", "scenario-test|e2e-blog|sandbox_tests|Makefile", "tests", "src/forgel"]` → exit 0
- `["grep", "-rn", "-E", "wrap_command|wrap_local|sandbox_argv|is_test_command|is_wrapped", "src/forgel"]` → exit 0
- `["grep", "-rn", "-E", "e2e|test", "src/forgel/environment.py"]` → exit 0
- `["grep", "-rn", "test_wrapper", "src/forgel"]` → exit 0
- `["grep", "-rn", "-E", "\"order\"|order field|seq|event shape|test_start|summary", "docs/program/specs/20261220111927_add-the-structured-test-progress-stream-.md", "docs/program/agent/20261220111927_add-the-structured-test-progress-stream-.review.md"]` → exit 0
- `["ls", "docs/program/agent"]` → exit 0
- `["grep", "-n", "\"order\"", "docs/program/agent/20261220111927_move-this-project-s-own-test-environment.transcript.jsonl"]` → exit 1
- `["grep", "-rn", "-E", "ForgelAdapter|UnittestAdapter|ForgelE2EAdapter|FORGEL_ADAPTER", "--exclude-dir=__pycache__", "--exclude-dir=.forgel", "--exclude-dir=docs", "."]` → exit 0
- `["grep", "-n", "ProjectEnvironmentSwitchTest\\|scripts\\|e2e_scenarios", "tests/test_project_test_environment.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project_test_environment", "tests.test_test_progress", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_project_test_environment", "tests.test_test_progress"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=acceptance_e2e", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["python3", "-m", "compileall", "-q", "src/forgel/test_wrapper.py", "tests/test_project_test_environment.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project_test_environment", "tests.test_test_progress"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project_test_environment", "tests.test_test_progress"]` → exit 0
- `["wc", "-l", "src/forgel/test_wrapper.py", "tests/test_project_test_environment.py", "tests/e2e/run_release_session_e2e.py"]` → exit 2
- `["ls", "docs/program/agent"]` → exit 0
- `["python3", "-c", "import importlib.util; print(importlib.util.find_spec('cryptography')); print(importlib.util.find_spec('tiktoken'))"]` → exit 0
- `["python3", "-m", "pip", "--version"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project_test_environment", "tests.test_test_progress"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_command_surface_gate"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=daemon_command_surface", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "unittest", "--", "python3", "-m", "unittest", "tests.test_project_test_environment", "tests.test_test_progress"]` → exit 0
- `["python3", "-m", "compileall", "-q", "src/forgel/test_wrapper.py", "tests/test_project_test_environment.py", "tests/e2e/run_release_session_e2e.py"]` → exit 2
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_project_test_environment", "tests.test_test_progress"]` → exit 0

## Final Test Output

```
running tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run", "type": "test_start"}
passed tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000442, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child", "type": "test_start"}
running tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child
passed tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child (0.059s)
running tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter
FORGEL_TEST_EVENT {"duration": 0.059226, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.9e-05, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic", "type": "test_start"}
passed tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter (0.000s)
running tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic
passed tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic (0.062s)
FORGEL_TEST_EVENT {"duration": 0.061994, "status": "passed", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network", "type": "test_start"}
running tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network
passed tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007989, "status": "passed", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter", "type": "test_start"}
running tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter
passed tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002312, "status": "passed", "test": "tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper (0.506s)
FORGEL_TEST_EVENT {"duration": 0.505884, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper (1.264s)
FORGEL_TEST_EVENT {"duration": 1.264018, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation (0.000s)
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end
FORGEL_TEST_EVENT {"duration": 0.000431, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end (1.906s)
FORGEL_TEST_EVENT {"duration": 1.905985, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_finish"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated (0.132s)
FORGEL_TEST_EVENT {"duration": 0.131947, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none (1.687s)
FORGEL_TEST_EVENT {"duration": 1.687147, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events (0.933s)
FORGEL_TEST_EVENT {"duration": 0.932977, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015051, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000364, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own (0.135s)
FORGEL_TEST_EVENT {"duration": 0.13468, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own", "type": "test_finish"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail", "type": "test_start"}
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail (0.189s)
FORGEL_TEST_EVENT {"duration": 0.189224, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail", "type": "test_finish"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress", "type": "test_start"}
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress (0.977s)
FORGEL_TEST_EVENT {"duration": 0.97741, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner (0.253s)
FORGEL_TEST_EVENT {"duration": 0.252785, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary (1.030s)
FORGEL_TEST_EVENT {"duration": 1.029788, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result (0.199s)
FORGEL_TEST_EVENT {"duration": 0.198538, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule", "type": "test_start"}
running tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule
passed tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003172, "status": "passed", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role", "type": "test_start"}
running tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role
passed tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role (0.011s)
running tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example
FORGEL_TEST_EVENT {"duration": 0.010989, "status": "passed", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.7e-05, "status": "passed", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests", "type": "test_start"}
passed tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example (0.000s)
running tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests
passed tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002693, "status": "passed", "test": "tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper (0.335s)
FORGEL_TEST_EVENT {"duration": 0.335409, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper (0.265s)
FORGEL_TEST_EVENT {"duration": 0.265295, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper", "type": "test_finish"}
running tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper", "type": "test_start"}
passed tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper (0.242s)
FORGEL_TEST_EVENT {"duration": 0.242492, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper", "type": "test_finish"}
running tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper", "type": "test_start"}
passed tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper (0.260s)
FORGEL_TEST_EVENT {"duration": 0.259737, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper (0.263s)
FORGEL_TEST_EVENT {"duration": 0.263158, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper", "type": "test_finish"}
running tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test", "type": "test_start"}
passed tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test (0.265s)
FORGEL_TEST_EVENT {"duration": 0.265011, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test", "type": "test_finish"}
running tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status", "type": "test_start"}
passed tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status (0.577s)
FORGEL_TEST_EVENT {"duration": 0.577183, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going", "type": "test_start"}
running tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going
passed tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going (1.418s)
FORGEL_TEST_EVENT {"duration": 1.417578, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape", "type": "test_start"}
running tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape
passed tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape (0.467s)
FORGEL_TEST_EVENT {"duration": 0.467252, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape", "type": "test_finish"}
running tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_start"}
passed tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end (2.291s)
FORGEL_TEST_EVENT {"duration": 2.290568, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_finish"}
running tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue", "type": "test_start"}
passed tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue (0.622s)
running tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained
FORGEL_TEST_EVENT {"duration": 0.622201, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained", "type": "test_start"}
passed tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained (0.230s)
FORGEL_TEST_EVENT {"duration": 0.229838, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained", "type": "test_finish"}
running tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue", "type": "test_start"}
passed tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue (1.537s)
FORGEL_TEST_EVENT {"duration": 1.537184, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue", "type": "test_finish"}

----------------------------------------------------------------------
Ran 38 tests in 18.154s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 38, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- run: wc -l src/forgel/test_wrapper.py tests/test_project_test_environment.py tests/e2e/run_release_session_e2e.py — Gauge the size of the files involved.
- run: grep -n "tail" tests/e2e/gate_report.py | head -30 — Find the tail helper definition in gate_report.
- search_files: tail\( @ tests/e2e/run_release_session_e2e.py — Locate tail usage in the failing e2e module.
- search_files: def tail @ tests/e2e/gate_report.py — Find the tail helper implementation.
- search_files: daemon_command_surface @ tests/e2e/run_release_session_e2e.py — Find the daemon_command_surface scenario definition.
- read_file: tests/e2e/gate_report.py — Read the tail helper and module header.
- read_file: tests/e2e/run_release_session_e2e.py — Read DaemonCommandSurfaceRun.install_engine and its failure paths.
- read_file: tests/e2e/run_release_session_e2e.py — Read the daemon_command_surface scenario implementation.
- read_file: tests/e2e/run_release_session_e2e.py — Check imports at top of the release session e2e module.
- read_file: install.sh — Inspect installer output lines to find the source of variable output.
- search_files: def _daemon_surface_environment @ tests/e2e/run_release_session_e2e.py — Check the environment variables provided to install.sh.
- read_file: tests/e2e/run_release_session_e2e.py — Read daemon surface environment and helpers.
- read_file: src/forgel/test_wrapper.py — Review the existing wrapper implementation.
- search_files: gate_report|from scenario_progress @ tests/e2e/run_release_session_e2e.py — Check whether gate_report helpers are imported.
- search_files: _result\(|scenario_progress @ tests/e2e/run_release_session_e2e.py — See how results and scenario progress are reported.
- read_file: tests/e2e/scenario_progress.py — Check the scenario progress reporting contract.
- search_files: from gate_report import|import gate_report @ tests/e2e — Match how sibling e2e scripts import gate_report helpers.
- read_file: tests/e2e/run_release_session_e2e.py — Read scenario selection and main entry point.
- read_file: tests/e2e/run_release_session_e2e.py — Read _result helper.
- read_file: pyproject.toml — Check engine runtime dependencies installed by install.sh.
- search_files: install_engine|install\.sh|FORGEL_SOURCE @ tests/e2e — Check other e2e scripts installing the engine and how they handle output.
- bash: TMPHOME=$(mktemp -d); env -i HOME="$TMPHOME" PATH="$(dirname "$(command -v python3)"):/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin" SHELL=/bin/sh LC_ALL=C LANG=C PYTHONIOENCODING=utf-8 FORGEL_SOURCE="$PWD" FORGEL_REF=latest FORGEL_PYTHON="$(command -v python3)" /bin/sh "$PWD/install.sh" >"$TMPHOME/out.txt" 2>"$TMPHOME/err.txt"; rc=$?; echo "RC=$rc"; echo "---STDOUT---"; cat "$TMPHOME/out.txt"; echo "---STDERR tail---"; tail -n 40 "$TMPHOME/err.txt"; echo "HOME=$TMPHOME" — Reproduce install.sh behavior in an isolated home to see the failure mode.
- run: ['python3', '-c', "import os,subprocess,sys,tempfile,pathlib\nhome=tempfile.mkdtemp(prefix='forgel-install-probe-')\nenv={k:v for k,v in os.environ.items() if not k.startswith(('FORGEL_','GITHUB_')) and k not in {'PYTHONPATH','DISPLAY','TERM','VIRTUAL_ENV'}}\nenv.update({'HOME':home,'PATH':os.pathsep.join([str(pathlib.Path(sys.executable).parent),'/usr/local/bin','/usr/bin','/bin','/usr/sbin','/sbin']),'SHELL':'/bin/sh','LC_ALL':'C','LANG':'C','PYTHONIOENCODING':'utf-8','FORGEL_SOURCE':os.getcwd(),'FORGEL_REF':'latest','FORGEL_PYTHON':sys.executable})\np=subprocess.run(['/bin/sh',os.path.join(os.getcwd(),'install.sh')],cwd=os.getcwd(),env=env,stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=900,check=False)\nprint('RC',p.returncode)\nprint('STDOUT',repr(p.stdout))\nprint('STDERR_TAIL',repr(p.stderr[-3000:]))"] — Reproduce install.sh in an isolated home to observe returncode and stdout.
- search_files: daemon_command_surface @ docs/program/agent — Find the QA report describing the daemon_command_surface failure.
- bash: python3 - <<'PY'
import os, subprocess, sys, tempfile, pathlib
home = tempfile.mkdtemp(prefix='forgel-install-probe-')
env = {k: v for k, v in os.environ.items() if not k.startswith(('FORGEL_', 'GITHUB_')) and k not in {'PYTHONPATH', 'DISPLAY', 'TERM', 'VIRTUAL_ENV'}}
env.update({
    'HOME': home,
    'PATH': os.pathsep.join([str(pathlib.Path(sys.executable).parent), '/usr/local/bin', '/usr/bin', '/bin', '/usr/sbin', '/sbin']),
    'SHELL': '/bin/sh',
    'LC_ALL': 'C',
    'LANG': 'C',
    'PYTHONIOENCODING': 'utf-8',
    'FORGEL_SOURCE': os.getcwd(),
    'FORGEL_REF': 'latest',
    'FORGEL_PYTHON': sys.executable,
})
p = subprocess.run(['/bin/sh', os.path.join(os.getcwd(), 'install.sh')], cwd=os.getcwd(), env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=900, check=False)
print('RC', p.returncode)
print('STDOUT', repr(p.stdout))
print('STDERR_TAIL', p.stderr[-3000:])
PY — Reproduce install.sh in an isolated home to observe its outcome.
- run: ['ls', 'docs/program/agent'] — List agent artifacts to find the QA report for this task.
- search_files: NameError: name 'tail' @ docs/program — Find QA evidence describing the tail NameError.
- read_file: docs/program/agent/20261220111927_move-this-project-s-own-test-environment.qa.md — Read QA findings from the previous attempt.
- read_file: docs/program/agent/20261220111927_move-this-project-s-own-test-environment.md — Read the task report from the previous attempt.
- search_files: the installed engine could not be installed|tail' is not defined @ . — Find any recorded failure detail or log of the install failure.
- search_files: daemon_command_surface @ docs/program — Look for QA or task artifacts mentioning the scenario failure details.
- search_files: PIP_|wheelhouse|\.whl|tiktoken|cryptography @ tests — Check whether tests already avoid network dependency installation or use local wheels.
- search_files: PIP_|wheelhouse|tiktoken|cryptography @ Makefile — Check project setup for dependency caching.
- search_files: PIP_|wheelhouse|tiktoken|cryptography @ environment.yaml — Check environment contract for dependency installation settings.
- read_file: tests/install_channel.py — Inspect the local distribution channel helper used by installer tests.
- read_file: tests/test_install.py — See how installer tests supply runtime dependencies deterministically.
- run: ['python3', '-c', "import importlib.util; print(importlib.util.find_spec('cryptography')); print(importlib.util.find_spec('tiktoken'))"] — Check whether runtime dependencies are already available locally.
- search_files: import cryptography|from cryptography|import tiktoken|from tiktoken @ src/forgel — Check how the engine uses runtime dependencies during the daemon scenario.
- search_files: PIP_INDEX_URL|PIP_CONFIG_FILE @ tests/e2e — Check whether e2e scripts already pin package index determines.
- run: ['python3', '-m', 'pip', '--version'] — Check available pip for potential local wheelhouse approach.
- run: ['ls', 'tests'] — Check whether tests is a package and what helpers exist.
- search_files: from tests\.|import tests\. @ tests/e2e — See if e2e scripts already reuse package-level test helpers.
- search_files: install_channel|publish_runtime_dependencies @ tests — Find all uses of the local distribution channel helper.
- read_file: tests/test_daemon_command_surface_gate.py — Check the daemon command surface gate and how it sets up installs.
- read_file: environment.yaml — Review declared test commands and e2e runs after the previous attempt.
- read_file: Makefile — Review how the unit suite is started.
- search_files: from forgel import.*tokens|from forgel\.tokens|import forgel\.tokens|from forgel\.providers\.github_auth|import github_auth @ src/forgel — Check whether daemon commands import runtime dependency modules eagerly.
- search_files: tokens\.|github_auth\. @ src/forgel — Check runtime dependency usage during daemon startup and command handling.
- read_file: src/forgel/tokens.py — Inspect token counting import behavior to choose stub fidelity.
- read_file: tests/e2e/run_release_session_e2e.py — Read the rest of DaemonCommandSurfaceRun including close and spawn_decoy.
- search_files: def daemon_command_facts|def _daemon_command_detail @ tests/e2e/run_release_session_e2e.py — Read the fact checks for daemon_command_surface to ensure no changes needed.
- read_file: tests/__init__.py — Check tests package init before importing its helper from e2e.
- read_file: tests/e2e/run_release_session_e2e.py — Re-read DaemonCommandSurfaceRun init and environment methods for editing.
- read_file: tests/e2e/run_release_session_e2e.py — Read install_engine and install_client surrounding lines for local channel wiring.
- read_file: tests/test_project_test_environment.py — Inspect structure and imports of the task test file before adding a regression test.
- read_file: tests/test_project_test_environment.py — Read the rest of the task test file to see existing helpers and patterns.
- edit_file: tests/e2e/run_release_session_e2e.py — Make the repository root importable for the shared installer channel helper and Gate report helper.
- edit_file: tests/e2e/run_release_session_e2e.py — Import the diagnostic tail helper and the deterministic local distribution channel.
- edit_file: tests/e2e/run_release_session_e2e.py — Keep the scenario isolated from the host's package index configuration.
- edit_file: tests/e2e/run_release_session_e2e.py — Serve the installer's runtime dependencies from a deterministic local index in the daemon command surface scenario.
- edit_file: tests/e2e/run_release_session_e2e.py — Close the local package index when the scenario run ends.
- edit_file: tests/e2e/run_release_session_e2e.py — Use files on disk instead of a local server so the installer needs no network at all.
- edit_file: tests/e2e/run_release_session_e2e.py — Direct pip to the local wheel directory and disable remote index lookups.
- run: ['python3', '-m', 'unittest', 'tests.test_project_test_environment', 'tests.test_test_progress'] — Run the task test command after the e2e scenario fix.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_command_surface_gate'] — Run the existing daemon command surface gate tests after touching the scenario module.
- run: ['env', 'FORGEL_E2E_SCENARIOS=daemon_command_surface', 'python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Exercise daemon_command_surface on both the first and repeated pass through the wrapper.
- edit_file: tests/test_project_test_environment.py — Add regression tests for offline dependency installation and the installer failure diagnostic.
- edit_file: tests/test_project_test_environment.py — Type the regression helper cleanly.
- edit_file: tests/test_project_test_environment.py — Type the regression helper cleanly.
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'unittest', '--', 'python3', '-m', 'unittest', 'tests.test_project_test_environment', 'tests.test_test_progress'] — Run the task test command through the wrapper after adding regression tests.
- run: ['python3', '-m', 'compileall', '-q', 'src/forgel/test_wrapper.py', 'tests/test_project_test_environment.py', 'tests/e2e/run_release_session_e2e.py'] — Check changed files compile cleanly.
- read_file: environment.yaml — Copy the exact declared release-session e2e command for verification.
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Run the complete declared release-session end-to-end run through the wrapper to prove every scenario passes.
