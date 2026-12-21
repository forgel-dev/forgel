# Agent Run: Deliver the documented versioned daemon API contract and serve every client operation through it

- Task: `20261219004119_deliver-the-documented-versioned-daemon-`
- Status: `done`
- Repository: `main`
- Steps: 198
- Finished: 2026-12-21T13:18:05+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- An endpoint is treated as private to the current user when the socket itself is owned by the current user and has no group/other permissions, or when it is owned by the current user and sits in a folder owned by the current user with no group/other permissions.
- A socket present at the standard endpoint and private to the current user fixes the endpoint, even if no daemon answers there; the client starts a daemon and waits on that endpoint instead of consulting the alternate path.
- A socket at either endpoint that fails the ownership/privacy verification is refused with a clear daemon-unavailable failure and the client never connects to it, so no request or environment is sent.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 198
- Estimated input tokens (all calls): 28562880
- Provider input/output tokens: 36385724 / 221178
- Provider cache hit/miss tokens: 35827712 / 558012
- Estimated prompt at the end: 184809 tokens
- State: not needed

## Specification (`docs/program/specs/20261219004119_deliver-the-documented-versioned-daemon-.md`)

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


## Summary

Addressed the reviewer's endpoint-privacy and fallback findings on top of the existing daemon API contract work:

- `src/forgel/forwarding.py`: added endpoint trust verification (`endpoint_trust`) requiring a socket owned by the current user and private to that user (private socket mode or user-private parent folder). `_connect_endpoint` now follows the documented rule deterministically: the standard endpoint is used whenever a private socket exists there (a non-answering standard endpoint never causes fallback to the alternate path), the alternate endpoint is only considered when no socket exists at the standard endpoint, and any socket at either endpoint that is not private to the current user is refused with a clear `DaemonUnavailable` failure before any connection is made. The daemon's `_bind` now requires `chmod` to succeed and verifies the socket's ownership and private mode; when it cannot make the endpoint private it closes the listener, removes the endpoint file and does not expose it, falling back to the other endpoint or failing.
- `docs/daemon-api.md`: the Endpoint section now defines "private to the current user", the daemon's privacy requirement and failure behaviour, and the complete deterministic client location rule including the standard-endpoint priority, no fallback merely on no answer, refusal of non-private sockets, and the fact that request and environment are sent only after a verified connection.
- `tests/test_daemon_api.py`: added tests for a non-private socket being refused and receiving no request/environment, a socket owned by another user being refused, a stale standard endpoint never falling back to the alternate, and a failed chmod exposing no endpoint (both fallback-to-alternate and total failure cases); fixtures for the legacy/wrong-version fake daemons now create their simulated socket private, as the real daemon does.
- `tests/e2e/run_daemon_api_e2e.py`: the standalone contract client now follows the ownership-checked endpoint rule, and a new `endpoint_rule` scenario verifies standard and alternate configurations, client auto-start on both endpoints, endpoint privacy, and refusal of an unexpected alternate listener without it receiving a connection or environment.

Verification: the task test command (`tests.test_daemon_api`, `tests.test_command_forwarding`, `tests.test_owner_message_interruption`, 59 tests) passes; related daemon event-stream/question/interruption and pending-message tests (46 tests) pass; daemon lifecycle tests (16 tests) pass; compileall passes; the new `endpoint_rule` e2e scenario and `daemon_lifecycle` scenario pass together in both orders with proportionate reset.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `docs/daemon-api.md`
- `src/forgel/client_cli.py`
- `src/forgel/daemon.py`
- `src/forgel/daemon_api.py`
- `src/forgel/forwarding.py`
- `src/forgel/preemption.py`
- `tests/e2e/run_daemon_api_e2e.py`
- `tests/test_command_forwarding.py`
- `tests/test_daemon_api.py`
- `tests/test_owner_message_interruption.py`

## Commands

- `["python3", "-c", "import glob;print('\n'.join(glob.glob('docs/program/agent/20261219004119*')))"]` → exit 1
- `["ls", "docs/program/agent"]` → exit 0
- `["ls", "src/forgel"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["ls", "docs"]` → exit 0
- `["ls", "docs/program"]` → exit 0
- `["ls", "docs/program/tasks"]` → exit 0
- `["ls", "docs/program/releases"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one", "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state", "tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon", "tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged", "tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_owner_message_interruption"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_daemon_api"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_daemon_api"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_daemon_api"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_lifecycle", "tests.test_daemon", "tests.test_pending_messages"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_forwarding"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api", "tests.test_command_forwarding", "tests.test_owner_message_interruption"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api", "tests.test_command_forwarding", "tests.test_owner_message_interruption"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api.EndpointRuleTest"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api", "tests.test_command_forwarding", "tests.test_owner_message_interruption"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_lifecycle"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon", "tests.test_pending_messages"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api", "tests.test_command_forwarding", "tests.test_owner_message_interruption"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order", "tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message", "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once", "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request"]` → exit 0
- `["python3", "-c", "import threading, time\nclass WidenedQueue:\n    def __init__(self):\n        self._items = []\n        self._lock = threading.Lock()\n    def append(self, item):\n        with self._lock:\n            self._items.append(item)\n    def pop(self, index=0):\n        with self._lock:\n            return self._items.pop(index)\n    def __bool__(self):\n        with self._lock:\n            present = bool(self._items)\n        if present:\n            time.sleep(0.05)\n        return present\nq = WidenedQueue()\nq.append('one')\nq.append('two')\ncount = 8\nstart = threading.Barrier(count)\ntaken, failures = [], []\ndef take():\n    try:\n        start.wait(10)\n        if q:\n            taken.append(q.pop(0))\n    except BaseException as exc:\n        failures.append(exc)\nworkers = [threading.Thread(target=take) for _ in range(count)]\nfor w in workers: w.start()\nfor w in workers: w.join(10)\nprint('taken', len(taken), 'failures', [type(e).__name__ for e in failures])"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order", "tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message", "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once", "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api", "tests.test_command_forwarding", "tests.test_owner_message_interruption"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_lifecycle"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api", "tests.test_command_forwarding", "tests.test_owner_message_interruption"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api.EndpointRuleTest"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api", "tests.test_command_forwarding", "tests.test_owner_message_interruption"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_daemon_lifecycle"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api.ContractRejectionTest"]` → exit 0
- `["python3", "-m", "py_compile", "tests/e2e/run_daemon_api_e2e.py"]` → exit 2
- `["python3", "-c", "import py_compile; py_compile.compile('tests/e2e/run_daemon_api_e2e.py', doraise=True); print('ok')"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=endpoint_rule", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=endpoint_rule", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=daemon_lifecycle,endpoint_rule", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api", "tests.test_command_forwarding", "tests.test_owner_message_interruption"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_event_stream", "tests.test_daemon_questions_interrupt", "tests.test_pending_messages"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api", "tests.test_command_forwarding", "tests.test_owner_message_interruption"]` → exit 0

## Final Test Output

```
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once (0.825s)
FORGEL_TEST_EVENT {"duration": 0.825065, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract (0.384s)
FORGEL_TEST_EVENT {"duration": 0.384134, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract (0.539s)
FORGEL_TEST_EVENT {"duration": 0.539031, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract (0.140s)
FORGEL_TEST_EVENT {"duration": 0.140228, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract (0.124s)
FORGEL_TEST_EVENT {"duration": 0.12443, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing
passed tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054046, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_finish"}
running tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result (0.048s)
FORGEL_TEST_EVENT {"duration": 0.048289, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result
passed tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result (0.514s)
FORGEL_TEST_EVENT {"duration": 0.513656, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads
passed tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads (0.121s)
FORGEL_TEST_EVENT {"duration": 0.121037, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result
passed tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result (0.058s)
FORGEL_TEST_EVENT {"duration": 0.058055, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_finish"}
running tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.019736, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used", "type": "test_start"}
passed tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch (0.020s)
running tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used
passed tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used (0.024s)
FORGEL_TEST_EVENT {"duration": 0.024131, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used", "type": "test_finish"}
running tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_start"}
passed tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client (0.059s)
FORGEL_TEST_EVENT {"duration": 0.05884, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving
passed tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving (0.058s)
FORGEL_TEST_EVENT {"duration": 0.057891, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving", "type": "test_finish"}
running tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_start"}
passed tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured (0.126s)
FORGEL_TEST_EVENT {"duration": 0.125787, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly
passed tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051947, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_finish"}
running tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_start"}
passed tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line (0.014s)
FORGEL_TEST_EVENT {"duration": 0.01382, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.9e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_start"}
running tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract
passed tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract (0.000s)
running tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one
passed tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one (0.000s)
FORGEL_TEST_EVENT {"duration": 4.7e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_start"}
running tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it (6.665s)
FORGEL_TEST_EVENT {"duration": 6.664911, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_finish"}
running tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_start"}
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations (0.030s)
FORGEL_TEST_EVENT {"duration": 0.029666, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_on_the_alternate_endpoint
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_on_the_alternate_endpoint", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_on_the_alternate_endpoint (4.183s)
FORGEL_TEST_EVENT {"duration": 4.183042, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_on_the_alternate_endpoint", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_socket_not_private_to_the_user_is_refused_and_receives_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_socket_not_private_to_the_user_is_refused_and_receives_nothing", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_socket_not_private_to_the_user_is_refused_and_receives_nothing (0.204s)
FORGEL_TEST_EVENT {"duration": 0.204059, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_socket_not_private_to_the_user_is_refused_and_receives_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_socket_owned_by_another_user_is_refused", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_socket_owned_by_another_user_is_refused
passed tests.test_daemon_api.EndpointRuleTest.test_a_socket_owned_by_another_user_is_refused (0.203s)
FORGEL_TEST_EVENT {"duration": 0.20271, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_socket_owned_by_another_user_is_refused", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_stale_standard_endpoint_never_falls_back_to_the_alternate
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_stale_standard_endpoint_never_falls_back_to_the_alternate", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_stale_standard_endpoint_never_falls_back_to_the_alternate (0.203s)
FORGEL_TEST_EVENT {"duration": 0.202685, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_stale_standard_endpoint_never_falls_back_to_the_alternate", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_that_cannot_be_made_private_is_not_exposed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_that_cannot_be_made_private_is_not_exposed", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_that_cannot_be_made_private_is_not_exposed (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003273, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_that_cannot_be_made_private_is_not_exposed", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_the_alternate_endpoint_is_used_when_the_standard_is_not_usable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_alternate_endpoint_is_used_when_the_standard_is_not_usable", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_the_alternate_endpoint_is_used_when_the_standard_is_not_usable (0.112s)
FORGEL_TEST_EVENT {"duration": 0.112042, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_alternate_endpoint_is_used_when_the_standard_is_not_usable", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_the_standard_endpoint_is_used_when_it_is_directly_usable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_standard_endpoint_is_used_when_it_is_directly_usable", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_the_standard_endpoint_is_used_when_it_is_directly_usable (0.111s)
FORGEL_TEST_EVENT {"duration": 0.110858, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_standard_endpoint_is_used_when_it_is_directly_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon (3.541s)
FORGEL_TEST_EVENT {"duration": 3.541445, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine (3.777s)
FORGEL_TEST_EVENT {"duration": 3.776726, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged (3.554s)
FORGEL_TEST_EVENT {"duration": 3.554339, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input (3.262s)
FORGEL_TEST_EVENT {"duration": 3.262059, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it
passed tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it (3.853s)
FORGEL_TEST_EVENT {"duration": 3.853308, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it (5.660s)
FORGEL_TEST_EVENT {"duration": 5.660115, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline (33.409s)
running tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen
FORGEL_TEST_EVENT {"duration": 33.408858, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen (1.979s)
FORGEL_TEST_EVENT {"duration": 1.978736, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001241, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing
passed tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing (0.523s)
FORGEL_TEST_EVENT {"duration": 0.522858, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged
passed tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged (0.474s)
FORGEL_TEST_EVENT {"duration": 0.473845, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon (0.242s)
FORGEL_TEST_EVENT {"duration": 0.242351, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure (2.611s)
FORGEL_TEST_EVENT {"duration": 2.611048, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order (0.041s)
FORGEL_TEST_EVENT {"duration": 0.040676, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message
passed tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00142, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request (0.030s)
FORGEL_TEST_EVENT {"duration": 0.030003, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state (3.618s)
FORGEL_TEST_EVENT {"duration": 3.617974, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once (0.107s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop
FORGEL_TEST_EVENT {"duration": 0.107253, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop (5.204s)
FORGEL_TEST_EVENT {"duration": 5.203542, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order (0.234s)
FORGEL_TEST_EVENT {"duration": 0.234394, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps (0.086s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon
FORGEL_TEST_EVENT {"duration": 0.086243, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon (0.029s)
FORGEL_TEST_EVENT {"duration": 0.028975, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs
passed tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012156, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one
passed tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one (0.432s)
FORGEL_TEST_EVENT {"duration": 0.431743, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap", "type": "test_start"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap (1.280s)
FORGEL_TEST_EVENT {"duration": 1.27988, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues (0.772s)
FORGEL_TEST_EVENT {"duration": 0.771968, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues", "type": "test_start"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues (0.851s)
FORGEL_TEST_EVENT {"duration": 0.850851, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished", "type": "test_start"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished (0.709s)
FORGEL_TEST_EVENT {"duration": 0.709257, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task (0.864s)
FORGEL_TEST_EVENT {"duration": 0.863663, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order (1.030s)
FORGEL_TEST_EVENT {"duration": 1.030146, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes (0.874s)
FORGEL_TEST_EVENT {"duration": 0.874163, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes", "type": "test_finish"}

----------------------------------------------------------------------
Ran 59 tests in 93.948s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 59, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- read_file: src/forgel/forwarding.py
- read_file: src/forgel/daemon.py
- read_file: docs/daemon-api.md
- search_files: EndpointRuleTest|alternate_socket_path|standard_socket_path|socket_paths|daemon\.sock @ tests
- search_files: alternate_socket_path|standard_socket_path|socket_paths|socket_path\(|DaemonRequestServer|alternate endpoint|standard endpoint @ . *.py
- read_file: tests/test_daemon_api.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: src/forgel/daemon.py
- read_file: src/forgel/daemon.py
- search_files: geteuid|S_ISSOCK|st_uid|st_mode|0o600|private|chmod @ . *.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/test_command_forwarding.py
- read_file: tests/test_daemon_api.py
- search_files: def ensure_daemon|def start_daemon|endpoint|daemon\.sock @ src/forgel/daemon.py
- read_file: tests/test_command_forwarding.py
- read_file: tests/test_command_forwarding.py
- read_file: src/forgel/daemon.py
- read_file: tests/test_command_forwarding.py
- edit_file: src/forgel/forwarding.py
- edit_file: src/forgel/forwarding.py
- edit_file: src/forgel/forwarding.py
- edit_file: docs/daemon-api.md
- edit_file: tests/e2e/run_daemon_api_e2e.py
- edit_file: tests/e2e/run_daemon_api_e2e.py
- edit_file: tests/test_daemon_api.py
- edit_file: tests/test_daemon_api.py
- edit_file: tests/test_daemon_api.py
- edit_file: tests/test_daemon_api.py
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api.EndpointRuleTest'] — verify the new endpoint privacy and chmod tests and existing endpoint rule tests
- search_files: AF_UNIX|\.connect\(|socket_paths\(|socket_path\( @ src/forgel
- search_files: _connect_or_start\(|_connect_endpoint\(|_wait_connect_endpoint\(|endpoint_trust\( @ src/forgel
- edit_file: tests/test_daemon_api.py
- read_file: docs/daemon-api.md
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api', 'tests.test_command_forwarding', 'tests.test_owner_message_interruption'] — run the task test command for the daemon API contract and forwarding
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_lifecycle'] — verify lifecycle operations still pass with the endpoint changes
- read_file: tests/test_daemon_api.py
- edit_file: tests/test_daemon_api.py
- edit_file: tests/test_daemon_api.py
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api.ContractRejectionTest'] — verify the corrected fake daemon endpoint fixtures
- edit_file: tests/e2e/run_daemon_api_e2e.py
- edit_file: tests/e2e/run_daemon_api_e2e.py
- edit_file: tests/e2e/run_daemon_api_e2e.py
- search_files: scenario 2|def error_facts @ tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- edit_file: tests/e2e/run_daemon_api_e2e.py
- search_files: def _long_home|def _prepare_project_home|def _client_operation|def scenario_endpoint_rule|def endpoint_rule_facts @ tests/e2e/run_daemon_api_e2e.py
- run: ['python3', '-m', 'py_compile', 'tests/e2e/run_daemon_api_e2e.py'] — check the end-to-end script syntax after adding the endpoint scenario
- run: ['python3', '-c', "import py_compile; py_compile.compile('tests/e2e/run_daemon_api_e2e.py', doraise=True); print('ok')"] — confirm the end-to-end module compiles
- bash: FORGEL_E2E_SCENARIOS=endpoint_rule python3 tests/e2e/run_daemon_api_e2e.py — verify the new endpoint-rule end-to-end scenario against the real daemon
- run: ['env', 'FORGEL_E2E_SCENARIOS=endpoint_rule', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — verify the new endpoint-rule end-to-end scenario against the real daemon
- edit_file: tests/e2e/run_daemon_api_e2e.py
- run: ['env', 'FORGEL_E2E_SCENARIOS=endpoint_rule', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — re-run the endpoint-rule end-to-end scenario after shortening the standard home path
- edit_file: tests/e2e/run_daemon_api_e2e.py
- edit_file: tests/e2e/run_daemon_api_e2e.py
- edit_file: tests/e2e/run_daemon_api_e2e.py
- run: ['env', 'FORGEL_E2E_SCENARIOS=daemon_lifecycle,endpoint_rule', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — verify the endpoint scenario and lifecycle scenario together in both orders
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api', 'tests.test_command_forwarding', 'tests.test_owner_message_interruption'] — run the complete task test command after the endpoint and chmod changes
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_event_stream', 'tests.test_daemon_questions_interrupt', 'tests.test_pending_messages'] — check related daemon surface tests that use the endpoint
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — confirm all sources and tests compile
