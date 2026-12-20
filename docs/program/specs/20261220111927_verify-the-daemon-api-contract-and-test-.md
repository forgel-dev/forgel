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
