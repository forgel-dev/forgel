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
