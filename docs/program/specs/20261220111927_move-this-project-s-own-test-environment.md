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
