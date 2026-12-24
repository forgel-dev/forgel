# Agent Run: A forwarded client operation never hangs and the daemon-contract end-to-end gate passes in any order

- Task: `20261224142159_a-forwarded-client-operation-never-hangs`
- Status: `done`
- Repository: `main`
- Steps: 131
- Finished: 2026-12-24T15:00:48+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The bounded wait applies only when no live daemon is recorded for the engine home; an endpoint backed by a live daemon serves operations for as long as the work takes, preserving long-running and streamed operations.
- The endpoint_rule e2e scenario uses minimal fresh homes without a project so unrelated daemon startup pipeline work cannot make its bounded timing flaky; it isolates HOME and runs the CLI from the scenario home.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 131
- Estimated input tokens (all calls): 30563900
- Provider input/output tokens: 39671713 / 128875
- Provider cache hit/miss tokens: 39347200 / 324513
- Estimated prompt at the end: 333000 tokens
- State: not needed

## Specification (`docs/program/specs/20261224142159_a-forwarded-client-operation-never-hangs.md`)

# Task Spec: A forwarded client operation never hangs and the daemon-contract end-to-end gate passes in any order

## Document Information

| Field | Value |
|-------|-------|
| Feature | A forwarded client operation never hangs and the daemon-contract end-to-end gate passes in any order |
| Project | — |
| Task | `20261224142159_a-forwarded-client-operation-never-hangs` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-24T14:32:22+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A client operation forwarded to the daemon can wait indefinitely when the place where the daemon listens is occupied by something that is not the daemon, and the declared end-to-end verification of the daemon contract is not a reliable gate: its outcome can depend on the order in which its scenarios run and on state left behind by other scenarios, so a run of it does not reliably finish successfully.

**Outcome:** Every forwarded client operation either reaches the real daemon and completes, or fails with a clear message within a bounded time — never waiting indefinitely — in both documented listening configurations and against an unexpected listener; and the declared daemon-contract end-to-end verification proves this behaviour through the real product, gives the same outcome for every scenario in either order starting each from fully reset state, and exits successfully.

## Product Intent

The daemon is the single place where client operations are processed and the documented daemon contract is the surface clients rely on; a client must reach the daemon reliably or fail clearly instead of hanging, and the declared contract gate must be trustworthy evidence whose result does not depend on the order in which it is exercised.

## User Experience

The owner issues any client operation with no daemon running: a daemon starts and the operation returns its normal result within a few seconds, whichever documented listening configuration applies. If something else already occupies the place where the daemon listens, the operation returns a clear refusal quickly instead of appearing frozen, and nothing is sent to a listener that may not be trusted. When the declared daemon-contract end-to-end verification is run as part of the release audit, it passes and reports the same outcome for every scenario whichever order the scenarios run in.

## Roadmap

—

## Goals

- A forwarded client operation never waits indefinitely: it completes through a daemon started for it, or fails clearly within a bounded time.
- An occupied listening location yields a clear refusal with nothing sent to a listener that may not be trusted and no daemon started.
- The declared daemon-contract end-to-end verification proves these behaviours through the real product, gives the same outcome in any scenario order from fully reset state, and exits successfully.
- Existing documented contract behaviour and guarantees are preserved.

## Non-Goals

- Changing the Forgel Code client or anything else outside the engine.
- Changing the documented trust rule for the daemon's listening locations, including the preference for the standard location and the refusal of locations that are not private to the current user.
- Making the daemon API reachable from another machine over a network.
- Parallel work on several projects inside one daemon.
- Adding a handshake, a new operation, a new contract version or any other new client-facing capability to the documented daemon contract.
- Rewriting the daemon to an asynchronous model or introducing a third-party runtime dependency.
- Hard limits or repeat counters that interrupt the development loop.
- Automated checks that read documentation text.
- A second progress-reporting mechanism beside the single one the project already uses for its tests.
- Changes to release, planning or review process beyond the named end-to-end verification.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-112 / D-138: The daemon's own life cycle (start, stop, status) stays a direct engine operation; all client operations work through the daemon API. | Recorded user-decision log: daemon API refactor request, item 2 |
| — | D-139 / D-127: Client operations go through the daemon API; the engine's command surface keeps the daemon's life-cycle operations. | Recorded user-decision log: daemon API refactor request, items 2 and 4 |
| — | D-140 / D-120: User messages and all command-line operations are processed inside the daemon's single main loop, and the command surface only forwards the call to it. | Recorded user-decision log: owner message on moving user-message and command handling into the daemon |
| — | D-122 / D-142: End-to-end rules are binding: every scenario has a deterministic verifiable outcome (change the criterion or remove the scenario with justification), and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | Recorded user-decision log: owner message introducing the binding end-to-end rules |
| — | D-129 / D-144: Any test at any stage runs only through one internal mechanism that emits structured real-time progress events suitable for the supervising liveness check. | Recorded user-decision log: replan request, item 1 |
| — | D-130 / D-145: Tests expose progress as it happens, without accumulated buffering, and are translated into the internal progress form at the same time; no presets. | Recorded user-decision log: replan request, item 2 |
| — | D-131 / D-146: The single mechanism invokes any tests at any stage and the project's own test environment is brought onto an adapter for it. | Recorded user-decision log: replan request, items 3 and 4 |
| — | D-123 / D-143: Automated tests that read documentation text are forbidden; documentation correctness is established by review of the text. | Recorded user-decision log: owner messages on the rule prohibiting documentation tests |

## Functional Requirements

- **FR-1**: R1: When no daemon is running for this engine state, a client operation forwarded to the daemon starts a daemon and completes through it within a bounded time, returning the documented result for that operation, in both documented listening configurations — the standard location and the fallback location used when the standard location cannot be used; exactly one daemon serves the operation, and no second daemon is started while one is already running.
- **FR-2**: R2: When a live listener that the client may not trust already occupies the selected listening location, the forwarded client operation fails with a clear message naming the refusal within a bounded time, sends nothing to that listener, starts no daemon, and leaves the documented trust rule for listening locations unchanged.
- **FR-3**: R3: When a listener that the client may trust occupies the listening location but does not answer as the daemon does, the forwarded client operation fails with a clear message within a bounded time instead of waiting indefinitely; no forwarded client operation waits indefinitely for any reason, while an operation served by a real daemon may take as long as the work takes and still delivers its streamed output, questions, interruption and result unchanged.
- **FR-4**: R4: The declared daemon-contract end-to-end verification proves, through the product's own client surface and the daemon's own direct life-cycle operations and with no stand-in for the product itself, that a forwarded client operation with no daemon running starts one and completes within a bounded time in both listening configurations, and that an unexpected listener at the listening location yields a clear refusal within a bounded time with nothing sent to a listener that may not be trusted and no daemon started.
- **FR-5**: R5: Every scenario of the declared daemon-contract end-to-end verification has a deterministic, reliably verifiable outcome and starts from fully reset state left by no other scenario, so a scenario gives the same outcome whichever order the scenarios run in and when it runs alone; the cost of the reset stays proportionate to the scenario work it serves; a scenario whose outcome cannot be verified reliably is changed to a verifiable criterion or removed with its justification recorded, and is never reported as passed or skipped.
- **FR-6**: R6: The declared daemon-contract end-to-end verification reports each scenario's progress as it happens, without buffering, so progress is visible while the scenario is still running; a run in which a scenario's progress reports are missing is reported as failed, and the verification exits successfully as a whole and for each of its named scenarios run on its own.
- **FR-7**: R7: The documented daemon contract states that a client operation issued while no daemon is running starts a daemon and completes through it, that a listener the client may not trust receives nothing and draws a clear refusal, and that a client never waits indefinitely when the listening location does not answer as the daemon; the description of the declared daemon-contract end-to-end verification states that its scenarios are order-independent and start from fully reset state. Correctness of this text is established by review of the text.

## User Stories

- As the owner, I want a client operation I run while no daemon is running to start the daemon and return its result, so I never have to start the daemon by hand or wait without knowing whether it is coming.
- As the owner, I want a clear refusal within seconds when something else occupies the place where the daemon listens, so my client never looks frozen and never talks to a stranger.
- As the release auditor, I want the declared daemon-contract end-to-end verification to give the same outcome in any scenario order from fully reset state, so its result is trustworthy evidence and its run exits successfully.
- As a client author, I want the documented contract to say what happens when the listening location is occupied or does not answer like the daemon, so I can implement a client that fails clearly instead of hanging.

## Acceptance Criteria

- **AC-1**: AC1: With no daemon running, a forwarded client operation returns the documented success result for that operation within a bounded time in the standard listening configuration and in the fallback listening configuration, and exactly one daemon serves it.
- **AC-2**: AC2: With an unexpected listener occupying the listening location, a forwarded client operation fails clearly within a bounded time; a listener the client may not trust receives no connection and no payload; no daemon is started; and a private listener that never answers produces a clear failure within a bounded time instead of a hang.
- **AC-3**: AC3: Behaviour served by a real daemon is unchanged: streamed output and live progress, questions with options, multi-select and free text, interruption of an operation in flight, structured error outcomes and the statement of an incompatible contract version behave as before, and long-running operations are not cut short.
- **AC-4**: AC4: The declared daemon-contract end-to-end verification exits successfully, and every named scenario of it passes when run alone and when the set is run in either order, with an identical outcome for a given scenario whichever order it runs in.
- **AC-5**: AC5: The declared daemon-contract end-to-end verification fails, naming the broken property, when the forwarded client operation hangs, when an unexpected listener is not refused clearly, or when a scenario's progress reports are missing; no scenario is reported as passed or skipped in those cases.
- **AC-6**: AC6: No scenario's outcome depends on state left by another scenario: each starts from fully reset state, the reset work stays proportionate to the scenario it serves, and any scenario removed for an unreliable outcome carries a recorded justification.
- **AC-7**: AC7: Review of the text confirms that the documented daemon contract describes the bounded completion and refusal behaviour consistently with the observed behaviour and that the declared daemon-contract end-to-end verification is described as order-independent with fully reset scenarios; no automated check that reads documentation text exists.

## Work Packages

### 1. Bounded forwarded client operation with no daemon running, and clear refusal when the listening location is occupied
- R1: When no daemon is running for this engine state, a client operation forwarded to the daemon starts a daemon and completes through it within a bounded time, returning the documented result for that operation, in both documented listening configurations — the standard location and the fallback location used when the standard location cannot be used; exactly one daemon serves the operation, and no second daemon is started while one is already running.
- R2: When a live listener that the client may not trust already occupies the selected listening location, the forwarded client operation fails with a clear message naming the refusal within a bounded time, sends nothing to that listener, starts no daemon, and leaves the documented trust rule for listening locations unchanged.
- R3: When a listener that the client may trust occupies the listening location but does not answer as the daemon does, the forwarded client operation fails with a clear message within a bounded time instead of waiting indefinitely; no forwarded client operation waits indefinitely for any reason, while an operation served by a real daemon may take as long as the work takes and still delivers its streamed output, questions, interruption and result unchanged.
- AC1: With no daemon running, a forwarded client operation returns the documented success result for that operation within a bounded time in the standard listening configuration and in the fallback listening configuration, and exactly one daemon serves it.
- AC2: With an unexpected listener occupying the listening location, a forwarded client operation fails clearly within a bounded time; a listener the client may not trust receives no connection and no payload; no daemon is started; and a private listener that never answers produces a clear failure within a bounded time instead of a hang.
- AC3: Behaviour served by a real daemon is unchanged: streamed output and live progress, questions with options, multi-select and free text, interruption of an operation in flight, structured error outcomes and the statement of an incompatible contract version behave as before, and long-running operations are not cut short.

### 2. Trustworthy daemon-contract end-to-end verification: real proof, deterministic order-independent outcomes, fully reset scenarios
- R4: The declared daemon-contract end-to-end verification proves, through the product's own client surface and the daemon's own direct life-cycle operations and with no stand-in for the product itself, that a forwarded client operation with no daemon running starts one and completes within a bounded time in both listening configurations, and that an unexpected listener at the listening location yields a clear refusal within a bounded time with nothing sent to a listener that may not be trusted and no daemon started.
- R5: Every scenario of the declared daemon-contract end-to-end verification has a deterministic, reliably verifiable outcome and starts from fully reset state left by no other scenario, so a scenario gives the same outcome whichever order the scenarios run in and when it runs alone; the cost of the reset stays proportionate to the scenario work it serves; a scenario whose outcome cannot be verified reliably is changed to a verifiable criterion or removed with its justification recorded, and is never reported as passed or skipped.
- R6: The declared daemon-contract end-to-end verification reports each scenario's progress as it happens, without buffering, so progress is visible while the scenario is still running; a run in which a scenario's progress reports are missing is reported as failed, and the verification exits successfully as a whole and for each of its named scenarios run on its own.
- AC4: The declared daemon-contract end-to-end verification exits successfully, and every named scenario of it passes when run alone and when the set is run in either order, with an identical outcome for a given scenario whichever order it runs in.
- AC5: The declared daemon-contract end-to-end verification fails, naming the broken property, when the forwarded client operation hangs, when an unexpected listener is not refused clearly, or when a scenario's progress reports are missing; no scenario is reported as passed or skipped in those cases.
- AC6: No scenario's outcome depends on state left by another scenario: each starts from fully reset state, the reset work stays proportionate to the scenario it serves, and any scenario removed for an unreliable outcome carries a recorded justification.

### 3. Documented contract and verification description state the bounded behaviour and the order-independent verification
- R7: The documented daemon contract states that a client operation issued while no daemon is running starts a daemon and completes through it, that a listener the client may not trust receives nothing and draws a clear refusal, and that a client never waits indefinitely when the listening location does not answer as the daemon; the description of the declared daemon-contract end-to-end verification states that its scenarios are order-independent and start from fully reset state. Correctness of this text is established by review of the text.
- AC7: Review of the text confirms that the documented daemon contract describes the bounded completion and refusal behaviour consistently with the observed behaviour and that the declared daemon-contract end-to-end verification is described as order-independent with fully reset scenarios; no automated check that reads documentation text exists.

## End-to-end Scope

—

## Scope Boundaries

- A forwarded client operation issued while no daemon is running starts a daemon and completes through it within a bounded time in both documented listening configurations.
- A forwarded client operation against a listening location already occupied by an unexpected listener fails clearly within a bounded time, sends nothing to a listener that may not be trusted, and starts no daemon.
- No forwarded client operation waits indefinitely for any reason, while an operation served by a real daemon may still run as long as the work takes.
- The declared daemon-contract end-to-end verification is extended to prove these behaviours through the real client surface and the real daemon.
- The scenarios of that verification have deterministic outcomes, start each from fully reset state, keep the reset proportionate, and give the same outcome in any order.
- The documented daemon contract and the description of that verification state the bounded behaviour and the order-independent verification.
- Changing the Forgel Code client or anything else outside the engine.
- Changing the documented trust rule for the daemon's listening locations, including the preference for the standard location and the refusal of locations that are not private to the current user.
- Making the daemon API reachable from another machine over a network.
- Parallel work on several projects inside one daemon.
- Adding a handshake, a new operation, a new contract version or any other new client-facing capability to the documented daemon contract.
- Rewriting the daemon to an asynchronous model or introducing a third-party runtime dependency.
- Hard limits or repeat counters that interrupt the development loop.
- Automated checks that read documentation text.
- A second progress-reporting mechanism beside the single one the project already uses for its tests.
- Changes to release, planning or review process beyond the named end-to-end verification.

## Risks

- A blanket time limit applied to every read from the daemon would cut off legitimate long-running daemon operations; the bound must apply to silence from the listening location, not to a working daemon's progress.
- A listener that accepts and trickles bytes slowly could keep a naive silence timer alive, so the bound must hold regardless of trickled data.
- Start-up timing on a loaded machine could keep the start-and-complete case flaky if the bound is too tight; the criterion is a deterministic outcome, not a lucky pass.
- Making the verification order-independent can expose further hidden shared state — process-wide settings, the chosen temporary location, leftover listening locations and stray records, daemons still running after teardown — each of which needs a full reset.
- Enlarging the per-scenario reset can make the reset cost grow beyond the proportionate limit the verification enforces; then the approach must change rather than the cost being accepted.
- Running the whole scenario set twice in opposite orders lengthens the verification and could exceed the time the audit allows for it.
- A change to the refusal behaviour could accidentally alter the documented trust rule or the guarantee that the fallback location is never used merely because the standard location did not answer.
- The verification could regress silently if it checked only the old refusal case and not the silence case; it must fail naming the broken property.
- Documentation drift: the contract text and the description of the verification must match the new bounded behaviour, and that is judged by review only.

## Open Questions

- None.

## Assumptions

- A forwarded client operation is the engine's client entry that relays one operation to the daemon and relays the daemon's outcome back; the daemon's start, stop and status operations stay direct engine operations and are not part of it.
- The two listening configurations are the two documented listening locations of the daemon for one engine state: the standard location and the fallback location used when the standard location cannot be used.
- Bounded time means a small fixed number of seconds on the order of the existing start-and-connect waits, not minutes; the exact bound is chosen by the implementation.
- A listener the client may trust that is not the daemon cannot be told apart from the daemon before contact, so for that case the requirement is a clear failure within a bounded time rather than zero contact; the requirement of zero contact applies to listeners the client may not trust.
- The declared daemon-contract end-to-end verification is the declared end-to-end entry for the daemon contract, and the release audit runs it once as a whole.
- Extending that verification may reshape or extend its existing scenarios rather than introduce a new entry.
- The scenario exercising the unexpected listener exercises it through the product's own client surface, not only through a client the verification implements itself.
- The bounded wait for the daemon's answer must not truncate an operation the real daemon is executing and reporting progress on.

## Related Documents

- docs/daemon-api.md
- tests/e2e/README.md

## Revision History

- 1.0.0 — initial specification: bounded forwarded client operation in both listening configurations and against an unexpected listener; order-independent, fully reset daemon-contract end-to-end verification; documentation of the bounded behaviour.
- 1.1.0 — grouped requirements and acceptance into three cohesive work packages, removed implementation details from requirements, acceptance, constraints, goals, user stories, risks and assumptions, and kept documentation correctness as a review-only criterion.
- 1.2.0 — each work package now carries its title, and remaining implementation wording was removed from assumptions and risks.
- 1.3.0 — removed the remaining implementation wording from non-goals and risks and kept the text purely about observable behaviour.


## Summary

Implemented bounded forwarded client operations and made the declared daemon-contract end-to-end gate deterministic and order-independent.

Product changes:
- Forwarded client operations now wait for an answer within a bounded time (5 seconds) when the selected endpoint is not backed by a recorded live daemon. This applies to a trusted socket occupied by a listener that never answers or trickles bytes: reads use an absolute deadline, so trickled bytes never extend the wait, and the failure is a clear refusal message. No daemon is started in place of that listener. Untrusted listeners still receive no connection and draw the existing clear refusal with the documented trust rule unchanged.
- Operations served by a real daemon (recorded live daemon owner) remain unbounded in duration and keep their streamed output, questions, interruption and result unchanged.
- The daemon-record probe reads the ledger read-only, avoiding migrations and side effects on every forwarded operation.
- The `endpoint_rule` e2e scenario now proves through the real product CLI and the daemon's direct lifecycle operations: with no daemon running, a forwarded operation starts one and returns its documented result within a bounded time on both standard and fallback endpoints, and a second operation is served by the same daemon; an untrusted listener at the selected location is refused clearly within a bounded time, receives nothing and starts no daemon; a trusted listener that never answers fails clearly within a bounded time instead of hanging. The scenario starts from minimal fresh homes, isolates HOME and cwd, and reports timings/outcomes with fact names naming broken properties.
- Scenario progress is counted only after it is actually reported; missing/lost progress reports make the run red.
- Documentation updated: `docs/daemon-api.md` states bounded completion/refusal, zero contact for untrusted listeners, and that a real daemon's operation is not cut short; `tests/e2e/README.md` states the gate scenarios are order-independent and start from fully reset state.

Verification performed:
- Unit suites for daemon API, daemon API e2e driver, daemon lock, daemon lifecycle, daemon questions/interrupt, daemon event stream and command forwarding passed.
- The full declared daemon-contract e2e run passed in both scenario orders (exit 0, reset 1.30s vs 37.49s limit).
- Every named scenario passed when run alone: daemon_lifecycle, endpoint_rule, contract_errors, live_delivery, questions_and_answers, interrupt_in_flight, protocol_version, progress_reaches_watchdog.
- `make lint` passed.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `docs/daemon-api.md`
- `src/forgel/forwarding.py`
- `src/forgel/ledger.py`
- `tests/e2e/README.md`
- `tests/e2e/run_daemon_api_e2e.py`
- `tests/test_daemon_api.py`
- `tests/test_daemon_api_e2e.py`

## Commands

- `["ls", "src/forgel", "tests", "tests/e2e"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=endpoint_rule", "PYTHONPATH=src", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["ls", "-la", "docs/program/specs", "docs/program"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api", "tests.test_daemon_api_e2e"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api.EndpointRuleTest"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_daemon_api.EndpointRuleTest"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api.EndpointRuleTest"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api_e2e"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=endpoint_rule", "PYTHONPATH=src", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 1
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=endpoint_rule", "PYTHONPATH=src", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api", "tests.test_daemon_api_e2e", "tests.test_daemon_questions_interrupt", "tests.test_daemon_event_stream", "tests.test_command_forwarding", "tests.test_daemon_lifecycle"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api.EndpointRuleTest", "tests.test_daemon_lock", "tests.test_daemon_lifecycle"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 1
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=endpoint_rule", "PYTHONPATH=src", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["ls", "-la", "src/forgel/templates/hello-web"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=endpoint_rule", "PYTHONPATH=src", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 1
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=endpoint_rule", "PYTHONPATH=src", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 1
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=endpoint_rule", "PYTHONPATH=src", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 1
- `["which", "docker"]` → exit 0
- `["which", "git"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=endpoint_rule", "PYTHONPATH=src", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=daemon_lifecycle", "PYTHONPATH=src", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=contract_errors", "PYTHONPATH=src", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=live_delivery", "PYTHONPATH=src", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=questions_and_answers", "PYTHONPATH=src", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=interrupt_in_flight", "PYTHONPATH=src", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=protocol_version", "PYTHONPATH=src", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=progress_reaches_watchdog", "PYTHONPATH=src", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["make", "lint"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api_e2e", "tests.test_daemon_api.EndpointRuleTest"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_daemon_api_e2e", "tests.test_daemon_api.EndpointRuleTest"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api", "tests.test_daemon_api_e2e"]` → exit 0

## Final Test Output

```
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once (0.345s)
FORGEL_TEST_EVENT {"duration": 0.34488, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract (0.331s)
FORGEL_TEST_EVENT {"duration": 0.33089, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract (0.277s)
FORGEL_TEST_EVENT {"duration": 0.277203, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract (0.113s)
running tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract
FORGEL_TEST_EVENT {"duration": 0.113314, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract (0.107s)
FORGEL_TEST_EVENT {"duration": 0.106762, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing
passed tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing (0.100s)
running tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result
FORGEL_TEST_EVENT {"duration": 0.099538, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result (0.100s)
running tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result
FORGEL_TEST_EVENT {"duration": 0.099948, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result (0.412s)
FORGEL_TEST_EVENT {"duration": 0.411968, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads
passed tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads (0.102s)
running tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result
FORGEL_TEST_EVENT {"duration": 0.101819, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result (0.111s)
FORGEL_TEST_EVENT {"duration": 0.110749, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch
passed tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015095, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used
passed tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used (0.015s)
running tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client
FORGEL_TEST_EVENT {"duration": 0.01542, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_start"}
passed tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client (0.114s)
FORGEL_TEST_EVENT {"duration": 0.114278, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving
passed tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving (0.103s)
running tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured
FORGEL_TEST_EVENT {"duration": 0.102712, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_start"}
passed tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured (0.108s)
running tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly
FORGEL_TEST_EVENT {"duration": 0.108116, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_start"}
passed tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly (0.099s)
FORGEL_TEST_EVENT {"duration": 0.09921, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_start"}
running tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line
passed tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line (0.010s)
running tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract
FORGEL_TEST_EVENT {"duration": 0.00994, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.8e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.8e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_start"}
passed tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract (0.000s)
running tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one
passed tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one (0.000s)
running tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it (4.375s)
FORGEL_TEST_EVENT {"duration": 4.37474, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_finish"}
running tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_start"}
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018261, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object", "type": "test_start"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object (0.352s)
FORGEL_TEST_EVENT {"duration": 0.352314, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer", "type": "test_start"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer (0.208s)
FORGEL_TEST_EVENT {"duration": 0.207514, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text", "type": "test_start"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text (0.351s)
FORGEL_TEST_EVENT {"duration": 0.351082, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout", "type": "test_start"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout (0.154s)
FORGEL_TEST_EVENT {"duration": 0.154335, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_on_the_alternate_endpoint", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_on_the_alternate_endpoint
passed tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_on_the_alternate_endpoint (4.081s)
FORGEL_TEST_EVENT {"duration": 4.081181, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_on_the_alternate_endpoint", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener
passed tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener (0.209s)
running tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short
FORGEL_TEST_EVENT {"duration": 0.208725, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short (0.921s)
FORGEL_TEST_EVENT {"duration": 0.920501, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_socket_not_private_to_the_user_is_refused_and_receives_nothing", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_socket_not_private_to_the_user_is_refused_and_receives_nothing
passed tests.test_daemon_api.EndpointRuleTest.test_a_socket_not_private_to_the_user_is_refused_and_receives_nothing (0.204s)
FORGEL_TEST_EVENT {"duration": 0.204365, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_socket_not_private_to_the_user_is_refused_and_receives_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_socket_owned_by_another_user_is_refused", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_socket_owned_by_another_user_is_refused
passed tests.test_daemon_api.EndpointRuleTest.test_a_socket_owned_by_another_user_is_refused (0.204s)
FORGEL_TEST_EVENT {"duration": 0.203694, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_socket_owned_by_another_user_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_stale_standard_endpoint_never_falls_back_to_the_alternate", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_stale_standard_endpoint_never_falls_back_to_the_alternate
passed tests.test_daemon_api.EndpointRuleTest.test_a_stale_standard_endpoint_never_falls_back_to_the_alternate (0.203s)
FORGEL_TEST_EVENT {"duration": 0.203456, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_stale_standard_endpoint_never_falls_back_to_the_alternate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time
passed tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time (0.509s)
FORGEL_TEST_EVENT {"duration": 0.509394, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_that_cannot_be_made_private_is_not_exposed", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_that_cannot_be_made_private_is_not_exposed
passed tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_that_cannot_be_made_private_is_not_exposed (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002702, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_that_cannot_be_made_private_is_not_exposed", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_the_alternate_endpoint_is_used_when_the_standard_is_not_usable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_alternate_endpoint_is_used_when_the_standard_is_not_usable", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_the_alternate_endpoint_is_used_when_the_standard_is_not_usable (0.113s)
FORGEL_TEST_EVENT {"duration": 0.113496, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_alternate_endpoint_is_used_when_the_standard_is_not_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_standard_endpoint_is_used_when_it_is_directly_usable", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_the_standard_endpoint_is_used_when_it_is_directly_usable
passed tests.test_daemon_api.EndpointRuleTest.test_the_standard_endpoint_is_used_when_it_is_directly_usable (0.112s)
FORGEL_TEST_EVENT {"duration": 0.111801, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_standard_endpoint_is_used_when_it_is_directly_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait
passed tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait (0.504s)
FORGEL_TEST_EVENT {"duration": 0.504248, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait", "type": "test_finish"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation (0.001s)
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared
FORGEL_TEST_EVENT {"duration": 0.000546, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared (0.004s)
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour
FORGEL_TEST_EVENT {"duration": 0.00377, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour (0.001s)
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script
FORGEL_TEST_EVENT {"duration": 0.001354, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script (0.001s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out
FORGEL_TEST_EVENT {"duration": 0.00145, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.001866, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression (0.001s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.001289, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression (0.001s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.00127, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001419, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001273, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001155, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001239, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001174, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001134, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004708, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails (0.001s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds
FORGEL_TEST_EVENT {"duration": 0.001026, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds (0.001s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails
FORGEL_TEST_EVENT {"duration": 0.001009, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails (0.001s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed
FORGEL_TEST_EVENT {"duration": 0.001002, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed (0.001s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour
FORGEL_TEST_EVENT {"duration": 0.001022, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour (0.001s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour
FORGEL_TEST_EVENT {"duration": 0.000968, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour (0.001s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out
FORGEL_TEST_EVENT {"duration": 0.000975, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out (0.001s)
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for
FORGEL_TEST_EVENT {"duration": 0.00097, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001028, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused (0.001s)
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario
FORGEL_TEST_EVENT {"duration": 0.001004, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00228, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_finish"}

----------------------------------------------------------------------
Ran 60 tests in 15.023s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 60, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- run: ['ls', 'src/forgel', 'tests', 'tests/e2e'] — Inspect the repository layout for daemon code and e2e tests.
- search_files: daemon_contract|daemon-contract|daemon contract @ . — Find the declared daemon-contract end-to-end verification.
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/README.md
- read_file: docs/daemon-api.md
- read_file: tests/e2e/run_daemon_api_e2e.py
- search_files: daemon.sock|forgel-.+\\.sock|fallback|trusted|private to the current user @ src/forgel — Find daemon endpoint selection and forwarding code.
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- search_files: daemon_api_e2e|e2e_scenarios|FORGEL_E2E_SCENARIOS @ . — Find the declared e2e scenario list and any related tests/docs.
- search_files: CONNECT_SECONDS|REQUEST_SECONDS|FORGEL_DAEMON_CONNECT @ . — Find timeout constants and their tests/docs.
- read_file: tests/test_daemon_api_e2e.py
- read_file: tests/test_command_forwarding.py
- bash: FORGEL_E2E_SCENARIOS=endpoint_rule python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python3 tests/e2e/run_daemon_api_e2e.py 2>&1 | tail -60 — Run the endpoint_rule e2e scenario to observe the current behaviour and failures.
- read_file: tests/test_daemon_api_e2e.py
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=endpoint_rule', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Run the endpoint_rule e2e scenario to observe the current failing behaviour.
- search_files: def ensure_daemon|def _live_daemon_owner|def daemon_status|def stop_daemon|class DaemonLock|def acquire @ src/forgel/daemon.py — Inspect daemon start and lock ownership to understand single-daemon guarantees.
- search_files: FORGEL_E2E_SCENARIOS|scenario_progress|def main @ tests/e2e/scenario_progress.py — Understand how scenario progress reporting works.
- read_file: tests/e2e/scenario_progress.py
- read_file: src/forgel/daemon.py
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Run the declared daemon API e2e verification to observe current failures and order dependence.
- run: ['ls', '-la', 'docs/program/specs', 'docs/program'] — Inspect control documents for this task and release context.
- search_files: endpoint_rule|forwarded client|never hangs|order-independent @ docs/program — Look for prior notes on the reliable gate issue.
- search_files: run_command|subprocess|Popen|communicate @ src/forgel/proc.py — Inspect how commands are executed and whether output streams through the daemon.
- search_files: CONNECT_SECONDS|connect_or_start|_connect_endpoint|frame|timeout @ tests/test_daemon_api.py — Find existing tests around daemon endpoint selection and forwarding timeouts.
- read_file: tests/test_daemon_api.py
- read_file: src/forgel/daemon.py
- read_file: tests/test_daemon_api.py
- search_files: hold\b|hold\.wait|timeout|silent|never answer|unexpected listener|FORGEL_DAEMON @ tests/test_daemon_api.py — Find tests exercising long-running daemon operations and listener edge cases.
- search_files: forwarding\.forward|FORGEL_DAEMON_CONNECT|daemon endpoint|refusing to connect @ tests — Find all tests touching forwarded client failure and endpoint rules.
- read_file: tests/test_daemon_api.py
- read_file: tests/test_daemon_api.py
- read_file: tests/test_daemon_api.py
- search_files: sys\.stdout\.write|print\(json\.dumps|progress_emit|live_progress|emit_progress @ src/forgel — Check whether long-running daemon operations emit output frames continuously.
- search_files: capture_output|subprocess\.run|subprocess\.Popen @ src/forgel/task_qa.py — Check whether long test commands stream output to the daemon output stream.
- read_file: src/forgel/client_cli.py
- read_file: src/forgel/client_cli.py
- search_files: StepEvents|report_event|report\(|progress_event|emit\( @ src/forgel/client_cli.py — Find where client operations report progress while running.
- search_files: DaemonRequestServer\(|socket\.bind\(str\(.*daemon\.sock|_listener\( @ tests — Find tests that run a raw listener instead of a real daemon.
- read_file: tests/test_command_forwarding.py
- search_files: _start_loop_server @ tests/test_command_forwarding.py — Check all uses of a daemon server started without the ledger lock.
- read_file: tests/test_command_forwarding.py
- search_files: _connect_or_start|_connect_endpoint|_wait_connect_endpoint @ . — Find callers of internal connect helpers to keep their contracts intact.
- search_files: _read_frame|FrameReader\( @ . — Check all FrameReader usages before changing its read signature and non-object handling.
- edit_file: src/forgel/forwarding.py — Add the bounded wait used when an endpoint is not backed by a live daemon.
- edit_file: src/forgel/forwarding.py — Let frame reads honour an absolute deadline and reject non-object frames clearly.
- edit_file: src/forgel/forwarding.py — Report from endpoint selection whether a live daemon is recorded for the home.
- edit_file: src/forgel/forwarding.py — Capture whether the connected endpoint is backed by a live daemon.
- edit_file: src/forgel/forwarding.py — Bound the reply wait for an unexpected listener while leaving a real daemon's work unbounded.
- read_file: src/forgel/forwarding.py
- edit_file: src/forgel/forwarding.py — Define the reply deadline from the daemon record and keep the endpoint path for messages.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api', 'tests.test_daemon_api_e2e'] — Verify the forwarding timeout change against existing daemon API tests.
- edit_file: tests/test_daemon_api.py — Add unit tests for the bounded wait, trickled bytes and long real-daemon operations.
- edit_file: tests/test_daemon_api.py — Fix cleanup order so listener threads stop before joining.
- edit_file: tests/test_daemon_api.py — Adjust the helper return value usage.
- edit_file: tests/test_daemon_api.py — Fix cleanup order for the trickle listener thread.
- edit_file: tests/test_daemon_api.py — Simplify the long-operation test block.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api.EndpointRuleTest'] — Run the new endpoint and bounded-wait unit tests.
- edit_file: tests/test_daemon_api.py — Fix the string output assertions in the new test.
- edit_file: tests/test_daemon_api.py — Fix the string output assertions in the trickle test.
- edit_file: tests/test_daemon_api.py — Fix the string output assertions in the long-operation test.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api.EndpointRuleTest'] — Verify the new endpoint and bounded-wait unit tests pass.
- edit_file: tests/test_daemon_api.py — Prove the fallback configuration completes in bounded time and reuses one daemon.
- edit_file: tests/test_daemon_api.py — Add a forwarded-operation test for an untrusted listener at the standard location.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api.EndpointRuleTest'] — Verify the extended endpoint tests.
- search_files: endpoint @ tests/test_daemon_api_e2e.py — Check whether endpoint facts already have regression tests.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Import Sequence for the client operation helper.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Declare the bounded time for a forwarded client operation in the gate.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Let client operations be run with an explicit command, environment and bounded timeout.
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- edit_file: tests/e2e/run_daemon_api_e2e.py
- search_files: _client_operation\(|endpoint_rule_facts|observed\["unexpected"\] @ tests/e2e/run_daemon_api_e2e.py — Verify all client operation callers use the new structured outcome.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Count a scenario's progress only after it was actually reported.
- edit_file: tests/test_daemon_api_e2e.py — Import mock for the bounded client operation timeout test.
- edit_file: tests/test_daemon_api_e2e.py — Add a passing endpoint observation fixture for regression tests.
- edit_file: tests/test_daemon_api_e2e.py — Add regression tests for the endpoint-rule and bounded-forwarding facts.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api_e2e'] — Verify the new driver fact tests and timeout test pass.
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=endpoint_rule', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Run the extended endpoint_rule e2e scenario against the real product and daemon.
- run: ['python3', '-c', "import sys, tempfile, json; sys.path[:0]=['src','tests/e2e']; import run_daemon_api_e2e as d; home=__import__('pathlib').Path(tempfile.mkdtemp(prefix='dbg-'))/'home'; d._prepare_project_home(home); o=d._client_operation(home); print(json.dumps({k:v for k,v in o.items() if k!='payload'}, indent=2)); print('PAYLOAD', o['payload']); print('STOP', d.Lifecycle(home).stop())"] — Diagnose why the forwarded projects operation result was not recognized in the e2e scenario.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Fix exit code handling for successful operations and capture diagnostic fields.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Record first operation diagnostics in the failure observation.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Use the shared exit code helper for refusal observations.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Use the shared exit code helper for silent listener observations.
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=endpoint_rule', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Re-run the extended endpoint_rule scenario after fixing the exit-code check.
- edit_file: docs/daemon-api.md — State explicitly that an untrusted listener receives nothing and draws a clear refusal.
- edit_file: docs/daemon-api.md — Document bounded completion and refusal for the listener at the selected endpoint.
- edit_file: tests/e2e/README.md — Describe the extended real-product endpoint scenarios and their order-independent fully reset state.
- read_file: docs/daemon-api.md
- edit_file: docs/daemon-api.md — State explicitly that an untrusted standard listener receives nothing and draws a refusal.
- edit_file: docs/daemon-api.md — State explicitly that an untrusted alternate listener receives nothing and draws a refusal.
- search_files: not private to @ docs/daemon-api.md — Locate exact text and whitespace for the endpoint rule bullet.
- edit_file: docs/daemon-api.md — State that an untrusted standard listener receives nothing and draws a clear refusal.
- edit_file: docs/daemon-api.md — State that an untrusted alternate listener receives nothing and draws a clear refusal.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Keep concise diagnostic timing fields instead of raw output in observations.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api', 'tests.test_daemon_api_e2e', 'tests.test_daemon_questions_interrupt', 'tests.test_daemon_event_stream', 'tests.test_command_forwarding', 'tests.test_daemon_lifecycle'] — Run daemon, forwarding and e2e-driver unit suites affected by the change.
- search_files: class Ledger|def __init__|def daemon_lock_owner @ src/forgel/ledger.py — Check whether opening the ledger just to check the daemon record has side effects or heavy setup.
- read_file: src/forgel/ledger.py
- read_file: src/forgel/ledger.py
- search_files: def _lock\(|_lock_conn|def _lock_stale @ src/forgel/ledger.py — Check how the daemon lock is read to avoid side effects in the probe.
- read_file: src/forgel/ledger.py
- search_files: read_only|daemon_lock_owner @ tests — Check read-only ledger expectations before using it for the daemon record probe.
- edit_file: src/forgel/ledger.py — Allow a read-only ledger to report the daemon record without migrations or writes.
- edit_file: src/forgel/forwarding.py — Probe the daemon record read-only so a forwarded operation has no ledger side effects.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api.EndpointRuleTest', 'tests.test_daemon_lock', 'tests.test_daemon_lifecycle'] — Verify the read-only daemon-record probe and forwarding tests.
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Run the declared daemon-contract e2e in both scenario orders to verify order independence and reset.
- search_files: ^def run_once @ src/forgel — Find what the daemon does in its first iteration after startup.
- search_files: run_once\( @ src/forgel/daemon.py — Locate run_once import and loop usage in the daemon.
- read_file: src/forgel/daemon.py
- search_files: def daemon_scope|def project_scope @ src/forgel/preemption.py — Check whether daemon scope startup performs slow work before serving requests.
- search_files: ^def create_project|workspace|control @ src/forgel/projects.py — Check what a prepared project leaves for the daemon's first iteration.
- search_files: FORGEL_PRODUCT_AGENT|product_agent @ src/forgel — Check if an enabled product agent could slow the daemon's first iteration in the e2e environment.
- read_file: src/forgel/preemption.py
- read_file: src/forgel/projects.py
- search_files: def _project_releases|def _select_next_release|def product.seed|def seed\( @ src/forgel — Find slow candidate in the daemon's first iteration for a freshly seeded project.
- read_file: src/forgel/daemon.py
- edit_file: tests/e2e/run_daemon_api_e2e.py — Temporarily print first-operation timing and daemon log to find the startup delay.
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=endpoint_rule', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Observe the timing breakdown of the first forwarded operation in the endpoint scenario.
- search_files: running iteration @ src/forgel — Find where the daemon logs the iteration to identify the slow step.
- search_files: def process_releases|def seed\( @ src/forgel — Inspect the release processing launched on a freshly seeded project.
- read_file: src/forgel/daemon.py
- read_file: src/forgel/release_train.py
- search_files: BRIDGE|bridge_dir|bridge.*timeout|FORGEL_MODEL_BRIDGE @ src/forgel — Find why the external model bridge stand-in delays the daemon iteration.
- search_files: def run\(self, project_id @ src/forgel/orchestrator.py — Inspect what the daemon iteration does for a freshly prepared project.
- read_file: src/forgel/model.py
- read_file: src/forgel/orchestrator.py
- search_files: budget\.seconds|BUDGET_SECONDS|FORGEL_MODEL_BUDGET|class .*Budget|poll_interval @ src/forgel/model.py — Find the timeout that makes the daemon iteration take about 18 seconds.
- search_files: def stage_intake|def stages_from @ src/forgel/orchestrator.py — Inspect the first orchestrator stage for a slow wait on a fresh project.
- read_file: src/forgel/orchestrator.py
- search_files: def stage_.*product|product_agent|ProjectAgent|product\. @ src/forgel/orchestrator.py — Check whether the orchestrator calls the model on a fresh project iteration.
- search_files: def stage_|STAGES|stages_from @ src/forgel — List orchestrator stages to identify a slow one.
- read_file: src/forgel/orchestrator.py
- read_file: src/forgel/preemption.py
- read_file: src/forgel/model_adapters.py
- read_file: src/forgel/orchestrator.py
- search_files: sandbox:|qa_runtime:|product_agent @ src/forgel/config.py — Compare default sandbox/QA settings with the unit fixture environment.
- run: ['ls', '-la', 'src/forgel/templates/hello-web'] — Inspect the hello-web template to understand the daemon iteration work.
- read_file: src/forgel/templates/hello-web/environment.yaml
- read_file: src/forgel/orchestrator.py
- read_file: src/forgel/orchestrator.py
- search_files: def _run_watched @ src/forgel/orchestrator.py — Inspect the watched QA command execution for the 17-second delay.
- read_file: src/forgel/orchestrator.py
- search_files: preemption\.checkpoint|checkpoint\(\) @ src/forgel — Find where long background work takes up waiting client requests.
- search_files: def drain|serve_pending|server @ src/forgel/preemption.py — Check how waiting client requests are served during background work.
- read_file: src/forgel/preemption.py
- search_files: WATCHDOG_AFTER|WATCHDOG_INTERVAL|def run_command|preemption.checkpoint @ src/forgel/watchdog.py — Check the watchdog loop cadence that serves waiting requests during a project command.
- read_file: src/forgel/watchdog.py
- read_file: src/forgel/watchdog.py
- read_file: src/forgel/watchdog.py
- read_file: src/forgel/templates/hello-web/e2e/check.py
- search_files: sleep|wait|timeout @ src/forgel/templates/hello-web — Check whether the template QA script waits for a server and how long.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Run the real CLI from the scenario's own fresh home so local project env files cannot change its outcome.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Remove the temporary timing debug print.
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=endpoint_rule', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Verify the fresh-home working directory makes the forwarded auto-start deterministic and bounded.
- search_files: subprocess|time\.sleep|watchdog\.|_run_watched|run_command|git @ src/forgel/orchestrator.py — Find every potentially slow call in the orchestrator iteration.
- read_file: src/forgel/orchestrator.py
- read_file: src/forgel/orchestrator.py
- search_files: "HOME"|FORGEL_MODEL_MODE.*bridge|def _engine_environment @ tests/e2e — Compare how other e2e drivers isolate the user environment.
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_session_e2e.py
- edit_file: tests/e2e/run_daemon_api_e2e.py — Isolate the scenario's user home so the local user's git and tool configuration cannot change the outcome.
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=endpoint_rule', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Verify the isolated HOME makes the forwarded auto-start complete promptly and deterministically.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Temporarily print the daemon log after stop to identify the slow startup stage.
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=endpoint_rule', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Inspect the daemon log to find the stage delaying the first forwarded operation.
- read_file: src/forgel/preemption.py
- search_files: qa_runtime|FORGEL_QA|sandbox=_env|FORGEL_SANDBOX @ src/forgel/config.py — Check how the daemon chooses QA runtime from environment.
- run: ['which', 'docker'] — Check whether a Docker CLI caused the slow QA runtime probe during daemon startup.
- run: ['which', 'git'] — Check whether git is present in the scenario environment.
- run: ['docker', 'info'] — Measure whether Docker availability probing explains the delay.
- search_files: _prepare_project_home|_long_home @ tests/e2e/run_daemon_api_e2e.py — Check remaining uses before simplifying the endpoint scenario fixture.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Remove the unused project-home preparation helper from the endpoint scenario.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Remove the temporary daemon log print.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Start each endpoint scenario from a minimal fresh home so startup work cannot make the outcome timing-dependent.
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=endpoint_rule', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Verify the minimal fresh-home endpoint scenario completes promptly and passes.
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Run the full declared daemon-contract e2e in both scenario orders.
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=daemon_lifecycle', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Verify daemon_lifecycle passes when run alone.
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=contract_errors', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Verify contract_errors passes when run alone.
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=live_delivery', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Verify live_delivery passes when run alone.
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=questions_and_answers', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Verify questions_and_answers passes when run alone.
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=interrupt_in_flight', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Verify interrupt_in_flight passes when run alone.
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=protocol_version', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Verify protocol_version passes when run alone.
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=progress_reaches_watchdog', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Verify progress_reaches_watchdog passes when run alone.
- run: ['make', 'lint'] — Run the repository lint gate on the changed code.
- search_files: DEBUG|print\(f"DEBUG @ . — Ensure no temporary debug output remains in the changes.
- search_files: _prepare_project_home|prepare\( @ tests/e2e/run_daemon_api_e2e.py — Ensure removed fixture helper references are gone.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api_e2e', 'tests.test_daemon_api.EndpointRuleTest'] — Run the changed driver and endpoint unit tests after the final e2e adjustments.
- edit_file: tests/test_daemon_api_e2e.py — Import tempfile for the hanging client operation test.
- edit_file: tests/test_daemon_api_e2e.py — Use a temporary existing home for the hanging client operation test.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api_e2e', 'tests.test_daemon_api.EndpointRuleTest'] — Confirm the changed driver and endpoint tests pass.
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- edit_file: tests/e2e/README.md — State explicitly that the scenarios are order-independent and start from fully reset state.
