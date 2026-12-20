# Task Spec: Serve every client operation as a structured daemon API request

## Document Information

| Field | Value |
|-------|-------|
| Feature | Serve every client operation as a structured daemon API request |
| Project | — |
| Task | `20261218200154_serve-every-client-operation-as-a-struct` |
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

Today a client drives Forgel by running the engine's command surface in its own process and reading what it prints, so client operations are not a stable contract: whatever a client does depends on that surface and its output, and the work bypasses the daemon. Before a client library, a rewritten terminal client and a separate messaging bot can be built, every client-facing operation has to reach the running daemon as a structured request that the daemon itself executes and answers with a result or a defined error.

**Outcome:** Every client operation is submitted to the daemon as a named request with parameters, is executed inside the daemon's own loop, and is answered with a result correlated to that request or with a structured error carrying a defined outcome code. A request that finds no daemon running starts one first and is then served. Starting, stopping and checking the daemon remain direct operations of the owner, and all existing client-visible behaviour is preserved. The documented contract describes this served operation surface, and the declared end-to-end scenario covering the daemon operation surface exercises this behaviour against the real daemon.

## Product Intent

Forgel exposes one stable, documented daemon interface as the single surface every client builds on; clients stop depending on the engine's command surface and its text output and instead receive structured results and errors, streaming, questions and interruption, while the daemon's own start, stop and status stay direct operations of the owner.

## User Experience

The owner starts, stops and checks the daemon directly. Client operations behave as before — free-text messages, state views, task actions, project selection, questions and answers, streamed progress, interruption — but the work is done by the running daemon, and a request made with no daemon running is answered after one has been started for it. A client author reads the contract document and implements a client from it alone.

## Roadmap

—

## Goals

- Every client operation is a named request served inside the daemon's own loop.
- Results are correlated to their requests and failures are defined outcome codes.
- A missing daemon is started for the request, while start, stop and status stay direct operations of the owner.
- An interruption reaches a request while it is still running, at its next safe boundary, rather than waiting behind it.
- Existing client-visible behaviour is preserved.
- The documented contract covers the whole served operation surface.
- The real daemon run covering the operation surface demonstrates the served requests, the outcome codes and the automatic start of a missing daemon.

## Non-Goals

- A separate client library, the rewrite of the terminal client onto it, and a replacement messaging bot in its own project (later releases).
- Removal of the built-in messaging integration and its configuration, secrets, health reporting and documentation (separate task).
- A web interface or any new client surface.
- New client features beyond the behaviour clients have today.
- Turning the daemon's own start, stop and status into served requests.
- Changes to the release, planning or review process.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | A separate documented daemon interface layer is created from the current client-engine interaction, covering operations, results, errors, a real-time event stream, user questions and answers, request interruption and protocol versioning. | D-111, docs/program/decisions.md |
| — | The daemon's own life cycle (start, stop, status) stays a direct operation of the owner; all client operations work through the daemon interface. | D-112, docs/program/decisions.md |
| — | All commands that currently go through the command-line interface must live in one thread inside the daemon: all direct processing happens inside the daemon's main loop, and the command interface only forwards the call to it. | D-109, docs/program/decisions.md |
| — | All user-message handlers live inside the daemon and are picked up in the daemon's main loop. | D-107, docs/program/decisions.md |
| — | Forwarded commands always run inside the daemon's loop, a missing daemon is started first, and starting, stopping and reporting on the daemon process remain direct operations of the owner. | Recorded owner answer to question q-8399274988fb, quoted in the release plan notes |
| — | The single free-text entry point and an optional single structured object as a command's closing answer stay; the active project is an engine-side session with the default key 'local'. | D-007, docs/program/decisions.md |
| — | Checks that read documentation text are forbidden; correctness of documentation is judged by reading it. | D-023, docs/program/decisions.md |

## Functional Requirements

- **FR-1**: Each client operation the engine offers today is submitted to the daemon as a named request carrying its parameters, and the work is performed inside the daemon's own loop rather than in the calling process.
- **FR-2**: Every answer carries the identity of the request it answers, so a client can match each result to its request while several requests are outstanding at once.
- **FR-3**: Client operations submitted to the daemon are served one at a time inside the daemon's single loop, in the order they arrive, with one exception: an interruption naming a request that is still running is admitted while that request runs and takes effect at that request's next safe boundary, instead of being queued behind it until it has finished; no client operation is ever executed outside the daemon's loop.
- **FR-4**: A client's own process only submits the request and presents the answer; it performs none of the work itself.
- **FR-5**: Every request ends with either a successful result or a structured error the client can act on without parsing free text.
- **FR-6**: A structured error carries a stable outcome code that distinguishes at least: an operation the daemon does not offer, invalid or missing parameters, an unknown target such as a project, session, task or release, an incompatible protocol version, and a failure while performing the work.
- **FR-7**: An error carries a readable message in addition to the outcome code, and the message never replaces the code.
- **FR-8**: A request rejected for an unoffered operation, invalid parameters, an unknown target or an incompatible protocol version changes no state.
- **FR-9**: The same structured outcome reaches every client regardless of which client sent the request.
- **FR-10**: Starting, stopping and checking the status of the daemon remain direct operations of the owner that work when no daemon is running, and they are not served as requests.
- **FR-11**: A client request that finds no running daemon causes one to be started first, after which the request is served by that daemon and answered.
- **FR-12**: When the daemon cannot be started, the client receives a structured error naming the cause instead of waiting or receiving unexplained text.
- **FR-13**: A client waiting for an answer when the daemon stops receives a structured error rather than waiting indefinitely.
- **FR-14**: Every operation a client can perform today keeps the same user-visible behaviour when served by the daemon: the free-text request, views of project, task and release state, task actions, project selection, session history, pause and resume, answering agent questions, streamed progress, and interruption of an in-flight request.
- **FR-15**: Human-readable answers remain available to callers that ask for text, alongside the structured answers.
- **FR-16**: An in-flight request can still be interrupted while it is running: the interruption is admitted during that request's work, takes effect at its next safe boundary, and the client observes that the request stopped.
- **FR-17**: The documented daemon interface contract describes every served operation with its parameters, its results and its outcome codes, the protocol version rule, the real-time event stream, user questions and answers, and interruption, so a client author can implement a client from the document alone.
- **FR-18**: The contract document states that the daemon's own start, stop and status are direct operations of the owner and that every client operation is served through the daemon.

## User Stories

- As a client author, I want every client operation to be a named request to the daemon with a correlated result or a defined error code, so that I can build a client without reading engine code.
- As the owner, I want my existing client operations to behave exactly as before while the daemon does the work, so that nothing regresses.
- As the owner, I want a request made with no daemon running to be answered after a daemon is started for it, while I still start, stop and check the daemon directly.
- As a client, I want a clear structured error when an operation is unknown, parameters are wrong, a target is missing, or the daemon speaks an incompatible protocol version, so that I can react instead of parsing text.
- As a client, I want an interruption to reach a request while it is still running, so that I can stop long work instead of waiting for it to finish first.

## Acceptance Criteria

- **AC-1**: Against a running daemon, a client's free-text request is answered by that daemon and the answer matches the request; observation shows the daemon, not the caller, performed the work.
- **AC-2**: Two clients with requests outstanding at the same time each receive the answer to their own request, and observation shows their requests served one after the other inside the daemon's loop, while an interruption naming a request that is still running is honoured at that request's next safe boundary instead of after it has finished.
- **AC-3**: A request naming an operation the daemon does not offer returns the unknown-operation outcome code and performs no work.
- **AC-4**: A request with missing or invalid parameters returns the invalid-parameters outcome code and leaves the stored state unchanged.
- **AC-5**: A request naming a project, session, task or release that does not exist returns the unknown-target outcome code.
- **AC-6**: A request carrying an unsupported protocol version returns the version-mismatch outcome code with a message stating that the client and the daemon versions are incompatible.
- **AC-7**: Every structured error carries both its outcome code and a readable message, and an operation that fails while performing the work returns the failure outcome code.
- **AC-8**: Starting, stopping and checking the status of the daemon succeed as direct operations of the owner while no daemon is running.
- **AC-9**: With no daemon running, a client's next operation is accepted, a daemon is started for it, and the request is served and answered by that daemon, as exercised by the declared end-to-end scenario covering the daemon operation surface.
- **AC-10**: When the daemon cannot be started, the client is answered with a structured error naming the cause.
- **AC-11**: A client waiting for an answer when the daemon stops is answered with a structured error instead of hanging.
- **AC-12**: Every operation offered today produces the same user-visible answer through the daemon as before, across the free-text request, state views, task actions, project selection, session history, pause and resume, agent questions and streamed progress.
- **AC-13**: A caller asking for text still receives the same human-readable answer it received before the change.
- **AC-14**: An in-flight request interrupted by the client while it is running stops at its next safe boundary, the client is told that it stopped, and the stored state reflects the interruption exactly as it did before.
- **AC-15**: A reviewer reading the contract document confirms it states every served operation, its parameters, its results and its outcome codes, the protocol version rule, the event stream, questions and answers, and interruption.
- **AC-16**: The contract document states that the daemon's own start, stop and status are direct operations of the owner and that every client operation is served through the daemon.

## Work Packages

### 1. Client requests served inside the daemon
- Each client operation the engine offers today is submitted to the daemon as a named request carrying its parameters, and the work is performed inside the daemon's own loop rather than in the calling process.
- Every answer carries the identity of the request it answers, so a client can match each result to its request while several requests are outstanding at once.
- Client operations submitted to the daemon are served one at a time inside the daemon's single loop, in the order they arrive, with one exception: an interruption naming a request that is still running is admitted while that request runs and takes effect at that request's next safe boundary, instead of being queued behind it until it has finished; no client operation is ever executed outside the daemon's loop.
- A client's own process only submits the request and presents the answer; it performs none of the work itself.
- Against a running daemon, a client's free-text request is answered by that daemon and the answer matches the request; observation shows the daemon, not the caller, performed the work.
- Two clients with requests outstanding at the same time each receive the answer to their own request, and observation shows their requests served one after the other inside the daemon's loop, while an interruption naming a request that is still running is honoured at that request's next safe boundary instead of after it has finished.

### 2. Defined outcome codes for every request
- Every request ends with either a successful result or a structured error the client can act on without parsing free text.
- A structured error carries a stable outcome code that distinguishes at least: an operation the daemon does not offer, invalid or missing parameters, an unknown target such as a project, session, task or release, an incompatible protocol version, and a failure while performing the work.
- The same structured outcome reaches every client regardless of which client sent the request.
- A request naming an operation the daemon does not offer returns the unknown-operation outcome code and performs no work.
- A request with missing or invalid parameters returns the invalid-parameters outcome code and leaves the stored state unchanged.
- A request naming a project, session, task or release that does not exist returns the unknown-target outcome code.
- A request carrying an unsupported protocol version returns the version-mismatch outcome code with a message stating that the client and the daemon versions are incompatible.

### 3. Readable failures that change nothing
- An error carries a readable message in addition to the outcome code, and the message never replaces the code.
- A request rejected for an unoffered operation, invalid parameters, an unknown target or an incompatible protocol version changes no state.
- Every structured error carries both its outcome code and a readable message, and an operation that fails while performing the work returns the failure outcome code.

### 4. Daemon life cycle and automatic start
- Starting, stopping and checking the status of the daemon remain direct operations of the owner that work when no daemon is running, and they are not served as requests.
- A client request that finds no running daemon causes one to be started first, after which the request is served by that daemon and answered.
- When the daemon cannot be started, the client receives a structured error naming the cause instead of waiting or receiving unexplained text.
- A client waiting for an answer when the daemon stops receives a structured error rather than waiting indefinitely.
- Starting, stopping and checking the status of the daemon succeed as direct operations of the owner while no daemon is running.
- With no daemon running, a client's next operation is accepted, a daemon is started for it, and the request is served and answered by that daemon, as exercised by the declared end-to-end scenario covering the daemon operation surface.
- When the daemon cannot be started, the client is answered with a structured error naming the cause.
- A client waiting for an answer when the daemon stops is answered with a structured error instead of hanging.

### 5. Preserved client-visible behaviour and interruption
- Every operation a client can perform today keeps the same user-visible behaviour when served by the daemon: the free-text request, views of project, task and release state, task actions, project selection, session history, pause and resume, answering agent questions, streamed progress, and interruption of an in-flight request.
- Human-readable answers remain available to callers that ask for text, alongside the structured answers.
- An in-flight request can still be interrupted while it is running: the interruption is admitted during that request's work, takes effect at its next safe boundary, and the client observes that the request stopped.
- Every operation offered today produces the same user-visible answer through the daemon as before, across the free-text request, state views, task actions, project selection, session history, pause and resume, agent questions and streamed progress.
- A caller asking for text still receives the same human-readable answer it received before the change.
- An in-flight request interrupted by the client while it is running stops at its next safe boundary, the client is told that it stopped, and the stored state reflects the interruption exactly as it did before.

### 6. Documented served contract
- The documented daemon interface contract describes every served operation with its parameters, its results and its outcome codes, the protocol version rule, the real-time event stream, user questions and answers, and interruption, so a client author can implement a client from the document alone.
- The contract document states that the daemon's own start, stop and status are direct operations of the owner and that every client operation is served through the daemon.
- A reviewer reading the contract document confirms it states every served operation, its parameters, its results and its outcome codes, the protocol version rule, the event stream, questions and answers, and interruption.
- The contract document states that the daemon's own start, stop and status are direct operations of the owner and that every client operation is served through the daemon.

## End-to-end Scope

—

## Scope Boundaries

- Every client operation offered today is served by the daemon as a named request with parameters.
- The daemon serves requests inside its own loop and correlates each answer with the request it answers.
- Structured results and structured errors with stable outcome codes for every request.
- Starting a daemon automatically when a request finds none running.
- Daemon start, stop and status stay direct operations of the owner.
- Preservation of all existing client-visible behaviour and of the human-readable answer form.
- Interruption of a running request is admitted while that request is still in flight and takes effect at its next safe boundary.
- Documentation of the served operation surface in the daemon interface contract.
- The declared end-to-end scenario that exercises the daemon operation surface covers the served operations, the outcome codes and the automatic start of a missing daemon.
- A separate client library, the rewrite of the terminal client onto it, and a replacement messaging bot in its own project (later releases).
- Removal of the built-in messaging integration and its configuration, secrets, health reporting and documentation (separate task).
- A web interface or any new client surface.
- New client features beyond the behaviour clients have today.
- Turning the daemon's own start, stop and status into served requests.
- Changes to the release, planning or review process.

## Risks

- Serving every operation inside the daemon's single loop can block background work while a long client operation runs; responsiveness of the loop and of the clients must both hold, while the interruption admission must still reach a running request at its safe boundary.
- Correlation must hold when several clients have requests outstanding; weak correlation breaks the contract later clients depend on.
- Automatic start can conflict with situations that expect no daemon running, and can start a daemon where a start failure should be reported.
- Stopping the daemon while clients wait can leave them hanging unless every waiting client is answered with a structured error.
- The existing terminal client keeps driving the engine the old way and reading its text output until it is rewritten, so changing what that surface produces can break the current client.
- Another concurrent line of work also touches daemon start and status behaviour, so overlapping changes can conflict.
- The contract document can drift from the served behaviour; since documentation is judged by review, the review must compare the document with the served operations.
- The declared end-to-end scenario that exercises the daemon operation surface must stay deterministic and reset its state between scenarios, so a missing-daemon start exercised there never makes its outcome depend on the order scenarios run in.

## Open Questions

- None.

## Assumptions

- The versioned daemon contract document produced by the preceding contract task exists; this task adds the served operation set, its results and its outcome codes to it.
- The client operation set is the one offered today: the free-text entry, state views, task actions, project selection, session history, pause and resume, agent questions and answers, streamed progress and interruption.
- Protocol compatibility is checked when a client and the daemon begin talking, so an incompatible pair is told apart before any work is attempted.
- The exchange between client and daemon happens on the same machine; how it is carried is left to the developer, because the requirements concern behaviour, not the mechanism.
- A request that runs without completing is interruptible at its safe boundaries, so admission of an interruption while it runs has an observable effect before that request ends.
- The declared end-to-end scenario that covers the daemon operation surface is the one this change affects and is the observation behind the served-operation, outcome-code, missing-daemon-starting and in-flight-interruption claims; the full declared end-to-end set belongs to the release audit.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification of the task that serves every client operation as a structured daemon request.
- 1.1.0 — grouped requirements and acceptance into cohesive work packages, removed implementation detail and any test command from the specification.
- 1.2.0 — gave every work package its title.
- 1.3.0 — removed the contradiction between the missing-daemon acceptance claim and the declared end-to-end scope: the task declares the real daemon operation-surface scenario it affects, and the missing-daemon, served-operation and outcome-code acceptance criteria name that declared end-to-end scenario as the observation.
- 1.4.0 — regrouped requirements and acceptance into six cohesive work packages of at most four acceptance criteria each, every index appearing exactly once; restated the mechanism-neutral wording so no implementation detail remains in risks, assumptions or constraints.
- 1.5.0 — narrowed the sequential-service statement and its acceptance criterion so an interruption naming a still-running request is admitted while that request runs and takes effect at its next safe boundary instead of being queued behind it, removing the contradiction with the interruption task while keeping the guarantee that no operation executes outside the daemon's loop.
- 1.6.0 — restored the explicit grouping into cohesive work packages with integer indices, every requirement and acceptance criterion appearing exactly once and no package covering more than four acceptance criteria.
