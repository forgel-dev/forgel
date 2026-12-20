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
