# Agent Run: Deliver the documented versioned daemon API contract and serve every client operation through it

- Task: `20261219004119_deliver-the-documented-versioned-daemon-`
- Status: `done`
- Repository: `main`
- Steps: 138
- Finished: 2026-12-20T05:20:22+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The alternate endpoint name is the first 24 lowercase hexadecimal characters of the SHA-256 digest of the absolute, symlink-resolved engine home path encoded as UTF-8, placed in the operating environment's temporary directory as forgel-<digest>.sock.
- The daemon binds the standard endpoint when it can and otherwise the alternate one; a client tries the standard endpoint first and then the alternate one, matching the documented rule without any hard-coded length threshold.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 138
- Estimated input tokens (all calls): 21932739
- Provider input/output tokens: 28184721 / 140703
- Provider cache hit/miss tokens: 27878528 / 306193
- Estimated prompt at the end: 92202 tokens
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

Completed the daemon API contract and endpoint rule after review feedback.

Changes in this attempt:
- The contract document (`docs/daemon-api.md`) now states the exact, deterministic, environment-neutral endpoint-location rule: the engine home path (absolute, symlink-resolved, UTF-8); the standard endpoint `daemon.sock` inside the engine home; the alternate endpoint `forgel-<digest>.sock` in the operating environment's temporary directory, where `<digest>` is the first 24 lowercase hexadecimal characters of the SHA-256 digest of the engine home path; the daemon listens on the standard endpoint when the location is usable for binding and otherwise on the alternate; a client tries the standard endpoint, then the alternate, and starts a daemon when neither accepts a connection. The previous vague derivation and the platform socket address limit detail were removed.
- `src/forgel/forwarding.py` now derives both endpoints (`standard_socket_path`, `alternate_socket_path`, `socket_paths`), binds the standard endpoint with fallback to the alternate one instead of a hard-coded path-length threshold, and has the client try the standard then the alternate endpoint for both connection and on-demand start; `socket_path` reports the endpoint in use.
- `src/forgel/daemon.py` stop cleanup removes whichever of the two derived endpoints the stopped daemon left behind.
- `tests/test_daemon_api.py` gained `EndpointRuleTest`, which checks the standard configuration, the alternate configuration with a home whose standard endpoint cannot be bound (verifying the documented digest derivation), and an on-demand daemon start through the alternate endpoint, all via the real client path.

Previously completed work kept: `src/forgel/daemon_api.py` (versioned contract, validation, structured results/errors, version mismatch), `src/forgel/forwarding.py` (structured request/result processing in the daemon loop), `src/forgel/client_cli.py` (result sink), `src/forgel/preemption.py` (owner message recognised by the contract operation, preserving existing step-level interruption unchanged), and the contract/forwarding/interruption tests.

Verification: `python3 -m unittest tests.test_daemon_api tests.test_command_forwarding tests.test_owner_message_interruption` (48 tests OK), plus `tests.test_daemon_lifecycle` (16 OK), `tests.test_daemon` and `tests.test_pending_messages` (43 OK), and `python3 -m compileall -q -x templates src tests`.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `docs/daemon-api.md`
- `src/forgel/client_cli.py`
- `src/forgel/daemon.py`
- `src/forgel/daemon_api.py`
- `src/forgel/forwarding.py`
- `src/forgel/preemption.py`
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

## Final Test Output

```
................................................
----------------------------------------------------------------------
Ran 48 tests in 117.294s

OK

```

## Actions

- read_file: docs/daemon-api.md
- search_files: socket|sun_path|tempfile|gettempdir|endpoint|MAX_|108|104 @ src/forgel *.py
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/preemption.py
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- search_files: socket_path|daemon\.sock|forgel-\{?|forgel-%s|forgel-.*sock @ . *.py
- read_file: src/forgel/daemon.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/test_command_forwarding.py
- read_file: tests/test_command_forwarding.py
- read_file: tests/e2e/run_release_session_e2e.py
- search_files: daemon_surface|daemon-surface|alternate|long_home|long home @ tests/e2e/run_release_session_e2e.py
- search_files: socket_path|daemon\.sock|endpoint @ tests test_*.py
- read_file: tests/test_command_forwarding.py
- recall — Check the earlier edit to preemption.py to confirm it only adapts the existing capability to the contract frame.
- read_file: tests/test_daemon_api.py
- read_file: tests/test_daemon_api.py
- read_file: tests/test_daemon_api.py
- search_files: _wait_connect|did not accept requests|is not answering|socket_path\( @ . *.py
- edit_file: src/forgel/forwarding.py — The documented endpoint rule needs the standard and alternate endpoints derived deterministically without a length limit.
- edit_file: src/forgel/forwarding.py — The daemon must listen on the standard endpoint when usable and fall back to the alternate one otherwise.
- edit_file: src/forgel/forwarding.py — A client locates the daemon by trying the standard endpoint and then the alternate one.
- edit_file: src/forgel/forwarding.py — The client starts a daemon when neither endpoint answers and waits on both endpoints.
- edit_file: src/forgel/forwarding.py — Keep the failure message readable.
- edit_file: src/forgel/daemon.py — Stopping the daemon removes whichever of the two endpoints it was bound to.
- edit_file: src/forgel/daemon.py — Clean both derived endpoints only when they are the ones the stopped daemon left behind.
- search_files: ^from pathlib import Path|DaemonRequestServer\( @ . *.py
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Verify the edited modules compile.
- search_files: daemon\.sock|temporary directory|socket address|endpoint @ docs *.md
- edit_file: docs/daemon-api.md — State the exact deterministic endpoint rule with the alternate derivation and no platform limit detail.
- read_file: tests/test_daemon_api.py
- search_files: def _prepare_environment @ src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- edit_file: tests/test_daemon_api.py — The endpoint test derives the alternate endpoint name from the documented rule.
- edit_file: tests/test_daemon_api.py — The helper must find whichever endpoint the daemon opened, standard or alternate.
- edit_file: tests/test_daemon_api.py — Add tests that prove the documented endpoint rule in both the standard and the alternate configuration.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api.EndpointRuleTest'] — Verify the endpoint rule tests pass in both endpoint configurations.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api', 'tests.test_command_forwarding', 'tests.test_owner_message_interruption'] — Run the task test command after the endpoint change.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_lifecycle'] — Check the daemon lifecycle tests that use socket_path still pass.
- search_files: def ensure_daemon|socket_path|daemon\.sock|forwarding\. @ src/forgel *.py
- read_file: docs/daemon-api.md
- read_file: src/forgel/daemon.py
- search_files: preemption\. @ src/forgel *.py
- search_files: preemption @ tests/test_owner_message_interruption.py
- run: ['python3', '-m', 'unittest', 'tests.test_daemon', 'tests.test_pending_messages'] — Check adjacent daemon tests affected by the endpoint change.
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Confirm every edited module compiles.
