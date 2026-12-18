# Task Spec: Verify the daemon API contract in a real end-to-end run

## Document Information

| Field | Value |
|-------|-------|
| Feature | Verify the daemon API contract in a real end-to-end run |
| Project | — |
| Task | `20261218200154_verify-the-daemon-api-contract-in-a-real` |
| Plan | `20261218194220_daemon-api-contract-in-the-engine-and-re` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-18T20:01:55+00:00 |
| Source | Plan `20261218194220_daemon-api-contract-in-the-engine-and-re` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine is delivering one documented daemon contract — client operations with their results and errors, a real-time event stream, user questions and answers, request interruption and protocol versioning — while starting, stopping and checking the daemon stay the operator's own direct operations. Nothing yet proves that contract against the real daemon when a real client connects, including the case where no daemon is running and a client's operation causes one to be started for it. Without a declared end-to-end verification on the full product, the contract could look correct in narrow checks and still fail, or be served by a stand-in, before this release closes.

**Outcome:** The engine's declared end-to-end set contains a named scenario that proves the contract against the real daemon: the operator's own direct start brings up the real daemon on a fresh project state, a real client connects through the contract, agrees the protocol version, submits an operation and receives its streamed progress, answers an agent question, interrupts a second in-flight request and receives defined errors for a malformed and an unknown request, after which the operator's own direct stop ends the run. The same scenario includes the missing-daemon case: with no daemon running, a client's next operation is accepted, a daemon is started for it, and that daemon serves and answers the request. The scenario's outcome is deterministic, state is fully reset between its cases and between it and the other declared scenarios, and it fails whenever any of these behaviours regresses.

## Product Intent

Forgel should expose one stable, documented daemon contract as the single surface every client builds on — the interactive terminal client, the SDK and the standalone Telegram bot — with the daemon's own life cycle staying the operator's direct operation (D-111, D-112). This work delivers the release gate that proves that contract against the real daemon rather than against a stand-in, including the case where a client request finds no daemon and one is started for it.

## User Experience

The owner runs the daemon and starts, stops and checks its status directly. A third party can build a client from the documented contract alone. This work makes that promise demonstrated in a real run: the declared scenario shows a real client reaching the real daemon, receiving streamed progress, answering a question, interrupting a request, getting clear error answers, and finding a daemon started for it when none was running, and it keeps failing the release audit if any of that stops working.

## Roadmap

—

## Goals

- Prove the documented daemon contract against the real daemon in one declared, deterministic end-to-end scenario.
- Show a real client reaching the real daemon only through the contract, with version agreement and clear incompatibility reporting.
- Show a submitted operation whose progress streams to the client while the work happens.
- Show an agent question answered through the contract and a second in-flight request interrupted through it.
- Show defined error answers for a malformed and an unknown request, with the daemon continuing to serve.
- Show the missing-daemon case: with no daemon running, a client's operation is accepted, a daemon is started for it, and that daemon serves and answers the request.
- Keep the daemon's start, stop and status as the operator's direct operations and show them in the same run.
- Make the scenario order-independent, fully reset, proportionate and failing on regression.

## Non-Goals

- The SDK as its own separate project, the client rewrite on the SDK and the new Telegram bot, which are later releases
- Removal of the built-in legacy Telegram bot from the engine, which is separate work in this release
- Extending, redefining or re-describing the contract beyond proving it in a real run
- Verification of the interactive terminal client surface, which is verified by its own real-terminal check
- Webhook or server-initiated Telegram delivery, a web interface or any further client surface
- Changes to the release, planning, review or approval process
- Any verification that uses a stand-in daemon, a simulated client path or a path inside the engine's own running process instead of the path a client process uses to reach the daemon

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | A separate documented daemon contract is created from the current client-engine interaction implementation, covering operations, results, errors, a real-time event stream, user questions and answers, request interruption and protocol versioning. | Recorded decision D-111, owner request item 2 |
| — | The daemon's own life cycle (start, stop, status) stays a direct operation for the operator; all client operations work through the daemon contract. | Recorded decision D-112, owner request item 2 |
| — | The built-in Telegram bot in the engine is legacy and must be removed; it will be replaced by a new bot living in its own separate project. | Recorded decision D-110, owner request item 1 (binding context for this release; its removal is separate work) |
| — | Verification on stand-ins or simulated input does not count; the real product's own handling must be exercised. | Recorded decision D-020 |
| — | Real end-to-end verification remains mandatory and must fail on a regression. | Recorded decision D-071 |
| — | Correctness of written instructions is judged by reading them; automated checks of written documentation are forbidden. | Recorded decision D-023 |

## Functional Requirements

- **FR-1**: The engine's declared end-to-end set contains a named scenario that proves the daemon contract against the real daemon and can be run on its own with a deterministically reported outcome.
- **FR-2**: In that scenario the daemon is the engine's real daemon, started with the operator's own direct start on a fresh project state, and no stand-in, simulated substitute or path inside the engine's own running process replaces the daemon or the path a client process uses to reach it.
- **FR-3**: The scenario's client reaches the daemon only through the documented contract over the path the daemon makes available to client processes, so the path it exercises is the one a third-party client would use.
- **FR-4**: The scenario ends by stopping the daemon with the operator's own direct stop, leaves no daemon running and leaves behind no state a later scenario could observe.
- **FR-5**: When no daemon is running, a client's next operation is accepted, a daemon is started for it, and the request is served and answered by that daemon; this missing-daemon case is part of the same named scenario, with the same deterministic outcome, full state reset and regression gate.
- **FR-6**: A client and the daemon agree the protocol version when the client connects: a supported version is accepted, and a version the daemon does not support is reported back to the client as a clear incompatibility instead of an obscure failure.
- **FR-7**: An operation a client submits is accepted by the daemon, and its progress reaches the client as a stream of events emitted while the work happens, not only as a single final answer.
- **FR-8**: Starting, stopping and reporting the status of the daemon remain the operator's own direct operations, distinct from the operations a client performs through the contract, and the scenario observes them as such.
- **FR-9**: An agent's question reaches the connected client through the contract, and the client's answer — a choice among the offered options or free text — is accepted by the daemon and returned to the agent that asked.
- **FR-10**: A second request still in flight can be interrupted through the contract, and the daemon reports that request as interrupted.
- **FR-11**: A malformed request and a request naming an operation the daemon does not offer each receive a defined error answer that identifies the failure, after which the daemon keeps serving further requests.
- **FR-12**: The scenario reaches its verdict deterministically, without a real model, external services or dependence on a fixed moment in time, and it reports failure whenever one of the behaviours it proves is broken, including the missing-daemon automatic start.
- **FR-13**: State is fully reset between the scenario's cases and between this scenario and the other declared scenarios, so that the order in which they run cannot change any outcome, and the cost of that reset stays proportionate to the behaviours it protects.

## User Stories

- As the owner, I want the daemon contract proven in a real run against the real daemon, so that I know the documented surface works and not only that it is described.
- As a client author, I want to see a real client connect, agree the version, receive streamed events, answer a question, interrupt a request and receive defined errors, so that I can rely on the contract when building my own client.
- As the owner, I want a client request to work when no daemon is running, so that the promise that a daemon is started for it is demonstrated and not assumed.
- As the release gate, I want a deterministic scenario that fails when any part of the contract or the missing-daemon start regresses, so that a broken contract cannot close the release.

## Acceptance Criteria

- **AC-1**: The declared end-to-end set lists this named scenario, and running it on its own against the real engine ends with a passing outcome.
- **AC-2**: Review of the scenario confirms that it brings up the engine's real daemon on a fresh project state and reaches it only through the path the daemon makes available to client processes, with no stand-in, simulated substitute or path inside the engine's own running process.
- **AC-3**: When the scenario ends, the daemon it started has been stopped with the operator's direct stop and no daemon process remains.
- **AC-4**: The scenario observes the operator's direct start, stop and status operations for the daemon, held separate from the operations performed through the contract.
- **AC-5**: The scenario includes a missing-daemon case in which no daemon is running, a client submits an operation, a daemon is started for it, and the request is served and answered by that daemon; the case has a deterministic outcome, its state is fully reset afterwards, and the scenario fails if this automatic start stops working.
- **AC-6**: The scenario shows a supported protocol version accepted at connection and an unsupported version reported to the client as a clear incompatibility.
- **AC-7**: The scenario shows a submitted client operation whose progress arrives at the client as streamed events while the work happens.
- **AC-8**: The scenario shows a second in-flight request interrupted through the contract and reported by the daemon as interrupted.
- **AC-9**: The scenario shows an agent question delivered to the connected client and answered through the contract, with the answer reaching the agent that asked.
- **AC-10**: The scenario shows a malformed request and a request for an unknown operation each answered with a defined, identifying error, with the daemon still serving requests afterwards.
- **AC-11**: Repeated runs of the scenario, and runs placed before or after other declared scenarios, produce the same outcome.
- **AC-12**: State is reset between the scenario's cases and after the scenario, including after the missing-daemon case, and that reset does not slow the run out of proportion to the behaviours it verifies.
- **AC-13**: The scenario reports failure when any behaviour it proves stops working: version agreement, streamed events for a submitted operation, answering an agent question, interrupting an in-flight request, a defined error for a malformed or unknown request, the missing-daemon automatic start, or the daemon's own start, stop and status operations.

## Work Packages

### 1. Real daemon reached only through the contract, with the operator's direct life cycle
- The engine's declared end-to-end set contains a named scenario that proves the daemon contract against the real daemon and can be run on its own with a deterministically reported outcome.
- In that scenario the daemon is the engine's real daemon, started with the operator's own direct start on a fresh project state, and no stand-in, simulated substitute or path inside the engine's own running process replaces the daemon or the path a client process uses to reach it.
- The scenario's client reaches the daemon only through the documented contract over the path the daemon makes available to client processes, so the path it exercises is the one a third-party client would use.
- The scenario ends by stopping the daemon with the operator's own direct stop, leaves no daemon running and leaves behind no state a later scenario could observe.
- Starting, stopping and reporting the status of the daemon remain the operator's own direct operations, distinct from the operations a client performs through the contract, and the scenario observes them as such.
- The declared end-to-end set lists this named scenario, and running it on its own against the real engine ends with a passing outcome.
- Review of the scenario confirms that it brings up the engine's real daemon on a fresh project state and reaches it only through the path the daemon makes available to client processes, with no stand-in, simulated substitute or path inside the engine's own running process.
- When the scenario ends, the daemon it started has been stopped with the operator's direct stop and no daemon process remains.
- The scenario observes the operator's direct start, stop and status operations for the daemon, held separate from the operations performed through the contract.

### 2. Missing-daemon automatic start inside the declared scenario
- When no daemon is running, a client's next operation is accepted, a daemon is started for it, and the request is served and answered by that daemon; this missing-daemon case is part of the same named scenario, with the same deterministic outcome, full state reset and regression gate.
- The scenario includes a missing-daemon case in which no daemon is running, a client submits an operation, a daemon is started for it, and the request is served and answered by that daemon; the case has a deterministic outcome, its state is fully reset afterwards, and the scenario fails if this automatic start stops working.

### 3. Protocol version agreement, streamed progress and interrupting an in-flight request
- A client and the daemon agree the protocol version when the client connects: a supported version is accepted, and a version the daemon does not support is reported back to the client as a clear incompatibility instead of an obscure failure.
- An operation a client submits is accepted by the daemon, and its progress reaches the client as a stream of events emitted while the work happens, not only as a single final answer.
- A second request still in flight can be interrupted through the contract, and the daemon reports that request as interrupted.
- The scenario shows a supported protocol version accepted at connection and an unsupported version reported to the client as a clear incompatibility.
- The scenario shows a submitted client operation whose progress arrives at the client as streamed events while the work happens.
- The scenario shows a second in-flight request interrupted through the contract and reported by the daemon as interrupted.

### 4. Answering an agent question and defined error answers for bad requests
- An agent's question reaches the connected client through the contract, and the client's answer — a choice among the offered options or free text — is accepted by the daemon and returned to the agent that asked.
- A malformed request and a request naming an operation the daemon does not offer each receive a defined error answer that identifies the failure, after which the daemon keeps serving further requests.
- The scenario shows an agent question delivered to the connected client and answered through the contract, with the answer reaching the agent that asked.
- The scenario shows a malformed request and a request for an unknown operation each answered with a defined, identifying error, with the daemon still serving requests afterwards.

### 5. Deterministic, order-independent outcome that fails on regression
- The scenario reaches its verdict deterministically, without a real model, external services or dependence on a fixed moment in time, and it reports failure whenever one of the behaviours it proves is broken, including the missing-daemon automatic start.
- State is fully reset between the scenario's cases and between this scenario and the other declared scenarios, so that the order in which they run cannot change any outcome, and the cost of that reset stays proportionate to the behaviours it protects.
- Repeated runs of the scenario, and runs placed before or after other declared scenarios, produce the same outcome.
- State is reset between the scenario's cases and after the scenario, including after the missing-daemon case, and that reset does not slow the run out of proportion to the behaviours it verifies.
- The scenario reports failure when any behaviour it proves stops working: version agreement, streamed events for a submitted operation, answering an agent question, interrupting an in-flight request, a defined error for a malformed or unknown request, the missing-daemon automatic start, or the daemon's own start, stop and status operations.

## End-to-end Scope

—

## Scope Boundaries

- A named end-to-end scenario added to the engine's declared end-to-end set that proves the daemon contract against the real daemon
- Running the real daemon, started and stopped with the operator's own direct operations, on a fresh project state
- A real client connecting to the running daemon only through the contract over the path the daemon makes available to client processes
- Protocol version agreement at connection and clear reporting of an unsupported version
- One submitted client operation whose progress reaches the client as streamed events while the work happens
- An agent question delivered to the client and answered through the contract, including option choice and free text
- Interruption of a second in-flight request through the contract
- Defined, identifying error answers for a malformed request and for a request naming an unknown operation, with the daemon continuing to serve
- The missing-daemon case: no daemon running, a client's operation accepted, a daemon started for it, and the request served and answered by that daemon
- Deterministic outcome, full state reset between cases and scenarios, and failure on regression
- The SDK as its own separate project, the client rewrite on the SDK and the new Telegram bot, which are later releases
- Removal of the built-in legacy Telegram bot from the engine, which is separate work in this release
- Extending, redefining or re-describing the contract beyond proving it in a real run
- Verification of the interactive terminal client surface, which is verified by its own real-terminal check
- Webhook or server-initiated Telegram delivery, a web interface or any further client surface
- Changes to the release, planning, review or approval process
- Any verification that uses a stand-in daemon, a simulated client path or a path inside the engine's own running process instead of the path a client process uses to reach the daemon

## Risks

- The behaviours this scenario proves are delivered by peer work in this release, including the automatic daemon start when none is running. If any of them is missing or wrong when this work runs, the scenario legitimately fails; this work is the release gate, and its remit is to make the real proof pass rather than to weaken it.
- The shape of the path the daemon makes available to client processes and the way a real client connects were not read from the engine's current sources when this specification was written; if the only reachable path turns out to be inside the engine's own running process, the scenario would break the real-stack rule and that path must be made reachable for a client process first.
- Determinism risk: if the scenario waits on background work, on a moment in time or on a real model response for the question, the interrupted request or the automatic daemon start, its outcome becomes unreliable and the rule that every declared scenario has a deterministic, reliably verifiable outcome is broken.
- Missing-daemon risk: the automatic start could be mistaken for the operator's direct start, could race with the client's request, or could leave the daemon it started running into a later case; the scenario must make that case distinguishable, deterministic and cleanly stopped.
- Reset risk: rebuilding the whole project state for each case would make the run slow out of proportion to the behaviours verified, which the isolation rule forbids; the reset must be complete yet cheap.
- Cleanliness risk: a daemon left running after the scenario would hold state that changes later scenarios' outcomes and break the order-independence guarantee.
- Regression-detection risk: a scenario that checks only the final result of a submitted operation would pass even if streaming, interruption, the defined error answers or the missing-daemon start broke; each behaviour needs an observable check that fails when it is removed.

## Open Questions

- None.

## Assumptions

- The recorded owner answer to q-8399274988fb settles the boundary between the contract and the process: a client request that finds no running daemon starts one first, while starting, stopping and reporting on the daemon process remain direct operator operations; this is why the declared scenario includes the missing-daemon case.
- The scenario is registered as one of the named cases of the engine's existing declared end-to-end run that already guards the daemon-owned operation surface, because that run already starts and stops the real daemon; the scenario name declared here is the name it registers.
- The engine's existing offline scripted behaviour drives the agent question, the streamed progress, the interruption and the automatic daemon start, so the verdict needs no real model and no external service.
- The client that connects is a real client process speaking the contract over the path the daemon makes available to client processes; this work does not choose how that path is carried and works with what the engine provides.
- The missing-daemon case is separated from the other cases by a full reset that leaves no daemon running and a fresh project state, and any daemon started for it is stopped before the next case.
- The operator's direct start, stop and status operations are observed as such, and the client operations are observed through the contract, keeping the boundary D-112 describes.
- The state involved is a local project state and a local daemon run, so a full reset between cases is proportionate to the behaviours it protects.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification for the release-gate end-to-end verification work
- 1.0.1 — regrouped requirements and acceptance into cohesive work packages of at most four acceptance criteria each, and removed implementation detail from requirements, acceptance, constraints, goals, assumptions and risks
- 1.0.2 — added a title to every work package
- 1.0.3 — removed remaining implementation wording from constraints and non-goals
- 1.0.4 — added the missing-daemon case to the declared scenario, its requirements, acceptance, work packages, scope, assumptions and risks, with deterministic outcome, full reset and regression-gate expectations
- 1.0.5 — delivered work packages as titled objects with integer requirement and acceptance indices, and removed remaining technical wording from requirements, acceptance, constraints, goals, user stories, risks and assumptions
