# Agent Run: Move this project's own test environment onto the wrapper adapter

- Task: `20261220111927_move-this-project-s-own-test-environment`
- Status: `done`
- Repository: `main`
- Steps: 50
- Finished: 2026-12-20T11:33:35+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The single wrapper, structured event format, stage routing, declared e2e wrapper commands and scenario progress helpers from the preceding work remain in place; this task refines the project adapter and progress stream and proves the requirements with focused tests.
- Ordering is represented as a per-run monotonic `order` field on every emitted progress event.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 50
- Estimated input tokens (all calls): 8501876
- Provider input/output tokens: 10283709 / 70021
- Provider cache hit/miss tokens: 10039936 / 243773
- Estimated prompt at the end: 247314 tokens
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
| Created | 2026-12-20T11:19:27+00:00 |
| Source | Plan `20261220104242_daemon-api-contract-in-the-engine-and-re` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The project's own tests — its unit suite and its declared end-to-end runs — still report the way they always did: each test process reports in its own shape and its output is only summarised once a run has finished. As a result the runtime and the watchdog cannot follow test progress while it happens. The shared test-progress contract and its single wrapper are established elsewhere in this release, but this project itself is not yet on them, and the project's declared end-to-end runs are where that gap is actually observable.

**Outcome:** This project's own unit suite and every declared end-to-end run of this project are driven through the single test wrapper and a dedicated adapter for this environment. Each unit test, and each end-to-end scenario of every declared run, produces a start event and a finish event carrying outcome and duration as it happens; the stream reaches a live consumer and the watchdog while the run is still going; the reported result is exactly the real result; and no test, scenario or scenario outcome is lost or loosened.

## Product Intent

The runtime needs one uniform way to observe test execution: a test environment is brought onto the single wrapper by first giving it an adapter, tests expose progress as it happens without being accumulated until the end, and the project's own test environment is reconfigured to that adapter so the watchdog judges a running run from live progress instead of from a finished summary. The project's declared end-to-end runs are the surface where that live progress is visible to an outside observer.

## User Experience

When this project's tests run at any stage — inside a task, in independent verification, in the release audit or in end-to-end verification — the owner and the runtime see progress moving test by test and scenario by scenario while the run is still in progress, instead of waiting in silence until it ends. The pass/fail result is exactly what it was before, a failing test or scenario is identifiable from the live stream, and a long-running test or scenario shows itself as started rather than as an unresponsive command.

## Roadmap

—

## Goals

- This project's own test environment reports through an adapter for the single test wrapper.
- Tests at every stage that runs this project's tests expose structured progress events as they happen, so the watchdog follows the run while it is going.
- The unit suite and the declared end-to-end runs keep their exact coverage and outcomes.
- Every declared end-to-end run of this project emits per-scenario start and finish events with outcome and duration while the run is still in progress.

## Non-Goals

- Adapters, presets or templates for any other test environment or other project repository.
- Changes to product behaviour, the daemon API contract, the removal of the built-in Telegram bot, or the watchdog verdict logic, which belong to other tasks of this release.
- Exposing test progress to end users through the daemon API or through any client.
- Turning the wrapper into a general-purpose test framework or a replacement for the project's existing test tooling.
- Removing, rewriting, skipping, relaxing or narrowing any existing test or end-to-end scenario.
- Adding any automated check that reads documentation text.
- Changing the set or the definition of the project's declared end-to-end scenarios.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Any test at any stage (inside a task, in QA, in audit, in e2e) runs only through one internal test-progress wrapper that emits structured real-time progress events suitable for the watchdog. | D-129 (user decision log; owner replan request item 1) |
| — | Test environment setup rule: the first step is an adapter for the wrapper, tests stream progress in real time without an accumulated buffer and are converted into the internal format simultaneously; no presets — a missing test environment is created in the required form. | D-130 (user decision log; owner replan request item 2) |
| — | A single wrapper invokes any tests at any stage (task work, QA, audit, e2e), and the project's own test environment is reconfigured to an adapter for it. | D-131 (user decision log; owner replan request items 3 and 4) |
| — | All existing tasks of the current release are kept; new requirements are added as separate work rather than replacing existing work. | D-132 (user decision log; latest replan request) |
| — | Every end-to-end scenario must have a deterministic, reliably verifiable outcome (otherwise the criterion is changed or the scenario is removed with justification), and state is fully reset between scenarios or related groups with a reset cost proportionate to the goal. | D-122 (user decision log; binding end-to-end rules) |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-123 (user decision log) |
| — | No hard limits or retry counters that interrupt the development loop may be introduced. | D-085 / D-104 (user decision log) |

## Functional Requirements

- **FR-1**: This project's unit suite, run through the single wrapper, reports progress per test as the tests run: a start event and a finish event carrying the test's identity, its outcome and its duration.
- **FR-2**: Unit-suite progress is produced during the run: each test's start and finish events are observable at the moment they occur rather than being collected and surfaced together at the end of the suite.
- **FR-3**: The unit suite's coverage and result are unchanged: the same tests run, a fully passing suite produces a successful result, and a failing test makes the result a failure with the failing test identifiable from the progress stream.
- **FR-4**: Each declared end-to-end run of this project reports progress per scenario through the wrapper: a start event when the scenario begins and a finish event carrying its outcome and duration, for every scenario of that run.
- **FR-5**: The declared end-to-end scenario set and the outcome of every scenario are unchanged by the move: failures remain failures and are identifiable from the stream, and no scenario is dropped, skipped or made less strict.
- **FR-6**: This project's test environment is adapted by one adapter that is the only place where the environment's own reporting is translated into the structured progress event stream; the wrapper itself stays environment-agnostic.
- **FR-7**: The progress stream is structured and uniform for the unit suite and for every declared end-to-end run, each event carrying the identity of the test or scenario, its status, its duration and its ordering, in a form the watchdog consumes directly.
- **FR-8**: Progress is exposed as it happens and is readable by a live consumer while the run is still going; it is never accumulated until the end of the run and no translation stage delays it.
- **FR-9**: The wrapper's reported result equals the real result of what it ran, including a failure of the adaptation itself: nothing is reported as successful while a test or scenario failed, and a fully passing run is not reported as failed.
- **FR-10**: Progress produced by this project's own runs reaches the watchdog as it happens, so a running and progressing test run is judged alive from live progress; a run that produces no progress and no output at all is still judged by the pre-existing attempt logic, and no new hard limit or repeat counter that interrupts the development loop is introduced.
- **FR-11**: Every stage that runs this project's tests — inside a task, in independent verification, in the release audit and in end-to-end verification — uses the single wrapper and this project's adapter, with no stage running them outside it.
- **FR-12**: The change introduces no automated check that reads a documentation file, and no ready-made adapter or preset for any test environment other than this project's own.

## User Stories

- As the owner, I want this project's own unit and end-to-end tests to report progress while they run, so that a long test run looks alive instead of silently blocking the work.
- As the runtime, I want the watchdog to receive structured progress events for this project's own runs as they happen, so that liveness is judged from live progress rather than from a finished summary.
- As the maintainer of this project, I want the translation from our test tooling into the shared progress format to live in one place, so that the stages that run tests do not each carry their own version of it.

## Acceptance Criteria

- **AC-1**: Running this project's unit suite through the wrapper yields one start event and one finish event per executed test, carrying outcome and duration in execution order, and the event totals agree with the suite's own reported result.
- **AC-2**: A live consumer reading the progress stream while the suite runs observes events for early tests before the last test finishes, so the stream is demonstrably not delivered only at the end.
- **AC-3**: A deliberately failing test appears in the stream with its failure status and is identifiable, and the overall result is a failure; a fully passing suite yields a successful result.
- **AC-4**: Every declared end-to-end run of this project emits per-scenario start and finish events with outcome and duration, and in at least one declared run a scenario's start event is observed by the live consumer before that scenario's finish event and before the run ends.
- **AC-5**: The declared end-to-end scenario set is identical to before this change and every scenario keeps its previous outcome; no scenario is removed, skipped or relaxed, and every scenario outcome remains deterministic and independent of the order in which scenarios run.
- **AC-6**: Translation of this project's test reporting into the structured event stream is found in exactly one adapter for this environment, and the wrapper carries no environment-specific translation.
- **AC-7**: Progress is not accumulated: for both the unit suite and the declared end-to-end runs, progress attributable to early tests or scenarios is readable by a consumer before the run ends.
- **AC-8**: Events from both the unit suite and the declared end-to-end runs are consumed by the watchdog in the same structured shape, each carrying identity, ordering, status and duration.
- **AC-9**: The reported overall result always matches the underlying run — a failed test, a failed scenario or a failed adaptation produces a failed result and a fully passing run produces success — demonstrated for both the unit suite and a declared end-to-end run.
- **AC-10**: While a progressing test run executes, progress reaches the watchdog without waiting for completion; a run that produces no progress and no output is still judged by the pre-existing attempt logic, and no new interruption for missing progress was introduced.
- **AC-11**: Review of the stages that run this project's tests shows each of them — task work, independent verification, release audit, end-to-end verification — going through the single wrapper and this project's adapter, with no direct invocation left behind.
- **AC-12**: Review confirms that no automated check reads documentation text and that no adapter or preset for any other test environment was added.

## Work Packages

### 1. Unit suite reports per-test progress as it runs
- This project's unit suite, run through the single wrapper, reports progress per test as the tests run: a start event and a finish event carrying the test's identity, its outcome and its duration.
- Unit-suite progress is produced during the run: each test's start and finish events are observable at the moment they occur rather than being collected and surfaced together at the end of the suite.
- The unit suite's coverage and result are unchanged: the same tests run, a fully passing suite produces a successful result, and a failing test makes the result a failure with the failing test identifiable from the progress stream.
- Running this project's unit suite through the wrapper yields one start event and one finish event per executed test, carrying outcome and duration in execution order, and the event totals agree with the suite's own reported result.
- A live consumer reading the progress stream while the suite runs observes events for early tests before the last test finishes, so the stream is demonstrably not delivered only at the end.
- A deliberately failing test appears in the stream with its failure status and is identifiable, and the overall result is a failure; a fully passing suite yields a successful result.

### 2. Declared end-to-end runs report per-scenario progress as they run
- Each declared end-to-end run of this project reports progress per scenario through the wrapper: a start event when the scenario begins and a finish event carrying its outcome and duration, for every scenario of that run.
- The declared end-to-end scenario set and the outcome of every scenario are unchanged by the move: failures remain failures and are identifiable from the stream, and no scenario is dropped, skipped or made less strict.
- Every declared end-to-end run of this project emits per-scenario start and finish events with outcome and duration, and in at least one declared run a scenario's start event is observed by the live consumer before that scenario's finish event and before the run ends.
- The declared end-to-end scenario set is identical to before this change and every scenario keeps its previous outcome; no scenario is removed, skipped or relaxed, and every scenario outcome remains deterministic and independent of the order in which scenarios run.

### 3. One adapter and one uniform live progress stream
- This project's test environment is adapted by one adapter that is the only place where the environment's own reporting is translated into the structured progress event stream; the wrapper itself stays environment-agnostic.
- The progress stream is structured and uniform for the unit suite and for every declared end-to-end run, each event carrying the identity of the test or scenario, its status, its duration and its ordering, in a form the watchdog consumes directly.
- Progress is exposed as it happens and is readable by a live consumer while the run is still going; it is never accumulated until the end of the run and no translation stage delays it.
- Translation of this project's test reporting into the structured event stream is found in exactly one adapter for this environment, and the wrapper carries no environment-specific translation.
- Progress is not accumulated: for both the unit suite and the declared end-to-end runs, progress attributable to early tests or scenarios is readable by a consumer before the run ends.
- Events from both the unit suite and the declared end-to-end runs are consumed by the watchdog in the same structured shape, each carrying identity, ordering, status and duration.

### 4. Result fidelity and watchdog liveness
- The wrapper's reported result equals the real result of what it ran, including a failure of the adaptation itself: nothing is reported as successful while a test or scenario failed, and a fully passing run is not reported as failed.
- Progress produced by this project's own runs reaches the watchdog as it happens, so a running and progressing test run is judged alive from live progress; a run that produces no progress and no output at all is still judged by the pre-existing attempt logic, and no new hard limit or repeat counter that interrupts the development loop is introduced.
- The reported overall result always matches the underlying run — a failed test, a failed scenario or a failed adaptation produces a failed result and a fully passing run produces success — demonstrated for both the unit suite and a declared end-to-end run.
- While a progressing test run executes, progress reaches the watchdog without waiting for completion; a run that produces no progress and no output is still judged by the pre-existing attempt logic, and no new interruption for missing progress was introduced.

### 5. Every stage uses the wrapper and no foreign or documentation-reading checks are added
- Every stage that runs this project's tests — inside a task, in independent verification, in the release audit and in end-to-end verification — uses the single wrapper and this project's adapter, with no stage running them outside it.
- The change introduces no automated check that reads a documentation file, and no ready-made adapter or preset for any test environment other than this project's own.
- Review of the stages that run this project's tests shows each of them — task work, independent verification, release audit, end-to-end verification — going through the single wrapper and this project's adapter, with no direct invocation left behind.
- Review confirms that no automated check reads documentation text and that no adapter or preset for any other test environment was added.

## End-to-end Scope

—

## Scope Boundaries

- An adapter for this project's own test environment that translates that environment's own reporting into the single structured progress event stream.
- Per-test progress for this project's unit suite, and per-scenario progress for each declared end-to-end run of this project, reported as the run happens.
- Real-time delivery of that progress to a live consumer and to the watchdog, without accumulation until the end of the run.
- Rerouting every stage that runs this project's tests — task work, independent verification, release audit, end-to-end verification — onto the single wrapper and this adapter.
- Preserving the existing test coverage, the existing end-to-end scenario set and every scenario's outcome.
- Keeping every declared end-to-end run of this project executable and passing on the declared set exactly as before, now reporting per-scenario progress through the adapter.
- Adapters, presets or templates for any other test environment or other project repository.
- Changes to product behaviour, the daemon API contract, the removal of the built-in Telegram bot, or the watchdog verdict logic, which belong to other tasks of this release.
- Exposing test progress to end users through the daemon API or through any client.
- Turning the wrapper into a general-purpose test framework or a replacement for the project's existing test tooling.
- Removing, rewriting, skipping, relaxing or narrowing any existing test or end-to-end scenario.
- Adding any automated check that reads documentation text.
- Changing the set or the definition of the project's declared end-to-end scenarios.

## Risks

- The project's current test tooling may only report at the end of a test or of a whole suite; making events observable in real time may require the project's reporting itself to become incremental, and silent accumulation in an intermediate layer would defeat the task.
- Very large suites may become slow or noisy once every test emits its own events; the volume of the stream must stay manageable for the watchdog.
- Some declared end-to-end scenarios produce long silent stretches between their own reporting points; without a start event at scenario begin such a run could be judged silent while it is in fact progressing.
- Rerouting every stage onto the wrapper touches task work, independent verification, release audit and end-to-end verification at once; a stage left invoking the tests directly would silently bypass the progress contract.
- Weakening, skipping or dropping any existing test or scenario during the move would conflict with recorded decisions and with the binding end-to-end rules.
- Adding a guard that reads documentation text would violate a recorded decision and re-enter a loop the owner already rejected.
- Because this task reroutes the project's whole test environment, its verification has to exercise the declared end-to-end runs themselves; unit-level checks alone cannot show that per-scenario events arrive while a declared run is still going.

## Open Questions

- None.

## Assumptions

- The single wrapper and the internal structured event format already exist from the preceding work of this release; this task delivers this project's adapter and reroutes the project's own test environment onto it.
- This project's test environment consists of its unit suite and its declared end-to-end runs; those are the surfaces that must be adapted.
- The declared end-to-end runs already go through the wrapper with this environment selected, so this task makes that selection actually translate the project's real reporting into live per-test and per-scenario events instead of passing it through unchanged.
- Per-scenario granularity is the natural unit for the end-to-end runs, because a scenario is the smallest thing those runs report; per-test granularity applies to the unit suite.
- The live consumer of progress is the watchdog and the runtime that feeds it; progress does not need to be shown to end users or to any client.
- The outcome of a run remains the result the wrapper forwards from the run it wrapped.
- Observing that scenario progress is live is shown by the order of events for a declared run — a scenario's start event observed before its finish event and before the run ends — rather than by wall-clock timing, so the check stays deterministic across machines.

## Related Documents

- docs/prompts.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification for the task that moves this project's own test environment onto the wrapper adapter; grouped into cohesive work packages and restated with observable behaviour only.
- 1.0.1 — work packages given explicit titles so each package is a named cohesive behavior set.
- 1.0.2 — rewritten after the release review defect: the end-to-end scope now names the declared end-to-end commands this task touches and, for each command that declares scenarios, those scenarios, instead of declaring no end-to-end scope while the acceptance requires per-scenario live progress; the live-progress observation is stated as event ordering so it stays deterministic.
- 1.0.3 — work packages carried as explicit structure with integer requirement and acceptance indices, each package covering at most four acceptance criteria; every requirement and every acceptance criterion appears in exactly one package.


## Summary

Moved Forgel's own test environment fully onto the single wrapper's project adapter and closed several progress-stream defects.

Changes:
- Consolidated the project's unit-suite and end-to-end scenario reporting translation into one `ForgelAdapter` shared by both adapter labels, with environment-specific command detection inside the adapter and the generic wrapper loop left environment-agnostic.
- Added an explicit stream ordering field (`order`) to every emitted progress event, so unit and scenario events share identity, status, duration and ordering.
- Gave the unit runner an internal event prefix separate from the wrapper's public stream, preventing nested wrapper output inside declared end-to-end scenario logs from leaking into the outer stream and inflating counts.
- Preserved `env VAR=value` prefixes when translating unit-suite commands.
- Made adapter setup and output-translation failures fail the run with a failed summary and nonzero exit instead of being reported as successful or as no-tests.
- Closed the child stdout reader reliably.

Tests added in `tests/test_project_test_environment.py`:
- unit-suite ordered start/finish pairs and summary totals matching unittest's own reported total;
- env-prefix preservation into the runner;
- one shared adapter for both project reporting surfaces;
- adapter setup and translation failures producing failed results;
- a real declared end-to-end driver reporting a scenario live through the wrapper;
- nested wrapper events in scenario output not being translated as outer events.

Verification:
- `python3 -m unittest tests.test_project_test_environment tests.test_test_progress` passed (33 tests).
- Ran the declared `run_control_e2e.py` acceptance scenario through the wrapper and observed live start/finish events and a clean passed summary with one scenario.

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

## Final Test Output

```
running tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "order": 1, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run", "type": "test_start"}
passed tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000402, "order": 2, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "order": 3, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child", "type": "test_start"}
running tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child
passed tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child (0.060s)
FORGEL_TEST_EVENT {"duration": 0.060491, "order": 4, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child", "type": "test_finish"}
running tests.test_project_test_environment.AdapterFidelityTest.test_the_project_reports_through_one_adapter
passed tests.test_project_test_environment.AdapterFidelityTest.test_the_project_reports_through_one_adapter (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "order": 5, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_the_project_reports_through_one_adapter", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.2e-05, "order": 6, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_the_project_reports_through_one_adapter", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "order": 7, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper (1.689s)
FORGEL_TEST_EVENT {"duration": 1.688741, "order": 8, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "order": 9, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation (0.001s)
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end
FORGEL_TEST_EVENT {"duration": 0.000624, "order": 10, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "order": 11, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end (1.942s)
FORGEL_TEST_EVENT {"duration": 1.94187, "order": 12, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "order": 13, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated (0.212s)
FORGEL_TEST_EVENT {"duration": 0.212445, "order": 14, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "order": 15, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none (1.665s)
FORGEL_TEST_EVENT {"duration": 1.665294, "order": 16, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "order": 17, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events (0.987s)
FORGEL_TEST_EVENT {"duration": 0.987448, "order": 18, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events", "type": "test_finish"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario
FORGEL_TEST_EVENT {"duration": 0.0, "order": 19, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario (0.037s)
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay
FORGEL_TEST_EVENT {"duration": 0.037195, "order": 20, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "order": 21, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay (0.015s)
FORGEL_TEST_EVENT {"duration": 0.01484, "order": 22, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "order": 23, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own (0.130s)
FORGEL_TEST_EVENT {"duration": 0.130229, "order": 24, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own", "type": "test_finish"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail
FORGEL_TEST_EVENT {"duration": 0.0, "order": 25, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail", "type": "test_start"}
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail (0.183s)
FORGEL_TEST_EVENT {"duration": 0.182548, "order": 26, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "order": 27, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress (1.038s)
FORGEL_TEST_EVENT {"duration": 1.037944, "order": 28, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "order": 29, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner (0.186s)
FORGEL_TEST_EVENT {"duration": 0.185925, "order": 30, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "order": 31, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result (0.184s)
FORGEL_TEST_EVENT {"duration": 0.18444, "order": 32, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result", "type": "test_finish"}
running tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule
FORGEL_TEST_EVENT {"duration": 0.0, "order": 33, "status": "running", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule", "type": "test_start"}
passed tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule (0.003s)
running tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role
FORGEL_TEST_EVENT {"duration": 0.003012, "order": 34, "status": "passed", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "order": 35, "status": "running", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.010878, "order": 36, "status": "passed", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role", "type": "test_finish"}
passed tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role (0.011s)
running tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example
passed tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example (0.000s)
running tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests
FORGEL_TEST_EVENT {"duration": 0.0, "order": 37, "status": "running", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6e-05, "order": 38, "status": "passed", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "order": 39, "status": "running", "test": "tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests", "type": "test_start"}
passed tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests (0.003s)
running tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper
FORGEL_TEST_EVENT {"duration": 0.002782, "order": 40, "status": "passed", "test": "tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "order": 41, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper", "type": "test_start"}
passed tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper (0.255s)
FORGEL_TEST_EVENT {"duration": 0.255386, "order": 42, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "order": 43, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper (0.242s)
FORGEL_TEST_EVENT {"duration": 0.241724, "order": 44, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper", "type": "test_finish"}
running tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper
FORGEL_TEST_EVENT {"duration": 0.0, "order": 45, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper", "type": "test_start"}
passed tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper (0.254s)
FORGEL_TEST_EVENT {"duration": 0.254489, "order": 46, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "order": 47, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper (0.237s)
FORGEL_TEST_EVENT {"duration": 0.236678, "order": 48, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "order": 49, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper (0.237s)
FORGEL_TEST_EVENT {"duration": 0.236639, "order": 50, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper", "type": "test_finish"}
running tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test
FORGEL_TEST_EVENT {"duration": 0.0, "order": 51, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test", "type": "test_start"}
passed tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test (0.195s)
FORGEL_TEST_EVENT {"duration": 0.195302, "order": 52, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "order": 53, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status", "type": "test_start"}
running tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status
passed tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status (0.549s)
FORGEL_TEST_EVENT {"duration": 0.548608, "order": 54, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "order": 55, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going", "type": "test_start"}
running tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going
passed tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going (1.419s)
FORGEL_TEST_EVENT {"duration": 1.41885, "order": 56, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "order": 57, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape", "type": "test_start"}
running tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape
passed tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape (0.452s)
FORGEL_TEST_EVENT {"duration": 0.452312, "order": 58, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape", "type": "test_finish"}
running tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end
FORGEL_TEST_EVENT {"duration": 0.0, "order": 59, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_start"}
passed tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end (2.229s)
FORGEL_TEST_EVENT {"duration": 2.229109, "order": 60, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "order": 61, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue", "type": "test_start"}
running tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue
passed tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue (0.741s)
FORGEL_TEST_EVENT {"duration": 0.741304, "order": 62, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "order": 63, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained", "type": "test_start"}
running tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained
passed tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained (0.282s)
FORGEL_TEST_EVENT {"duration": 0.282103, "order": 64, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "order": 65, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue", "type": "test_start"}
running tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue
passed tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue (1.552s)
FORGEL_TEST_EVENT {"duration": 1.552197, "order": 66, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue", "type": "test_finish"}

----------------------------------------------------------------------
Ran 33 tests in 16.997s

OK
FORGEL_TEST_EVENT {"failed": 0, "order": 67, "passed": 33, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: test_progress|test-progress|progress_event|TestProgress|test_progress_wrapper @ . — Find existing test progress wrapper and adapter code
- search_files: adapters?|adapter @ . src/forgel/**/*.py — Locate adapter modules
- list_files — Inspect tests layout including e2e folder
- list_files — List engine modules
- search_files: test_wrapper|wrapper|TEST_PROGRESS|progress event @ src/forgel — Find wrapper implementation
- read_file: src/forgel/test_wrapper.py — Read the wrapper and existing adapters
- read_file: environment.yaml — Read the project's declared test environment and e2e runs
- read_file: Makefile — Read project test and e2e commands
- read_file: tests/test_test_progress.py — Read existing test-progress tests
- search_files: FORGEL_SCENARIO_START|FORGEL_SCENARIO_FINISH @ . — Check whether e2e scripts emit scenario progress reports
- search_files: test_wrapper @ . tests/**/*.py — Find tests covering wrapper and stage wiring
- read_file: tests/test_project_test_environment.py — Read the project test-environment tests
- read_file: tests/e2e/scenario_progress.py — Read the e2e scenario progress helper
- bash: tail -n 20 docs/program/agent/20261220111927_move-this-project-s-own-test-environment.transcript.jsonl 2>/dev/null || true — Check prior session steps for this task
- run: ['wc', '-l', 'docs/program/agent/20261220111927_move-this-project-s-own-test-environment.transcript.jsonl'] — Find transcript length to inspect prior session work
- search_files: scenario_progress|FORGEL_SCENARIO @ tests/e2e — See which e2e scripts use the scenario progress helper
- search_files: environment\.yaml|test_wrapper|forgel\.test_wrapper @ . src/**/*.py — Find stage wiring that selects wrapper or test commands
- read_file: docs/program/agent/20261220111927_move-this-project-s-own-test-environment.transcript.jsonl — Inspect prior steps of this task to understand what remains
- run: ['python3', '-m', 'unittest', 'tests.test_project_test_environment', 'tests.test_test_progress', '-v'] — Run existing tests around the wrapper and project test environment
- search_files: 20261220111927 @ . — Find any review, QA or state artifacts for this task
- search_files: scenario_progress|test_wrapper @ . docs/program/*.md — Check program state/plan for context of this task
- search_files: 20261220111927 @ docs/program — Locate task records in program state
- search_files: test wrapper|test_wrapper|adapter @ . docs/program/specs/*.md — Read sibling task specifications for the wrapper scope
- search_files: wrapper|adapter|test progress @ docs/program — Find release plan and state references to this task
- list_files — List task specifications for the current release
- run: ['ls', 'docs/program/specs'] — List task specs to identify sibling wrapper tasks
- read_file: docs/program/state.md — Check current release task state and notes
- read_file: docs/program/specs/20261220111927_add-the-structured-test-progress-stream-.md — Read the sibling wrapper task spec to see what this task adds
- read_file: docs/program/specs/20261219004119_move-this-project-s-own-test-environment.md — Read earlier version of this task spec for context
- read_file: docs/program/specs/20261219004119_add-a-structured-test-progress-stream-on.md — Read earlier wrapper task spec for context
- read_file: tests/e2e/run_session_e2e.py — Inspect session e2e scenario reporting
- read_file: tests/e2e/run_release_session_e2e.py — Inspect release-session e2e scenario reporting
- read_file: tests/e2e/run_control_e2e.py — Inspect control e2e scenario reporting
- read_file: tests/e2e/run_self_hosting_e2e.py — Inspect self-hosting e2e scenario reporting
- read_file: tests/e2e/run_client_e2e.py — Inspect client e2e scenario reporting
- read_file: tests/e2e/run_client_terminal_e2e.py — Inspect terminal e2e scenario reporting
- read_file: src/forgel/task_qa.py — Inspect QA stage test invocation path
- read_file: src/forgel/release_train.py — Placeholder; will search for _run_program_units
- search_files: def _run_program_units @ src/forgel — Locate release audit unit runner
- search_files: def _run_qa_environment|run_test|def _run_command @ src/forgel — Locate stage invocation helpers
- read_file: src/forgel/orchestrator.py — Inspect orchestrator e2e wrapping path
- read_file: src/forgel/sandbox.py — Inspect sandbox test runner path
- read_file: src/forgel/release_train.py — Inspect release audit program units runner
- read_file: src/forgel/orchestrator.py — Inspect orchestrator e2e environment execution
- read_file: src/forgel/coding_agent.py — Inspect coder command execution path
- read_file: src/forgel/task_qa.py — Inspect QA sandbox test check path
- read_file: src/forgel/controller.py — Inspect controller test run path
- read_file: src/forgel/repo_init.py — Inspect repo init command path
- search_files: def scenario_selection|SCENARIO_RUNNERS|SCENARIOS|FORGEL_E2E_SCENARIOS @ tests/e2e — Inspect e2e scenario selection and drivers
- read_file: tests/e2e/run_client_terminal_e2e.py — Read terminal e2e driver ending and selection
- search_files: requested =|def main|selected = @ tests/e2e/run_client_terminal_e2e.py — Find terminal e2e scenario selection
- read_file: environment/Dockerfile — Check whether wrapper module is available in sandbox
- search_files: def sandbox_argv|is_wrapped|_exec\(|mount|PYTHONPATH @ src/forgel/sandbox.py — Inspect sandbox mounting and command execution
- read_file: src/forgel/sandbox.py — Inspect sandbox session creation and wrapper availability
- search_files: unittest discover -s tests @ . — Find declared unit commands and direct invocations
- search_files: run_self_hosting_e2e|run_control_e2e|run_release_session_e2e|run_client_terminal_e2e|run_session_e2e|run_client_e2e @ . — Find all references to declared e2e scripts
- search_files: python3 -m forgel.test_wrapper|python .*tests/e2e/run_ @ tests/e2e/README.md — Check documented e2e commands for direct invocations
- search_files: tests/e2e/run_ @ . docs/**/*.md — Find documented direct e2e invocations
- search_files: run_control_e2e @ tests/e2e/README.md — Check control e2e documentation command
- read_file: tests/test_environment.py — Inspect environment tests around e2e commands
- read_file: tests/test_e2e.py — Inspect e2e test checks on declared scripts
- search_files: ADAPTER_UNITTEST|ADAPTER_FORGEL_E2E|ForgelE2EAdapter|UnittestAdapter|scenario_progress @ . — Find all references to project adapters
- search_files: test_wrapper|scenario_progress @ docs/program/agent — See whether a prior task report mentions these files
- search_files: 20261220111927_add-the-structured-test-progress-stream @ docs/program — Find task record for sibling wrapper task
- search_files: 20261219004119_move-this-project-s-own-test-environment|20261220111927_move-this-project-s-own-test-environment @ docs/program — Find any task record for this task
- run: ['ls', 'docs/program/agent'] — List latest agent artifacts to see mature tasks
- search_files: move-this-project-s-own-test-environment @ docs/program/agent — Find any prior artifact for this task title
- run: ['ls', '-la', 'docs/program'] — Inspect program control artifacts and timestamps
- read_file: docs/program/agent/20261219004119_move-this-project-s-own-test-environment.review.md — Read earlier review of the same feature
- read_file: docs/program/agent/20261220111927_add-the-structured-test-progress-stream-.review.md — Read review of sibling task to see scope delivered
- read_file: docs/program/agent/20261220111927_add-the-structured-test-progress-stream-.qa.md — Read QA evidence of sibling task
- read_file: src/forgel/watchdog.py — Inspect how the watchdog consumes live test progress
- read_file: docs/liveness.md — Read liveness documentation for test progress contract
- search_files: live_progress|event_count|recent|test_start|test_finish @ src/forgel — Find all consumers of the test progress event shape
- read_file: docs/program/specs/20261220111927_move-this-project-s-own-test-environment.md — Read the current task spec from disk including end-to-end scope
- search_files: parse_event|event_line|start_event|finish_event|summary_event|live_progress @ . — Find tests that assert exact event shape
- search_files: FORGEL_TEST_EVENT @ . — Find tests consuming wrapper events
- search_files: "seq"|sequence|"order"|"index" @ src/forgel/progress.py — Check existing event ordering field conventions
- search_files: "seq":|"sequence":|"order": @ src/forgel — Find ordering field conventions across engine events
- read_file: tests/e2e/run_client_e2e.py — Estimate runtime and scope of the client e2e declared run
- read_file: tests/e2e/run_self_hosting_e2e.py — Estimate runtime and scope of self-hosting e2e
- read_file: tests/e2e/run_control_e2e.py — Inspect control e2e driver structure for a lightweight real-run test
- read_file: tests/e2e/run_control_e2e.py — Inspect acceptance_e2e scenario to judge cost and feasibility
- read_file: docs/program/agent/20261219004119_add-a-structured-test-progress-stream-on.review.md — Compare old sibling task review to see what new task added
- read_file: docs/program/agent/20261219004119_move-this-project-s-own-test-environment.qa.md — Read old task QA evidence to see coverage already proven
- search_files: FORGEL_E2E_SCENARIOS|::|scenarios @ src/forgel/environment.py — Understand how declared scenario arguments drive the e2e script
- search_files: e2e_scenarios|scenarios\( @ src/forgel — Find how scenario arguments are passed to e2e commands
- read_file: src/forgel/task_qa.py — Check how declared e2e scenarios are passed to the runner
- edit_file: src/forgel/test_wrapper.py — Give every progress event its order in the stream
- edit_file: src/forgel/test_wrapper.py — Consolidate the project's reporting translation into one adapter and keep env prefixes
- edit_file: src/forgel/test_wrapper.py — Keep stripping a leading env wrapper even without assignments
- edit_file: src/forgel/test_wrapper.py — Report an adapter setup failure as a failed run
- edit_file: src/forgel/test_wrapper.py — Record an adapter translation failure without losing the run
- edit_file: src/forgel/test_wrapper.py — Make a failed adaptation fail the overall result
- edit_file: tests/test_project_test_environment.py — Import regex helper for checking unittest's reported total
- edit_file: tests/test_project_test_environment.py — Cover ordering, result fidelity and adaptation failure of the project adapter
- edit_file: tests/test_project_test_environment.py — Demonstrate live per-scenario events for a declared end-to-end driver through the wrapper
- run: ['python3', '-m', 'unittest', 'tests.test_project_test_environment', '-v'] — Run the updated project test-environment tests
- edit_file: src/forgel/test_wrapper.py — Close the child's output stream when reading finishes
- run: ['python3', '-m', 'unittest', 'tests.test_test_progress', '-v'] — Verify wrapper changes against the general test-progress tests
- run: ['env', 'FORGEL_E2E_SCENARIOS=acceptance_e2e', 'python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python', 'tests/e2e/run_control_e2e.py'] — Exercise a real declared end-to-end scenario through the adapter
- run: ['env', 'FORGEL_E2E_SCENARIOS=acceptance_e2e', 'python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_control_e2e.py'] — Run the declared end-to-end acceptance scenario through the wrapper with the available Python executable
- edit_file: src/forgel/test_wrapper.py — Separate the unit runner's internal events from the wrapper's public stream
- edit_file: src/forgel/test_wrapper.py — Let the adapter parse its internal runner events without accepting nested public events
- edit_file: src/forgel/test_wrapper.py — Emit the unit runner's internal events with their own prefix
- edit_file: src/forgel/test_wrapper.py — Translate only this project's own runner and scenario reports
- edit_file: src/forgel/test_wrapper.py — Translate only this project's own runner and scenario reports
- run: ['python3', '-m', 'unittest', 'tests.test_project_test_environment', '-v'] — Verify the internal runner prefix change and updated tests
- run: ['env', 'FORGEL_E2E_SCENARIOS=acceptance_e2e', 'python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_control_e2e.py'] — Confirm the declared scenario stream now contains only its own scenario events
- edit_file: tests/test_project_test_environment.py — Guard against nested wrapper events leaking into the scenario stream
- run: ['python3', '-m', 'unittest', 'tests.test_project_test_environment', 'tests.test_test_progress', '-v'] — Run all affected repository tests after the stream isolation fix
- read_file: src/forgel/test_wrapper.py — Review the final adapter and detection region
- read_file: src/forgel/test_wrapper.py — Review the event stream and parsing region
- read_file: src/forgel/test_wrapper.py — Review the run_wrapped adaptation failure handling
- edit_file: tests/test_project_test_environment.py — Assert the project's two reporting surfaces share one adapter
- run: ['python3', '-m', 'unittest', 'tests.test_project_test_environment', 'tests.test_test_progress'] — Final run of the affected test modules
- run: ['python3', '-m', 'compileall', '-q', 'src/forgel/test_wrapper.py', 'tests/test_project_test_environment.py'] — Check the changed Python files compile cleanly
