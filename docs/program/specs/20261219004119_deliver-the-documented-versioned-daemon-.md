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
| Created | 2026-12-19T00:41:19+00:00 |
| Source | Plan `20261218232316_daemon-api-contract-in-the-engine-and-re` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Clients currently depend on the engine command surface and on text output they must interpret, and there is no single documented, versioned daemon contract for client operations. Adding or changing clients therefore risks divergence, ambiguous failures and differing behaviour between clients.

**Outcome:** The engine exposes one documented, versioned daemon contract for client operations, covering operations, structured successful results, structured error results and compatibility versioning. Every base client operation is served as a structured request through the daemon while existing client-visible behaviour is preserved. The daemon's own start, stop and status remain direct engine operations, and a client operation invoked while no daemon is running starts one first and completes through it.

## Product Intent

Forgel should expose one stable, documented daemon contract as the single surface every client builds on, while the daemon and its own life-cycle operations remain in the engine.

## User Experience

The owner starts, stops and checks the daemon directly and can perform any client operation even when no daemon is running: the daemon starts and the operation completes through it. Existing client users keep the same visible behaviour for messages, replies, existing progress updates, projects, sessions, tasks and releases. A client developer can implement a client from the documented contract alone, and a client using an incompatible version is told clearly that the versions do not match.

## Roadmap

—

## Goals

- Provide one documented, versioned daemon contract for base client operations, results, errors and compatibility versioning.
- Serve every base client operation as a structured daemon request while preserving current client-visible behaviour.
- Keep the daemon's start, stop and status as direct engine operations.
- Make a client operation start a daemon when none is running and complete through it.
- Report incompatible versions clearly to the client.

## Non-Goals

- Delivering the dedicated real-time event stream, user question-and-answer flow or in-flight interruption as part of this task; those are separate tasks of the same release.
- Removing the legacy built-in Telegram bot; that is handled by another task.
- Delivering an SDK, rewriting Forgel Code or creating a new Telegram bot.
- Changing release, planning, review or audit process behaviour.
- Adding a web interface or any new user surface.
- Introducing new client features beyond serving existing base client operations through the documented contract.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-111: A separate documented daemon contract layer is created from the current client–engine interaction implementation, covering operations, results, errors, a real-time event stream, user questions and answers, request interruption and versioning. | Current request, item 2; user decision log. |
| — | D-112: The daemon's own life cycle (start, stop, status) stays a direct engine operation; all client operations work through the daemon contract. | Current request, item 2; user decision log. |
| — | D-117: A separate documented daemon contract layer is created from the current client–engine interaction implementation, covering operations, results, errors, a real-time event stream, user questions and answers, request interruption and versioning. | Current request; user decision log. |
| — | D-118: The machine-readable parameterised command surface is no longer the client's entry point: client operations go through the daemon contract, and the command surface is left with the daemon's life-cycle operations. | Current request, items 2 and 4; user decision log. |
| — | D-120: User messages and all client operations are processed inside the daemon; a user message preempts background work after one completed step for any agent, and the chat agent decides where to route the request. | Earlier owner message; user decision log. |
| — | D-121: The engine may be changed in this work if that is required to achieve the goal. | Earlier owner message; user decision log. |
| — | D-122: End-to-end rules are binding: every scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | Earlier owner message; user decision log. |
| — | D-123: Automated checks that read documentation files are forbidden; documentation correctness is established by review of the text. | Earlier owner messages; user decision log. |

## Functional Requirements

- **FR-1**: The daemon exposes one documented, versioned contract for client operations that defines the invokable operations, the structured result each successful operation returns, the structured result each failed operation returns, and the compatibility version.
- **FR-2**: The contract covers every base client operation current clients rely on, so no existing client capability is lost.
- **FR-3**: The contract is a standalone document from which a third-party client author can implement a client without reading engine code; it describes the stable contract only, and its correctness is established by review.
- **FR-4**: Version compatibility is enforced: a client and daemon sharing a supported version complete operations, and incompatible versions produce a clear mismatch report to the client.
- **FR-5**: Every base client operation in the contract is served as a structured request to the daemon and returns a structured result; successful and failed outcomes are distinguishable without parsing free-form text.
- **FR-6**: A failed client operation returns a stable structured error outcome that identifies the failure; malformed or unsupported requests are rejected without crashing the daemon or producing ambiguous output.
- **FR-7**: The daemon's own start, stop and status remain direct engine operations and are not replaced by client operations; all other client operations are performed through the daemon contract.
- **FR-8**: When a client operation is invoked while no daemon is running, a daemon is started first and the operation completes through it; when a daemon is already running it is used and no second daemon is started.
- **FR-9**: Existing client-visible behaviour is preserved through the contract: sending messages and receiving replies and existing progress updates, selecting and inspecting projects and sessions, reading task and release state, and performing base client actions.
- **FR-10**: Client operations and user messages are processed together without losing, reordering, duplicating or interrupting work beyond the step in progress; the existing step-level interruption behaviour is unchanged.
- **FR-11**: Base client actions that existed before the change remain available through the contract without relying on the engine's text command output.

## User Stories

- As the owner, I want to start, stop and check the daemon directly and have any client operation work even when the daemon is not running, so that I never prepare the daemon manually.
- As a client developer, I want a standalone documented versioned daemon contract so that I can implement a client without reading engine code.
- As an existing client user, I want all base client operations to keep working through the daemon with the same visible behaviour so that moving to the contract does not regress my workflow.
- As a client process, I want incompatible versions reported clearly so that I understand why an operation cannot proceed.

## Acceptance Criteria

- **AC-1**: Review confirms the contract is standalone and defines operations, successful results, error results and compatibility versioning, and that a third-party client author can implement a client from it without reading engine code.
- **AC-2**: Review confirms the contract covers each base client capability and contains no volatile implementation detail; documentation correctness is established by review of the text.
- **AC-3**: Against a running daemon, a client using a supported version completes a client operation and receives a structured result.
- **AC-4**: Against a daemon with an incompatible version, the client receives a clear version-mismatch report and the operation does not fail obscurely.
- **AC-5**: A client invoking each supported base client operation against the running daemon receives a structured result with a clear success or failure outcome, without parsing free-form text.
- **AC-6**: An unsupported or malformed client request produces a structured error outcome and leaves the daemon running and responsive.
- **AC-7**: Start, stop and status of the daemon work as direct engine operations, and client operations do not require those life-cycle operations to go through the client contract.
- **AC-8**: With no daemon running, a client operation starts one and completes through it; with a daemon already running, the operation uses it and no duplicate daemon appears.
- **AC-9**: Through the contract, a client can send a message, receive the reply and existing progress updates, select or inspect projects and sessions, and read task and release state with the same visible outcome as before.
- **AC-10**: A user message and a client operation submitted while work runs are both processed without loss, reordering, duplication, or interruption beyond the step in progress.
- **AC-11**: A client performs the base client operations through the contract without relying on the engine's text command output.

## Work Packages

### 1. Contract definition and version compatibility
- The daemon exposes one documented, versioned contract for client operations that defines the invokable operations, the structured result each successful operation returns, the structured result each failed operation returns, and the compatibility version.
- The contract covers every base client operation current clients rely on, so no existing client capability is lost.
- The contract is a standalone document from which a third-party client author can implement a client without reading engine code; it describes the stable contract only, and its correctness is established by review.
- Version compatibility is enforced: a client and daemon sharing a supported version complete operations, and incompatible versions produce a clear mismatch report to the client.
- Review confirms the contract is standalone and defines operations, successful results, error results and compatibility versioning, and that a third-party client author can implement a client from it without reading engine code.
- Review confirms the contract covers each base client capability and contains no volatile implementation detail; documentation correctness is established by review of the text.
- Against a running daemon, a client using a supported version completes a client operation and receives a structured result.
- Against a daemon with an incompatible version, the client receives a clear version-mismatch report and the operation does not fail obscurely.

### 2. Structured operation serving and error outcomes
- Every base client operation in the contract is served as a structured request to the daemon and returns a structured result; successful and failed outcomes are distinguishable without parsing free-form text.
- A failed client operation returns a stable structured error outcome that identifies the failure; malformed or unsupported requests are rejected without crashing the daemon or producing ambiguous output.
- A client invoking each supported base client operation against the running daemon receives a structured result with a clear success or failure outcome, without parsing free-form text.
- An unsupported or malformed client request produces a structured error outcome and leaves the daemon running and responsive.

### 3. Daemon life-cycle boundaries and on-demand start
- The daemon's own start, stop and status remain direct engine operations and are not replaced by client operations; all other client operations are performed through the daemon contract.
- When a client operation is invoked while no daemon is running, a daemon is started first and the operation completes through it; when a daemon is already running it is used and no second daemon is started.
- Start, stop and status of the daemon work as direct engine operations, and client operations do not require those life-cycle operations to go through the client contract.
- With no daemon running, a client operation starts one and completes through it; with a daemon already running, the operation uses it and no duplicate daemon appears.

### 4. Behaviour preservation and existing processing
- Existing client-visible behaviour is preserved through the contract: sending messages and receiving replies and existing progress updates, selecting and inspecting projects and sessions, reading task and release state, and performing base client actions.
- Client operations and user messages are processed together without losing, reordering, duplicating or interrupting work beyond the step in progress; the existing step-level interruption behaviour is unchanged.
- Base client actions that existed before the change remain available through the contract without relying on the engine's text command output.
- Through the contract, a client can send a message, receive the reply and existing progress updates, select or inspect projects and sessions, and read task and release state with the same visible outcome as before.
- A user message and a client operation submitted while work runs are both processed without loss, reordering, duplication, or interruption beyond the step in progress.
- A client performs the base client operations through the contract without relying on the engine's text command output.

## End-to-end Scope

—

## Scope Boundaries

- One standalone, documented and versioned daemon contract for client operations, results, errors and compatibility versioning.
- Structured serving of every base client operation through the daemon, with distinguishable success and failure outcomes.
- Keeping the daemon's start, stop and status as direct engine operations while all other client operations use the daemon contract.
- Starting a daemon first when a client operation is invoked while none is running, and completing that operation through it.
- Preserving existing client-visible behaviour and the daemon's existing operation ordering and step-level interruption behaviour.
- Reporting incompatible versions clearly to the client.
- Delivering the dedicated real-time event stream, user question-and-answer flow or in-flight interruption as part of this task; those are separate tasks of the same release.
- Removing the legacy built-in Telegram bot; that is handled by another task.
- Delivering an SDK, rewriting Forgel Code or creating a new Telegram bot.
- Changing release, planning, review or audit process behaviour.
- Adding a web interface or any new user surface.
- Introducing new client features beyond serving existing base client operations through the documented contract.

## Risks

- The contract may omit an operation current clients rely on, forcing a client back to text command output; acceptance checks capability parity.
- Version compatibility may be documented but not enforced on every operation, allowing silent drift or obscure failures.
- Starting a daemon on demand could race, block or create duplicate daemons if the life-cycle path is not robust.
- The work overlaps in-flight daemon changes around operation processing and interruption; a careless change could create conflicting or duplicate serving paths.
- Because documentation is review-only, an incomplete or wrong contract is not caught by automated checks.
- The separate tasks for the event stream, questions and interruption will extend the contract; an inflexible base contract could require breaking version changes.

## Open Questions

- None.

## Assumptions

- The daemon contract is available to client processes on the same machine; the internal representation is left to the developer.
- Existing daemon operation ordering and step-level interruption behaviour are the baseline and are preserved rather than redesigned.
- Base client operations are those current clients use for messages, replies, existing progress updates, projects, sessions, tasks, releases and base client actions; the dedicated event stream, questions and interruption are handled by separate tasks.
- The daemon's own start, stop and status are available as direct engine operations, and a client operation can start the daemon when it is absent.
- Contract documentation is text reviewed by a human.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- docs/engine-behaviour.md
- PLAN.md

## Revision History

- 1.0.0 — Initial specification for the documented versioned daemon contract and structured serving of base client operations.
- 1.1.0 — Grouped requirements and acceptance into cohesive work packages, removed implementation details and added explicit package titles.
- 1.2.0 — Removed repository-boundary implementation detail from constraints.
