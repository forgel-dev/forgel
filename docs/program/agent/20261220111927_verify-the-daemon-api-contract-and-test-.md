# Agent Run: Verify the daemon API contract and test-progress reporting in a real end-to-end run

- Task: `20261220111927_verify-the-daemon-api-contract-and-test-`
- Status: `done`
- Repository: `main`
- Steps: 176
- Finished: 2026-12-20T13:41:57+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The verification keeps the daemon paused through the documented `pause` operation while scenario work runs, so the real daemon serves every client operation without starting background task work in the middle of the checks; start, status and stop still go only through its direct life-cycle operations.
- The interruption scenario expects the contract's step-boundary behaviour: the answer step in progress finishes streaming, then the request ends interrupted with the text delivered so far recorded as the interrupted answer and the next request starting no later step.
- The list of several pending questions is shown in the contract's no-project scope across two projects, because the engine keeps one pending question per asking agent at a time.
- The deterministic model stand-in is the engine's file bridge driven by the script, since the external model provider is the only element that may be substituted.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 176
- Estimated input tokens (all calls): 43884686
- Provider input/output tokens: 54708688 / 155243
- Provider cache hit/miss tokens: 54338432 / 370256
- Estimated prompt at the end: 388510 tokens
- State: not needed

## Specification (`docs/program/specs/20261220111927_verify-the-daemon-api-contract-and-test-.md`)

# Task Spec: Verify the daemon API contract and test-progress reporting in a real end-to-end run

## Document Information

| Field | Value |
|-------|-------|
| Feature | Verify the daemon API contract and test-progress reporting in a real end-to-end run |
| Project | — |
| Task | `20261220111927_verify-the-daemon-api-contract-and-test-` |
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

The release delivers a documented daemon API contract — operations, results, errors, live event delivery, user questions and answers, interruption and protocol versioning — and one test-progress path that reports structured progress to the watchdog while tests run. Nothing yet proves that a client knowing only that contract can drive a real running daemon through all of it, or that test progress really reaches the watchdog while a run is still in progress rather than as one report at the end. Without that proof the contract can satisfy local checks and still be unusable, and progress reporting can look correct while being buffered. The engine's declared end-to-end scenario set also contains no entry that executes this proof, so nothing in the full audit run exercises it.

**Outcome:** The engine's declared end-to-end scenario set gains a declared end-to-end entry with its own named scenarios that starts, checks and stops the real local daemon through the daemon's own direct life-cycle operations while a client restricted to the documented contract performs the documented client operations against it: sending a message, receiving streamed replies and live work progress, meeting a contract-defined error and surviving it, receiving an agent question with options, a list of several questions, a multi-select answer and a free-text answer, interrupting an in-flight request, and getting a clear statement when the protocol version is not supported. The same run shows structured test-progress events reaching the watchdog while the run is still going, fails whenever a verified behaviour or the progress reporting regresses, gives every scenario a deterministic and reliably verifiable outcome, resets state so scenario order cannot change results, relies on nothing from the removed built-in Telegram bot, and offers no automated check that reads documentation text as evidence. Because the entry and its scenarios are declared in the engine's end-to-end set, the release audit runs them together with the rest of that set.

## Product Intent

Forgel should expose one stable, documented daemon API as the single client surface, with the daemon's own start, stop and status remaining direct life-cycle operations, and every test at every stage must be observable as it happens through structured progress events handed to the watchdog. This task supplies the real end-to-end evidence that the contract and that progress reporting work on the full local product stack and keep working.

## User Experience

The owner starts, checks and stops the daemon with the daemon's own direct life-cycle operations. A client built from the documented contract alone talks to the running daemon and sees replies and live progress arrive while work is in flight, answers agent questions — a single choice, a multi-choice list, several selected choices, or free text — interrupts a running request, and receives a clear statement of a protocol incompatibility instead of an obscure failure. In the same declared verification the owner sees structured test progress reaching the watchdog while the run is still going, the same outcome for a scenario run alone as inside the whole set, and the run turning red as soon as a verified behaviour or the progress reporting regresses. The owner also sees this verification listed with the rest of the declared end-to-end scenarios, so the audit of the release runs it.

## Roadmap

—

## Goals

- Deliver the declared real end-to-end verification of the daemon API contract as a declared entry with named scenarios inside the engine's end-to-end scenario set, so the release audit runs it.
- Prove, against the real local daemon and a client bound to the documented contract only, the documented operations, results, error reporting, live event delivery, user questions and answers including multi-select and free text, interruption, and protocol version reporting.
- Keep daemon start, stop and status with the daemon's own direct life-cycle operations while every client action goes through the contract.
- Prove that structured test-progress events reach the watchdog while the verification run is in progress.
- Give every scenario a deterministic, reliably verifiable outcome with full state reset between scenarios or groups, and make the run fail on regression.
- Keep the verification free of automated checks that read documentation text and free of any dependence on the removed built-in Telegram bot.

## Non-Goals

- Adding or changing documented operations beyond what the verification must exercise; this task proves the contract instead of extending it
- The SDK for the daemon API in its own new repository, the rewrite of the terminal client onto it, and the new Telegram bot in its own new repository (later releases recorded on the roadmap)
- Any change to the terminal client
- Any Telegram-related verification or dependence on Telegram
- Redefining the structured test-progress event format or the single progress-reporting path delivered earlier in this release
- Changing the watchdog rules about missing verdicts and missing answers delivered by another task of this release
- Presets or ready-made adapters for other test environments
- Automated checks that read documentation text
- Replacing the daemon, its storage or the client with stubs, fake screens or recorded transcripts

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The built-in Telegram bot in the engine is legacy and must be removed; it is replaced by a new bot in its own separate repository. | D-110 / D-116, owner message, refactor request item 1 and closing note |
| — | A separate documented daemon API layer covers operations, results, errors, a real-time event stream, user questions and answers, request interruption and protocol versioning. | D-111 / D-117 / D-124, owner refactor request item 2 |
| — | The daemon's own life cycle (start, stop, status) stays a direct operation of the daemon; all client operations work through the daemon API. | D-112, owner message item 2 |
| — | The machine-readable parameterised command surface is no longer the client's entry point; client operations go through the daemon API, and the command surface keeps the daemon's life-cycle operations. | D-118 / D-127, owner refactor request items 2 and 4 |
| — | User messages and all client commands are processed inside the daemon's single main loop; the command surface only forwards the call. | D-120, earlier owner message on moving handling into the daemon |
| — | Every end-to-end scenario has a deterministic, reliably verifiable outcome (change the criterion or remove the scenario with recorded justification), and state is fully reset between scenarios or related groups with a reset cost proportionate to the goal. | D-122, owner message introducing the binding end-to-end rules |
| — | Automated tests that read documentation files are forbidden; documentation correctness and sufficiency are established by review of the text. | D-123, owner messages on prohibiting documentation tests |
| — | Any test at any stage runs only through one internal test-progress path that emits structured real-time progress events suitable for the watchdog. | D-129, owner replan request item 1 |
| — | Test environment setup rule: an adapter for that progress path comes first, tests report progress in real time without buffered accumulation and are converted into the internal format simultaneously; no presets are offered. | D-130, owner replan request item 2 |
| — | A single invocation path runs any tests at any stage, and the project's own test environment is reconfigured onto an adapter for it. | D-131, owner replan request items 3 and 4 |
| — | All existing tasks of the release are kept and the watchdog fix is added as an additional task rather than replacing existing work. | D-132, owner latest replan request |
| — | A model answer without a valid verdict is re-asked until a valid verdict arrives, with no counter for that case; no answer at all uses the existing attempt counter and stops after five calls without any answer; both the command path and the model path behave identically. | D-133, D-134, D-135, owner latest replan request items 1–3 |
| — | Owner decisions D-120..D-127 in FORGEL.md are binding. | D-092 / D-099, owner message |

## Functional Requirements

- **FR-1**: The declared end-to-end verification starts, checks the status of and stops the daemon only through the daemon's own direct life-cycle operations.
- **FR-2**: Every client action in the verification — sending a message, receiving replies and live progress, answering a question, interrupting, inspecting attached projects, and reading task and release state — is performed through the documented daemon API against a running daemon by a client that uses nothing but that documented contract.
- **FR-3**: The verification runs against the real local daemon with its real storage and services; only the genuinely external model provider may be supplied by a deterministic stand-in.
- **FR-4**: The verification exercises the documented client operations and confirms that each returns the result the contract documents for it: sending a message, streamed reply, live work and progress events, asking and answering agent questions, interrupting a request, selecting and inspecting projects, and reading task and release state.
- **FR-5**: The verification confirms the contract's error reporting: an operation invoked with an argument the contract defines as invalid yields the error the contract defines, the daemon reports it and keeps running, and it serves later operations normally.
- **FR-6**: The verification fails the run when any confirmed operation stops returning its documented result or its documented error.
- **FR-7**: The verification shows that events, live work progress and replies reach the connected client while the work producing them is still in progress, before the producing operation completes.
- **FR-8**: The verification confirms that events arrive in the order the daemon produced them and that a client receives them by subscribing rather than by asking repeatedly.
- **FR-9**: The verification shows an agent question reaching the client through the contract with its offered options, several questions arriving as a list, a multi-select question answered with several choices, and a free-text answer accepted alongside option selection.
- **FR-10**: The verification shows the daemon continuing after the client's answer, with the recorded answer matching the choice or the text the client supplied.
- **FR-11**: The verification shows an in-flight request interrupted through the contract: the daemon stops work on that request, reports it as interrupted, and serves later operations normally.
- **FR-12**: The verification shows that a client naming a protocol version the daemon does not support receives a clear statement of the incompatibility instead of an unexplained failure, and that the daemon stays usable afterwards.
- **FR-13**: The verification confirms that the daemon reports its protocol version through the contract so that a client can compare it with its own before beginning work.
- **FR-14**: The verification is delivered as one declared entry of the engine's declared end-to-end scenario set with its own named scenarios, so the release audit runs those scenarios together with the rest of the set.
- **FR-15**: The verification produces structured real-time test-progress events for the scenarios it runs — which test started, which finished, its status and its duration — of the kind every test stage must report.
- **FR-16**: The verification shows those structured progress events reaching the watchdog as they are produced, so the watchdog observes progress before the run completes, not as a single report delivered at the end.
- **FR-17**: A run that produces no structured progress events is not a successful verification, and losing the progress reporting during the run fails it.
- **FR-18**: Every scenario of this verification has an outcome that is deterministic and can be verified reliably; where reliability is not achievable the criterion is changed to one that is verifiable, and where that is not possible the scenario is removed with its justification recorded.
- **FR-19**: State is fully reset between scenarios or between related groups of scenarios so that the order of execution cannot affect any outcome; a scenario run on its own yields the same outcome as inside the whole set, and the cost of the reset stays proportionate to the goal it serves.
- **FR-20**: The verification fails the run when a verified contract behaviour or the progress reporting regresses.
- **FR-21**: Correctness and sufficiency of the daemon API documentation are established by reading and reviewing its text; no automated check that reads documentation text is offered or accepted as evidence for this work.
- **FR-22**: The verification relies on no behaviour of the removed built-in Telegram bot and completes with no Telegram component present.

## User Stories

- As the owner I want the daemon started, checked and stopped by its own direct life-cycle operations while every client action goes through the documented contract, so that the contract really is the single client surface.
- As a third-party client author I want a real end-to-end run proving that the documented operations, live events, questions and answers, interruption and error reporting work against the running daemon, so that a client can be built from the documented contract alone.
- As the owner I want the verification to report structured test progress into the watchdog while the run is still going, so that I see progress followed live and a run without it fail.
- As the owner I want the verification to fail on regression and to give the same result whatever order its scenarios run in, so that its green result is trustworthy evidence.
- As the owner I want the verification declared with the rest of the engine's end-to-end scenarios, so that the release audit actually runs it.

## Acceptance Criteria

- **AC-1**: The declared end-to-end run starts, checks the status of and stops the daemon using only the daemon's own direct life-cycle operations, and performs every client action of its scenarios through the documented contract.
- **AC-2**: The scenario set completes against the real local daemon with its real storage and services, with the client interacting only through the documented contract.
- **AC-3**: The run exercises each documented client operation named in the requirements and obtains the documented result for each of them.
- **AC-4**: An operation invoked with a contract-invalid argument yields the contract-defined error, and the daemon then serves subsequent operations normally.
- **AC-5**: The run fails when any confirmed operation stops returning its documented result or its documented error.
- **AC-6**: During the run the connected client receives live work progress and the reply while work is still in progress, before the producing operation completes.
- **AC-7**: Received events appear in the order the daemon produced them and arrive by subscription without the client asking repeatedly.
- **AC-8**: The run shows an agent question arriving with its options, several questions as a list, a multi-select question answered with several choices and a free-text answer, and shows the daemon continuing with the recorded answer matching what the client supplied.
- **AC-9**: The run shows an in-flight request interrupted through the contract, reported as interrupted, and the daemon serving later operations normally.
- **AC-10**: A client naming a protocol version the daemon does not support receives a clear incompatibility statement, and the daemon stays usable afterwards.
- **AC-11**: The daemon's protocol version is readable through the contract and a client compares it with its own before work begins.
- **AC-12**: Structured progress events are produced for every scenario the verification executes, carrying per-test start, completion, status and duration.
- **AC-13**: The watchdog observes the structured progress events while the run is still in progress, not only after it has finished.
- **AC-14**: A run without structured progress events is not accepted as a successful verification, and losing the progress reporting during the run fails it.
- **AC-15**: Every scenario has a deterministic, reliably verifiable outcome, and any scenario removed because its outcome cannot be verified reliably is recorded together with its justification.
- **AC-16**: Running a single scenario on its own yields the same outcome as running the whole set, showing full state reset between scenarios or groups at a proportionate cost.
- **AC-17**: The run fails whenever a verified contract behaviour or the progress reporting regresses.
- **AC-18**: The new entry and its named scenarios are declared in the engine's end-to-end scenario set, and the release audit's full run executes them together with the rest of that set.
- **AC-19**: Review of the delivered verification confirms that the API documentation is judged by reading its text and that no automated check reading documentation text is offered as evidence.
- **AC-20**: The run completes with no built-in Telegram bot present and depends on no Telegram behaviour.

## Work Packages

### 1. Daemon life cycle and client surface
- The declared end-to-end verification starts, checks the status of and stops the daemon only through the daemon's own direct life-cycle operations.
- Every client action in the verification — sending a message, receiving replies and live progress, answering a question, interrupting, inspecting attached projects, and reading task and release state — is performed through the documented daemon API against a running daemon by a client that uses nothing but that documented contract.
- The verification runs against the real local daemon with its real storage and services; only the genuinely external model provider may be supplied by a deterministic stand-in.
- The declared end-to-end run starts, checks the status of and stops the daemon using only the daemon's own direct life-cycle operations, and performs every client action of its scenarios through the documented contract.
- The scenario set completes against the real local daemon with its real storage and services, with the client interacting only through the documented contract.

### 2. Documented operations, results and error reporting
- The verification exercises the documented client operations and confirms that each returns the result the contract documents for it: sending a message, streamed reply, live work and progress events, asking and answering agent questions, interrupting a request, selecting and inspecting projects, and reading task and release state.
- The verification confirms the contract's error reporting: an operation invoked with an argument the contract defines as invalid yields the error the contract defines, the daemon reports it and keeps running, and it serves later operations normally.
- The verification fails the run when any confirmed operation stops returning its documented result or its documented error.
- The run exercises each documented client operation named in the requirements and obtains the documented result for each of them.
- An operation invoked with a contract-invalid argument yields the contract-defined error, and the daemon then serves subsequent operations normally.
- The run fails when any confirmed operation stops returning its documented result or its documented error.

### 3. Live delivery of events, replies and progress
- The verification shows that events, live work progress and replies reach the connected client while the work producing them is still in progress, before the producing operation completes.
- The verification confirms that events arrive in the order the daemon produced them and that a client receives them by subscribing rather than by asking repeatedly.
- During the run the connected client receives live work progress and the reply while work is still in progress, before the producing operation completes.
- Received events appear in the order the daemon produced them and arrive by subscription without the client asking repeatedly.

### 4. Questions, answers and interruption
- The verification shows an agent question reaching the client through the contract with its offered options, several questions arriving as a list, a multi-select question answered with several choices, and a free-text answer accepted alongside option selection.
- The verification shows the daemon continuing after the client's answer, with the recorded answer matching the choice or the text the client supplied.
- The verification shows an in-flight request interrupted through the contract: the daemon stops work on that request, reports it as interrupted, and serves later operations normally.
- The run shows an agent question arriving with its options, several questions as a list, a multi-select question answered with several choices and a free-text answer, and shows the daemon continuing with the recorded answer matching what the client supplied.
- The run shows an in-flight request interrupted through the contract, reported as interrupted, and the daemon serving later operations normally.

### 5. Protocol compatibility
- The verification shows that a client naming a protocol version the daemon does not support receives a clear statement of the incompatibility instead of an unexplained failure, and that the daemon stays usable afterwards.
- The verification confirms that the daemon reports its protocol version through the contract so that a client can compare it with its own before beginning work.
- A client naming a protocol version the daemon does not support receives a clear incompatibility statement, and the daemon stays usable afterwards.
- The daemon's protocol version is readable through the contract and a client compares it with its own before work begins.

### 6. Test progress reaching the watchdog
- The verification produces structured real-time test-progress events for the scenarios it runs — which test started, which finished, its status and its duration — of the kind every test stage must report.
- The verification shows those structured progress events reaching the watchdog as they are produced, so the watchdog observes progress before the run completes, not as a single report delivered at the end.
- A run that produces no structured progress events is not a successful verification, and losing the progress reporting during the run fails it.
- Structured progress events are produced for every scenario the verification executes, carrying per-test start, completion, status and duration.
- The watchdog observes the structured progress events while the run is still in progress, not only after it has finished.
- A run without structured progress events is not accepted as a successful verification, and losing the progress reporting during the run fails it.

### 7. Determinism, isolation and regression guard
- Every scenario of this verification has an outcome that is deterministic and can be verified reliably; where reliability is not achievable the criterion is changed to one that is verifiable, and where that is not possible the scenario is removed with its justification recorded.
- State is fully reset between scenarios or between related groups of scenarios so that the order of execution cannot affect any outcome; a scenario run on its own yields the same outcome as inside the whole set, and the cost of the reset stays proportionate to the goal it serves.
- The verification fails the run when a verified contract behaviour or the progress reporting regresses.
- Every scenario has a deterministic, reliably verifiable outcome, and any scenario removed because its outcome cannot be verified reliably is recorded together with its justification.
- Running a single scenario on its own yields the same outcome as running the whole set, showing full state reset between scenarios or groups at a proportionate cost.
- The run fails whenever a verified contract behaviour or the progress reporting regresses.

### 8. Declared end-to-end entry and audit coverage
- The verification is delivered as one declared entry of the engine's declared end-to-end scenario set with its own named scenarios, so the release audit runs those scenarios together with the rest of the set.
- The new entry and its named scenarios are declared in the engine's end-to-end scenario set, and the release audit's full run executes them together with the rest of that set.

### 9. Documentation judged by review and absence of the legacy bot
- Correctness and sufficiency of the daemon API documentation are established by reading and reviewing its text; no automated check that reads documentation text is offered or accepted as evidence for this work.
- The verification relies on no behaviour of the removed built-in Telegram bot and completes with no Telegram component present.
- Review of the delivered verification confirms that the API documentation is judged by reading its text and that no automated check reading documentation text is offered as evidence.
- The run completes with no built-in Telegram bot present and depends on no Telegram behaviour.

## End-to-end Scope

—

## Scope Boundaries

- A new declared end-to-end entry and its named scenarios, part of the engine's declared end-to-end set and separate from product code, for the documented daemon API contract
- The real local daemon with its real storage and services, and a client that uses only the documented contract
- Documented client operations, their documented results and documented error reporting
- Live delivery of events, replies and work progress to the connected client while work is in flight
- Agent questions and answers: a single option, several questions as a list, a multi-select answer, and free text
- Interruption of an in-flight request and the daemon continuing to serve afterwards
- Clear reporting of an unsupported protocol version, and reading the daemon's protocol version through the contract
- Structured test-progress events produced while the scenarios run and received by the watchdog during the run
- Deterministic, reliably verifiable outcomes per scenario and full state reset between scenarios or related groups
- The verification failing when a verified behaviour or the progress reporting regresses
- Daemon start, status and stop kept as the daemon's own direct life-cycle operations while every client action in the verification goes through the contract
- Registration of the new entry and its named scenarios in the engine's declared end-to-end set so the release audit executes them
- Adding or changing documented operations beyond what the verification must exercise; this task proves the contract instead of extending it
- The SDK for the daemon API in its own new repository, the rewrite of the terminal client onto it, and the new Telegram bot in its own new repository (later releases recorded on the roadmap)
- Any change to the terminal client
- Any Telegram-related verification or dependence on Telegram
- Redefining the structured test-progress event format or the single progress-reporting path delivered earlier in this release
- Changing the watchdog rules about missing verdicts and missing answers delivered by another task of this release
- Presets or ready-made adapters for other test environments
- Automated checks that read documentation text
- Replacing the daemon, its storage or the client with stubs, fake screens or recorded transcripts

## Risks

- If the declared end-to-end entry and its named scenarios are not registered in the engine's end-to-end set, the verification is left out of the release audit's full run even though its scenarios exist.
- If the daemon API, the live event delivery, the question flow or the progress reporting is still incomplete when this task runs, the verification will fail; that is the intended signal, and the fix belongs to the task that owns the behaviour rather than to a weaker scenario.
- Buffered or accumulated test-progress output would let the watchdog see progress only after completion and would fail this task; detecting exactly that is the purpose of the verification.
- Driving a real daemon process may hit process, timing or local port constraints; replacing the daemon with an in-process fake would invalidate the verification.
- The deterministic stand-in may not be able to provoke a multi-question flow, a multi-select answer or an interruption reliably enough; scenario content must stay within what the stand-in can drive without stubbing the product.
- A reset that rebuilds all daemon state per scenario would grow out of proportion to the goal and force a different isolation approach.
- Removing a scenario because its outcome cannot be verified reliably requires recorded justification and must not quietly shrink coverage of the contract.
- Protocol-version handling is also covered at the unit level; repeating it here can surface inconsistencies between the documented contract and the implemented behaviour.

## Open Questions

- None.

## Assumptions

- The verification is delivered as a new declared end-to-end entry and scenario set alongside the existing ones in the engine's declared end-to-end set, so the release audit's full run executes it together with the rest of the set; scenario names may differ as long as the coverage named here is present.
- The new entry reports through the same progress-reporting path every test stage uses, and its declaration in the engine's declared end-to-end set is part of this change, not a later task.
- A deterministic model is needed, so the external model provider is driven by a deterministic stand-in; the provider is the only element that may be substituted because it is genuinely external.
- The daemon API, the live event delivery, the question-and-answer and interruption mechanisms, and the test-progress reporting are delivered by earlier tasks of this release; this task exercises and proves them and adds no new operation to the contract.
- Because the SDK and the rewritten terminal client arrive in later releases, the consumer side of this verification is a client that speaks only the documented contract against the real daemon; no product component is stubbed and no screen is faked, since the surface under verification is the daemon's documented programmatic contract.
- Exercising an unsupported client is done by naming a protocol version the running daemon does not accept, rather than by installing an older product.
- Scenario state is reset by isolating each scenario or related group rather than by rebuilding all daemon state, keeping the reset cost proportionate to the goal.
- Re-asking on a missing or invalid verdict without a counter keeps the run alive while staying deterministic, because the stand-in always produces a well-formed answer or no answer for the case under test.

## Related Documents

- docs/daemon-api.md
- FORGEL.md
- AGENTS.md
- docs/prompts.md
- docs/liveness.md

## Revision History

- 1.0.0 — initial specification for the end-to-end verification of the daemon API contract and test-progress reporting in the engine.
- 1.0.1 — requirements and acceptance split into explicit work packages of at most four acceptance criteria each; implementation details and the verification command removed from the document.
- 1.0.2 — every work package given a title; documentation correctness stated as a review judgement with no automated documentation check.
- 1.0.3 — declared the end-to-end entry and the exact scenarios this task contributes to the engine's declared set, removed the contradicting statement that it is proven by unit tests only, and added the registration of the entry and its scenarios as a requirement, acceptance criterion, package and risk.
- 1.0.4 — work packages restored as explicit named groups covering every requirement and acceptance index once, and every implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks, assumptions and open questions.
- 1.0.5 — work packages carry titles and integer index groups, and every requirement and acceptance index appears exactly once.


## Summary

Delivered the declared end-to-end verification of the daemon API contract and structured test-progress reporting.

Added `tests/e2e/run_daemon_api_e2e.py`, a driver with seven named scenarios declared in `environment.yaml` (`e2e` and `e2e_scenarios`) so the release audit executes it with the rest of the engine's end-to-end set. The run starts, checks and stops a real local daemon only through its own direct life-cycle CLI operations (`forgel daemon --ensure/--status/--stop`); every client action is a raw newline-JSON frame on the documented socket endpoint from a contract-only client that imports nothing from the engine. The daemon runs as a real process with its real storage and services; only the external model provider is answered by a deterministic file bridge driven by the script.

Scenarios (each on a fresh engine home, reported through the project's scenario progress path, repeated in reverse order with signature comparison and a proportionate reset check):
- `daemon_lifecycle`: start/status/ensure/stop through the direct operations; `projects`, `use`, `session`, `session release`, `project-for`, `active`, `pause`, `resume`, `task add`, `tasks`, `status`, `history` through the contract, and no endpoint accepting connections after the stop.
- `contract_errors`: `invalid_params`, `malformed_request`, `unsupported_operation` (with supported operations) and `operation_failed`, with the daemon staying up and serving later operations.
- `live_delivery`: `subscribe`/`subscribed`/`snapshot` first, streamed `say` reply whose own text arrives as live progress events and whose work-event activity arrives while the request is still in flight, event ordering and attribution, subscription without polling, and conversation history.
- `questions_and_answers`: agent questions recorded during `plan`, several pending questions listed as one ordered list, project-scoped listing, single-select and multi-select answers (several choices plus free text) with matching decisions in `questions`/`history`, repeated answer refused, and `plan` continuing with the recorded answer reaching the agent and recording its tasks and release.
- `interrupt_in_flight`: an in-flight `say` interrupted mid-answer, reported as interrupted with the delivered part recorded as an interrupted turn reused as context of the next message, unknown-request interruption and later operations normal.
- `protocol_version`: version read from a reply frame before work, `version_mismatch` for an unsupported and a missing version, rejected subscription with an unsupported version, daemon still usable.
- `progress_reaches_watchdog`: runs the real wrapper over scenario reports under the real watchdog with a deterministic judge stand-in, proves structured start/finish events (status, duration) reach the watchdog while the run is still going, and proves a run without events and a run that loses a finish are red.

Unit tests in `tests/test_daemon_api_e2e.py` (22 tests) cover the declaration, scenario selection, report, every fact's regression turning red, progress coverage, no Telegram dependence and no automated check reading the API documentation. Updated declaration expectations in `tests/test_e2e.py`, `tests/test_project_test_environment.py` and `tests/test_test_progress.py`, added the script to `test_wrapper.PROJECT_E2E_SCRIPTS`, and documented the gate in `tests/e2e/README.md`.

Tested: the new unit tests and the three affected existing modules pass; the complete declared entry was run through the wrapper and passed (14 structured scenario runs across both orders, green summary).; escalated unrelated changes for the planner: .env.deploy.example, src/forgel/agent.py, src/forgel/git_ops.py, tests/test_agent.py, tests/test_coding_agent.py, tests/test_git_ops.py

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `environment.yaml`
- `src/forgel/test_wrapper.py`
- `tests/e2e/README.md`
- `tests/e2e/run_daemon_api_e2e.py`
- `tests/test_daemon_api_e2e.py`
- `tests/test_e2e.py`
- `tests/test_project_test_environment.py`
- `tests/test_test_progress.py`

## Commands

- `["cat", "Makefile"]` → exit 0
- `["python3", "-m", "py_compile", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["wc", "-l", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=protocol_version", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=daemon_lifecycle", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=daemon_lifecycle", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=contract_errors", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=live_delivery", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=interrupt_in_flight", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=interrupt_in_flight", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=interrupt_in_flight", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=interrupt_in_flight", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=questions_and_answers", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=progress_reaches_watchdog", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=progress_reaches_watchdog", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=progress_reaches_watchdog", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_daemon_api_e2e", "-v"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_e2e", "tests.test_project_test_environment", "tests.test_test_progress"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_daemon_api_e2e"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=daemon_lifecycle,progress_reaches_watchdog", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_daemon_api_e2e"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api_e2e", "tests.test_e2e", "tests.test_project_test_environment", "tests.test_test_progress"]` → exit 0

## Final Test Output

```
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000432, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_finish"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004419, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour (0.002s)
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script
FORGEL_TEST_EVENT {"duration": 0.002011, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001992, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.002361, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002147, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001958, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001631, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001728, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001645, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression (0.003s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails
FORGEL_TEST_EVENT {"duration": 0.002549, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails (0.001s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails
FORGEL_TEST_EVENT {"duration": 0.001429, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001431, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds (0.001s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails
FORGEL_TEST_EVENT {"duration": 0.001405, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails (0.001s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed
FORGEL_TEST_EVENT {"duration": 0.00138, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed (0.001s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour
FORGEL_TEST_EVENT {"duration": 0.001356, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002286, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001249, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001204, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for (0.001s)
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused
FORGEL_TEST_EVENT {"duration": 0.001293, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001325, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001297, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.DeclaredE2ETest.test_the_declared_e2e_commands_are_present", "type": "test_start"}
running tests.test_e2e.DeclaredE2ETest.test_the_declared_e2e_commands_are_present
passed tests.test_e2e.DeclaredE2ETest.test_the_declared_e2e_commands_are_present (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001927, "status": "passed", "test": "tests.test_e2e.DeclaredE2ETest.test_the_declared_e2e_commands_are_present", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.EndToEndTest.test_pipeline_reaches_done", "type": "test_start"}
running tests.test_e2e.EndToEndTest.test_pipeline_reaches_done
passed tests.test_e2e.EndToEndTest.test_pipeline_reaches_done (1.313s)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
running tests.test_e2e.EndToEndTest.test_resume_is_idempotent
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
FORGEL_TEST_EVENT {"duration": 1.313141, "status": "passed", "test": "tests.test_e2e.EndToEndTest.test_pipeline_reaches_done", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.EndToEndTest.test_resume_is_idempotent", "type": "test_start"}
passed tests.test_e2e.EndToEndTest.test_resume_is_idempotent (1.320s)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
running tests.test_e2e.EndToEndTest.test_rollback_restores_the_external_change
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
FORGEL_TEST_EVENT {"duration": 1.320429, "status": "passed", "test": "tests.test_e2e.EndToEndTest.test_resume_is_idempotent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.EndToEndTest.test_rollback_restores_the_external_change", "type": "test_start"}
passed tests.test_e2e.EndToEndTest.test_rollback_restores_the_external_change (2.702s)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
FORGEL_TEST_EVENT {"duration": 2.701633, "status": "passed", "test": "tests.test_e2e.EndToEndTest.test_rollback_restores_the_external_change", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.EndToEndTest.test_sync_starts_new_generation_after_external_edit", "type": "test_start"}
running tests.test_e2e.EndToEndTest.test_sync_starts_new_generation_after_external_edit
passed tests.test_e2e.EndToEndTest.test_sync_starts_new_generation_after_external_edit (2.646s)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
FORGEL_TEST_EVENT {"duration": 2.646376, "status": "passed", "test": "tests.test_e2e.EndToEndTest.test_sync_starts_new_generation_after_external_edit", "type": "test_finish"}
running tests.test_e2e.ProofRunContractTest.test_the_control_fixture_declares_accepted_steps
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunContractTest.test_the_control_fixture_declares_accepted_steps", "type": "test_start"}
passed tests.test_e2e.ProofRunContractTest.test_the_control_fixture_declares_accepted_steps (0.252s)
FORGEL_TEST_EVENT {"duration": 0.252328, "status": "passed", "test": "tests.test_e2e.ProofRunContractTest.test_the_control_fixture_declares_accepted_steps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunContractTest.test_the_control_scenarios_are_selected_in_any_order", "type": "test_start"}
running tests.test_e2e.ProofRunContractTest.test_the_control_scenarios_are_selected_in_any_order
passed tests.test_e2e.ProofRunContractTest.test_the_control_scenarios_are_selected_in_any_order (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001255, "status": "passed", "test": "tests.test_e2e.ProofRunContractTest.test_the_control_scenarios_are_selected_in_any_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunContractTest.test_the_self_hosting_fixture_declares_accepted_steps", "type": "test_start"}
running tests.test_e2e.ProofRunContractTest.test_the_self_hosting_fixture_declares_accepted_steps
passed tests.test_e2e.ProofRunContractTest.test_the_self_hosting_fixture_declares_accepted_steps (0.120s)
FORGEL_TEST_EVENT {"duration": 0.119586, "status": "passed", "test": "tests.test_e2e.ProofRunContractTest.test_the_self_hosting_fixture_declares_accepted_steps", "type": "test_finish"}
running tests.test_e2e.ProofRunReportTest.test_the_control_run_is_green_when_every_step_passed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_green_when_every_step_passed", "type": "test_start"}
passed tests.test_e2e.ProofRunReportTest.test_the_control_run_is_green_when_every_step_passed (0.001s)
running tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_a_step_failed
FORGEL_TEST_EVENT {"duration": 0.001145, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_green_when_every_step_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_a_step_failed", "type": "test_start"}
passed tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_a_step_failed (0.001s)
running tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_it_judged_no_step
FORGEL_TEST_EVENT {"duration": 0.000698, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_a_step_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_it_judged_no_step", "type": "test_start"}
passed tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_it_judged_no_step (0.001s)
running tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_green_when_every_step_passed
FORGEL_TEST_EVENT {"duration": 0.000635, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_it_judged_no_step", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_green_when_every_step_passed", "type": "test_start"}
passed tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_green_when_every_step_passed (0.001s)
running tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_a_step_failed
FORGEL_TEST_EVENT {"duration": 0.000676, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_green_when_every_step_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_a_step_failed", "type": "test_start"}
passed tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_a_step_failed (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000635, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_a_step_failed", "type": "test_finish"}
running tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_crashed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_crashed", "type": "test_start"}
passed tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_crashed (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000588, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_crashed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_judged_no_step", "type": "test_start"}
running tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_judged_no_step
passed tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_judged_no_step (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000607, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_judged_no_step", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_adopted_fixture_project_keeps_the_provider_policy", "type": "test_start"}
running tests.test_e2e.ReleaseSessionFixtureTest.test_the_adopted_fixture_project_keeps_the_provider_policy
passed tests.test_e2e.ReleaseSessionFixtureTest.test_the_adopted_fixture_project_keeps_the_provider_policy (0.508s)
FORGEL_TEST_EVENT {"duration": 0.508334, "status": "passed", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_adopted_fixture_project_keeps_the_provider_policy", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_keeps_the_provider_policy", "type": "test_start"}
running tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_keeps_the_provider_policy
passed tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_keeps_the_provider_policy (0.226s)
FORGEL_TEST_EVENT {"duration": 0.225859, "status": "passed", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_keeps_the_provider_policy", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_policy_overrides_the_runtime_setting", "type": "test_start"}
running tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_policy_overrides_the_runtime_setting
passed tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_policy_overrides_the_runtime_setting (0.235s)
FORGEL_TEST_EVENT {"duration": 0.235067, "status": "passed", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_policy_overrides_the_runtime_setting", "type": "test_finish"}
running tests.test_e2e.ReleaseSessionPlanTest.test_a_re_asked_verdict_covers_the_criteria_it_is_asked_for
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_a_re_asked_verdict_covers_the_criteria_it_is_asked_for", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionPlanTest.test_a_re_asked_verdict_covers_the_criteria_it_is_asked_for (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004103, "status": "passed", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_a_re_asked_verdict_covers_the_criteria_it_is_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_each_planned_task_answers_with_its_own_work", "type": "test_start"}
running tests.test_e2e.ReleaseSessionPlanTest.test_each_planned_task_answers_with_its_own_work
passed tests.test_e2e.ReleaseSessionPlanTest.test_each_planned_task_answers_with_its_own_work (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002744, "status": "passed", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_each_planned_task_answers_with_its_own_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_plan_holds_three_tasks_and_the_third_is_the_help_screen", "type": "test_start"}
running tests.test_e2e.ReleaseSessionPlanTest.test_the_plan_holds_three_tasks_and_the_third_is_the_help_screen
passed tests.test_e2e.ReleaseSessionPlanTest.test_the_plan_holds_three_tasks_and_the_third_is_the_help_screen (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002825, "status": "passed", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_plan_holds_three_tasks_and_the_third_is_the_help_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_covers_every_acceptance_criterion", "type": "test_start"}
running tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_covers_every_acceptance_criterion
passed tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_covers_every_acceptance_criterion (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005632, "status": "passed", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_covers_every_acceptance_criterion", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_a_run_that_stops_after_the_second_task_is_red", "type": "test_start"}
running tests.test_e2e.ReleaseSessionResultTest.test_a_run_that_stops_after_the_second_task_is_red
passed tests.test_e2e.ReleaseSessionResultTest.test_a_run_that_stops_after_the_second_task_is_red (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002829, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_a_run_that_stops_after_the_second_task_is_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_a_step_that_could_not_be_exercised_leaves_it_red", "type": "test_start"}
running tests.test_e2e.ReleaseSessionResultTest.test_a_step_that_could_not_be_exercised_leaves_it_red
passed tests.test_e2e.ReleaseSessionResultTest.test_a_step_that_could_not_be_exercised_leaves_it_red (0.002s)
running tests.test_e2e.ReleaseSessionResultTest.test_it_is_green_when_every_step_passed
FORGEL_TEST_EVENT {"duration": 0.002467, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_a_step_that_could_not_be_exercised_leaves_it_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_green_when_every_step_passed", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionResultTest.test_it_is_green_when_every_step_passed (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003434, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_green_when_every_step_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_start"}
running tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_and_names_the_missing_behaviour
passed tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_and_names_the_missing_behaviour (0.002s)
running tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_it_judged_no_behaviour
FORGEL_TEST_EVENT {"duration": 0.002475, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_it_judged_no_behaviour (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002597, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_the_session_could_not_be_carried_out", "type": "test_start"}
running tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_the_session_could_not_be_carried_out
passed tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_the_session_could_not_be_carried_out (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008796, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_the_session_could_not_be_carried_out", "type": "test_finish"}
running tests.test_e2e.ReleaseSessionResultTest.test_it_keeps_the_answers_of_a_green_run_out_of_the_report
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_keeps_the_answers_of_a_green_run_out_of_the_report", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionResultTest.test_it_keeps_the_answers_of_a_green_run_out_of_the_report (0.002s)
running tests.test_e2e.ReleaseSessionResultTest.test_it_prints_the_recorded_answers_when_it_is_red
FORGEL_TEST_EVENT {"duration": 0.002337, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_keeps_the_answers_of_a_green_run_out_of_the_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_prints_the_recorded_answers_when_it_is_red", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionResultTest.test_it_prints_the_recorded_answers_when_it_is_red (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002223, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_prints_the_recorded_answers_when_it_is_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_a_later_release_cannot_stand_in_for_the_first", "type": "test_start"}
running tests.test_e2e.ReleaseSessionScopeTest.test_a_later_release_cannot_stand_in_for_the_first
passed tests.test_e2e.ReleaseSessionScopeTest.test_a_later_release_cannot_stand_in_for_the_first (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002342, "status": "passed", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_a_later_release_cannot_stand_in_for_the_first", "type": "test_finish"}
running tests.test_e2e.ReleaseSessionScopeTest.test_a_plan_that_holds_the_whole_request_does_not_hold
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_a_plan_that_holds_the_whole_request_does_not_hold", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionScopeTest.test_a_plan_that_holds_the_whole_request_does_not_hold (0.002s)
running tests.test_e2e.ReleaseSessionScopeTest.test_an_audit_scope_of_the_whole_request_does_not_hold
FORGEL_TEST_EVENT {"duration": 0.002425, "status": "passed", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_a_plan_that_holds_the_whole_request_does_not_hold", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_an_audit_scope_of_the_whole_request_does_not_hold", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionScopeTest.test_an_audit_scope_of_the_whole_request_does_not_hold (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004223, "status": "passed", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_an_audit_scope_of_the_whole_request_does_not_hold", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_the_first_release_holds_for_both_the_plan_and_the_audit", "type": "test_start"}
running tests.test_e2e.ReleaseSessionScopeTest.test_the_first_release_holds_for_both_the_plan_and_the_audit
passed tests.test_e2e.ReleaseSessionScopeTest.test_the_first_release_holds_for_both_the_plan_and_the_audit (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002214, "status": "passed", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_the_first_release_holds_for_both_the_plan_and_the_audit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionUnexercisedStepTest.test_a_step_that_raises_is_a_failure_naming_it", "type": "test_start"}
running tests.test_e2e.ReleaseSessionUnexercisedStepTest.test_a_step_that_raises_is_a_failure_naming_it
passed tests.test_e2e.ReleaseSessionUnexercisedStepTest.test_a_step_that_raises_is_a_failure_naming_it (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005957, "status": "passed", "test": "tests.test_e2e.ReleaseSessionUnexercisedStepTest.test_a_step_that_raises_is_a_failure_naming_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run", "type": "test_start"}
running tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run
passed tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run (0.000s)
running tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child
FORGEL_TEST_EVENT {"duration": 0.000246, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child", "type": "test_start"}
passed tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child (0.059s)
FORGEL_TEST_EVENT {"duration": 0.05876, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.5e-05, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter", "type": "test_finish"}
running tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter
passed tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter (0.000s)
running tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter", "type": "test_start"}
passed tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002433, "status": "passed", "test": "tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter", "type": "test_finish"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper (0.400s)
FORGEL_TEST_EVENT {"duration": 0.399919, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper (1.206s)
FORGEL_TEST_EVENT {"duration": 1.205577, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00039, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end (1.915s)
FORGEL_TEST_EVENT {"duration": 1.915132, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated (0.134s)
FORGEL_TEST_EVENT {"duration": 0.13374, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none (1.670s)
FORGEL_TEST_EVENT {"duration": 1.670125, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events (0.928s)
FORGEL_TEST_EVENT {"duration": 0.928047, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events", "type": "test_finish"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario (0.003s)
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay
FORGEL_TEST_EVENT {"duration": 0.002867, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003043, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own (0.133s)
FORGEL_TEST_EVENT {"duration": 0.13279, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own", "type": "test_finish"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail", "type": "test_start"}
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail (0.187s)
FORGEL_TEST_EVENT {"duration": 0.186674, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress (0.989s)
FORGEL_TEST_EVENT {"duration": 0.989074, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner (0.187s)
FORGEL_TEST_EVENT {"duration": 0.187133, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary (1.104s)
running tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result
FORGEL_TEST_EVENT {"duration": 1.103572, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result", "type": "test_start"}
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result (0.322s)
FORGEL_TEST_EVENT {"duration": 0.321817, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result", "type": "test_finish"}
running tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule", "type": "test_start"}
passed tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010284, "status": "passed", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role", "type": "test_start"}
running tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role
passed tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role (0.018s)
FORGEL_TEST_EVENT {"duration": 0.01839, "status": "passed", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000121, "status": "passed", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests", "type": "test_start"}
running tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example
passed tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example (0.000s)
running tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests
passed tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005892, "status": "passed", "test": "tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests", "type": "test_finish"}
running tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper", "type": "test_start"}
passed tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper (0.312s)
FORGEL_TEST_EVENT {"duration": 0.31187, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper", "type": "test_finish"}
running tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper", "type": "test_start"}
passed tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper (0.281s)
FORGEL_TEST_EVENT {"duration": 0.281068, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper (0.311s)
FORGEL_TEST_EVENT {"duration": 0.311371, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper (0.264s)
FORGEL_TEST_EVENT {"duration": 0.264418, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper (0.264s)
FORGEL_TEST_EVENT {"duration": 0.2643, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper", "type": "test_finish"}
running tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test", "type": "test_start"}
passed tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test (0.260s)
FORGEL_TEST_EVENT {"duration": 0.259854, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status", "type": "test_start"}
running tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status
passed tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status (0.880s)
FORGEL_TEST_EVENT {"duration": 0.880164, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going", "type": "test_start"}
running tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going
passed tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going (1.651s)
FORGEL_TEST_EVENT {"duration": 1.650545, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape", "type": "test_start"}
running tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape
passed tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape (0.854s)
FORGEL_TEST_EVENT {"duration": 0.854299, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape", "type": "test_finish"}
running tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_start"}
passed tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end (2.698s)
FORGEL_TEST_EVENT {"duration": 2.698228, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_finish"}
running tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue", "type": "test_start"}
passed tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue (0.616s)
FORGEL_TEST_EVENT {"duration": 0.616145, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained", "type": "test_start"}
running tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained
passed tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained (0.262s)
FORGEL_TEST_EVENT {"duration": 0.26187, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue", "type": "test_start"}
running tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue
passed tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue (1.580s)
FORGEL_TEST_EVENT {"duration": 1.579512, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue", "type": "test_finish"}

----------------------------------------------------------------------
Ran 93 tests in 28.955s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 93, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- read_file: docs/daemon-api.md
- read_file: environment.yaml
- read_file: tests/e2e/scenario_progress.py
- read_file: tests/test_e2e.py
- search_files: forgel-e2e|FORGEL_SCENARIO|progress_event|ProgressEvent @ src/forgel
- search_files: def scenario_selection|SCENARIOS|if __name__|def main\(|scenario_progress @ tests/e2e/run_release_session_e2e.py
- read_file: src/forgel/test_wrapper.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_control_e2e.py
- read_file: src/forgel/daemon_api.py
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/event_stream.py
- search_files: ^def scenario_daemon_command_surface|^def _start_daemon|^def _forgel|^class OwnerMessageBridge|^def _bridge|^def _child_environment|^MODEL_|FORGEL_MODEL_BASE_URL|^def _say @ tests/e2e/run_release_session_e2e.py
- search_files: daemon @ src/forgel/cli.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: src/forgel/questions.py
- read_file: src/forgel/api_questions.py
- search_files: question_store\.ask|questions\.ask|ask\(|ASK_OWNER|ask_owner @ src/forgel/planner.py
- search_files: questions\.ask|ask\(|ASK_OWNER|ask_owner|question_store @ src/forgel/product.py
- read_file: src/forgel/product.py
- read_file: src/forgel/planner.py
- read_file: tests/e2e/run_release_session_e2e.py
- search_files: FORGEL_MODEL_MODE|bridge @ src/forgel/model_adapters.py
- search_files: bridge|FORGEL_MODEL_MODE @ src/forgel/model.py
- read_file: src/forgel/model.py
- read_file: src/forgel/model.py
- read_file: src/forgel/preemption.py
- search_files: take_pending_request|interrupt|serve_pending|def _serve|request_server|def run_once|def run_daemon @ src/forgel/daemon.py
- read_file: src/forgel/daemon.py
- read_file: src/forgel/api_requests.py
- search_files: RequestInterrupted|interrupted @ src/forgel/agent.py
- search_files: RequestInterrupted|kind.*interrupted|"live"|progress @ src/forgel/client_cli.py
- read_file: src/forgel/client_cli.py
- read_file: src/forgel/agent.py
- search_files: def _answer_stream|def emit\(|def fail\( @ src/forgel/client.py
- search_files: def _answer_stream|def emit|def fail @ src/forgel/client_cli.py
- read_file: src/forgel/client_cli.py
- read_file: src/forgel/client_cli.py
- search_files: daemon_api|api_questions|event_stream|forwarding|test_progress @ tests *.py
- run: ['bash', '-c', 'ls tests | head -120'] — List the test suite modules.
- search_files: request_id|class .*Test|def test_|stream|output @ tests/test_daemon_questions_interrupt.py
- read_file: tests/test_daemon_questions_interrupt.py
- read_file: src/forgel/test_wrapper.py
- read_file: src/forgel/test_wrapper.py
- read_file: src/forgel/watchdog.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/test_test_progress.py
- search_files: def create_project|def resolve_project|def list_projects @ src/forgel/projects.py
- search_files: ^def plan_project|^def _plan_project|question|paused|goal @ src/forgel/planner.py
- read_file: src/forgel/planner.py
- read_file: src/forgel/planner.py
- read_file: src/forgel/planner.py
- read_file: src/forgel/planner.py
- read_file: src/forgel/planner.py
- read_file: tests/e2e/run_release_session_e2e.py
- search_files: ^FIRST_PLAN|^PLANNED|^FIRST_RELEASE|^SECOND_RELEASE|^THIRD_RELEASE|^RELEASE_REVIEW|^SPEC_|_CONTENT|^SIZING @ tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- search_files: def _parse_plan|tasks.*required|at least one @ src/forgel/planner.py
- search_files: ^def write_task_spec|^def review_release|SPEC_SYSTEM|GATE_SYSTEM|return \{|work_packages|json.dumps @ src/forgel/specs.py
- read_file: src/forgel/planner.py
- read_file: src/forgel/specs.py
- read_file: src/forgel/specs.py
- read_file: src/forgel/specs.py
- search_files: def _looks_like_spec|_looks_like_spec\( @ src/forgel/specs.py
- search_files: def _dependency_call @ src/forgel/planner.py
- read_file: src/forgel/specs.py
- read_file: src/forgel/planner.py
- read_file: src/forgel/projects.py
- search_files: def (projects|session|history|tasks|active|project_for|task|plan|questions|answer|interrupt|use|status)_?\(|^def cmd_|^def _cmd_ @ src/forgel/client_cli.py
- read_file: src/forgel/client_cli.py
- read_file: src/forgel/client_cli.py
- read_file: src/forgel/cli.py
- search_files: ^def (daemon_status|stop_daemon|ensure_daemon|_live_daemon_owner|daemon_binary|_spawn) @ src/forgel/daemon.py
- search_files: cli_daemon_status_running|cli_daemon_stopped|cli_daemon_nothing_to_stop @ src/forgel
- search_files: "daemon"|should_forward|def execute\( @ src/forgel/entry.py
- read_file: src/forgel/cli.py
- search_files: add_argument\("--json"|--json.., action @ src/forgel/cli.py
- read_file: src/forgel/daemon.py
- search_files: def _daemon_spawn_environment @ src/forgel/daemon.py
- read_file: src/forgel/daemon.py
- search_files: _answer_round|classification =|kind == "question"|def answer\(|def handle_message|def route\( @ src/forgel/agent.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/model.py
- read_file: src/forgel/agent.py
- search_files: class _ReplyStream @ src/forgel/agent.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- search_files: You classify the owner's message @ src/forgel/agent.py
- search_files: def handle_outcome|def _classify|classification == "question"|kind == "question"|"question": @ src/forgel
- search_files: class ProgressWatch|class AllProjectsWatch|def _emit|POLL|interval|def attach|def stop|event\"|activity\" @ src/forgel/progress.py
- read_file: src/forgel/progress.py
- read_file: src/forgel/progress.py
- read_file: src/forgel/environment.py
- search_files: FORGEL_E2E_SCENARIOS|scenarios\( @ src/forgel
- read_file: src/forgel/task_qa.py
- search_files: ^def size\(|^def current_sizing|^def seed\( @ src/forgel/product.py
- read_file: src/forgel/product.py
- read_file: src/forgel/product.py
- read_file: src/forgel/product.py
- read_file: src/forgel/planner.py
- search_files: product\.refresh|product\.size|def _route|ACTION_HANDLERS|\"action\" == |action == \"plan\" @ src/forgel
- search_files: def _execute_action|def _run_action|action == " @ src/forgel/chat.py
- read_file: src/forgel/planner.py
- read_file: src/forgel/session.py
- search_files: product_agent @ src/forgel/config.py
- read_file: src/forgel/product.py
- search_files: ^def _context\( @ src/forgel/planner.py
- read_file: src/forgel/planner.py
- search_files: DEFAULT_TEMPLATE_REPOS = @ src/forgel/program_manifest.py
- search_files: DEFAULT_TEMPLATE_REPOS @ src/forgel
- read_file: src/forgel/program_manifest.py
- search_files: early_blockers|integration_problem|def integration_problem @ src/forgel/planner.py
- search_files: def integration_problem|def integration_warning @ src/forgel
- read_file: src/forgel/planner.py
- read_file: src/forgel/specs.py
- search_files: def project_view|def release_view|def plan_status|def project_state @ src/forgel/client_cli.py
- read_file: src/forgel/client_cli.py
- search_files: def project_for_folder|class FolderError @ src/forgel/project_resolution.py
- read_file: src/forgel/project_resolution.py
- read_file: src/forgel/daemon.py
- search_files: def _project_releases|def process_releases|def eligible_pending_task|def release_tick|def advance @ src/forgel
- read_file: src/forgel/daemon.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/client_cli.py
- read_file: src/forgel/progress.py
- read_file: src/forgel/activity.py
- read_file: src/forgel/locales/en.json
- search_files: daemon --(status|stop|ensure)|forgel daemon @ docs
- search_files: daemon --(status|stop|ensure) @ README.md
- run: ['cat', 'Makefile'] — Check how the project runs its test suite and lint.
- search_files: unittest|PYTHONPATH @ Makefile
- search_files: PROJECT_E2E_SCRIPTS @ tests
- search_files: run_client_terminal_e2e|run_release_session_e2e @ tests
- read_file: tests/test_project_test_environment.py
- read_file: tests/e2e/README.md
- search_files: ^def plan_release @ src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- search_files: ^def discover_base @ src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- search_files: def is_paused|def set_paused @ src/forgel
- read_file: tests/test_daemon_questions_interrupt.py
- read_file: src/forgel/model.py
- search_files: def detect|self.control|kind == "container"|layout.control = @ src/forgel/layout.py
- read_file: src/forgel/layout.py
- read_file: src/forgel/layout.py
- search_files: ^SYSTEM_PROMPT|^NATIVE_AGENT_SYSTEM_PROMPT @ src/forgel/agent.py
- search_files: ^SIZING_SYSTEM|^PLANNER_SYSTEM|^RELEASE_REVIEW_PROMPT|^SPEC_SYSTEM_PROMPT @ src/forgel
- read_file: src/forgel/planner.py
- search_files: def _normalize_sizing|def _sizing_problem @ src/forgel/product.py
- read_file: src/forgel/product.py
- search_files: def run\(self|def _stage_|def run_stage|STAGES = @ src/forgel/orchestrator.py
- read_file: src/forgel/orchestrator.py
- read_file: src/forgel/program_manifest.py
- search_files: def repo_path|def repos_root|def project_is_done @ src/forgel
- search_files: RESET_SHARE_LIMIT @ tests/e2e/run_release_session_e2e.py
- search_files: ^def report\( @ tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- search_files: ^def create_task @ src/forgel/tasks.py
- read_file: src/forgel/tasks.py
- read_file: src/forgel/specs.py
- search_files: ^def implementation_problems|IMPLEMENTATION_WORDS|TECHNICAL|_DETAIL @ src/forgel/specs.py
- search_files: def implementation_problems @ src/forgel
- search_files: implementation_problems @ src/forgel
- search_files: def requirement_problems @ src/forgel
- read_file: src/forgel/runtime_model.py
- read_file: src/forgel/runtime_model.py
- read_file: src/forgel/planner.py
- write_file: tests/e2e/run_daemon_api_e2e.py — Add the declared end-to-end verification of the daemon API contract and test-progress reporting.
- run: ['python3', '-m', 'py_compile', 'tests/e2e/run_daemon_api_e2e.py'] — Check the new driver compiles.
- run: ['wc', '-l', 'tests/e2e/run_daemon_api_e2e.py'] — Check the driver size.
- read_file: tests/e2e/run_daemon_api_e2e.py
- search_files: ^def |^class  @ tests/e2e/run_daemon_api_e2e.py
- edit_file: tests/e2e/run_daemon_api_e2e.py — Use the same peak-hour setting as the other bridge-driven e2e drivers.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Remove an unused helper.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Remove the unused guard variable from the lifecycle scenario.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Close the lifecycle fixture in one clean finally block.
- read_file: tests/e2e/run_daemon_api_e2e.py
- edit_file: tests/e2e/run_daemon_api_e2e.py — Record whether the stream event arrived while the say request was still in flight.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Simplify the live-delivery ordering checks and drop unused locals.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Remove the unused cleanup line.
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=protocol_version', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Run the protocol version scenario against the real daemon to verify it.
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=daemon_lifecycle', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Run the daemon lifecycle scenario to verify it.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Read repository ids from the project manifest instead of the empty repository folders.
- read_file: src/forgel/daemon.py
- read_file: src/forgel/cli.py
- search_files: DAEMON_STOP_SECONDS|DAEMON_STALE_SECONDS @ src/forgel/daemon.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- edit_file: tests/e2e/run_daemon_api_e2e.py — Match the resume check to the documented result without a selected project.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Pause the daemon before its project exists and check resume while no work is queued.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Remove the duplicate pause call moved before the fixture.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Drop the late resume call that would have started queued work.
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=daemon_lifecycle', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Re-run the daemon lifecycle scenario after fixing the fixture order.
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=contract_errors', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Run the contract error scenario to verify it.
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=live_delivery', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Run the live delivery scenario to verify streamed reply and event stream behaviour.
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=interrupt_in_flight', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Run the interruption scenario to verify interrupt and continuation behaviour.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Name what was observed when the interrupt scenario fails.
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=interrupt_in_flight', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Re-run the interrupt scenario to read the observed values.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Capture the interrupted response detail for diagnosis.
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=interrupt_in_flight', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Inspect the interrupted response detail.
- read_file: tests/e2e/run_daemon_api_e2e.py
- edit_file: tests/e2e/run_daemon_api_e2e.py — Let the interruption take up at the step boundary and check the ordering of frames.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Require the interruption to be accepted while the named request was still in flight.
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=interrupt_in_flight', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Re-run the interruption scenario with the step-boundary behaviour.
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=questions_and_answers', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Run the questions and answers scenario against the real daemon and planner.
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=progress_reaches_watchdog', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Run the progress-to-watchdog scenario.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Compare finish names against the set of finished tests.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Name what was observed when the progress scenario fails.
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=progress_reaches_watchdog', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Re-run the progress scenario after fixing the fact comparison.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Accept the running status of start events in the progress facts.
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=progress_reaches_watchdog', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Re-run the progress scenario after fixing the start status expectation.
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Run the whole declared daemon API e2e entry through the wrapper with both scenario orders.
- edit_file: src/forgel/test_wrapper.py — Recognise the new declared e2e script as a Forgel e2e command for the forgel-e2e adapter.
- edit_file: environment.yaml — Describe the new declared e2e entry in the environment contract.
- edit_file: environment.yaml — Declare the new entry in the engine's end-to-end command set.
- edit_file: environment.yaml — Declare the named scenarios of the new entry in the engine's end-to-end scenario set.
- edit_file: tests/test_project_test_environment.py — The declared set now carries a fourth scenario entry.
- edit_file: tests/test_e2e.py — Expect the new declared daemon API entry among the declared e2e scripts.
- edit_file: tests/test_test_progress.py — Expect the new declared daemon API entry among the wrapped e2e scripts.
- read_file: tests/e2e/README.md
- search_files: ^##  @ tests/e2e/README.md
- read_file: tests/e2e/README.md
- edit_file: tests/e2e/README.md — List the new declared daemon API driver in the e2e folder documentation.
- edit_file: tests/e2e/README.md — Document the new daemon API gate in the e2e folder README.
- write_file: tests/test_daemon_api_e2e.py — Add unit tests for the new daemon API end-to-end entry and its contract facts.
- edit_file: tests/test_daemon_api_e2e.py — Fix the helper signature typo.
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_daemon_api_e2e', '-v'] — Run the new unit tests for the daemon API e2e entry.
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_e2e', 'tests.test_project_test_environment', 'tests.test_test_progress'] — Run the existing declaration and wrapper tests affected by the new entry.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Describe the red condition accurately in the driver docstring.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Check that the stopped status is reported before the daemon starts.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Remove an unused assignment in the error scenario.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Drop the unused bridge variable in the live delivery scenario.
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- edit_file: tests/e2e/run_daemon_api_e2e.py — Measure only the scenario's fresh-state setup and teardown time.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Release the scenario's temporary folder before reporting the result.
- edit_file: tests/test_daemon_api_e2e.py — Include the stopped status before the start in the passing lifecycle observation.
- edit_file: tests/test_daemon_api_e2e.py — Cover the new pre-start status fact with a regression case.
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_daemon_api_e2e'] — Re-run the new unit tests after the latest edits.
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Lint the changed Python sources for syntax.
- run: ['env', 'FORGEL_E2E_SCENARIOS=daemon_lifecycle,progress_reaches_watchdog', 'python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Re-run the two changed scenarios in both orders through the wrapper.
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Run the complete declared entry once more after all edits.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Drop an unused parameter from the engine environment helper.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Remove a class attribute the client does not use.
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Final syntax check of all changed Python sources.
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_daemon_api_e2e'] — Final run of the new unit tests.
