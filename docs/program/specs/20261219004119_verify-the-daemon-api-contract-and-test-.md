# Task Spec: Verify the daemon API contract and test-progress reporting in a real end-to-end run

## Document Information

| Field | Value |
|-------|-------|
| Feature | Verify the daemon API contract and test-progress reporting in a real end-to-end run |
| Project | — |
| Task | `20261219004119_verify-the-daemon-api-contract-and-test-` |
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

The daemon API contract (operations, results, structured errors, a real-time event stream, user questions and answers, interruption of a running request and protocol versioning), the removal of the engine's built-in legacy bot, and the rule that every test run reports structured per-test progress through one wrapper are delivered piecewise in this release, but nothing proves them together on the real stack. Without one declared real end-to-end run, a regression in the API surface or a silent return to buffered test output goes unnoticed, and a record that the behaviour was not observed would stand in for proof.

**Outcome:** A declared real end-to-end scenario of the engine drives the real daemon through the documented API contract — every client operation with its results and errors, the live event stream as work happens, user questions and answers including several questions, option choice, multi-select and free text, interruption of a request in flight, the clear report of incompatible protocol versions, and the daemon's own start, stop and status remaining direct command-line operations — confirms the built-in bot is gone, and in the same run shows that every test run it starts reports per-test progress in the project's internal format while the tests execute, through the single wrapper and the project's test-environment adapter, visible to the runtime's liveness supervision before the run ends. The scenario fails non-zero and names the behaviour when either surface regresses, its outcomes are deterministic with state fully reset between scenarios, and no existing test or declared end-to-end scenario is weakened.

## Product Intent

Forgel must expose one documented, versioned daemon API as the surface every client builds on (D-117, D-118), free itself of the built-in bot (D-116), and run every test at every stage through one wrapper that reports structured progress in real time so the runtime always sees how a run is going; this task proves those surfaces on the real product instead of in isolation.

## User Experience

The owner runs the declared end-to-end check and sees the real engine daemon served through the documented API: a message sent, live events and the reply arriving while work runs, questions presented with options and free text and then answered, a running request stopped on interruption, an incompatible client told plainly that versions do not match, the daemon started, stopped and inspected directly from the command line, and no trace of the old built-in bot. At the same time the owner and the runtime see each test's progress appear as the tests execute rather than at the end. When any of that changes, the check fails and says which behaviour broke.

## Roadmap

—

## Goals

- Show the documented daemon API contract working on the real running daemon: operations, results, structured errors, the live event stream, questions and answers, interruption, protocol versioning and the daemon's own direct command-line life cycle.
- Show that the built-in bot is gone from the engine.
- Show that every test run performed in the scenario reports structured per-test progress in real time in the internal format through the single wrapper and the project's test-environment adapter, visible to liveness supervision while the run executes.
- Deliver a deterministic, isolated regression gate that fails and names the behaviour when either surface regresses, without weakening existing coverage.

## Non-Goals

- The SDK project, the client rewrite on the SDK, and the new bot project (later releases of the roadmap).
- A delivery mode in which updates are handed to the new bot by the service instead of the bot fetching them itself, and any bot feature beyond relaying messages, commands and streamed answers.
- Adding a web interface or any further client surface.
- Changing the release, planning or review process, or the content of the daemon API contract beyond what the observed behaviour requires.
- Automated checks that read documentation text; correctness of documentation is established by review.
- Creating, tagging, publishing or deploying any release.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The built-in bot in the engine is legacy and must be removed; a new bot lives in its own separate project. | D-110, D-116 — owner message, item 1, and the closing note |
| — | A separate documented daemon API layer is created from the current client–engine interaction implementation, covering operations, results, errors, a real-time event stream (streaming), user questions and answers, request interruption and protocol versioning. | D-111, D-117 — owner message, item 2 |
| — | The daemon's own life cycle (start, stop, status) stays a direct command-line operation; all client operations work through the daemon API. | D-112 — owner message, item 2; recorded owner answer to q-8399274988fb |
| — | The machine-readable parameterised command surface is no longer the client's entry point: client operations go through the daemon API, leaving the daemon's life-cycle operations on the command line. | D-118 — owner request, items 2 and 4 |
| — | e2e rules are binding on plans, specifications, acceptance criteria, implementation, verification, review and release audit: every scenario has a deterministic verifiable outcome (change the criterion or delete the scenario with justification), and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | D-122 — owner message introducing the binding e2e rules |
| — | Automated checks that read documentation text are forbidden; documentation correctness is established by review of the text. | D-123 — owner messages on the rule prohibiting documentation checks |
| — | Verification must be a full end-to-end run on the real product stack; verification on stand-ins or simulated input does not count, and a regression must fail the check. | D-019, D-020, D-051, D-071 |

## Functional Requirements

- **FR-1**: R0: The project's declared end-to-end set contains a scenario that starts the real engine daemon and exercises it through the documented API contract, with no stand-in for the daemon, the runtime, the control state or the test environment; only genuinely external services may be scripted, and every outcome is observed from that real run.
- **FR-2**: R1: In that run every client operation the contract describes returns the result the contract describes, a request the daemon rejects yields a structured error describing the failure, and the daemon keeps serving further operations afterwards.
- **FR-3**: R2: Starting, stopping and reporting the status of the daemon remain direct command-line operations, and after a stop and a fresh start the daemon still sees the work recorded before the restart.
- **FR-4**: R3: A client announcing a protocol version the daemon does not support is told clearly that the versions are incompatible instead of failing obscurely, while a client with a supported version is served normally.
- **FR-5**: R4: While a request is in flight, progress events and the reply arrive on the daemon's real-time stream before the request completes, reflecting the work as it happens, without the client polling.
- **FR-6**: R5: Questions reach the client as a list of options with the possibility of a free-text answer, several questions at once are presented as a list, a multi-select question accepts several chosen options together with optional free text, and submitting the chosen and typed answers resumes the work with those answers.
- **FR-7**: R6: An interruption requested by the client while a request runs is reported to the client, the request stops promptly, and the daemon keeps serving subsequent operations.
- **FR-8**: R7: The engine offers no behaviour of its built-in bot, and nothing present in the engine — configuration, secret entries, health behaviour, deployment settings, tests or documentation — describes or exposes a built-in bot.
- **FR-9**: R8: Every test run the scenario performs reports structured per-test progress in the project's internal format — test started, test finished, status and duration — as the tests execute, in real time and not assembled after the run ends.
- **FR-10**: R9: Every test run the scenario performs is started through the project's single test wrapper, which starts what the project's test environment needs and whose adapter for that environment converts native progress into the internal format; no test run bypasses it.
- **FR-11**: R10: The per-test progress of a test run that is still executing is available to the runtime's liveness supervision before that run ends, so a stalled run becomes visible while it is running.
- **FR-12**: R11: When per-test progress reporting regresses — a run finishing without structured per-test events, or delivering them only after completion — the declared scenario fails.
- **FR-13**: R12: The declared scenario fails with a non-zero outcome and names the affected behaviour when any verified behaviour regresses: a contract operation or its result, a structured error, a live streamed event, a question or answer, an interruption, the version-mismatch report, the absence of the built-in bot, or the per-test progress reporting.
- **FR-14**: R13: Every scenario has an outcome that is deterministic and can be verified reliably; state — daemon data, recorded work and temporary state — is fully reset between scenarios or related groups so running order cannot change an outcome, and the reset cost stays proportionate to the goal it serves.
- **FR-15**: R14: Existing unit tests and already declared end-to-end scenarios stay present and are not weakened, skipped or removed except scenarios the owner explicitly ordered removed, and the new scenario belongs to the project's declared end-to-end set.

## User Stories

- As the owner I want one declared real end-to-end check that serves the daemon through its documented API and shows the live stream, questions and answers, interruption and the absent built-in bot working, so that the contract is proven on the real product and not only in unit tests.
- As the runtime's liveness supervision I want every test run started by that check to report each test's start, finish, status and duration while it happens, through the single wrapper, so that a stalled run is visible before it ends.
- As the release auditor I want the check to fail and name the behaviour when the API contract or the progress reporting regresses, with deterministic outcomes and reset state, so that a regression cannot hide behind a flaky or order-dependent run.

## Acceptance Criteria

- **AC-1**: A0: The declared end-to-end scenario runs the real daemon and, for every client operation of the documented contract, the described result is returned; a rejected request returns a structured error and the daemon serves further operations afterwards. Judged by the repository test gate.
- **AC-2**: A1: Starting, stopping and checking the daemon status are performed as direct command-line operations, and after a stop and fresh start the previously recorded work is still visible to the daemon. Judged by the repository test gate.
- **AC-3**: A2: A client announcing an unsupported protocol version is told clearly that the versions are incompatible, while a client with a supported version is served. Judged by the repository test gate.
- **AC-4**: A3: Events and the reply for an in-flight request arrive on the real-time stream before the request completes, and the events show progress as the work happens with no polling client. Judged by the repository test gate.
- **AC-5**: A4: Questions reach the client — several at once, single choice, multi-select and free text — and submitting chosen and typed answers resumes the work with those answers. Judged by the repository test gate.
- **AC-6**: A5: An interruption of a running request is reported to the client, the request stops promptly, and the following operations still succeed. Judged by the repository test gate.
- **AC-7**: A6: Neither the run nor the engine's configuration, health behaviour, deployment settings, tests or documentation exposes or describes a built-in bot. Judged by review of the observed run output and the remaining engine artefacts.
- **AC-8**: A7: The tests the scenario launches emit per-test progress events in the internal format while they execute, with each test's start, finish, status and duration visible before that run ends. Judged by the repository test gate.
- **AC-9**: A8: Every test run launched during the declared run goes through the single wrapper and the project's test-environment adapter, and no run is launched outside them. Judged by review of the observed progress stream together with the run outcome.
- **AC-10**: A9: The per-test progress of a test run is observed by the runtime's liveness supervision while that run is still executing. Judged by the repository test gate.
- **AC-11**: A10: A run in which per-test progress is suppressed, or delivered only after completion, makes the declared scenario fail. Judged by the repository test gate against that deliberately regressed case.
- **AC-12**: A11: A regression in any verified contract behaviour or in per-test progress makes the declared scenario end with a non-zero outcome and names the affected behaviour. Judged by the repository test gate and its failure output.
- **AC-13**: A12: Repeating the scenario, and running it in different orders together with the other declared scenarios, yields the same outcomes; no state carries over between scenarios and the reset cost stays proportionate to the goal. Judged by repeated runs of the declared scenario and review of the reset.
- **AC-14**: A13: The declared end-to-end set contains the new scenario, and every previously declared unit test and end-to-end scenario remains present and unweakened, except those the owner explicitly ordered removed. Judged by the repository test gate and the declared end-to-end set.

## Work Packages

### 1. Contract operations, errors, life cycle and versioning on the real daemon
- R0: The project's declared end-to-end set contains a scenario that starts the real engine daemon and exercises it through the documented API contract, with no stand-in for the daemon, the runtime, the control state or the test environment; only genuinely external services may be scripted, and every outcome is observed from that real run.
- R1: In that run every client operation the contract describes returns the result the contract describes, a request the daemon rejects yields a structured error describing the failure, and the daemon keeps serving further operations afterwards.
- R2: Starting, stopping and reporting the status of the daemon remain direct command-line operations, and after a stop and a fresh start the daemon still sees the work recorded before the restart.
- R3: A client announcing a protocol version the daemon does not support is told clearly that the versions are incompatible instead of failing obscurely, while a client with a supported version is served normally.
- A0: The declared end-to-end scenario runs the real daemon and, for every client operation of the documented contract, the described result is returned; a rejected request returns a structured error and the daemon serves further operations afterwards. Judged by the repository test gate.
- A1: Starting, stopping and checking the daemon status are performed as direct command-line operations, and after a stop and fresh start the previously recorded work is still visible to the daemon. Judged by the repository test gate.
- A2: A client announcing an unsupported protocol version is told clearly that the versions are incompatible, while a client with a supported version is served. Judged by the repository test gate.

### 2. Live interaction surfaces: event stream, questions and answers, interruption
- R4: While a request is in flight, progress events and the reply arrive on the daemon's real-time stream before the request completes, reflecting the work as it happens, without the client polling.
- R5: Questions reach the client as a list of options with the possibility of a free-text answer, several questions at once are presented as a list, a multi-select question accepts several chosen options together with optional free text, and submitting the chosen and typed answers resumes the work with those answers.
- R6: An interruption requested by the client while a request runs is reported to the client, the request stops promptly, and the daemon keeps serving subsequent operations.
- A3: Events and the reply for an in-flight request arrive on the real-time stream before the request completes, and the events show progress as the work happens with no polling client. Judged by the repository test gate.
- A4: Questions reach the client — several at once, single choice, multi-select and free text — and submitting chosen and typed answers resumes the work with those answers. Judged by the repository test gate.
- A5: An interruption of a running request is reported to the client, the request stops promptly, and the following operations still succeed. Judged by the repository test gate.

### 3. Absence of the legacy built-in bot
- R7: The engine offers no behaviour of its built-in bot, and nothing present in the engine — configuration, secret entries, health behaviour, deployment settings, tests or documentation — describes or exposes a built-in bot.
- A6: Neither the run nor the engine's configuration, health behaviour, deployment settings, tests or documentation exposes or describes a built-in bot. Judged by review of the observed run output and the remaining engine artefacts.

### 4. Per-test progress reporting through the single wrapper
- R8: Every test run the scenario performs reports structured per-test progress in the project's internal format — test started, test finished, status and duration — as the tests execute, in real time and not assembled after the run ends.
- R9: Every test run the scenario performs is started through the project's single test wrapper, which starts what the project's test environment needs and whose adapter for that environment converts native progress into the internal format; no test run bypasses it.
- R10: The per-test progress of a test run that is still executing is available to the runtime's liveness supervision before that run ends, so a stalled run becomes visible while it is running.
- R11: When per-test progress reporting regresses — a run finishing without structured per-test events, or delivering them only after completion — the declared scenario fails.
- A7: The tests the scenario launches emit per-test progress events in the internal format while they execute, with each test's start, finish, status and duration visible before that run ends. Judged by the repository test gate.
- A8: Every test run launched during the declared run goes through the single wrapper and the project's test-environment adapter, and no run is launched outside them. Judged by review of the observed progress stream together with the run outcome.
- A9: The per-test progress of a test run is observed by the runtime's liveness supervision while that run is still executing. Judged by the repository test gate.
- A10: A run in which per-test progress is suppressed, or delivered only after completion, makes the declared scenario fail. Judged by the repository test gate against that deliberately regressed case.

### 5. Regression failure, determinism and preserved coverage
- R12: The declared scenario fails with a non-zero outcome and names the affected behaviour when any verified behaviour regresses: a contract operation or its result, a structured error, a live streamed event, a question or answer, an interruption, the version-mismatch report, the absence of the built-in bot, or the per-test progress reporting.
- R13: Every scenario has an outcome that is deterministic and can be verified reliably; state — daemon data, recorded work and temporary state — is fully reset between scenarios or related groups so running order cannot change an outcome, and the reset cost stays proportionate to the goal it serves.
- R14: Existing unit tests and already declared end-to-end scenarios stay present and are not weakened, skipped or removed except scenarios the owner explicitly ordered removed, and the new scenario belongs to the project's declared end-to-end set.
- A11: A regression in any verified contract behaviour or in per-test progress makes the declared scenario end with a non-zero outcome and names the affected behaviour. Judged by the repository test gate and its failure output.
- A12: Repeating the scenario, and running it in different orders together with the other declared scenarios, yields the same outcomes; no state carries over between scenarios and the reset cost stays proportionate to the goal. Judged by repeated runs of the declared scenario and review of the reset.
- A13: The declared end-to-end set contains the new scenario, and every previously declared unit test and end-to-end scenario remains present and unweakened, except those the owner explicitly ordered removed. Judged by the repository test gate and the declared end-to-end set.

## End-to-end Scope

—

## Scope Boundaries

- One declared real end-to-end scenario of the engine that exercises the daemon API contract against the real running daemon on the full local stack.
- The same run showing that every test run it starts reports structured per-test progress in the project's internal format while the tests execute, through the single wrapper and the project's test-environment adapter, visible to liveness supervision before the run ends.
- Declaring the scenario in the project's end-to-end set and making it fail when either surface regresses.
- Delivering any behaviour on the verified surfaces that the run shows to be missing, so the required outcome is actually observed rather than recorded as unobserved.
- Keeping every existing unit test and declared end-to-end scenario present and unweakened.
- The SDK project, the client rewrite on the SDK, and the new bot project (later releases of the roadmap).
- A delivery mode in which updates are handed to the new bot by the service instead of the bot fetching them itself, and any bot feature beyond relaying messages, commands and streamed answers.
- Adding a web interface or any further client surface.
- Changing the release, planning or review process, or the content of the daemon API contract beyond what the observed behaviour requires.
- Automated checks that read documentation text; correctness of documentation is established by review.
- Creating, tagging, publishing or deploying any release.

## Risks

- If the contract surfaces (event stream, questions, interruption, versioning) are incomplete or diverge from the documented contract, the scenario fails; the missing behaviour must be delivered rather than the criterion weakened.
- Live observations such as events arriving before a request completes can be non-deterministic; the binding determinism rule requires changing the criterion to something reliably verifiable rather than adding tolerance.
- The project's test environment may buffer its output, which would prevent progress from appearing while tests execute; the adapter must then change how the run is started rather than accept delayed progress.
- Resetting daemon state between scenarios may grow slow; the proportionate-cost rule requires a different reset approach instead of accepting the cost.
- Removing the built-in bot may leave health, deployment or configuration references not yet cleaned by earlier tasks, failing the absence check.
- Scope pressure to skip the verification and accept a record that the behaviour was not observed must be resisted; that is never acceptance.

## Open Questions

- None.

## Assumptions

- The daemon API contract, the real-time event stream, user questions and answers, interruption, protocol versioning and the removal of the built-in bot are delivered by the other tasks of this release; the single test wrapper, the internal per-test progress format and the project's test-environment adapter are delivered by the test-environment tasks of the same release.
- The new scenario joins the engine's existing self-hosting end-to-end set; for this run the live model service may be replaced by the project's scripted model behaviour, while the daemon, runtime, control state and test environment remain the real ones.
- Removal of the built-in bot covers its logic, configuration, secret entries, health behaviour, deployment references, tests and documentation.
- The project's test environment is exercised through the single wrapper with an adapter for that environment, without changing what the tests assert.
- No new project repository is created by this task; the SDK and the new bot projects belong to later releases of the roadmap.

## Related Documents

- FORGEL.md
- AGENTS.md
- environment.yaml
- docs/liveness.md

## Revision History

- 1.0.0 — initial specification for the release's final real end-to-end verification of the daemon API contract and of per-test progress reporting.
- 1.0.1 — requirements and acceptance grouped into five work packages of at most four acceptance criteria each, with integer work package indices and no implementation detail in requirement text.
- 1.0.2 — every work package carries an explicit title.
- 1.0.3 — non-goal reworded without implementation detail.
