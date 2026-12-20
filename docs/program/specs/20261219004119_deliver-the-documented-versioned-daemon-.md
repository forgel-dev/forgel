# Task Spec: Deliver the documented versioned daemon API contract and serve every client operation through it

## Document Information

| Field | Value |
|-------|-------|
| Feature | Deliver the documented versioned daemon API contract and serve every client operation through it |
| Project | — |
| Task | `20261219004119_deliver-the-documented-versioned-daemon-` |
| Plan | `20261218232316_daemon-api-contract-in-the-engine-and-re` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-20T05:13:28+00:00 |
| Source | Plan `20261218232316_daemon-api-contract-in-the-engine-and-re` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Client operations against the Forgel daemon have no documented, versioned contract: clients know the daemon only through the engine's command surface and its text output, so a third-party client cannot be built without reading engine code, and a protocol mismatch has no clear surface. This task delivers the documented, versioned daemon API contract in the engine and serves every client operation as a structured request through it, while client-visible behaviour stays as it is: the daemon's own start, stop and status remain direct command-line operations, and a client operation invoked while no daemon is running starts one and completes through it.

**Outcome:** A standalone, versioned API contract document exists from which a third-party client author can implement a client without reading engine code; the contract defines the complete, deterministic, stable rule for locating the daemon endpoint in every case; every client operation is served by the daemon as a structured request returning a structured result or a structured error; already-existing capabilities that clients rely on keep their behaviour unchanged while their request and response shaping moves to the contract; the declared end-to-end run for the daemon surface and the repository tests pass, and the contract document is accepted by review.

## Product Intent

Forgel should expose one stable, documented daemon API as the single surface every client builds on — Forgel Code, the future SDK and the future Telegram bot. Clients stop depending on the engine's command surface and its text output and instead speak a versioned protocol, while the engine keeps its daemon and its own life-cycle operations.

## User Experience

The owner starts, stops and checks the daemon with direct command-line operations as before, while every client operation — sending a message, reading task, project and release state, answering agent questions, interrupting work already under way, and any other operation current clients rely on — reaches the daemon as a structured request and returns a structured result or a structured error. If the owner invokes a client operation while no daemon is running, a daemon is started and the operation completes through it. A client naming an incompatible protocol version is told clearly that the versions are incompatible. Someone who reads only the published contract can implement a client that connects and works.

## Roadmap

—

## Goals

- The engine exposes one documented, versioned daemon API contract from which a third-party client author can implement a client without reading engine code.
- The contract defines the complete, deterministic, stable rule for locating the daemon endpoint in every case, in environment-neutral terms.
- Every client operation is served as a structured request through the daemon, returning a structured result or a structured error.
- The daemon's own start, stop and status remain direct command-line operations; a client operation invoked while no daemon is running starts one and completes through it; protocol version incompatibility is reported clearly.
- The behaviour of every operation, including already-existing question-and-answer and interruption capabilities, is unchanged.

## Non-Goals

- Delivering a new real-time event-stream feature: streaming live progress and replies is a separate task of this release; this task only documents the stream's place in the contract and keeps any already-existing event emission working.
- Delivering a new user question-and-answer feature: asking questions, option selection, multi-select and free text are a separate task of this release. Preserving the already-existing question-and-answer loop and its decision input unchanged, with only the shaping of requests and responses moving to the structured contract, is in scope and is not excluded by this non-goal.
- Delivering a new in-flight interruption feature: interrupting a running request is a separate task of this release. Preserving the already-existing step-level interruption behaviour unchanged, with only the shaping of requests and responses moving to the structured contract, is in scope and is not excluded by this non-goal.
- Delivering the SDK, rewriting Forgel Code on it, the new Telegram bot, or removing the built-in Telegram bot — each belongs to other releases or other tasks.
- The daemon's own start, stop and status ceasing to be direct command-line operations.
- Changing any client-visible behaviour the owner observes today.
- A web interface or any further client surface.
- Changes to the release, planning or review process.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-110 / D-116: The built-in Telegram bot in the engine is legacy and must be removed; it is replaced by a new bot living in its own separate repository. | User decision log, current request item 1 |
| — | D-117 / D-111: A separate documented daemon API layer is created from the current client–engine interaction implementation, covering operations, results, errors, a real-time event stream (streaming), user questions and answers, request interruption and protocol versioning. | User decision log, current request item 2 |
| — | D-112: The daemon's own life cycle (start, stop, status) stays a direct command-line operation; all client operations work through the daemon API. | User decision log, current request item 2 |
| — | D-118: The machine-readable parameterised CLI commands are no longer the client's entry point: client operations go through the daemon API and the SDK, and the CLI is left with the daemon's life-cycle operations. | User decision log, superseding the earlier client entry-point decision |
| — | D-113: An SDK for the daemon API is delivered in a separate new repository of the project. | User decision log, current request item 3 |
| — | D-114: Forgel Code is rewritten to use the SDK instead of calling the command line directly and parsing output, keeping its current behaviour: messages, reply streaming, questions and answers, interruption, project handling and all other client capabilities; it stays in its existing repository. | User decision log, current request item 4 |
| — | D-115: A new Telegram bot is delivered in a separate new repository of the project: a simple Python process started explicitly, polling the Telegram API and talking to the daemon through the SDK, forwarding user messages and commands and streaming the reply back to Telegram; the old built-in bot is removed. | User decision log, current request item 5 |
| — | D-120: User messages and all CLI commands are processed inside the daemon's single main loop; the CLI only forwards the call; a user message preempts background work after one completed step for any agent, and the chat agent decides where to route the request. | User decision log, earlier owner message on moving user-message handling and CLI command processing into the daemon |
| — | D-121: The engine may be changed in this work if that is required to achieve the goal. | User decision log, earlier owner message allowing engine changes |
| — | D-122: e2e rules are binding: every scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | User decision log, earlier owner message introducing the binding e2e rules |
| — | D-123: Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | User decision log, earlier owner messages on the rule prohibiting documentation tests |

## Functional Requirements

- **FR-1**: Contract document: one versioned documented daemon API contract exists and defines the operations a client can invoke, the result each returns, the errors a client can receive, the place of user questions and answers and of interruption of work in flight in the contract, and protocol versioning.
- **FR-2**: Contract document: the document is standalone — a client author can implement a client from it alone, without reading engine code — and it states the stable contract and behaviour only, with no volatile implementation or environment detail.
- **FR-3**: Daemon endpoint rule: the contract states the complete, deterministic and stable rule by which a client locates the daemon endpoint in every case, including the alternate endpoint used when the standard location is not directly usable, in environment-neutral terms with no platform-specific path, length or limit detail.
- **FR-4**: Daemon endpoint rule: following that documented rule alone, a client connects to a running daemon in every supported configuration, and the daemon's actual endpoint behaviour matches the documented rule everywhere the endpoint is offered.
- **FR-5**: Structured service: every client operation reachable today is served by the running daemon as a structured request that returns either a structured result or a structured error describing why the request failed.
- **FR-6**: Structured service: the set of operations covers the interactions current clients have with the engine, so no client capability is lost, and the client-visible outcome of each operation is unchanged.
- **FR-7**: Life-cycle and version rules: starting, stopping and checking the daemon status remain direct command-line operations of the engine, while every client operation goes through the daemon.
- **FR-8**: Life-cycle and version rules: when a client operation is invoked and no daemon is running, a daemon is started and the operation completes through it.
- **FR-9**: Life-cycle and version rules: when a client and the daemon name incompatible protocol versions, the client is told clearly that the versions are incompatible instead of failing obscurely.
- **FR-10**: Unchanged already-existing capabilities: capabilities that already exist and that clients rely on keep their current behaviour unchanged and are served through the structured contract — the question-and-answer loop and its decision input for proposed changes, session and project state, reading tasks, projects and releases, cancelling work as it exists today, and the boundary at which a user message is taken up.
- **FR-11**: Unchanged already-existing capabilities: preserving those capabilities means no behavioural change — only the shaping of requests and responses moves to the structured contract; no existing capability is removed, weakened or re-split, and no new streaming, question-and-answer or interruption feature is delivered.

## User Stories

- As a third-party client author, I want a standalone documented daemon API contract so that I can build a client without reading engine code.
- As the owner, I want the daemon's start, stop and status to remain direct command-line operations while every client operation goes through the documented API, so that clients share one stable surface.
- As the owner, I want an already-existing capability such as answering an agent's question or interrupting in-flight work to keep working exactly as before through the new contract, so that nothing I rely on is lost.
- As a client, I want to be told clearly when my protocol version is incompatible with the daemon's, so that a mismatch does not fail obscurely.
- As a client, I want to connect to the daemon using only the documented rule for locating it, including when the standard location is not directly usable, so that the contract is sufficient in every supported case.

## Acceptance Criteria

- **AC-1**: Review of the contract document confirms that operations, results, errors, the place of questions and answers and of interruption, and protocol versioning are defined, and that a client can be implemented from the document alone.
- **AC-2**: Review of the contract document confirms it states the stable contract and behaviour only and carries no volatile implementation or environment detail.
- **AC-3**: Review of the contract document confirms it states the exact rule for locating the daemon endpoint for the standard case and for the alternate case in stable, environment-neutral terms, with no platform-specific path, length or limit detail.
- **AC-4**: In the running product a client that follows only the documented endpoint rule connects to a running daemon in each supported configuration, and the daemon's endpoint behaviour matches the documented rule; observed in the declared end-to-end run for the daemon surface and the repository tests.
- **AC-5**: In the running product each operation current clients rely on reaches the daemon as a structured request and returns a structured result, and a failing request returns a structured error that identifies the failure; observed in the declared end-to-end run for the daemon surface.
- **AC-6**: The repository tests confirm that the operations current clients rely on remain available with unchanged client-visible results.
- **AC-7**: In the running product starting, stopping and checking the daemon status are direct command-line operations, while every client operation in the contract is performed through the daemon; observed in the declared end-to-end run for the daemon surface.
- **AC-8**: In the running product a client operation invoked while no daemon is running results in a daemon being started and the operation completing through it; observed in the declared end-to-end run for the daemon surface.
- **AC-9**: In the running product a client naming an incompatible protocol version receives a clear report that the versions are incompatible; observed in the declared end-to-end run for the daemon surface.
- **AC-10**: The repository tests for the already-existing question-and-answer decision input and for the boundary at which a user message is taken up pass without weakening.
- **AC-11**: The declared end-to-end run for the daemon surface and the repository tests show the same observable outcomes for the already-existing capabilities through the structured contract as before the change.

## Work Packages

### 1. Contract document
- Contract document: one versioned documented daemon API contract exists and defines the operations a client can invoke, the result each returns, the errors a client can receive, the place of user questions and answers and of interruption of work in flight in the contract, and protocol versioning.
- Contract document: the document is standalone — a client author can implement a client from it alone, without reading engine code — and it states the stable contract and behaviour only, with no volatile implementation or environment detail.
- Review of the contract document confirms that operations, results, errors, the place of questions and answers and of interruption, and protocol versioning are defined, and that a client can be implemented from the document alone.
- Review of the contract document confirms it states the stable contract and behaviour only and carries no volatile implementation or environment detail.

### 2. Daemon endpoint rule
- Daemon endpoint rule: the contract states the complete, deterministic and stable rule by which a client locates the daemon endpoint in every case, including the alternate endpoint used when the standard location is not directly usable, in environment-neutral terms with no platform-specific path, length or limit detail.
- Daemon endpoint rule: following that documented rule alone, a client connects to a running daemon in every supported configuration, and the daemon's actual endpoint behaviour matches the documented rule everywhere the endpoint is offered.
- Review of the contract document confirms it states the exact rule for locating the daemon endpoint for the standard case and for the alternate case in stable, environment-neutral terms, with no platform-specific path, length or limit detail.
- In the running product a client that follows only the documented endpoint rule connects to a running daemon in each supported configuration, and the daemon's endpoint behaviour matches the documented rule; observed in the declared end-to-end run for the daemon surface and the repository tests.

### 3. Structured service of every client operation
- Structured service: every client operation reachable today is served by the running daemon as a structured request that returns either a structured result or a structured error describing why the request failed.
- Structured service: the set of operations covers the interactions current clients have with the engine, so no client capability is lost, and the client-visible outcome of each operation is unchanged.
- In the running product each operation current clients rely on reaches the daemon as a structured request and returns a structured result, and a failing request returns a structured error that identifies the failure; observed in the declared end-to-end run for the daemon surface.
- The repository tests confirm that the operations current clients rely on remain available with unchanged client-visible results.

### 4. Life-cycle, auto-start and version reporting
- Life-cycle and version rules: starting, stopping and checking the daemon status remain direct command-line operations of the engine, while every client operation goes through the daemon.
- Life-cycle and version rules: when a client operation is invoked and no daemon is running, a daemon is started and the operation completes through it.
- Life-cycle and version rules: when a client and the daemon name incompatible protocol versions, the client is told clearly that the versions are incompatible instead of failing obscurely.
- In the running product starting, stopping and checking the daemon status are direct command-line operations, while every client operation in the contract is performed through the daemon; observed in the declared end-to-end run for the daemon surface.
- In the running product a client operation invoked while no daemon is running results in a daemon being started and the operation completing through it; observed in the declared end-to-end run for the daemon surface.
- In the running product a client naming an incompatible protocol version receives a clear report that the versions are incompatible; observed in the declared end-to-end run for the daemon surface.

### 5. Unchanged already-existing capabilities
- Unchanged already-existing capabilities: capabilities that already exist and that clients rely on keep their current behaviour unchanged and are served through the structured contract — the question-and-answer loop and its decision input for proposed changes, session and project state, reading tasks, projects and releases, cancelling work as it exists today, and the boundary at which a user message is taken up.
- Unchanged already-existing capabilities: preserving those capabilities means no behavioural change — only the shaping of requests and responses moves to the structured contract; no existing capability is removed, weakened or re-split, and no new streaming, question-and-answer or interruption feature is delivered.
- The repository tests for the already-existing question-and-answer decision input and for the boundary at which a user message is taken up pass without weakening.
- The declared end-to-end run for the daemon surface and the repository tests show the same observable outcomes for the already-existing capabilities through the structured contract as before the change.

## End-to-end Scope

—

## Scope Boundaries

- One versioned, documented daemon API contract covering the operations a client can invoke, the result each returns, the errors a client can receive, the place of user questions and answers and of interruption of work in flight in the contract, and protocol versioning.
- A single, complete, deterministic and stable documented rule by which a client locates the daemon endpoint in every case, including the alternate endpoint used when the standard location is not directly usable, stated in environment-neutral terms so a client connects from the contract alone.
- Serving every client operation as a structured request through the daemon, returning a structured result or a structured error.
- Preserving unchanged the behaviour of capabilities that already exist and that clients rely on, including the question-and-answer loop and its decision input for proposed changes and the boundary at which a user message is taken up; only the shaping of requests and responses moves to the structured contract.
- Preserving the daemon's own start, stop and status as direct command-line operations.
- Starting a daemon when a client operation is invoked and no daemon is running, so the operation completes through it.
- Reporting a protocol version incompatibility clearly to the client.
- A standalone contract document from which a third-party client author can implement a client without reading engine code.
- Delivering a new real-time event-stream feature: streaming live progress and replies is a separate task of this release; this task only documents the stream's place in the contract and keeps any already-existing event emission working.
- Delivering a new user question-and-answer feature: asking questions, option selection, multi-select and free text are a separate task of this release. Preserving the already-existing question-and-answer loop and its decision input unchanged, with only the shaping of requests and responses moving to the structured contract, is in scope and is not excluded by this non-goal.
- Delivering a new in-flight interruption feature: interrupting a running request is a separate task of this release. Preserving the already-existing step-level interruption behaviour unchanged, with only the shaping of requests and responses moving to the structured contract, is in scope and is not excluded by this non-goal.
- Delivering the SDK, rewriting Forgel Code on it, the new Telegram bot, or removing the built-in Telegram bot — each belongs to other releases or other tasks.
- The daemon's own start, stop and status ceasing to be direct command-line operations.
- Changing any client-visible behaviour the owner observes today.
- A web interface or any further client surface.
- Changes to the release, planning or review process.

## Risks

- The contract can fall short of an operation a current client relies on, forcing clients back onto the earlier command surface; the contract must be checked against every existing client capability.
- An incomplete endpoint rule leaves a third-party client unable to connect in the alternate case; the rule must be complete, deterministic and stated in environment-neutral terms.
- Moving already-existing question-and-answer and interruption capabilities into the structured contract can silently alter their behaviour if the change goes beyond the shaping of requests and responses; those paths must stay behaviourally identical.
- A contract document that drifts from the daemon's actual behaviour is caught only by review, because documentation is judged by reading it.
- Separate tasks of the same release deliver the event stream, the question-and-answer flow and in-flight interruption after this task; their requirements may change the contract envelope, so the contract must be shaped so those tasks extend it rather than redefine it.
- Reading the non-goals as excluding all question-and-answer or interruption work would wrongly remove the preservation of already-existing behaviour from scope; the non-goals state explicitly that preserving those capabilities is in scope.

## Open Questions

- None.

## Assumptions

- The daemon is exposed over the local machine so a client process on the same machine reaches it; the transport is left to the developer.
- The contract document is published in the engine repository as the single documented contract and is judged by review of its text.
- An alternate daemon endpoint location exists for the case where the standard location is not directly usable; the contract must define both cases precisely in stable terms rather than describing them loosely.
- Preserving an already-existing capability through the contract means no behavioural change to that capability; only the shaping of the request and its response moves to the structured contract.
- The stream, the question-and-answer flow and in-flight interruption delivered as separate tasks of this release extend this contract rather than replace it, so this task fixes the operation, result, error and version envelope those tasks extend.
- Binding owner decisions recorded for this release, including the life-cycle rule, the end-to-end rules and the prohibition of automated checks that read documentation, stay in force and are not re-opened here.

## Related Documents

- docs/daemon-api.md
- docs/prompts.md
- AGENTS.md
- FORGEL.md
- PLAN.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification for the documented versioned daemon API contract and structured service of every client operation.
- 1.1.0 — rewritten to fix the first review defect: the Non-Goals now explicitly keep preserving already-existing question-and-answer and step-level interruption capabilities in scope (only their request and response shaping moves to the contract), while delivering new stream, question-and-answer and interruption features stays excluded; the contract must state the complete, deterministic, stable endpoint-location rule in environment-neutral terms so a client connects from the document alone.
- 1.2.0 — requirements and acceptance grouped into cohesive work packages of at most four acceptance criteria each, with integer indices; commands and implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions; the contract document and its correctness are verified by review of the text only.
- 1.3.0 — every work package now carries an explicit title.
