# Agent Run: Move this project's own test environment onto the wrapper adapter

- Task: `20261220111927_move-this-project-s-own-test-environment`
- Status: `done`
- Repository: `main`
- Steps: 94
- Finished: 2026-12-20T11:52:35+00:00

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
- Model calls: 94
- Estimated input tokens (all calls): 17643903
- Provider input/output tokens: 20565947 / 111510
- Provider cache hit/miss tokens: 20054272 / 511675
- Estimated prompt at the end: 270963 tokens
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

Brought the project's own test environments cleanly onto the single test-progress wrapper in line with the rewritten specification, closing the remaining gaps from the previous attempt.

Changes:
- Restored one adapter per project environment (`UnittestAdapter` for the unit suite, `ForgelE2EAdapter` for the declared end-to-end scenario scripts) instead of a single shared adapter object, and restored direct environment detection.
- Removed the non-spec `order` field from emitted progress events so the wrapper's public event shape stays exactly as fixed by the preceding work.
- Kept the previous attempt's translation fixes: env-prefix preservation for unit commands, an internal runner event prefix isolated from the public stream, adapter failure reporting as a failed run, and reliable stdout closure.
- Strengthened tests to cover human-readable start/finish lines for passed, failed and skipped tests, live scenario start/finish reporting before the run ends, closing summary agreement with per-test and per-scenario reports, a failing declared driver reported through the wrapper, `live_progress` showing running before the summary and finished only after it, and the declared e2e run set remaining unchanged and wrapped with its own adapter.

Verification:
- `python3 -m unittest tests.test_project_test_environment tests.test_test_progress` passed (36 tests).
- Ran the declared `tests/e2e/run_control_e2e.py` run whole and its `acceptance_e2e` selection through `forgel.test_wrapper --adapter forgel-e2e`, observing live scenario start/finish reports and passing summaries whose counts matched the per-scenario reports.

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

## Final Test Output

```
running tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run", "type": "test_start"}
passed tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run (0.000s)
running tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child
FORGEL_TEST_EVENT {"duration": 0.000355, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child", "type": "test_start"}
passed tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057328, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000118, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter", "type": "test_finish"}
running tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter
passed tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter (0.000s)
running tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter", "type": "test_start"}
passed tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter (0.002s)
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper
FORGEL_TEST_EVENT {"duration": 0.002192, "status": "passed", "test": "tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper (0.405s)
FORGEL_TEST_EVENT {"duration": 0.405162, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper (1.214s)
FORGEL_TEST_EVENT {"duration": 1.213964, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000639, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end (1.921s)
FORGEL_TEST_EVENT {"duration": 1.921391, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated (0.143s)
FORGEL_TEST_EVENT {"duration": 0.142866, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none (1.680s)
FORGEL_TEST_EVENT {"duration": 1.680314, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events (0.978s)
FORGEL_TEST_EVENT {"duration": 0.978402, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario (0.036s)
FORGEL_TEST_EVENT {"duration": 0.036304, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014811, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay", "type": "test_finish"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own (0.139s)
FORGEL_TEST_EVENT {"duration": 0.13889, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own", "type": "test_finish"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail", "type": "test_start"}
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail (0.183s)
FORGEL_TEST_EVENT {"duration": 0.183268, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress (1.028s)
FORGEL_TEST_EVENT {"duration": 1.028353, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner (0.188s)
FORGEL_TEST_EVENT {"duration": 0.187684, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary (0.986s)
FORGEL_TEST_EVENT {"duration": 0.985615, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result (0.187s)
FORGEL_TEST_EVENT {"duration": 0.186959, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result", "type": "test_finish"}
running tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule", "type": "test_start"}
passed tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule (0.003s)
running tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role
FORGEL_TEST_EVENT {"duration": 0.002927, "status": "passed", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role", "type": "test_start"}
passed tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role (0.011s)
running tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example
FORGEL_TEST_EVENT {"duration": 0.010512, "status": "passed", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role", "type": "test_finish"}
passed tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests", "type": "test_start"}
running tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests
passed tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001802, "status": "passed", "test": "tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper (0.202s)
FORGEL_TEST_EVENT {"duration": 0.202276, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper", "type": "test_finish"}
running tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper", "type": "test_start"}
passed tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper (0.239s)
FORGEL_TEST_EVENT {"duration": 0.239306, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper (0.250s)
FORGEL_TEST_EVENT {"duration": 0.250055, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper (0.191s)
FORGEL_TEST_EVENT {"duration": 0.190724, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper (0.244s)
FORGEL_TEST_EVENT {"duration": 0.244117, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper", "type": "test_finish"}
running tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test", "type": "test_start"}
passed tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test (0.185s)
FORGEL_TEST_EVENT {"duration": 0.185284, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status", "type": "test_start"}
running tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status
passed tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status (0.533s)
FORGEL_TEST_EVENT {"duration": 0.533354, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going", "type": "test_start"}
running tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going
passed tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going (1.415s)
FORGEL_TEST_EVENT {"duration": 1.415217, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape", "type": "test_start"}
running tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape
passed tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape (0.458s)
FORGEL_TEST_EVENT {"duration": 0.457546, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape", "type": "test_finish"}
running tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_start"}
passed tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end (2.215s)
FORGEL_TEST_EVENT {"duration": 2.215421, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue", "type": "test_start"}
running tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue
passed tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue (0.575s)
FORGEL_TEST_EVENT {"duration": 0.575454, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained", "type": "test_start"}
running tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained
passed tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained (0.199s)
FORGEL_TEST_EVENT {"duration": 0.199394, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue", "type": "test_start"}
running tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue
passed tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue (1.556s)
FORGEL_TEST_EVENT {"duration": 1.55603, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue", "type": "test_finish"}

----------------------------------------------------------------------
Ran 36 tests in 17.449s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 36, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- read_file: src/forgel/test_wrapper.py — Inspect the existing wrapper implementation from the previous attempt.
- read_file: tests/test_project_test_environment.py — Inspect the existing project test environment tests.
- read_file: tests/test_test_progress.py — Inspect the wrapper progress contract tests.
- read_file: environment.yaml — Check the declared e2e runs and unit test command wiring.
- read_file: tests/e2e/scenario_progress.py — Inspect the e2e scenario progress helper.
- read_file: docs/program/specs/20261220111927_move-this-project-s-own-test-environment.md — Read the current rewritten specification.
- read_file: Makefile — Check how the project starts its unit suite.
- search_files: unittest discover|python3? -m unittest|forgel\.test_wrapper @ . !docs/** — Find all invocations of the unit suite and wrapper across the project.
- search_files: test_wrapper|live_progress|test_progress @ src/forgel/watchdog.py — Check how the liveness judgement consumes progress.
- run: ['grep', '-rn', '-E', 'forgel\\.test_wrapper|python3? -m unittest|unittest discover|pytest|run_blog_e2e', '--exclude-dir=.git', '--exclude-dir=docs', '--exclude-dir=__pycache__', '--exclude-dir=.pytest_cache', '.'] — Find every test invocation in code and configuration outside docs.
- read_file: .github/workflows/image.yml — Check CI test invocation.
- list_files — List declared e2e scripts and helpers.
- read_file: program.yaml — Check declared project repositories and test commands.
- run: ['grep', '-rn', '-E', 'forgel\\.test_wrapper|python3? -m unittest|unittest discover', 'Makefile', 'program.yaml', 'environment.yaml', 'tests/e2e', 'src/forgel', '--exclude-dir=__pycache__'] — Find test invocations in the active code and config only.
- run: ['ls', 'tests/e2e'] — List e2e scripts and helpers.
- run: ['grep', '-rn', 'scenario_progress', 'tests/e2e'] — Check that every declared e2e scenario script reports each scenario through the helper.
- run: ['ls', 'sandbox_tests'] — See whether the scenario-test target runs a real test suite.
- read_file: src/forgel/watchdog.py — Inspect how watchdog liveness evidence includes test progress.
- run: ['grep', '-rn', '-E', 'scenario-test|e2e-blog|sandbox_tests|Makefile', 'tests', 'src/forgel'] — See if tests assert on Makefile targets or sandbox suite.
- read_file: tests/e2e/run_control_e2e.py — Check the declared scenario driver reports each scenario and failing outcome.
- read_file: tests/e2e/gate_report.py — Check how declared e2e runs summarize scenarios.
- read_file: tests/e2e/run_self_hosting_e2e.py — Check self-hosting scenario reporting.
- read_file: tests/e2e/run_client_e2e.py — Check client e2e scenario reporting.
- read_file: tests/e2e/run_session_e2e.py — Check session e2e scenario reporting.
- read_file: tests/e2e/run_release_session_e2e.py — Check release session e2e scenario reporting.
- read_file: tests/e2e/run_client_terminal_e2e.py — Check client terminal e2e scenario reporting.
- run: ['grep', '-rn', '-E', 'wrap_command|wrap_local|sandbox_argv|is_test_command|is_wrapped', 'src/forgel'] — Check every engine path that runs tests goes through the wrapper.
- run: ['grep', '-rn', '-E', 'e2e|test', 'src/forgel/environment.py'] — Check how declared e2e and test commands are parsed and used.
- run: ['grep', '-rn', 'test_wrapper', 'src/forgel'] — List files integrating the test wrapper.
- run: ['grep', '-rn', '-E', '"order"|order field|seq|event shape|test_start|summary', 'docs/program/specs/20261220111927_add-the-structured-test-progress-stream-.md', 'docs/program/agent/20261220111927_add-the-structured-test-progress-stream-.review.md'] — Check the fixed progress contract from the preceding task for the order field.
- run: ['ls', 'docs/program/agent'] — Locate prior review/report for this task to see baseline.
- run: ['grep', '-n', '"order"', 'docs/program/agent/20261220111927_move-this-project-s-own-test-environment.transcript.jsonl'] — Check whether the order field was added during this task's previous attempt.
- read_file: docs/program/agent/20261220111927_add-the-structured-test-progress-stream-.md — Read previous task report to see the fixed wrapper contract and baseline adapters.
- bash: python3 - <<'PY'
import json
path='docs/program/agent/20261220111927_move-this-project-s-own-test-environment.transcript.jsonl'
for i,line in enumerate(open(path),1):
    try: obj=json.loads(line)
    except Exception: continue
    s=json.dumps(obj)
    if '"tool"' in s and ('edit_file' in s or 'write_file' in s):
        # print compact info
        print(i, obj.get('tool'), obj.get('path'), 'old_len', len(obj.get('old','')), 'new_len', len(obj.get('new','')))
        if obj.get('path','').endswith('test_wrapper.py'):
            print('  OLD:', repr(obj.get('old','')[:200]))
            print('  NEW:', repr(obj.get('new','')[:400]))
PY — Inspect the previous attempt's edits to distinguish baseline from changes.
- run: ['python3', '-c', "import json\np='docs/program/agent/20261220111927_move-this-project-s-own-test-environment.transcript.jsonl'\nfor i,line in enumerate(open(p),1):\n try: o=json.loads(line)\n except Exception: continue\n if o.get('tool') in ('edit_file','write_file'):\n  print(i,o.get('tool'),o.get('path'),'old',len(o.get('old','')),'new',len(o.get('new','')))\n  if str(o.get('path','')).endswith('test_wrapper.py'):\n   print(' OLD',repr(o.get('old','')[:160]))\n   print(' NEW',repr(o.get('new','')[:300]))"] — Inspect the previous attempt's edits to distinguish baseline from changes.
- bash: python3 -c "
import json
p='docs/program/agent/20261220111927_move-this-project-s-own-test-environment.transcript.jsonl'
for i,line in enumerate(open(p),1):
    try: o=json.loads(line)
    except Exception: continue
    if o.get('tool') in ('edit_file','write_file'):
        print(i,o.get('tool'),o.get('path'),'old',len(o.get('old','')),'new',len(o.get('new','')))
" — List the previous attempt's edits to identify baseline changes.
- search_files: payload\["order"\]|"order" @ docs/program/agent/20261220111927_move-this-project-s-own-test-environment.transcript.jsonl — Check whether the previous attempt's transcript records adding the order field.
- search_files: ForgelAdapter|UnittestAdapter|FORGEL_RUNNER_EVENT @ docs/program/agent/20261220111927_move-this-project-s-own-test-environment.transcript.jsonl — Check previous attempt edits around adapters.
- read_file: docs/program/agent/20261220111927_move-this-project-s-own-test-environment.transcript.jsonl — Inspect transcript structure to locate prior attempts.
- search_files: test_wrapper\.py: lines|class UnittestAdapter|class ForgelE2EAdapter|class ForgelAdapter|ADAPTER_OBJECTS @ docs/program/agent/20261220111927_move-this-project-s-own-test-environment.transcript.jsonl — Locate the baseline wrapper content recorded in the previous attempt.
- read_file: docs/program/agent/20261220111927_move-this-project-s-own-test-environment.transcript.jsonl — Inspect the baseline wrapper observation from the previous attempt.
- read_file: docs/program/agent/20261220111927_move-this-project-s-own-test-environment.transcript.jsonl — Read the baseline wrapper source recorded before previous edits.
- run: ['grep', '-rn', '-E', 'ForgelAdapter|UnittestAdapter|ForgelE2EAdapter|FORGEL_ADAPTER', '--exclude-dir=__pycache__', '--exclude-dir=.forgel', '--exclude-dir=docs', '.'] — Find all references to adapter classes before restoring separate adapters.
- edit_file: src/forgel/test_wrapper.py — Keep the wrapper's fixed event shape unchanged by removing the added order field.
- edit_file: src/forgel/test_wrapper.py — Restore a separate adapter for each of the project's two test environments.
- edit_file: src/forgel/test_wrapper.py — Map each environment label to its own adapter instance.
- edit_file: src/forgel/test_wrapper.py — Detect each environment's own adapter without a shared adapter object.
- edit_file: tests/test_project_test_environment.py — Assert stream ordering without changing the wrapper event shape.
- edit_file: tests/test_project_test_environment.py — Verify human-readable start and finish lines for every test outcome.
- edit_file: tests/test_project_test_environment.py — Reflect the requirement that each test environment uses its own adapter.
- read_file: tests/test_project_test_environment.py — Locate scenario live progress test assertions to extend.
- read_file: tests/test_project_test_environment.py — Locate the declared driver wrapper test to update and extend.
- read_file: tests/test_project_test_environment.py — Locate the environment switch test to strengthen declared set checks.
- edit_file: tests/test_project_test_environment.py — Check readable scenario finish lines alongside the structured events.
- edit_file: tests/test_project_test_environment.py — Verify a failing declared scenario yields a failed report and failing run without the order field.
- edit_file: tests/test_project_test_environment.py — Cover live progress semantics for in-flight runs and closing summaries.
- edit_file: tests/test_project_test_environment.py — Check the declared e2e run set was not reduced or changed.
- read_file: tests/test_project_test_environment.py — Read the environment switch test to apply the remaining edit.
- read_file: tests/test_project_test_environment.py — Find the declared environment test snippet for the edit.
- search_files: class ProjectEnvironmentSwitchTest|assertIn\(name, scripts\) @ tests/test_project_test_environment.py — Locate the environment switch test lines.
- run: ['grep', '-n', 'ProjectEnvironmentSwitchTest\\|scripts\\|e2e_scenarios', 'tests/test_project_test_environment.py'] — Locate the environment switch test in the file.
- search_files: ProjectEnvironmentSwitch|e2e_scenarios|PROJECT_E2E_SCRIPTS @ tests/test_project_test_environment.py — Find the environment test after edits.
- read_file: tests/test_project_test_environment.py — Inspect the tail of the test file.
- edit_file: tests/test_project_test_environment.py — Load the declared project environment for the coverage checks.
- edit_file: tests/test_project_test_environment.py — Assert the declared e2e runs and named scenario selections stay unchanged and wrapped.
- edit_file: tests/test_project_test_environment.py — Parse the declared command strings with shell splitting.
- edit_file: tests/test_project_test_environment.py — Use shell splitting consistently for declared commands.
- run: ['python3', '-m', 'unittest', 'tests.test_project_test_environment', 'tests.test_test_progress', '-v'] — Run the task tests after restoring separate adapters and the fixed event shape.
- search_files: order @ tests/test_project_test_environment.py — Find any remaining order field assertions.
- search_files: order @ src/forgel/test_wrapper.py — Find any remaining order field in the wrapper.
- read_file: tests/test_project_test_environment.py — Read the broken adapter test snippet.
- edit_file: tests/test_project_test_environment.py — Drop the last assertion on the removed order field.
- edit_file: tests/test_project_test_environment.py — Prove scenario start and finish reports arrive while the declared run is still going.
- run: ['python3', '-m', 'unittest', 'tests.test_project_test_environment', 'tests.test_test_progress'] — Run the task tests after the final test updates.
- read_file: src/forgel/environment.py — Check how declared scenario selection commands are materialized.
- search_files: e2e_scenarios|FORGEL_E2E_SCENARIOS|scenarios_for @ src/forgel — Find how declared scenario selections turn into env values.
- run: ['env', 'FORGEL_E2E_SCENARIOS=acceptance_e2e', 'PYTHONPATH=src', 'python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_control_e2e.py'] — Exercise a declared end-to-end scenario through the wrapper to verify live progress and passing summary.
- read_file: src/forgel/test_wrapper.py — Review the restored per-environment adapters and detection.
- run: ['python3', '-m', 'compileall', '-q', 'src/forgel/test_wrapper.py', 'tests/test_project_test_environment.py'] — Check the changed files compile cleanly.
- edit_file: src/forgel/test_wrapper.py — Remove a leftover adapter method left from the shared-adapter experiment.
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_control_e2e.py'] — Run the declared control end-to-end run whole through the wrapper to verify per-scenario progress and summary.
- run: ['python3', '-m', 'unittest', 'tests.test_project_test_environment', 'tests.test_test_progress'] — Final run of the task tests after the last wrapper edit.
