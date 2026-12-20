# Task Spec: Define the versioned daemon API contract and publish its documentation

## Document Information

| Field | Value |
|-------|-------|
| Feature | Define the versioned daemon API contract and publish its documentation |
| Project | — |
| Task | `20261218200154_define-the-versioned-daemon-api-contract` |
| Plan | `20261218194220_daemon-api-contract-in-the-engine-and-re` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-18T20:01:54+00:00 |
| Source | Plan `20261218194220_daemon-api-contract-in-the-engine-and-re` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Clients currently depend on the engine's operation surface and human-oriented output, and there is no single documented, versioned description of how a client works with the daemon. Without one, each client capability would be invented independently and later clients could not target a stable surface.

**Outcome:** A standalone, review-approved description of the daemon API is published as the single authoritative contract: it defines protocol version exchange and the incompatibility rule, the catalogue of client operations and their inputs, uniform success and failure outcomes, live progress and reply events, questions and answers, request interruption, project attribution, and the explicit exclusion of daemon lifecycle operations. A third-party client author can implement a client from the description alone. No daemon behavior is changed by this task.

## Product Intent

Forgel should expose one stable, documented daemon API as the single surface every client builds on: the interactive terminal client Forgel Code, an SDK, and a standalone Telegram bot. Clients stop depending on the engine's operation surface and its text output, and instead use a versioned contract with streaming, questions and interruption.

## User Experience

A client author reads one standalone document and understands how to establish a working relationship with the daemon, check protocol compatibility, invoke every client operation, interpret success and failure, consume live events, ask and answer questions, interrupt work and attribute operations to a project. The owner continues to start, stop and check the daemon as direct engine operations. Existing clients and engine behavior remain unchanged in this task; the published contract becomes the reference future clients use.

## Roadmap

—

## Goals

- Establish one authoritative, versioned description of the daemon API.
- Make protocol compatibility and incompatible-version reporting unambiguous.
- Catalogue every client operation offered today with its inputs, results and failures.
- Define the live event stream, agent questions and answers, and request interruption.
- Keep daemon lifecycle operations outside the API.
- Make the contract sufficient for a third-party client author to implement a client without reading engine code.

## Non-Goals

- Implementing or changing daemon behavior to serve API operations, stream events, ask and answer questions or interrupt requests.
- Building the SDK, rewriting Forgel Code or creating the new Telegram bot.
- Removing the built-in Telegram bot from the engine.
- Changing existing operations, their output or current client behavior.
- Adding a web interface, another client surface or daemon lifecycle operations to the API.
- Adding automated verification of documentation text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | A separate documented daemon API layer is created from the current client-engine interaction implementation, covering operations, results, errors, a real-time event stream, user questions and answers, request interruption and protocol versioning. | D-111, current user message item 2 |
| — | The daemon's own life cycle (start, stop, status) stays a direct operation; all client operations work through the daemon API. | D-112, current user message item 2 |
| — | Correctness of documentation is judged by review; automated checks that inspect documentation text are not used. | D-023, owner message on the README test |
| — | Forgel Code has exactly two project modes: an explicitly set project, including one determined from the folder, or no project where every daemon message is shown without filtering. | D-047 and D-052, owner messages on project selection |

## Functional Requirements

- **FR-1**: The published daemon API description defines an explicit protocol version that a client and the daemon establish when the client begins working with the daemon, before any client operation is carried out, so both sides know which version governs the exchange.
- **FR-2**: The description defines one compatibility rule: a client and the daemon can work together only when the daemon supports the protocol version the client declares; when it does not, the client is refused before any operation is carried out.
- **FR-3**: The description defines the observable outcome of an incompatible protocol version: the client is told clearly that the versions are incompatible, learns the version it asked for and the versions the daemon supports, and this outcome is distinct from an operation failure and is never reported as success.
- **FR-4**: The description states how a client can learn which protocol versions the daemon supports before choosing one, so an independent implementation can detect or avoid a mismatch without reading engine code.
- **FR-5**: The description catalogues every client operation offered today, other than daemon lifecycle operations, and for each operation states its purpose, its inputs (which are required and optional and what each means), the successful result and the failures it can produce.
- **FR-6**: The catalogue covers at least: sending an owner message; receiving a live stream of progress and reply content; receiving and answering agent questions; interrupting an in-progress request; selecting and inspecting projects; and viewing task and release state, together with every other client operation offered today.
- **FR-7**: The description defines one uniform successful outcome and one uniform failure outcome shared by all operations, so a client can tell success from failure and can read the operation-specific result and the human-readable reason in the same way for every operation.
- **FR-8**: The description defines stable, distinguishable failure categories for at least incompatible protocol version, unknown operation, invalid inputs, unknown project or task, and failure while carrying out an operation; each failure carries a human-readable reason and never exposes secrets.
- **FR-9**: The description defines the live event stream as an ordered sequence of progress and reply events for a client request: a client can subscribe once, receive live progress and streamed reply content while work happens, and recognise when the request has finished.
- **FR-10**: The description defines the agent question exchange: the daemon can ask one or several questions, each with options or a free-text answer or both; a question can require a single answer or multiple answers; the client can return chosen options, free text or both; and the description states how the daemon continues after answers are returned.
- **FR-11**: The description defines request interruption: a client can ask to interrupt an in-progress request, the daemon stops that request, the client learns that it was interrupted, and interruption is distinct from failure.
- **FR-12**: The description states explicitly that starting, stopping and checking the status of the daemon are direct engine operations outside the daemon API, while every other client operation belongs to the API.
- **FR-13**: The description defines how a client operation is attributed to a project: a client can state a project explicitly, or omit it to operate in the no-project mode; the description states what the daemon does in each case, including that an explicitly stated project scopes the operation and an omitted project means no project filter.
- **FR-14**: The daemon API description is published as one standalone document that is the single authoritative source of the daemon API contract and is reachable from client-facing project documentation.
- **FR-15**: A third-party client author can implement a client from the published description alone, without reading engine code, because version handling, the operation catalogue, success and failure outcomes, live events, questions, interruption, project attribution and the lifecycle boundary are all described there.
- **FR-16**: The description presents the contract as a stable interface and limits itself to stable contract behavior; it does not include volatile implementation details such as internal structure, local environment specifics or timings.
- **FR-17**: The description is self-consistent: the protocol version rule, the operation catalogue, the success and failure outcomes, and the lifecycle boundary do not contradict one another or any recorded owner decision.

## User Stories

- As a third-party client author, I want one standalone daemon API contract covering version handling, operations, outcomes, events, questions and interruption, so that I can implement a client without reading engine code.
- As the owner, I want daemon start, stop and status to remain direct engine operations outside the API, so that clients cannot accidentally control the daemon through the API.
- As a future SDK or client developer, I want an unambiguous protocol compatibility rule, so that an incompatible client and daemon report the mismatch clearly instead of failing obscurely.

## Acceptance Criteria

- **AC-1**: Review of the published description confirms that it states the protocol version established when a client and the daemon begin working together, when this happens, and the compatibility rule that decides whether the client may proceed.
- **AC-2**: Review confirms the incompatible-version outcome is clearly stated with the requested version and the daemon-supported versions, and is distinguishable from operation failure and from success.
- **AC-3**: Review confirms the description explains how a client learns the daemon-supported protocol versions before choosing one, sufficiently for an independent implementation.
- **AC-4**: Review confirms every client-facing interaction offered today appears in the operation catalogue with its inputs, successful result and possible failures; a reviewer can match each current client capability to a documented operation.
- **AC-5**: Review confirms the description defines one common successful outcome and one common failure outcome and explains how a client tells them apart and reads operation-specific data and the human-readable reason.
- **AC-6**: Review confirms the documented failure categories include incompatible protocol version, unknown operation, invalid inputs, unknown project or task, and operation failure, and that the categories are distinguishable without interpreting free text; failures are explicit with a reason, never success or partial success, and never expose secrets.
- **AC-7**: Review confirms an independent client can, from the description alone, subscribe to the live event stream, receive progress and reply events in order and recognise completion of a request.
- **AC-8**: Review confirms the description covers single and multiple questions, single-select and multi-select answers, free-text answers and the daemon's continuation after answers are returned.
- **AC-9**: Review confirms the description tells how a client interrupts an in-progress request, what the client observes when the request is interrupted, and that interruption is distinct from failure.
- **AC-10**: Review confirms the description lists daemon start, stop and status as direct engine operations outside the daemon API and states that every other client operation belongs to the API.
- **AC-11**: Review confirms the description defines explicit-project and no-project attribution, states what each mode does with the operation, and does not leave a third project mode open.
- **AC-12**: Review by a reader who has not read engine code confirms the published description is sufficient to implement a client covering version handling, operations, results, failures, live events, questions, interruption, project attribution and the lifecycle boundary.
- **AC-13**: Review confirms the description is standalone, reachable from client-facing project documentation, and identified as the single authoritative daemon API contract.
- **AC-14**: Review confirms the description is self-consistent and contains no volatile implementation details such as internal structure, local environment specifics or timings.

## Work Packages

### 1. Protocol version and compatibility
- The published daemon API description defines an explicit protocol version that a client and the daemon establish when the client begins working with the daemon, before any client operation is carried out, so both sides know which version governs the exchange.
- The description defines one compatibility rule: a client and the daemon can work together only when the daemon supports the protocol version the client declares; when it does not, the client is refused before any operation is carried out.
- The description defines the observable outcome of an incompatible protocol version: the client is told clearly that the versions are incompatible, learns the version it asked for and the versions the daemon supports, and this outcome is distinct from an operation failure and is never reported as success.
- The description states how a client can learn which protocol versions the daemon supports before choosing one, so an independent implementation can detect or avoid a mismatch without reading engine code.
- Review of the published description confirms that it states the protocol version established when a client and the daemon begin working together, when this happens, and the compatibility rule that decides whether the client may proceed.
- Review confirms the incompatible-version outcome is clearly stated with the requested version and the daemon-supported versions, and is distinguishable from operation failure and from success.
- Review confirms the description explains how a client learns the daemon-supported protocol versions before choosing one, sufficiently for an independent implementation.

### 2. Operation catalogue and uniform outcomes
- The description catalogues every client operation offered today, other than daemon lifecycle operations, and for each operation states its purpose, its inputs (which are required and optional and what each means), the successful result and the failures it can produce.
- The catalogue covers at least: sending an owner message; receiving a live stream of progress and reply content; receiving and answering agent questions; interrupting an in-progress request; selecting and inspecting projects; and viewing task and release state, together with every other client operation offered today.
- The description defines one uniform successful outcome and one uniform failure outcome shared by all operations, so a client can tell success from failure and can read the operation-specific result and the human-readable reason in the same way for every operation.
- The description defines stable, distinguishable failure categories for at least incompatible protocol version, unknown operation, invalid inputs, unknown project or task, and failure while carrying out an operation; each failure carries a human-readable reason and never exposes secrets.
- Review confirms every client-facing interaction offered today appears in the operation catalogue with its inputs, successful result and possible failures; a reviewer can match each current client capability to a documented operation.
- Review confirms the description defines one common successful outcome and one common failure outcome and explains how a client tells them apart and reads operation-specific data and the human-readable reason.
- Review confirms the documented failure categories include incompatible protocol version, unknown operation, invalid inputs, unknown project or task, and operation failure, and that the categories are distinguishable without interpreting free text; failures are explicit with a reason, never success or partial success, and never expose secrets.

### 3. Live events, questions and interruption
- The description defines the live event stream as an ordered sequence of progress and reply events for a client request: a client can subscribe once, receive live progress and streamed reply content while work happens, and recognise when the request has finished.
- The description defines the agent question exchange: the daemon can ask one or several questions, each with options or a free-text answer or both; a question can require a single answer or multiple answers; the client can return chosen options, free text or both; and the description states how the daemon continues after answers are returned.
- The description defines request interruption: a client can ask to interrupt an in-progress request, the daemon stops that request, the client learns that it was interrupted, and interruption is distinct from failure.
- Review confirms an independent client can, from the description alone, subscribe to the live event stream, receive progress and reply events in order and recognise completion of a request.
- Review confirms the description covers single and multiple questions, single-select and multi-select answers, free-text answers and the daemon's continuation after answers are returned.
- Review confirms the description tells how a client interrupts an in-progress request, what the client observes when the request is interrupted, and that interruption is distinct from failure.

### 4. Lifecycle boundary and project attribution
- The description states explicitly that starting, stopping and checking the status of the daemon are direct engine operations outside the daemon API, while every other client operation belongs to the API.
- The description defines how a client operation is attributed to a project: a client can state a project explicitly, or omit it to operate in the no-project mode; the description states what the daemon does in each case, including that an explicitly stated project scopes the operation and an omitted project means no project filter.
- Review confirms the description lists daemon start, stop and status as direct engine operations outside the daemon API and states that every other client operation belongs to the API.
- Review confirms the description defines explicit-project and no-project attribution, states what each mode does with the operation, and does not leave a third project mode open.

### 5. Standalone authoritative contract
- The daemon API description is published as one standalone document that is the single authoritative source of the daemon API contract and is reachable from client-facing project documentation.
- A third-party client author can implement a client from the published description alone, without reading engine code, because version handling, the operation catalogue, success and failure outcomes, live events, questions, interruption, project attribution and the lifecycle boundary are all described there.
- The description presents the contract as a stable interface and limits itself to stable contract behavior; it does not include volatile implementation details such as internal structure, local environment specifics or timings.
- The description is self-consistent: the protocol version rule, the operation catalogue, the success and failure outcomes, and the lifecycle boundary do not contradict one another or any recorded owner decision.
- Review by a reader who has not read engine code confirms the published description is sufficient to implement a client covering version handling, operations, results, failures, live events, questions, interruption, project attribution and the lifecycle boundary.
- Review confirms the description is standalone, reachable from client-facing project documentation, and identified as the single authoritative daemon API contract.
- Review confirms the description is self-consistent and contains no volatile implementation details such as internal structure, local environment specifics or timings.

## End-to-end Scope

—

## Scope Boundaries

- Define and publish the versioned daemon API contract as a stable, implementation-neutral surface for clients.
- Define the protocol version exchange and the compatibility and incompatibility behavior.
- Catalogue every client operation offered today, with its inputs, successful result and possible failures.
- Define one uniform successful outcome and one uniform failure outcome, with stable failure categories.
- Define the live event stream, agent questions and answers, and request interruption.
- Define explicit-project and no-project attribution for client operations.
- State explicitly that daemon start, stop and status are direct engine operations outside the API.
- Publish the contract as a standalone document that is judged by review.
- Implementing or changing daemon behavior to serve API operations, stream events, ask and answer questions or interrupt requests.
- Building the SDK, rewriting Forgel Code or creating the new Telegram bot.
- Removing the built-in Telegram bot from the engine.
- Changing existing operations, their output or current client behavior.
- Adding a web interface, another client surface or daemon lifecycle operations to the API.
- Adding automated verification of documentation text.

## Risks

- The contract may omit a client interaction offered today, forcing later clients back to the operation surface or output interpretation.
- The version compatibility rule may remain underspecified, allowing client and daemon versions to drift silently.
- The description may include volatile implementation details, contradicting the stable-interface rule.
- Because the contract is judged by review, an incomplete or contradictory description may be discovered late by later implementation tasks.
- Later implementation tasks may invent behavior not defined in this contract unless this description is treated as authoritative.

## Open Questions

- None.

## Assumptions

- The operation catalogue is based on the client interactions offered today and must cover them all without introducing new client features.
- The exact identity scheme for protocol versions is a contract detail chosen while writing the description; this specification fixes only that a version is established, one compatibility rule applies and mismatches are clearly reported.
- How a client reaches the daemon may be fixed by later implementation tasks, but the published description states enough for an independent implementation to establish a working relationship and establish the protocol version.
- Later tasks in the release implement serving the documented operations, the event stream, questions and interruption; this task does not change runtime behavior.
- The published contract is judged by review because correctness of documentation is established by reading it.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- docs/engine-behaviour.md
- README.md
- PLAN.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — Initial specification for the versioned daemon API contract and documentation task.
- 1.1.0 — Grouped requirements and acceptance into cohesive work packages and removed implementation detail from functional statements.
- 1.2.0 — Named the work packages and kept the grouping consistent.
