# Agent Run: Deliver the documented versioned daemon API contract and serve every client operation through it

- Task: `20261219004119_deliver-the-documented-versioned-daemon-`
- Status: `done`
- Repository: `main`
- Steps: 109
- Finished: 2026-12-20T05:09:39+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Base client operations are the machine-readable client commands; the long-lived streaming session (`live`), chat/serve/telegram sessions, the pure version and cost reports and the daemon's start/stop/status remain direct engine operations, matching the existing documented command surface and the separate event-stream task.
- The contract version is the integer 1; a client and daemon complete operations only when the client's version is one the daemon supports.
- Engine command-line operations that are not base client operations are served through the contract's documented `command` operation carrying the command line, so the existing engine command surface keeps working through the same versioned daemon request.
- The command surface keeps its existing visible output: the daemon returns the structured result and the invoking command relays output and result unchanged; human (non-JSON) invocations request the text surface so existing behaviour is preserved.
- The existing `questions` and `answer` client commands are included as base operations to lose no existing client capability; the dedicated live question-and-answer flow and in-flight interruption remain for the separate task.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 109
- Estimated input tokens (all calls): 19742350
- Provider input/output tokens: 25494296 / 113021
- Provider cache hit/miss tokens: 25270784 / 223512
- Estimated prompt at the end: 245231 tokens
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


## Summary

Delivered the documented, versioned daemon API contract and moved every base client operation onto it.

Documentation: added `docs/daemon-api.md`, a standalone contract describing the local endpoint, newline-delimited JSON frames, the compatibility version (1) with mismatch reporting, request/context fields, reply frames (output progress, need_stdin, terminal result), input frames, the result envelope, the stable error codes, every base client operation with its parameters and result fields, ordering/step-level interruption guarantees, and the separation of the daemon's start/stop/status (plus pure reports and long-lived sessions) as direct engine operations. It contains no volatile implementation detail.

Implementation:
- New `src/forgel/daemon_api.py` owns the contract: version and supported versions, operation/parameter schemas, request validation with structured `ApiError` codes (`version_mismatch`, `malformed_request`, `unsupported_operation`, `invalid_params`), result/error/terminal frame builders, version-mismatch reporting for clients, and lossless mapping between a command line and a structured request (and back).
- `src/forgel/forwarding.py`: the command surface now sends a versioned structured request and interprets structured result frames; the daemon validates every request (rejecting malformed, unsupported or incompatible-version requests with a structured error while staying responsive), executes base client operations through the engine's client command path and returns the captured structured envelope as the result frame, serves the non-client engine command surface as the documented `command` operation, relays output/progress frames, keeps on-demand daemon start/reuse and direct lifecycle operations, and reports an incompatible daemon (wrong version or a reply without a supported version) with a clear version-mismatch message.
- `src/forgel/client_cli.py`: added a result sink so the closing envelope of a served operation is captured for the structured result frame without changing the visible output of the command itself.
- `src/forgel/preemption.py`: recognises an owner message by the contract operation so step-level interruption and ordering are preserved.

Tests: added `tests/test_daemon_api.py` (each base operation returns a structured result; success/failure distinguishable without parsing text; malformed, unsupported and wrong-version requests return structured errors and leave the daemon responsive; incompatible daemon reported clearly in both directions; lifecycle stays direct; on-demand start and reuse of a running daemon; message reply, progress/proposal updates, selection, task/release state and message+operation ordering through the contract; request/argv round trip). Updated `tests/test_command_forwarding.py` and `tests/test_owner_message_interruption.py` to speak the structured contract while keeping every existing assertion, plus the recorded direct-baseline parity test still passes. Ran `python3 -m compileall -q -x templates src tests` and `python3 -m unittest tests.test_daemon_api tests.test_command_forwarding tests.test_owner_message_interruption` (45 tests OK).

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `docs/daemon-api.md`
- `src/forgel/client_cli.py`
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

## Final Test Output

```
.............................................
----------------------------------------------------------------------
Ran 45 tests in 114.619s

OK

```

## Actions

- bash: ls -la docs/program/specs/20261219004119* 2>/dev/null; ls docs/program/agent/20261219004119* 2>/dev/null — Check the spec and artifacts for this task
- bash: wc -l docs/program/agent/20261219004119_deliver-the-documented-versioned-daemon-.transcript.jsonl 2>/dev/null — Check transcript size
- run: ['python3', '-c', "import glob;print('\n'.join(glob.glob('docs/program/agent/20261219004119*')))"] — List task artifacts for this task
- search_files: daemon @ src/forgel — Locate daemon-related code
- list_files — List engine module files
- run: ['ls', 'docs/program/agent'] — Check task artifacts naming
- run: ['python3', '-c', "import os; p='docs/program/agent/20261219004119_deliver-the-documented-versioned-daemon-.transcript.jsonl'; print(os.path.getsize(p)); print(sum(1 for _ in open(p)))"] — Check transcript size
- search_files: daemon contract|daemon-api|daemon_api|DAEMON_API|contract @ src/forgel — Look for existing daemon contract implementation
- read_file: docs/program/agent/20261219004119_deliver-the-documented-versioned-daemon-.transcript.jsonl — Inspect transcript format
- search_files: "action": ?"done"|"action":"done"|summary @ docs/program/agent/20261219004119_deliver-the-documented-versioned-daemon-.transcript.jsonl — Find previous attempt summary
- search_files: daemon @ src/forgel *.py — Find daemon socket/server code
- read_file: docs/program/agent/20261219004119_deliver-the-documented-versioned-daemon-.transcript.jsonl — Read the rest of the transcript
- run: ['ls', 'src/forgel'] — List engine modules
- run: ['ls', 'tests'] — List test files
- read_file: src/forgel/protocol.py — Read the protocol module
- read_file: src/forgel/forwarding.py — Read command forwarding module
- run: ['ls', 'docs'] — List documentation files
- read_file: tests/test_daemon_command_surface_gate.py — Read existing gate test for daemon command surface
- search_files: daemon|Daemon @ docs/engine-behaviour.md — Inspect documentation of daemon behaviour
- read_file: src/forgel/daemon.py — Read daemon module header and lifecycle
- search_files: versioned|contract version|api_version|protocol_version|daemon contract @ docs — Search for existing daemon contract documentation
- read_file: docs/engine-behaviour.md — Read daemon behaviour documentation
- search_files: 20261219004119_deliver-the-documented-versioned-daemon @ docs/program *.{md,json,yaml} — Find the task record and previous report
- run: ['ls', 'docs/program'] — List program artifacts
- run: ['ls', 'docs/program/tasks'] — List task records
- run: ['ls', 'docs/program/releases'] — List releases
- read_file: docs/program/tasks/20261219004119_deliver-the-documented-versioned-daemon-.json — Read the task record and previous attempt report
- run: ['ls', 'docs/program/specs'] — List specs
- run: ['python3', '-c', "import json,glob; [print(p.split('/')[-1], json.load(open(p)).get('order'), json.load(open(p)).get('status')) for p in sorted(glob.glob('docs/program/tasks/20261219004119*.json'))]"] — Check release task order and statuses
- search_files: ^## |^### |^- \*\*FR-|AC- @ docs/program/specs/20261219004119_stream-real-time-work-events-over-the-da.md — Check sibling stream spec requirements
- search_files: ^## |^### |^- \*\*FR-|AC- @ docs/program/specs/20261219004119_verify-the-daemon-api-contract-and-test-.md — Check verification task spec
- read_file: src/forgel/entry.py — Read the CLI entry point and forwarding dispatch
- search_files: serve_pending|take_pending_request|DaemonRequestServer|preemption|forwarding @ src/forgel/daemon.py — See how tests use the request server
- read_file: src/forgel/daemon.py — Read daemon loop and request server usage
- search_files: def (ensure_daemon|daemon_status|stop_daemon|run_daemon|_live_daemon_owner) @ src/forgel/daemon.py — Locate lifecycle functions
- read_file: src/forgel/daemon.py — Read daemon lifecycle functions
- read_file: tests/test_command_forwarding.py — Read existing forwarding tests
- search_files: take_pending_request|execute_request|DaemonRequestServer|serve_pending @ src/forgel — Find all users of the request server API
- read_file: src/forgel/preemption.py — Read preemption and request-taking logic
- read_file: src/forgel/client.py — Read the machine-readable client command surface
- search_files: ^def |^class |envelope\( @ src/forgel/client_cli.py — Locate the client CLI envelope helpers
- read_file: src/forgel/client_cli.py — Read client_cli header and envelope helper
- read_file: src/forgel/client_cli.py — Read step events, fail, emit and say implementation
- search_files: print\( @ src/forgel/client_cli.py — Find direct prints in client CLI
- search_files: write\(|emit\(|fail\( @ src/forgel/client_cli.py — Find all client result emission points
- read_file: src/forgel/client_cli.py — Read settle_changes and live handling
- read_file: src/forgel/client_cli.py — Read projects/session/active/project_for/history/tasks/answer implementations
- read_file: src/forgel/client_cli.py — Read task/status/plan/pause/resume implementations
- search_files: ^def (conversation|session_view|session_key|get_session_project|set_session_project|clear_session_project) @ src/forgel/session.py — Inspect session conversation entry shape
- search_files: def payload @ src/forgel/questions.py — Inspect question payload shape
- read_file: src/forgel/session.py — Read session conversation entry shape
- read_file: src/forgel/questions.py — Read question payload
- search_files: DaemonRequestServer|"type": "request"|"type": "done"|forwarding\. @ tests *.py — Find tests that touch the daemon wire protocol
- read_file: tests/test_owner_message_interruption.py — Read owner message interruption test protocol usage
- search_files: "type": "request"|"argv"|forwarding\. @ tests/e2e — Check e2e usage of the forwarding wire protocol
- search_files: "type": "request"|"argv" @ tests/scenarios — Check scenario usage of the wire protocol
- search_files: "say" @ tests test_client*.py — Find say tests
- search_files: entry\.main|entry\.execute @ tests *.py — Find tests exercising entry dispatch
- read_file: tests/test_cli_entry.py — Read CLI entry tests
- read_file: tests/test_proposed_changes.py — Check entry.main usage in proposed changes tests
- read_file: tests/test_progress.py — Check entry.main usage in progress tests
- read_file: tests/test_progress.py — Check entry.main usage in progress tests
- search_files: def from_env|home: @ src/forgel/config.py — Check settings home resolution
- read_file: src/forgel/config.py — Read Settings.from_env
- search_files: def main|SystemExit|parse_args @ src/forgel/cli.py — Check CLI main SystemExit handling
- read_file: src/forgel/__main__.py — Check module entry exit handling
- search_files: system_exit @ tests — Check tests relying on system_exit forwarding
- search_files: system_exit @ src — Find system_exit users
- read_file: tests/test_daemon_lifecycle.py — Read lifecycle tests using entry.main
- write_file: src/forgel/daemon_api.py — Create the versioned daemon API contract module
- edit_file: src/forgel/client_cli.py — Add contextlib and Iterator imports for the result sink
- edit_file: src/forgel/client_cli.py — Capture the structured envelope when an operation is served by the daemon
- edit_file: src/forgel/client_cli.py — Record the failure envelope for the daemon result frame
- search_files: _handle\( @ src/forgel/forwarding.py — Check whether the private request handler is used
- edit_file: src/forgel/forwarding.py — Describe the contract-based forwarding in the module docstring
- edit_file: src/forgel/forwarding.py — Import the daemon API contract module
- edit_file: src/forgel/forwarding.py — Distinguish a malformed frame from the end of the connection
- edit_file: src/forgel/forwarding.py — Treat an unreadable input frame as the end of the call's input
- read_file: src/forgel/forwarding.py — Read the request server section to replace
- edit_file: src/forgel/forwarding.py — Remember the home the daemon serves operations for
- edit_file: src/forgel/forwarding.py — Serve structured contract requests and answer with structured result frames
- read_file: src/forgel/forwarding.py — Read the client-side forwarding and connection code
- edit_file: src/forgel/forwarding.py — Return the daemon home alongside the connection
- edit_file: src/forgel/forwarding.py — Return the daemon home alongside the connection
- edit_file: src/forgel/forwarding.py — Send contract requests and interpret structured result frames
- edit_file: src/forgel/forwarding.py — Type the mapping arguments of the result helper
- edit_file: src/forgel/preemption.py — Recognise an owner message by its contract operation
- edit_file: tests/test_command_forwarding.py — Import the contract module in the forwarding tests
- edit_file: tests/test_command_forwarding.py — Speak the structured contract in the forwarding test helpers
- edit_file: tests/test_command_forwarding.py — Assert the daemon executes an equivalent structured operation
- read_file: tests/test_owner_message_interruption.py — Read owner message test imports
- edit_file: tests/test_owner_message_interruption.py — Import the contract module in the owner message tests
- edit_file: tests/test_owner_message_interruption.py — Send the structured contract request and read the structured result
- run: ['python3', '-m', 'unittest', 'tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop', 'tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order', 'tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs'] — Run the protocol-level forwarding tests
- edit_file: src/forgel/forwarding.py — Carry the contract version on the output stream frames
- edit_file: src/forgel/forwarding.py — Carry the contract version on the input-request frame
- run: ['python3', '-m', 'unittest', 'tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop', 'tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order', 'tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs'] — Re-run the protocol-level forwarding tests
- edit_file: tests/test_command_forwarding.py — Compare parsed arguments without the position-vs-flag alias
- run: ['python3', '-m', 'unittest', 'tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop', 'tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one', 'tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps'] — Run the loop and preemption protocol tests
- run: ['python3', '-m', 'unittest', 'tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state', 'tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon', 'tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged', 'tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon'] — Run forwarding entry tests against real daemons
- run: ['python3', '-m', 'unittest', 'tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline'] — Verify every operation still matches the recorded direct baseline
- run: ['python3', '-m', 'unittest', 'tests.test_owner_message_interruption'] — Verify owner message interruption through the new protocol
- search_files: class Outcome|def handle_outcome|kind=|Outcome\( @ src/forgel/outcome.py — Inspect the say outcome shape
- read_file: src/forgel/outcome.py — Read the outcome kinds and payloads for the contract
- search_files: def conversation_items @ src/forgel/questions.py — Inspect question conversation entry shape for history docs
- read_file: src/forgel/questions.py — Read question conversation items
- write_file: docs/daemon-api.md — Write the standalone versioned daemon API contract document
- search_files: FORGEL_MODEL_MODE|model-script.json|FORGEL_SCRIPT @ src/forgel/model.py — Check scripted model client configuration
- write_file: tests/test_daemon_api.py — Add unit tests covering the daemon API contract requirements
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api'] — Run the new daemon API contract tests
- search_files: def handle\(|classify|kind.*answer|answer.*kind @ src/forgel/agent.py — Inspect how the project agent consumes scripted answers
- edit_file: tests/test_daemon_api.py — Script the classification and the answer for the proposal case
- edit_file: tests/test_daemon_api.py — Script the classification and the answer for the reply case
- edit_file: tests/test_daemon_api.py — Script the classification and the answer for the message test
- edit_file: tests/test_daemon_api.py — Check the daemon life-cycle names stay outside the contract
- edit_file: tests/test_daemon_api.py — Include the actor parameter in the expected task parameters
- edit_file: tests/test_daemon_api.py — Script a successful reply for the say operation
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api'] — Re-run the daemon API contract tests
- read_file: src/forgel/agent.py — Read the project agent handle flow to script the responses
- search_files: "classification"|"kind": "question"|"reason" @ tests test_proposed_changes.py — Find scripted classification answers in tests
- search_files: model-script.json|responses @ tests/test_proposed_changes.py — Find scripted model responses in proposal tests
- read_file: tests/test_proposed_changes.py — Read how say replies are scripted in proposal tests
- read_file: tests/test_proposed_changes.py — Read scripted say proposal flow
- read_file: src/forgel/agent.py — Read the classification flow
- read_file: src/forgel/model.py — Read the scripted model client response behaviour
- search_files: class ScriptedModelClient @ src/forgel/model.py — Read ScriptedModelClient
- read_file: src/forgel/model.py — Read the scripted model client
- edit_file: tests/test_daemon_api.py — The scripted client answers classification itself
- edit_file: tests/test_daemon_api.py — Use the answer response the scripted client expects
- edit_file: tests/test_daemon_api.py — Use the answer response the scripted client expects
- edit_file: tests/test_daemon_api.py — Use the answer response the scripted client expects
- edit_file: tests/test_daemon_api.py — Check the parser's attribute names for task lists
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api'] — Re-run the daemon API contract tests
- search_files: "kind": "answer" @ tests *.py — Find scripted plain answer responses used by tests
- read_file: tests/test_client.py — Read scripted say reply test setup
- edit_file: tests/test_daemon_api.py — Script responses as JSON text the scripted client parses
- edit_file: tests/test_daemon_api.py — Script responses as JSON text the scripted client parses
- edit_file: tests/test_daemon_api.py — Script responses as JSON text the scripted client parses
- edit_file: tests/test_daemon_api.py — Script responses as JSON text the scripted client parses
- search_files: "responses" @ tests/test_daemon_api.py — Find remaining scripted response definitions
- read_file: tests/test_daemon_api.py — Read first remaining response script
- read_file: tests/test_daemon_api.py — Read remaining response scripts
- edit_file: tests/test_daemon_api.py — Script responses as JSON text the scripted client parses
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api'] — Re-run the daemon API contract tests
- search_files: FrameReader|DaemonRequestServer|_forward_stdin|tar:  @ tests — Find remaining wire protocol users in tests
- search_files: _SocketInput|FrameReader|daemon_api|forwarding\. @ src — Find all source users of the forwarding protocol helpers
- read_file: docs/program/tasks/20261219004119_stream-real-time-work-events-over-the-da.json — Check the sibling stream task scope
- read_file: docs/program/tasks/20261219004119_carry-user-questions-answers-and-in-flig.json — Check the sibling questions task scope
- read_file: Makefile — Check the lint and test commands
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Run the project lint step
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_lifecycle', 'tests.test_daemon', 'tests.test_pending_messages'] — Run daemon and pending-message tests affected by the protocol change
- run: ['python3', '-m', 'unittest', 'tests.test_client'] — Run the client command tests after the result-sink change
- search_files: "--json" @ src/forgel/cli.py — Check which engine commands accept --json
- edit_file: docs/daemon-api.md — State the remaining direct engine operations in the contract
- search_files: def plan_status @ src/forgel/planner.py — Check the plan status summary fields for the contract
- read_file: src/forgel/planner.py — Read the plan status summary shape
- read_file: src/forgel/planner.py — Read the plan status task entries
- edit_file: docs/daemon-api.md — Document the plan status summary fields accurately
- search_files: FORGEL_HOME|home directory|\.forgel @ docs — Check how the engine home is described in documentation
- run: ['python3', '-m', 'unittest', 'tests.test_command_forwarding'] — Run the whole forwarding test module
- edit_file: src/forgel/daemon_api.py — Keep an explicit zero max-tasks value from the command line
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Re-run the lint step after the final edit
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api'] — Re-run the contract tests after the final edit
- read_file: src/forgel/forwarding.py — Review the client-side contract forwarding code
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api', 'tests.test_command_forwarding', 'tests.test_owner_message_interruption'] — Run every test module changed or added by this task
