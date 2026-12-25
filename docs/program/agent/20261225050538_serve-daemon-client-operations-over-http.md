# Agent Run: Serve daemon client operations over HTTP on the loopback interface with automatic local access

- Task: `20261225050538_serve-daemon-client-operations-over-http`
- Status: `done`
- Repository: `main`
- Steps: 208
- Finished: 2026-12-25T10:03:59+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Per-user local access is carried by two private files in the engine home: `daemon.endpoint` (loopback address and port) and `daemon.token` (credential).
- The HTTP surface uses `POST /v1/operations/{operation}`, `GET /v1/events`, `POST /v1/requests/{request_id}/input` and an unauthenticated `GET /v1/handshake` that names the engine-home instance identifier.
- A missing or invalid credential is refused with HTTP 401 and a structured error object (`type: error`, `error.code: unauthorized`), leaving the documented operation failure codes unchanged.
- Operations that require answer input are addressed by their `request_id` on the input endpoint; the CLI always provides one.

## Test Removals

- tests/test_daemon_request_failures.py::DaemonIterationFailureTest original iteration-failure case: replaced -> tests/test_daemon_request_failures.py::DaemonIterationFailureTest.test_a_failed_iteration_is_reported_and_the_loop_keeps_serving

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 208
- Estimated input tokens (all calls): 56307935
- Provider input/output tokens: 76732075 / 232262
- Provider cache hit/miss tokens: 76371968 / 360107
- Estimated prompt at the end: 406626 tokens
- State: not needed

## Specification (`docs/program/specs/20261225050538_serve-daemon-client-operations-over-http.md`)

# Task Spec: Serve daemon client operations over HTTP on the loopback interface with automatic local access

## Document Information

| Field | Value |
|-------|-------|
| Feature | Serve daemon client operations over HTTP on the loopback interface with automatic local access |
| Project | — |
| Task | `20261225050538_serve-daemon-client-operations-over-http` |
| Plan | `20261225005630_migrate-the-daemon-api-from-a-local-unix` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-25T05:05:38+00:00 |
| Source | Plan `20261225005630_migrate-the-daemon-api-from-a-local-unix` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The daemon's client API is served only over a machine-local socket, so a client must run on the same machine as the daemon and the transport can never serve a client elsewhere. The release migrates the daemon API to an HTTP REST API; this task delivers its transport foundation: the trusted local case moves from the socket to an HTTP REST interface on the loopback interface with automatic per-user access, so the real-time channel, owner-created remote tokens, remote client behaviour and the published contract of the release all have an HTTP surface to build on, while the existing local operations and the current interactive client keep working unchanged.

**Outcome:** The daemon serves every operation of its documented client API over one HTTP REST interface reachable only on the loopback interface of the machine it runs on. The engine issues a local access credential for the current operating-system user automatically, that credential is accessible only to that user, and any client running as that user obtains it with nothing configured by the owner. The documented contract behaviour is unchanged over the new interface: protocol versioning, structured failures, operation ordering, interruption of a request in flight, owner questions and answers, step-level interruption of background work, streamed output and progress, and the live work-event stream. Existing local operations, their forwarding into the daemon and automatic local start of a missing daemon behave exactly as before, the daemon's own start, status and stop stay direct operations of the engine, the daemon core stays synchronous and gains no third-party runtime library, the documented contract describes the new local access model, and the declared daemon API end-to-end scenarios pass against a real daemon on a real loopback connection.

## Product Intent

Migrate the daemon API from a machine-local socket to a public HTTP REST API so that clients — the interactive client, the future Telegram bot, a web interface, an SDK and third-party clients — can work with the daemon from another machine over the network, not only on the same machine. This task is the first step of that migration: the HTTP REST interface on the loopback interface with automatic trusted local access on which every later step of the release builds. The access model is already decided: one HTTP listener on the loopback interface serves local clients and the engine generates a per-user local credential stored where only the current operating-system user can read it, so the owner still configures no token (recorded owner answer to question q-136e7a969092, plan notes); the daemon never terminates encrypted transport itself and network access is served only behind a TLS-terminating reverse proxy in a later step of the release (recorded owner answer to question q-054640e167b9, plan notes).

## User Experience

The owner keeps starting, stopping and checking the daemon with the same direct commands, keeps using the same local operations and the same interactive client session, and configures nothing — no token is pasted anywhere and no option is added. A client running under the owner's account reaches the daemon over the local HTTP REST interface automatically, while any other operating-system user on the same machine is refused with a structured failure and no operation takes effect. An operation issued while no daemon runs starts one on this machine and completes through it; an operation issued while a daemon runs is served by that same daemon. A client author reads the contract document and finds the HTTP REST interface on the loopback interface, the automatic per-user local access and its refusal rule, and the unchanged operations, frames, stable failure reasons, compatibility version and live event stream, without reading engine sources. Streamed output, progress and live work events still arrive as they happen, without the client asking again.

## Roadmap

—

## Goals

- Serve every documented client operation of the daemon as an HTTP REST interface on the loopback interface instead of the machine-local socket.
- Give trusted same-machine clients automatic access through a per-user local credential accessible only to the current operating-system user, with no owner configuration.
- Keep the whole contract behaviour unchanged over the new interface: versioning, structured failures, ordering, interruption, owner questions and answers, step-level interruption, streamed output and the live work-event stream.
- Keep existing local operations, their forwarding, automatic local start of a missing daemon and the current interactive client behaving as before, with the daemon's start, status and stop staying direct operations of the engine.
- Keep the daemon core synchronous and the engine free of third-party runtime libraries.
- Bring the documented client API contract in line with the new local access model and keep every existing expectation's coverage at least as strong as before.

## Non-Goals

- Remote access over the network, owner-created revocable access tokens, explicit enabling of network exposure and the protected channel for transferring tokens — these are later steps of the same release.
- The daemon terminating encrypted transport itself; by the recorded owner answer to question q-054640e167b9 it never does.
- Changing the documented operation set, its parameters, its result fields, its stable failure reasons or its compatibility version; this task moves the transport and the local access rule only.
- Rewriting the daemon core to an asynchronous model, or introducing any third-party runtime library or external web framework.
- Rewriting the interactive client, an SDK, a Telegram bot or a web interface, and any change in the client repository.
- Turning the daemon's own start, status and stop into operations of the client interface.
- Automated checks that read documentation text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Trusted same-machine access keeps the 'only the current operating-system user' boundary through one HTTP listener on the loopback interface: the engine generates a per-user local credential stored where only the current operating-system user can read it, and local clients pick it up automatically, so the owner still configures no token. | Planned task notes, binding owner answer to question q-136e7a969092 |
| — | The protected channel for transferring a token over the network is provided only behind a TLS-terminating reverse proxy: the daemon never terminates encrypted transport and network mode binds the loopback interface, refusing any direct plaintext request from a non-local peer. | Planned task notes, binding owner answer to question q-054640e167b9 |
| — | The daemon's own start, stop and status stay direct command operations, and a missing daemon is started for a forwarded command on the same machine; automatic local start applies only to the same machine, and a remote address without an address or token gets a clear failure. | Plan notes citing the already recorded owner answer q-8399274988fb |
| — | The daemon's own life cycle (start, stop, status) stays a direct operation; all client operations work through the daemon API. | User decision log, D-112 and D-138 |
| — | User messages and all command-line operations are processed inside the daemon's main loop; the command interface only forwards the call. | User decision log, D-109, D-120 and D-140 |
| — | A separate documented daemon API layer exists, derived from the current client–engine interaction, covering operations, results, errors, a real-time event stream, user questions and answers, interruption and protocol versioning. | User decision log, D-111, D-117, D-124 and D-137 |
| — | The engine may be changed where that is required to reach the goal. | User decision log, D-121 and D-141 |
| — | End-to-end rules are binding: every scenario has a deterministic verifiable outcome and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | User decision log, D-122 and D-142 |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | User decision log, D-123 and D-143 |
| — | Any test at any stage reports structured progress as it runs, and a test environment is brought onto that reporting through an adapter as its first step. | User decision log, D-129, D-144, D-145 and D-146 |

## Functional Requirements

- **FR-1**: The daemon serves every operation of its documented client API as an HTTP REST interface reachable only on the loopback interface of the machine it runs on; the former machine-local socket no longer serves client operations.
- **FR-2**: The daemon opens no listener on any other interface; access from beyond the local machine is not enabled by this change.
- **FR-3**: The daemon keeps executing its operations one at a time in their order on a synchronous core: the core is not rewritten to an asynchronous model, and no third-party runtime library or external web framework is added to the engine.
- **FR-4**: One running daemon serves one project home: a start request repeated while a daemon already serves that home leaves exactly one daemon serving it and serving the requests.
- **FR-5**: Trusted access from the same machine requires no action by the owner: the engine issues a local access credential for the current operating-system user automatically, and a client running as that user obtains and uses it with nothing configured by the owner and nothing supplied by the caller.
- **FR-6**: The local access credential is accessible only to the current operating-system user; when the engine cannot keep it private to that user, the daemon exposes no interface and says so.
- **FR-7**: A request that carries no valid local credential, or a credential belonging to another user, fails with the documented structured failure and performs no operation; the daemon stays available and serves the next valid request normally.
- **FR-8**: A client sends a request and its context only to an interface it has established to belong to its own daemon and only with a credential private to the current user; when the listener there does not answer as the daemon, or the credential is not usable by the current user, the client reports a clear failure within a bounded time and starts no daemon in that listener's place.
- **FR-9**: Protocol versioning is unchanged: a request naming a version the daemon supports is served, a missing or unsupported version is refused with the documented structured failure naming the offered version and the supported versions, and a reply naming no supported version is never guessed at.
- **FR-10**: Structured failures are unchanged: a malformed request, an unknown operation, invalid parameters, an operation that ran and did not succeed, an interrupted request and an internal failure produce the documented structured failures with the same stable reasons, and a refused request leaves the daemon unaffected.
- **FR-11**: Operation ordering, interruption of a request in flight, owner questions and answers with a single choice, several choices and free text, step-level interruption of background work and interrupted outcomes behave as documented.
- **FR-12**: Output and progress of a running operation, input requests, the operation result and the live work-event stream reach the client as they are produced, without the client asking again.
- **FR-13**: Every local operation the daemon already serves keeps its existing behaviour — the same human-readable rendering, the same machine-readable envelope, the same results and failures — now through the local HTTP REST interface.
- **FR-14**: An operation invoked while no daemon runs starts one on the same machine and completes through it; when a daemon already runs, that daemon serves the operation and no second daemon is started.
- **FR-15**: Starting, checking the status of and stopping the daemon remain direct operations of the engine itself and are not turned into operations of the client interface.
- **FR-16**: The current interactive client keeps working through the unchanged operations with no change on its side; the whole change happens inside the engine.
- **FR-17**: The documented client API contract describes the new local access model — the HTTP REST interface on the loopback interface, the automatic per-user local access and the rule for selecting and refusing an interface — in place of the machine-local socket, while keeping its standalone coverage of operations, frames, failures, protocol versioning and the live event stream.
- **FR-18**: The documented contract stays free of volatile implementation detail, and its correctness is established by review of the text.
- **FR-19**: Every existing expectation that asserted the former socket access rule is rewritten for the new rule with equal or stronger coverage, and no existing check is deleted, skipped or weakened.

## User Stories

- As the owner of the machine, I want the daemon to serve its client operations as an HTTP REST interface on the local loopback interface instead of a machine-local socket, without my configuring anything.
- As the user running local operations and the interactive client, I want my client to be recognised automatically while another operating-system user on the same machine is refused, so that the trust boundary of the private socket is preserved.
- As the user relying on the daemon today, I want existing local operations, their forwarding and automatic daemon start to behave as before, so that the migration does not break my daily work.
- As a client author, I want the documented contract to name the local HTTP REST interface, the automatic local access and the unchanged operations, failures, compatibility version and live event stream, so that I can write a client without reading engine sources.

## Acceptance Criteria

- **AC-1**: Judged by the repository test gate: against a running daemon every documented client operation succeeds through the local HTTP REST interface and returns the documented outcome, and no client operation depends on the former machine-local socket.
- **AC-2**: Judged by the repository test gate: nothing the daemon listens on is reachable from outside the local machine, and the engine starts and serves with no third-party runtime library available.
- **AC-3**: Judged by the repository test gate: the daemon executes its operations one at a time in their order, and a repeated start request leaves exactly one daemon serving the project home.
- **AC-4**: Judged by the repository test gate: from a fresh project home a client running as the current user performs a documented operation through the local HTTP REST interface with nothing configured by the owner and nothing supplied by the caller.
- **AC-5**: Judged by the repository test gate: the issued local credential cannot be read by another operating-system user, and an interface whose credential cannot be kept private is not exposed and is reported as such.
- **AC-6**: Judged by the repository test gate: a request with no credential and a request with a wrong or foreign credential each fail with the documented structured failure without performing the operation, and the next valid request succeeds.
- **AC-7**: Judged by the repository test gate: a client that finds a credential it may not use, or a listener that answers but does not behave as the daemon, reports a clear failure within a bounded time and starts no daemon in that listener's place.
- **AC-8**: Judged by the repository test gate: every documented structured failure is produced unchanged through the local HTTP REST interface, and a refused request leaves the following request successful.
- **AC-9**: Judged by the repository test gate: protocol versioning, the ordering of accepted requests, interruption of a request in flight, owner questions and answers and step-level interruption behave as documented through the local HTTP REST interface.
- **AC-10**: Judged by the declared daemon API end-to-end scenarios: a client built from the documented contract alone receives streamed output and live work events while the work is in flight, answers single-choice and multi-choice questions with free text, interrupts a request in flight and meets the clear protocol-incompatibility statement, against a real daemon, each scenario starting from fully reset state.
- **AC-11**: Judged by review of the change and by the repository test gate: the set of operations, their parameters, their results and their stable failure reasons are unchanged — nothing added, removed or redefined.
- **AC-12**: Judged by the repository test gate: the existing expectations over the local command path — outcomes, machine-readable envelopes, failures and exit statuses — still hold with the local HTTP REST interface in place.
- **AC-13**: Judged by the repository test gate and the declared daemon API end-to-end scenarios: an operation issued with no daemon running starts one on the same machine and completes through it, an operation issued while a daemon runs is served by that same daemon, and starting, checking and stopping the daemon remain direct operations of the engine with no client request involved.
- **AC-14**: Judged by review: nothing outside the engine is changed and no capability of the current client is lost.
- **AC-15**: Judged by review of the contract text: a client author finds the local HTTP REST interface, the automatic local access and the rule for refusing an untrusted one without reading engine sources; no part of the text still presents the machine-local socket as the interface; the text carries no volatile implementation detail.
- **AC-16**: Judged by the repository test gate and by review of the test change: every expectation that asserted the former socket access rule now exercises the new rule and no behaviour it covered lost coverage, while documentation correctness is established only by review of the text.

## Work Packages

### 1. A local HTTP REST interface replaces the machine-local socket transport
- The daemon serves every operation of its documented client API as an HTTP REST interface reachable only on the loopback interface of the machine it runs on; the former machine-local socket no longer serves client operations.
- The daemon opens no listener on any other interface; access from beyond the local machine is not enabled by this change.
- The daemon keeps executing its operations one at a time in their order on a synchronous core: the core is not rewritten to an asynchronous model, and no third-party runtime library or external web framework is added to the engine.
- One running daemon serves one project home: a start request repeated while a daemon already serves that home leaves exactly one daemon serving it and serving the requests.
- Judged by the repository test gate: against a running daemon every documented client operation succeeds through the local HTTP REST interface and returns the documented outcome, and no client operation depends on the former machine-local socket.
- Judged by the repository test gate: nothing the daemon listens on is reachable from outside the local machine, and the engine starts and serves with no third-party runtime library available.
- Judged by the repository test gate: the daemon executes its operations one at a time in their order, and a repeated start request leaves exactly one daemon serving the project home.

### 2. Automatic per-user access for trusted clients on the same machine
- Trusted access from the same machine requires no action by the owner: the engine issues a local access credential for the current operating-system user automatically, and a client running as that user obtains and uses it with nothing configured by the owner and nothing supplied by the caller.
- The local access credential is accessible only to the current operating-system user; when the engine cannot keep it private to that user, the daemon exposes no interface and says so.
- A request that carries no valid local credential, or a credential belonging to another user, fails with the documented structured failure and performs no operation; the daemon stays available and serves the next valid request normally.
- A client sends a request and its context only to an interface it has established to belong to its own daemon and only with a credential private to the current user; when the listener there does not answer as the daemon, or the credential is not usable by the current user, the client reports a clear failure within a bounded time and starts no daemon in that listener's place.
- Judged by the repository test gate: from a fresh project home a client running as the current user performs a documented operation through the local HTTP REST interface with nothing configured by the owner and nothing supplied by the caller.
- Judged by the repository test gate: the issued local credential cannot be read by another operating-system user, and an interface whose credential cannot be kept private is not exposed and is reported as such.
- Judged by the repository test gate: a request with no credential and a request with a wrong or foreign credential each fail with the documented structured failure without performing the operation, and the next valid request succeeds.
- Judged by the repository test gate: a client that finds a credential it may not use, or a listener that answers but does not behave as the daemon, reports a clear failure within a bounded time and starts no daemon in that listener's place.

### 3. The documented contract behaviour is unchanged over the new interface
- Protocol versioning is unchanged: a request naming a version the daemon supports is served, a missing or unsupported version is refused with the documented structured failure naming the offered version and the supported versions, and a reply naming no supported version is never guessed at.
- Structured failures are unchanged: a malformed request, an unknown operation, invalid parameters, an operation that ran and did not succeed, an interrupted request and an internal failure produce the documented structured failures with the same stable reasons, and a refused request leaves the daemon unaffected.
- Operation ordering, interruption of a request in flight, owner questions and answers with a single choice, several choices and free text, step-level interruption of background work and interrupted outcomes behave as documented.
- Output and progress of a running operation, input requests, the operation result and the live work-event stream reach the client as they are produced, without the client asking again.
- Judged by the repository test gate: every documented structured failure is produced unchanged through the local HTTP REST interface, and a refused request leaves the following request successful.
- Judged by the repository test gate: protocol versioning, the ordering of accepted requests, interruption of a request in flight, owner questions and answers and step-level interruption behave as documented through the local HTTP REST interface.
- Judged by the declared daemon API end-to-end scenarios: a client built from the documented contract alone receives streamed output and live work events while the work is in flight, answers single-choice and multi-choice questions with free text, interrupts a request in flight and meets the clear protocol-incompatibility statement, against a real daemon, each scenario starting from fully reset state.
- Judged by review of the change and by the repository test gate: the set of operations, their parameters, their results and their stable failure reasons are unchanged — nothing added, removed or redefined.

### 4. Existing local operations, their forwarding and the daemon's direct life cycle keep working
- Every local operation the daemon already serves keeps its existing behaviour — the same human-readable rendering, the same machine-readable envelope, the same results and failures — now through the local HTTP REST interface.
- An operation invoked while no daemon runs starts one on the same machine and completes through it; when a daemon already runs, that daemon serves the operation and no second daemon is started.
- Starting, checking the status of and stopping the daemon remain direct operations of the engine itself and are not turned into operations of the client interface.
- The current interactive client keeps working through the unchanged operations with no change on its side; the whole change happens inside the engine.
- Judged by the repository test gate: the existing expectations over the local command path — outcomes, machine-readable envelopes, failures and exit statuses — still hold with the local HTTP REST interface in place.
- Judged by the repository test gate and the declared daemon API end-to-end scenarios: an operation issued with no daemon running starts one on the same machine and completes through it, an operation issued while a daemon runs is served by that same daemon, and starting, checking and stopping the daemon remain direct operations of the engine with no client request involved.
- Judged by review: nothing outside the engine is changed and no capability of the current client is lost.

### 5. The published contract describes the new local access model and coverage stays at least as strong
- The documented client API contract describes the new local access model — the HTTP REST interface on the loopback interface, the automatic per-user local access and the rule for selecting and refusing an interface — in place of the machine-local socket, while keeping its standalone coverage of operations, frames, failures, protocol versioning and the live event stream.
- The documented contract stays free of volatile implementation detail, and its correctness is established by review of the text.
- Every existing expectation that asserted the former socket access rule is rewritten for the new rule with equal or stronger coverage, and no existing check is deleted, skipped or weakened.
- Judged by review of the contract text: a client author finds the local HTTP REST interface, the automatic local access and the rule for refusing an untrusted one without reading engine sources; no part of the text still presents the machine-local socket as the interface; the text carries no volatile implementation detail.
- Judged by the repository test gate and by review of the test change: every expectation that asserted the former socket access rule now exercises the new rule and no behaviour it covered lost coverage, while documentation correctness is established only by review of the text.

## End-to-end Scope

—

## Scope Boundaries

- One HTTP REST interface of the daemon, reachable only on the loopback interface, serving every operation of the documented client API; the former machine-local socket no longer serves client operations.
- Automatic per-user local access: the engine issues a local credential accessible only to the current operating-system user, and local clients obtain it with no owner configuration.
- The complete contract behaviour carried over the new interface unchanged: protocol versioning, structured failures, operation ordering, request parameters and results, interruption in flight, owner questions and answers, step-level interruption of background work, streamed output and progress, and the live work-event stream.
- Unchanged behaviour of the existing local operations, their forwarding into the daemon, automatic local start of a missing daemon, and the daemon's direct start, status and stop.
- The daemon core stays synchronous and the engine gains no third-party runtime library or external web framework.
- The documented client API contract is brought into line with the new local access model.
- Regression coverage: the expectations that assert the former socket access rule are rewritten for the new rule, and the declared daemon API end-to-end scenarios are exercised against a real daemon.
- Remote access over the network, owner-created revocable access tokens, explicit enabling of network exposure and the protected channel for transferring tokens — these are later steps of the same release.
- The daemon terminating encrypted transport itself; by the recorded owner answer to question q-054640e167b9 it never does.
- Changing the documented operation set, its parameters, its result fields, its stable failure reasons or its compatibility version; this task moves the transport and the local access rule only.
- Rewriting the daemon core to an asynchronous model, or introducing any third-party runtime library or external web framework.
- Rewriting the interactive client, an SDK, a Telegram bot or a web interface, and any change in the client repository.
- Turning the daemon's own start, status and stop into operations of the client interface.
- Automated checks that read documentation text.

## Risks

- Every local operation and the current terminal session of the interactive client depend on this transport; a partial switch that leaves some path on the old socket breaks those paths silently until an end-to-end run catches it.
- The trust boundary can be widened by accident: a credential readable by others, passed together with the address, echoed in a failure message or written to a log breaks the 'only the current operating-system user' rule.
- Changing the access rule changes what the endpoint-selection expectations assert; deleting or loosening them instead of rewriting them would be read as lost coverage.
- The daemon serves requests on its own work loop; a long-lived streamed response, a slow or disconnecting client, or many simultaneous connections must not stall the loop or leave an accepted request running forever.
- Served output and events must not degrade into the client asking again; real-time delivery is a hard requirement of the release.
- The contract text currently describes the machine-local socket; if it is not updated in the same change the published contract is wrong, and because documentation is judged only by review nothing automated catches it.
- Two daemons serving different project homes, or a stale listener left on a loopback address, must not take each other's interface or be mistaken for this daemon; discovery must stay tied to the project home.
- Two clients bringing a daemon up at the same moment must still leave one daemon and one usable interface.
- The permission model for the credential differs across operating systems; only the meaning 'accessible only to the current user' can be required, not one specific mechanism.
- This task does not re-run the terminal verification of the interactive client, so a client-visible regression outside the daemon API scenarios would only be caught by the release audit, which runs the full declared end-to-end set.

## Open Questions

- None.

## Assumptions

- The documented operation set, parameters, frames, stable failure reasons and compatibility version stay as they are; only the local transport and the local access rule change.
- How a client discovers its daemon's local interface, and how the per-user credential is named and kept private to the user, are choices left to the developer.
- Real-time output, progress and live work events are delivered over the new interface as they are produced, and the client never has to ask again for what it already received, as recorded in the plan notes.
- Both loopback address families of the machine are acceptable; which of them the daemon uses is a choice left to the developer.
- The new interface is served by the same daemon process and work loop that serve the operations today.
- The local credential is created by whichever party brings the daemon up first — the running daemon or the client that starts it; both paths are acceptable.
- Existing local operation options, output shapes and machine-readable envelopes are unchanged.
- The existing scenario that exercises the endpoint-selection rule is rewritten for the new access model inside this task rather than removed; it keeps using fresh project homes and keeps exercising an untrusted listener and a silent listener under the new rule.
- The bounded wait for an unexpected listener and the connection budget used when a daemon is started keep their present values.

## Related Documents

- docs/daemon-api.md
- docs/install.md
- PLAN.md

## Revision History

- 1.0.0 — initial specification for the task 'Serve daemon client operations over HTTP on the loopback interface with automatic local access' in the engine repository.
- 1.1.0 — requirements and acceptance criteria regrouped into work packages; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — work packages now declared explicitly as five cohesive packages with integer indices, each covering at most four acceptance criteria.


## Summary

Moved the daemon's client API transport from the machine-local Unix socket to one HTTP REST interface bound only to the loopback interface, with automatic per-user local access:

- Added `src/forgel/daemon_http.py`: loopback HTTP listeners/replies (NDJSON streaming responses), HTTP request/response parsing, engine-home endpoint/credential files (`daemon.endpoint`, `daemon.token`) kept private to the current OS user, per-user access refusal, and the engine-home handshake identity.
- Rewrote `src/forgel/forwarding.py` around HTTP: `POST /v1/operations/{operation}`, `GET /v1/events`, `POST /v1/requests/{request_id}/input`, `GET /v1/handshake`; automatic credential discovery with private-file verification; refusal of untrusted/non-loopback/foreign interfaces without sending requests or context and without auto-starting a daemon in their place; bounded wait for unexpected listeners; unchanged operation execution, ordering, interruption, questions/answers, streamed output and result/failure envelopes.
- Adapted `src/forgel/event_stream.py` to the transport connection interface and `src/forgel/daemon.py` to remove the HTTP access files on stop.
- Updated `docs/daemon-api.md` and `tests/e2e/README.md` to document the loopback HTTP REST interface, automatic per-user local access, handshake identity, HTTP request/reply framing and unchanged contract behaviour.
- Rewrote existing socket-access expectations and the declared daemon API e2e contract client/scenario (`tests/e2e/run_daemon_api_e2e.py`) for the HTTP access rule, and added unit tests for credential refusal, foreign-home daemon refusal, loopback-only binding, private credential files, and dependency-free startup under `python -S`.
- Smoke-checked the rewritten daemon API e2e scenarios `endpoint_rule`, `daemon_lifecycle`, `contract_errors`, `protocol_version`, `live_delivery`, `interrupt_in_flight` and `questions_and_answers` against a real daemon; all passed.

Tests: `python3 -m unittest tests.test_daemon_api tests.test_command_forwarding tests.test_daemon_event_stream tests.test_daemon_questions_interrupt tests.test_owner_message_interruption tests.test_daemon_request_failures tests.test_daemon_lifecycle tests.test_daemon_api_e2e` (163 tests passed).

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `docs/daemon-api.md`
- `src/forgel/daemon.py`
- `src/forgel/daemon_api.py`
- `src/forgel/daemon_http.py`
- `src/forgel/event_stream.py`
- `src/forgel/forwarding.py`
- `tests/e2e/README.md`
- `tests/e2e/run_daemon_api_e2e.py`
- `tests/e2e/run_release_session_e2e.py`
- `tests/http_support.py`
- `tests/test_command_forwarding.py`
- `tests/test_daemon_api.py`
- `tests/test_daemon_api_e2e.py`
- `tests/test_daemon_event_stream.py`
- `tests/test_daemon_lifecycle.py`
- `tests/test_daemon_questions_interrupt.py`
- `tests/test_daemon_request_failures.py`
- `tests/test_owner_message_interruption.py`

## Commands

- `["wc", "-l", "src/forgel/daemon.py", "src/forgel/daemon_api.py", "src/forgel/client.py", "src/forgel/forwarding.py", "docs/daemon-api.md", "src/forgel/protocol.py", "src/forgel/event_stream.py"]` → exit 0
- `["ls", "-la", "docs"]` → exit 0
- `["ls", "-la", "docs/program", "docs/program/specs", "docs/program/plans"]` → exit 0
- `["grep", "-n", "select\\.\\|socket\\.\\|json\\.", "src/forgel/event_stream.py"]` → exit 0
- `["python3", "-m", "py_compile", "src/forgel/daemon_http.py", "src/forgel/forwarding.py", "src/forgel/event_stream.py", "src/forgel/daemon_api.py", "src/forgel/daemon.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start", "tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon", "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon", "-v"]` → exit 1
- `["ls", "-la", ".venv/lib/python3.14/site-packages"]` → exit 0
- `["env"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start", "tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon", "-v"]` → exit 0
- `["ls", "-la", "docs/program/agent/20261225050538_serve-daemon-client-operations-over-http.transcript.jsonl"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_request_failures", "tests.test_daemon_lifecycle", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_daemon_event_stream"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_daemon_event_stream"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_forwarding"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_owner_message_interruption"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api_e2e"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api", "tests.test_daemon_request_failures"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_daemon_request_failures", "tests.test_daemon_api.HttpLocalAccessTest", "tests.test_owner_message_interruption"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon", "tests.test_daemon_lock", "tests.test_cli_entry"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e", "tests.test_e2e_policy", "tests.test_e2e_layout", "tests.test_daemon_command_surface_gate", "tests.test_test_progress"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=endpoint_rule", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=protocol_version", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=contract_errors", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=live_delivery", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=interrupt_in_flight", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=questions_and_answers", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=daemon_lifecycle", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["python3", "-m", "compileall", "-q", "src/forgel", "tests"]` → exit 0
- `["python3", "-m", "ruff", "check", "src/forgel/daemon_http.py", "src/forgel/forwarding.py", "src/forgel/event_stream.py", "tests/http_support.py", "tests/test_daemon_api.py", "tests/test_daemon_request_failures.py", "tests/test_daemon_event_stream.py", "tests/test_daemon_questions_interrupt.py", "tests/test_owner_message_interruption.py", "tests/test_command_forwarding.py", "tests/e2e/run_daemon_api_e2e.py", "tests/test_daemon_api_e2e.py"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_daemon_api.ContractRejectionTest", "tests.test_daemon_api.HttpLocalAccessTest", "tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api", "tests.test_command_forwarding"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=endpoint_rule", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api_e2e", "tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed", "tests.test_daemon_api.HttpLocalAccessTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api.EndpointRuleTest", "tests.test_daemon_request_failures", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_event_stream", "tests.test_daemon_questions_interrupt"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api", "tests.test_command_forwarding", "tests.test_daemon_event_stream", "tests.test_daemon_questions_interrupt", "tests.test_owner_message_interruption", "tests.test_daemon_request_failures", "tests.test_daemon_lifecycle", "tests.test_daemon_api_e2e"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api", "tests.test_command_forwarding", "tests.test_daemon_event_stream", "tests.test_daemon_questions_interrupt", "tests.test_owner_message_interruption", "tests.test_daemon_request_failures", "tests.test_daemon_lifecycle", "tests.test_daemon_api_e2e"]` → exit 0

## Final Test Output

```
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once (0.382s)
FORGEL_TEST_EVENT {"duration": 0.38157, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract (0.362s)
FORGEL_TEST_EVENT {"duration": 0.362026, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract (0.419s)
FORGEL_TEST_EVENT {"duration": 0.418616, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract (0.116s)
FORGEL_TEST_EVENT {"duration": 0.115842, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract (0.118s)
FORGEL_TEST_EVENT {"duration": 0.118029, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing
passed tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing (0.110s)
running tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result
FORGEL_TEST_EVENT {"duration": 0.110102, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result (0.112s)
running tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result
FORGEL_TEST_EVENT {"duration": 0.111827, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result (0.470s)
FORGEL_TEST_EVENT {"duration": 0.470037, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_finish"}
running tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads (0.120s)
running tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result
FORGEL_TEST_EVENT {"duration": 0.119777, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result (0.106s)
FORGEL_TEST_EVENT {"duration": 0.105509, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch
passed tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch (0.218s)
FORGEL_TEST_EVENT {"duration": 0.218157, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used
passed tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used (0.217s)
FORGEL_TEST_EVENT {"duration": 0.216889, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client
passed tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client (0.123s)
FORGEL_TEST_EVENT {"duration": 0.123449, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving
passed tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving (0.110s)
running tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured
FORGEL_TEST_EVENT {"duration": 0.109601, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_start"}
passed tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured (0.118s)
running tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly
FORGEL_TEST_EVENT {"duration": 0.118047, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_start"}
passed tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly (0.100s)
FORGEL_TEST_EVENT {"duration": 0.099954, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_start"}
running tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line
passed tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line (0.009s)
running tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract
FORGEL_TEST_EVENT {"duration": 0.008672, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.8e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.5e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_finish"}
passed tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract (0.000s)
running tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one
passed tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one (0.000s)
running tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_start"}
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it (5.168s)
FORGEL_TEST_EVENT {"duration": 5.167593, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_start"}
running tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017633, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_finish"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object", "type": "test_start"}
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object (0.350s)
FORGEL_TEST_EVENT {"duration": 0.350268, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object", "type": "test_finish"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.280258, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer", "type": "test_finish"}
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer (0.280s)
running tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text", "type": "test_start"}
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text (0.361s)
FORGEL_TEST_EVENT {"duration": 0.36129, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout", "type": "test_start"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout (0.155s)
FORGEL_TEST_EVENT {"duration": 0.155473, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint (4.160s)
FORGEL_TEST_EVENT {"duration": 4.160171, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused
passed tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused (0.204s)
running tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener
FORGEL_TEST_EVENT {"duration": 0.204021, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener (0.214s)
FORGEL_TEST_EVENT {"duration": 0.214361, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start (0.205s)
running tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short
FORGEL_TEST_EVENT {"duration": 0.205227, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short (0.986s)
FORGEL_TEST_EVENT {"duration": 0.985897, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed
passed tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002341, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon
passed tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon (22.376s)
FORGEL_TEST_EVENT {"duration": 22.37629, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time
passed tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time (0.511s)
FORGEL_TEST_EVENT {"duration": 0.511443, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing
passed tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing (0.205s)
FORGEL_TEST_EVENT {"duration": 0.205289, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused
passed tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused (0.206s)
running tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private
FORGEL_TEST_EVENT {"duration": 0.205914, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private (0.116s)
FORGEL_TEST_EVENT {"duration": 0.116138, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait
passed tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait (0.504s)
FORGEL_TEST_EVENT {"duration": 0.503983, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one (0.215s)
FORGEL_TEST_EVENT {"duration": 0.215381, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one", "type": "test_finish"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012853, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing (0.118s)
running tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface
FORGEL_TEST_EVENT {"duration": 0.117906, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010743, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface", "type": "test_finish"}
running tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library (0.311s)
FORGEL_TEST_EVENT {"duration": 0.311101, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon (3.145s)
FORGEL_TEST_EVENT {"duration": 3.144634, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine (3.390s)
FORGEL_TEST_EVENT {"duration": 3.390341, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged (3.255s)
FORGEL_TEST_EVENT {"duration": 3.254882, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input (2.978s)
FORGEL_TEST_EVENT {"duration": 2.978455, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it
passed tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it (3.440s)
FORGEL_TEST_EVENT {"duration": 3.439888, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it
passed tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it (5.275s)
FORGEL_TEST_EVENT {"duration": 5.27492, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline (27.763s)
FORGEL_TEST_EVENT {"duration": 27.762539, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen
passed tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen (2.026s)
FORGEL_TEST_EVENT {"duration": 2.026307, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged
passed tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged (0.001s)
running tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing
FORGEL_TEST_EVENT {"duration": 0.001073, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing (0.507s)
FORGEL_TEST_EVENT {"duration": 0.5069, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged (0.464s)
FORGEL_TEST_EVENT {"duration": 0.463647, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon
passed tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon (0.248s)
FORGEL_TEST_EVENT {"duration": 0.248075, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure
passed tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure (2.598s)
FORGEL_TEST_EVENT {"duration": 2.598077, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order (0.043s)
FORGEL_TEST_EVENT {"duration": 0.042621, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message
passed tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message (0.038s)
FORGEL_TEST_EVENT {"duration": 0.038427, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018393, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state (3.260s)
FORGEL_TEST_EVENT {"duration": 3.259713, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once (0.122s)
FORGEL_TEST_EVENT {"duration": 0.122286, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop
passed tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop (1.799s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order
FORGEL_TEST_EVENT {"duration": 1.798794, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order (0.221s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps
FORGEL_TEST_EVENT {"duration": 0.220802, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps (0.081s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon
FORGEL_TEST_EVENT {"duration": 0.081488, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon (0.023s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs
FORGEL_TEST_EVENT {"duration": 0.022976, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010286, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one
passed tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one (0.409s)
FORGEL_TEST_EVENT {"duration": 0.409201, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest", "type": "test_start"}
running tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest
passed tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001067, "status": "passed", "test": "tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers", "type": "test_start"}
running tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers
passed tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers (0.038s)
FORGEL_TEST_EVENT {"duration": 0.038351, "status": "passed", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers", "type": "test_finish"}
running tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang", "type": "test_start"}
passed tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013691, "status": "passed", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion", "type": "test_start"}
running tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion
passed tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion (0.487s)
running tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every
FORGEL_TEST_EVENT {"duration": 0.487329, "status": "passed", "test": "tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every", "type": "test_start"}
passed tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every (0.888s)
FORGEL_TEST_EVENT {"duration": 0.888498, "status": "passed", "test": "tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every", "type": "test_finish"}
running tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events", "type": "test_start"}
passed tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events (0.374s)
FORGEL_TEST_EVENT {"duration": 0.373849, "status": "passed", "test": "tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events", "type": "test_start"}
running tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events
passed tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events (0.330s)
running tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client
FORGEL_TEST_EVENT {"duration": 0.329918, "status": "passed", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client", "type": "test_start"}
passed tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client (0.492s)
running tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running
FORGEL_TEST_EVENT {"duration": 0.492433, "status": "passed", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running", "type": "test_start"}
passed tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running (0.504s)
FORGEL_TEST_EVENT {"duration": 0.504169, "status": "passed", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly", "type": "test_start"}
running tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly
passed tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly (0.189s)
running tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream
FORGEL_TEST_EVENT {"duration": 0.188762, "status": "passed", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream", "type": "test_start"}
passed tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream (0.515s)
FORGEL_TEST_EVENT {"duration": 0.514999, "status": "passed", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_client_issued_request_carries_an_id_and_is_interrupted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_client_issued_request_carries_an_id_and_is_interrupted", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_client_issued_request_carries_an_id_and_is_interrupted (0.345s)
FORGEL_TEST_EVENT {"duration": 0.344563, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_client_issued_request_carries_an_id_and_is_interrupted", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it (0.793s)
FORGEL_TEST_EVENT {"duration": 0.793105, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted (0.341s)
FORGEL_TEST_EVENT {"duration": 0.341267, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused", "type": "test_start"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused (0.342s)
FORGEL_TEST_EVENT {"duration": 0.341574, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session (0.376s)
FORGEL_TEST_EVENT {"duration": 0.375649, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing (1.002s)
FORGEL_TEST_EVENT {"duration": 1.001788, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes", "type": "test_start"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes (0.631s)
FORGEL_TEST_EVENT {"duration": 0.630946, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_outcomes_are_distinct_and_only_accepted_stops
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_outcomes_are_distinct_and_only_accepted_stops", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_outcomes_are_distinct_and_only_accepted_stops (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013823, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_outcomes_are_distinct_and_only_accepted_stops", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing", "type": "test_start"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing (0.081s)
FORGEL_TEST_EVENT {"duration": 0.08107, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_declined_planner_question_resumes_the_plan_when_answered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_declined_planner_question_resumes_the_plan_when_answered", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_declined_planner_question_resumes_the_plan_when_answered (0.144s)
FORGEL_TEST_EVENT {"duration": 0.143551, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_declined_planner_question_resumes_the_plan_when_answered", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles (0.097s)
FORGEL_TEST_EVENT {"duration": 0.096502, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once (0.116s)
FORGEL_TEST_EVENT {"duration": 0.115894, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue (0.100s)
FORGEL_TEST_EVENT {"duration": 0.100268, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open (0.152s)
FORGEL_TEST_EVENT {"duration": 0.151741, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_settled_answers_and_declines_keep_their_existing_semantics", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_settled_answers_and_declines_keep_their_existing_semantics
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_settled_answers_and_declines_keep_their_existing_semantics (0.111s)
FORGEL_TEST_EVENT {"duration": 0.111455, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_settled_answers_and_declines_keep_their_existing_semantics", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once (0.096s)
FORGEL_TEST_EVENT {"duration": 0.096109, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope (0.128s)
FORGEL_TEST_EVENT {"duration": 0.127979, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions (0.086s)
FORGEL_TEST_EVENT {"duration": 0.085641, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content (0.093s)
FORGEL_TEST_EVENT {"duration": 0.093232, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_reading_an_empty_scope_succeeds_and_says_there_are_none", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_reading_an_empty_scope_succeeds_and_says_there_are_none
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_reading_an_empty_scope_succeeds_and_says_there_are_none (0.086s)
FORGEL_TEST_EVENT {"duration": 0.085776, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_reading_an_empty_scope_succeeds_and_says_there_are_none", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_the_active_project_never_decides_the_question_scope", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_the_active_project_never_decides_the_question_scope
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_the_active_project_never_decides_the_question_scope (0.092s)
FORGEL_TEST_EVENT {"duration": 0.091707, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_the_active_project_never_decides_the_question_scope", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors (0.121s)
FORGEL_TEST_EVENT {"duration": 0.121308, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues (1.284s)
FORGEL_TEST_EVENT {"duration": 1.284065, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once (0.417s)
FORGEL_TEST_EVENT {"duration": 0.416576, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap", "type": "test_start"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap (1.162s)
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action
FORGEL_TEST_EVENT {"duration": 1.161656, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action (0.995s)
FORGEL_TEST_EVENT {"duration": 0.994843, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing (0.730s)
FORGEL_TEST_EVENT {"duration": 0.730252, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues (0.657s)
FORGEL_TEST_EVENT {"duration": 0.657409, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state (0.846s)
FORGEL_TEST_EVENT {"duration": 0.845971, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_release_change_message_replans_the_running_release_at_the_boundary
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_release_change_message_replans_the_running_release_at_the_boundary", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_release_change_message_replans_the_running_release_at_the_boundary (1.242s)
FORGEL_TEST_EVENT {"duration": 1.241566, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_release_change_message_replans_the_running_release_at_the_boundary", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements (0.999s)
FORGEL_TEST_EVENT {"duration": 0.998625, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled (0.699s)
FORGEL_TEST_EVENT {"duration": 0.698723, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported (0.661s)
FORGEL_TEST_EVENT {"duration": 0.660935, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported (0.660s)
FORGEL_TEST_EVENT {"duration": 0.659616, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues (0.701s)
FORGEL_TEST_EVENT {"duration": 0.701211, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished (0.635s)
FORGEL_TEST_EVENT {"duration": 0.634966, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task (0.908s)
FORGEL_TEST_EVENT {"duration": 0.907616, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order (0.776s)
FORGEL_TEST_EVENT {"duration": 0.776109, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes (0.873s)
FORGEL_TEST_EVENT {"duration": 0.873445, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state (0.877s)
FORGEL_TEST_EVENT {"duration": 0.876985, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles (0.756s)
FORGEL_TEST_EVENT {"duration": 0.756134, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles", "type": "test_finish"}
running tests.test_daemon_request_failures.DaemonIterationFailureTest.test_a_failed_iteration_is_reported_and_the_loop_keeps_serving
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_request_failures.DaemonIterationFailureTest.test_a_failed_iteration_is_reported_and_the_loop_keeps_serving", "type": "test_start"}
passed tests.test_daemon_request_failures.DaemonIterationFailureTest.test_a_failed_iteration_is_reported_and_the_loop_keeps_serving (0.022s)
running tests.test_daemon_request_failures.RequestFailureTest.test_a_ledger_failure_while_tracking_still_serves_the_request
FORGEL_TEST_EVENT {"duration": 0.022167, "status": "passed", "test": "tests.test_daemon_request_failures.DaemonIterationFailureTest.test_a_failed_iteration_is_reported_and_the_loop_keeps_serving", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_request_failures.RequestFailureTest.test_a_ledger_failure_while_tracking_still_serves_the_request", "type": "test_start"}
passed tests.test_daemon_request_failures.RequestFailureTest.test_a_ledger_failure_while_tracking_still_serves_the_request (0.038s)
FORGEL_TEST_EVENT {"duration": 0.037883, "status": "passed", "test": "tests.test_daemon_request_failures.RequestFailureTest.test_a_ledger_failure_while_tracking_still_serves_the_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_request_failures.RequestFailureTest.test_a_request_served_at_a_step_boundary_is_answered_on_failure", "type": "test_start"}
running tests.test_daemon_request_failures.RequestFailureTest.test_a_request_served_at_a_step_boundary_is_answered_on_failure
passed tests.test_daemon_request_failures.RequestFailureTest.test_a_request_served_at_a_step_boundary_is_answered_on_failure (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009135, "status": "passed", "test": "tests.test_daemon_request_failures.RequestFailureTest.test_a_request_served_at_a_step_boundary_is_answered_on_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_request_failures.RequestFailureTest.test_an_internal_failure_is_reported_and_the_loop_keeps_serving", "type": "test_start"}
running tests.test_daemon_request_failures.RequestFailureTest.test_an_internal_failure_is_reported_and_the_loop_keeps_serving
passed tests.test_daemon_request_failures.RequestFailureTest.test_an_internal_failure_is_reported_and_the_loop_keeps_serving (0.043s)
FORGEL_TEST_EVENT {"duration": 0.043268, "status": "passed", "test": "tests.test_daemon_request_failures.RequestFailureTest.test_an_internal_failure_is_reported_and_the_loop_keeps_serving", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_request_failures.RequestFailureTest.test_an_os_error_while_serving_is_reported_not_dropped", "type": "test_start"}
running tests.test_daemon_request_failures.RequestFailureTest.test_an_os_error_while_serving_is_reported_not_dropped
passed tests.test_daemon_request_failures.RequestFailureTest.test_an_os_error_while_serving_is_reported_not_dropped (0.038s)
FORGEL_TEST_EVENT {"duration": 0.038335, "status": "passed", "test": "tests.test_daemon_request_failures.RequestFailureTest.test_an_os_error_while_serving_is_reported_not_dropped", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_a_stop_that_cannot_end_the_worker_fails_with_its_reason
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_a_stop_that_cannot_end_the_worker_fails_with_its_reason", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_a_stop_that_cannot_end_the_worker_fails_with_its_reason (1.264s)
FORGEL_TEST_EVENT {"duration": 1.263629, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_a_stop_that_cannot_end_the_worker_fails_with_its_reason", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_all_three_lifecycle_operations_are_recognised
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_all_three_lifecycle_operations_are_recognised", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_all_three_lifecycle_operations_are_recognised (1.541s)
FORGEL_TEST_EVENT {"duration": 1.541483, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_all_three_lifecycle_operations_are_recognised", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_failures_carry_their_reason_and_a_non_success_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_failures_carry_their_reason_and_a_non_success_outcome", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_failures_carry_their_reason_and_a_non_success_outcome (0.027s)
FORGEL_TEST_EVENT {"duration": 0.027126, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_failures_carry_their_reason_and_a_non_success_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_start_after_stop_starts_a_fresh_worker", "type": "test_start"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_start_after_stop_starts_a_fresh_worker
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_start_after_stop_starts_a_fresh_worker (1.516s)
FORGEL_TEST_EVENT {"duration": 1.516426, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_start_after_stop_starts_a_fresh_worker", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_and_stop_answer_in_a_completely_empty_home
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_and_stop_answer_in_a_completely_empty_home", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_and_stop_answer_in_a_completely_empty_home (1.987s)
FORGEL_TEST_EVENT {"duration": 1.986904, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_and_stop_answer_in_a_completely_empty_home", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_does_not_start_a_worker_when_none_runs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_does_not_start_a_worker_when_none_runs", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_does_not_start_a_worker_when_none_runs (0.823s)
FORGEL_TEST_EVENT {"duration": 0.823287, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_does_not_start_a_worker_when_none_runs", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_reports_running_with_unknown_version_for_an_older_worker
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_reports_running_with_unknown_version_for_an_older_worker", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_reports_running_with_unknown_version_for_an_older_worker (0.686s)
FORGEL_TEST_EVENT {"duration": 0.685582, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_reports_running_with_unknown_version_for_an_older_worker", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_with_no_worker_is_a_successful_not_running_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_with_no_worker_is_a_successful_not_running_answer", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_with_no_worker_is_a_successful_not_running_answer (0.581s)
FORGEL_TEST_EVENT {"duration": 0.581407, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_with_no_worker_is_a_successful_not_running_answer", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_with_running_worker_names_version_and_leaves_it_running
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_with_running_worker_names_version_and_leaves_it_running", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_with_running_worker_names_version_and_leaves_it_running (4.234s)
FORGEL_TEST_EVENT {"duration": 4.233877, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_with_running_worker_names_version_and_leaves_it_running", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_an_unrelated_process
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_an_unrelated_process", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_an_unrelated_process (0.408s)
FORGEL_TEST_EVENT {"duration": 0.407991, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_an_unrelated_process", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_another_engine_worker
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_another_engine_worker", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_another_engine_worker (1.194s)
FORGEL_TEST_EVENT {"duration": 1.194262, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_another_engine_worker", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_the_process_that_issued_the_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_the_process_that_issued_the_request", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_the_process_that_issued_the_request (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020118, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_the_process_that_issued_the_request", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_removes_only_the_endpoint_of_the_worker_it_ends
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_removes_only_the_endpoint_of_the_worker_it_ends", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_removes_only_the_endpoint_of_the_worker_it_ends (0.808s)
FORGEL_TEST_EVENT {"duration": 0.808138, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_removes_only_the_endpoint_of_the_worker_it_ends", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_skips_cleanup_that_would_hold_the_worker_past_its_limit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_skips_cleanup_that_would_hold_the_worker_past_its_limit", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_skips_cleanup_that_would_hold_the_worker_past_its_limit (0.754s)
FORGEL_TEST_EVENT {"duration": 0.754477, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_skips_cleanup_that_would_hold_the_worker_past_its_limit", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_with_no_worker_succeeds_repeats_and_starts_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_with_no_worker_succeeds_repeats_and_starts_nothing", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_with_no_worker_succeeds_repeats_and_starts_nothing (5.513s)
FORGEL_TEST_EVENT {"duration": 5.513123, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_with_no_worker_succeeds_repeats_and_starts_nothing", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_with_running_worker_ends_it_and_status_reports_none
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_with_running_worker_ends_it_and_status_reports_none", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_with_running_worker_ends_it_and_status_reports_none (1.180s)
FORGEL_TEST_EVENT {"duration": 1.18008, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_with_running_worker_ends_it_and_status_reports_none", "type": "test_finish"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000732, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_finish"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared (0.040s)
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour
FORGEL_TEST_EVENT {"duration": 0.040337, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.033884, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour (0.034s)
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out
FORGEL_TEST_EVENT {"duration": 0.0015, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out (0.035s)
FORGEL_TEST_EVENT {"duration": 0.03521, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression (0.037s)
FORGEL_TEST_EVENT {"duration": 0.037124, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression (0.034s)
FORGEL_TEST_EVENT {"duration": 0.033758, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression (0.036s)
FORGEL_TEST_EVENT {"duration": 0.036195, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression (0.032s)
FORGEL_TEST_EVENT {"duration": 0.032143, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression (0.034s)
FORGEL_TEST_EVENT {"duration": 0.033783, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression (0.033s)
FORGEL_TEST_EVENT {"duration": 0.033181, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression (0.036s)
FORGEL_TEST_EVENT {"duration": 0.035661, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression (0.033s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails
FORGEL_TEST_EVENT {"duration": 0.033369, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails (0.035s)
FORGEL_TEST_EVENT {"duration": 0.034681, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails (0.033s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds
FORGEL_TEST_EVENT {"duration": 0.032822, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds (0.033s)
FORGEL_TEST_EVENT {"duration": 0.032996, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails
FORGEL_TEST_EVENT {"duration": 0.032276, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails (0.032s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed (0.035s)
FORGEL_TEST_EVENT {"duration": 0.035315, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_finish"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour (0.031s)
FORGEL_TEST_EVENT {"duration": 0.031125, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour (0.036s)
FORGEL_TEST_EVENT {"duration": 0.035905, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out (0.033s)
FORGEL_TEST_EVENT {"duration": 0.032829, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for (0.032s)
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused
FORGEL_TEST_EVENT {"duration": 0.031717, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused (0.032s)
FORGEL_TEST_EVENT {"duration": 0.032231, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario (0.034s)
FORGEL_TEST_EVENT {"duration": 0.034326, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_finish"}

----------------------------------------------------------------------
Ran 163 tests in 149.531s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 163, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- run: ['wc', '-l', 'src/forgel/daemon.py', 'src/forgel/daemon_api.py', 'src/forgel/client.py', 'src/forgel/forwarding.py', 'docs/daemon-api.md', 'src/forgel/protocol.py', 'src/forgel/event_stream.py'] — Size up the core files to plan reading
- search_files: socket|AF_UNIX|daemon\.sock|SOCK_STREAM @ src/forgel — Locate the current socket transport implementation
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/client.py
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/event_stream.py
- read_file: src/forgel/event_stream.py
- read_file: src/forgel/daemon_api.py
- read_file: src/forgel/daemon_api.py
- read_file: src/forgel/daemon_api.py
- read_file: src/forgel/daemon_api.py
- read_file: src/forgel/event_stream.py
- read_file: docs/daemon-api.md
- search_files: socket_paths|endpoint_trust|standard_socket_path|alternate_socket_path|socket_path\(|daemon\.sock|AF_UNIX|FrameReader|_Sender|_SocketOutput|_SocketInput @ . — Find all references to the socket transport across code and tests
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: docs/daemon-api.md
- read_file: docs/daemon-api.md
- read_file: docs/daemon-api.md
- search_files: DaemonRequestServer|serve_pending|take_pending_request|take_deferred|defer_request|execute_request|stream\.subscribe|\.wait\(|forwarding\. @ src/forgel/daemon.py — Locate how the daemon drives its request server
- search_files: forwarding\.(socket|endpoint|_connect|DaemonUnavailable)|forwarding import @ tests — Find test references to the current endpoint API
- search_files: credential|loopback|HTTP REST|local access @ docs — Check plan and program notes about the HTTP local access design
- list_files — List program artifacts for plan notes and specs
- read_file: .forgelpaths
- bash: ls -la && ls docs && ls docs/program 2>/dev/null | head; cat .forgelpaths — Inspect repository root and paths file
- run: ['ls', '-la', 'docs'] — Check docs directory including hidden/untracked program artifacts
- run: ['ls', '-la', 'docs/program', 'docs/program/specs', 'docs/program/plans'] — Find the plan and related notes for this release
- read_file: docs/program/plans/20261225005630_migrate-the-daemon-api-from-a-local-unix.md
- search_files: endpoint|credential|token|header|/api|Authorization|localhost|127\.0\.0\.1|port|route|path @ docs/program/specs/20261225050538_document-the-http-rest-daemon-api-contra.md — Find expected HTTP contract naming and shape for later tasks
- read_file: docs/program/specs/20261225050538_document-the-http-rest-daemon-api-contra.md
- read_file: docs/program/specs/20261225050538_make-clients-connect-to-a-remote-daemon-.md
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/test_daemon_api_e2e.py
- read_file: src/forgel/daemon.py
- read_file: src/forgel/daemon.py
- read_file: src/forgel/event_stream.py
- search_files: take_pending_request|defer_request|stream\.subscribe|request_handle|poll_request|interrupt_request @ src/forgel — Understand how interrupt and deferred requests are served during an operation
- read_file: src/forgel/api_requests.py
- read_file: src/forgel/preemption.py
- read_file: src/forgel/preemption.py
- read_file: tests/test_daemon_api.py
- read_file: tests/test_daemon_api.py
- read_file: tests/test_daemon_api.py
- search_files: socket\.socket|socketpair|\.connect\(|accept\(\)|sendall\( @ tests — Inventory direct socket usage in tests that must move to HTTP
- read_file: src/forgel/preemption.py
- read_file: src/forgel/daemon.py
- read_file: tests/test_command_forwarding.py
- read_file: tests/test_command_forwarding.py
- read_file: tests/test_daemon_request_failures.py
- read_file: tests/test_daemon_api.py
- read_file: tests/test_daemon_api.py
- read_file: tests/test_daemon_api.py
- read_file: tests/test_daemon_api.py
- read_file: tests/test_daemon_api.py
- read_file: tests/test_daemon_event_stream.py
- read_file: tests/test_daemon_event_stream.py
- read_file: tests/test_daemon_event_stream.py
- read_file: tests/test_daemon_event_stream.py
- read_file: tests/test_daemon_questions_interrupt.py
- read_file: tests/test_daemon_questions_interrupt.py
- read_file: tests/test_owner_message_interruption.py
- read_file: tests/test_owner_message_interruption.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- search_files: \.raw\(|endpoint|socket|protocol_version|_frame\(|send_raw\( @ tests/e2e/run_daemon_api_e2e.py — Find e2e client uses of raw frames, endpoints and protocol scenarios
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- search_files: endpoint_rule|_endpoint|endpoint_closed|standard|alternate|silent|unexpected @ tests/test_daemon_api_e2e.py — Find unit expectations over the e2e endpoint-rule scenario
- search_files: forwarding\.socket_path|daemon\.sock|socket_path\( @ tests/e2e/run_release_session_e2e.py — Check other e2e use of the socket endpoint
- search_files: daemon endpoint|endpoint|socket @ tests *.py — Find test expectations about endpoint wording
- search_files: daemon\.sock|socket|stream socket|Unix @ docs *.md — Find documentation that describes the old socket interface
- search_files: could not listen|could not be made private|not answering on|could not open @ tests — Check tests asserting daemon/server failure wording
- search_files: README|daemon\.sock|daemon endpoint|socket @ docs/install.md — Check install documentation for daemon interface mentions
- search_files: _SocketInput|_SocketOutput|_Sender|FrameReader|DaemonRequestServer|serve_pending|take_pending_request|defer_request|answer_failure|_execute_request @ tests — Inventory test references to internal transport classes before refactoring
- read_file: tests/test_daemon_api.py
- read_file: tests/test_daemon_api.py
- read_file: tests/test_command_forwarding.py
- read_file: tests/test_command_forwarding.py
- read_file: tests/test_command_forwarding.py
- write_file: src/forgel/daemon_http.py — Create the HTTP transport module for the daemon API and local access
- edit_file: src/forgel/daemon_api.py — Expose version validation for the HTTP input route
- edit_file: src/forgel/event_stream.py — Send event frames through the transport connection interface
- edit_file: src/forgel/event_stream.py — Ask the transport connection whether the stream peer is gone
- edit_file: src/forgel/event_stream.py — Reject a stream subscription through the transport connection
- run: ['grep', '-n', 'select\\.\\|socket\\.\\|json\\.', 'src/forgel/event_stream.py'] — Check unused imports after event stream transport change
- edit_file: src/forgel/event_stream.py — Drop imports the event stream no longer uses
- edit_file: src/forgel/event_stream.py — Type the stream connection as the transport interface
- edit_file: src/forgel/event_stream.py — Type the subscribe connection as the transport interface
- write_file: src/forgel/forwarding.py — Rewrite forwarding for the HTTP transport, local access and unchanged contract behaviour
- edit_file: src/forgel/daemon.py — Track the daemon's local HTTP files when stopping the daemon
- edit_file: src/forgel/daemon.py — Report the local HTTP interface failure clearly
- edit_file: src/forgel/forwarding.py — Keep a failed send from raising into its caller
- edit_file: src/forgel/forwarding.py — Let the stdin thread end quietly on any transport failure
- run: ['python3', '-m', 'py_compile', 'src/forgel/daemon_http.py', 'src/forgel/forwarding.py', 'src/forgel/event_stream.py', 'src/forgel/daemon_api.py', 'src/forgel/daemon.py'] — Check the modified modules compile
- write_file: tests/http_support.py — Add a test-side HTTP client for exercising the new daemon interface
- edit_file: tests/http_support.py — Accept either an engine home or its endpoint path in the test client
- search_files: import (http_support|scenario_progress)|from tests import|from tests\. @ tests — Check how test support modules are imported in this suite
- edit_file: tests/test_daemon_api.py — Use the HTTP test client in the daemon API tests
- edit_file: tests/test_daemon_api.py — Wait for the daemon's local HTTP endpoint record in the shared fixture
- edit_file: tests/test_daemon_api.py — Move the shared operation exchange helper onto HTTP
- edit_file: src/forgel/daemon_http.py — Report the offered contract version faithfully from its header value
- edit_file: tests/test_daemon_api.py — Rewrite malformed and version rejection tests for the HTTP request form
- edit_file: tests/test_daemon_api.py — Rewrite the incompatible-daemon tests against fake HTTP listeners
- edit_file: tests/test_daemon_api.py — Rewrite the endpoint-selection tests for the loopback HTTP access rule
- search_files: socket_path|_connect_endpoint|AF_UNIX|FrameReader|daemon\.sock|hashlib|socket\.socket @ tests/test_daemon_api.py — Find remaining socket-era references in the daemon API tests
- edit_file: tests/test_daemon_api.py — Drop the unused digest import
- edit_file: tests/test_daemon_api.py — Assert no local HTTP endpoint record is left behind
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads', '-v'] — Smoke-test the HTTP operation path before updating the remaining tests
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api'] — Run the daemon API test module to find remaining failures
- context_page: obs-121 page 3 — Read the error details from the daemon API test run
- search_files: need_stdin|stdin|input_lines|send_input @ tests/e2e/run_daemon_api_e2e.py — Check how the contract e2e client supplies answer input
- search_files: stdin_lines|stdin.*present.*True|present.*True @ tests — Find unit tests that exercise answer input over the contract
- run: ['python3', '-c', "import json, os, shutil, socket\nfrom pathlib import Path\nfrom forgel import daemon_http, forwarding, daemon\nroot=Path('tmp/http-probe'); shutil.rmtree(root, ignore_errors=True); home=root/'home'; home.mkdir(parents=True)\ns=socket.socket(); s.bind(('127.0.0.1',0)); s.listen(1); port=s.getsockname()[1]; s.close()\ndaemon_http.write_private_file(daemon_http.credential_path(home),'old-token\\n')\ndaemon_http.write_private_file(daemon_http.endpoint_path(home), json.dumps({'address':'127.0.0.1','port':port})+'\\n')\nprint('forward code', forwarding.forward(['projects','--json','--home',str(home)]))\nlog=home/'daemon.log'\nprint('LOG', log.read_text() if log.exists() else 'none')\nprint('endpoint', daemon_http.endpoint_path(home).exists())\n"] — Reproduce the stale endpoint start failure and read the daemon log
- read_file: src/forgel/daemon.py
- read_file: tests/__init__.py
- edit_file: tests/test_daemon_api.py — Surface the daemon log when a stale record does not start a daemon
- edit_file: tests/test_daemon_api.py — Name the request so its answer input has an identifier
- edit_file: tests/test_daemon_api.py — Let the fake daemon handle simultaneous test connections
- read_file: tests/test_daemon_api.py
- edit_file: tests/test_daemon_api.py — Remove the superseded single-connection fake handler
- edit_file: tests/test_daemon_api.py — Handle the probe and handshake connections independently in the non-daemon listener test
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start', 'tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon', 'tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract', '-v'] — Re-run the three failing daemon API tests
- search_files: class Settings|def from_env|home @ src/forgel/config.py — Check how the engine home path is normalized
- search_files: running iteration @ src/forgel — Find where the daemon logs this line to understand the stale start
- edit_file: tests/test_daemon_api.py — Include the home listing in the stale-start assertion for diagnosis
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon', '-v'] — Re-run the stale endpoint start test with diagnostics
- run: ['ls', '-la', '.venv/lib/python3.14/site-packages'] — Check whether forgel is installed as a copy in the virtual environment
- run: ['env'] — Inspect PYTHONPATH and virtual environment settings
- edit_file: tests/test_daemon_api.py — Keep the spawn environment's relative PYTHONPATH valid in the forwarded call
- edit_file: tests/test_daemon_api.py — Restore the focused stale-start assertion
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start', 'tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon', '-v'] — Re-run the two endpoint rule tests after the spawn-path fix
- edit_file: tests/test_daemon_api.py — Stop the fake listener thread before waiting on its join
- edit_file: tests/http_support.py — Add a helper to read the terminal result of an open operation
- write_file: tests/test_daemon_request_failures.py — Move the daemon request-failure tests onto the HTTP interface
- context_page: obs-55 page 2 — Recover the second half of the request-failure tests I replaced
- search_files: iteration failed|failed iteration|max_cycles=2|run_daemon\( @ tests — Find related coverage of daemon iteration failure to rewrite the test faithfully
- search_files: DaemonIterationFailureTest|iteration never takes the daemon down|def test_.*iteration @ docs/program/agent — Search the task transcript for the original test content I replaced
- run: ['ls', '-la', 'docs/program/agent/20261225050538_serve-daemon-client-operations-over-http.transcript.jsonl'] — Check the task transcript file for the recovered file content
- search_files: DaemonIteration|0235\| @ docs/program/agent/20261225050538_serve-daemon-client-operations-over-http.transcript.jsonl — Look for the original second half of the test file in the transcript
- search_files: DaemonIterationFailureTest|test_daemon_request_failures @ docs — Search program artifacts for the original test name
- search_files: DaemonIterationFailureTest @ . — Search the repository tree for any other copy of the original test
- search_files: _exchange\(|_exchange_async\(|_SayConnection\(|_daemon\(|socket_path|stdin_lines|_Sender @ tests/test_daemon_questions_interrupt.py — Inventory the questions/interrupt test helpers and calls
- read_file: tests/test_daemon_questions_interrupt.py
- read_file: tests/test_daemon_questions_interrupt.py
- read_file: tests/test_daemon_questions_interrupt.py
- read_file: tests/test_daemon_questions_interrupt.py
- read_file: tests/test_daemon_questions_interrupt.py
- edit_file: tests/test_daemon_questions_interrupt.py — Move the question and interrupt exchange helper onto HTTP
- edit_file: tests/test_daemon_questions_interrupt.py — Wait for the daemon's local HTTP endpoint record in the question tests
- edit_file: tests/test_daemon_questions_interrupt.py — Keep the streaming say connection open over HTTP
- read_file: tests/test_daemon_questions_interrupt.py
- edit_file: tests/test_daemon_questions_interrupt.py — Import the HTTP transport and test client for question tests
- edit_file: tests/test_daemon_questions_interrupt.py — Use the shared HTTP test client in the question tests
- edit_file: tests/test_daemon_questions_interrupt.py — Describe the transport the question tests now use
- edit_file: tests/test_owner_message_interruption.py — Move the owner-message test helpers onto the HTTP interface
- edit_file: tests/test_owner_message_interruption.py — Wait for the daemon's endpoint record in the owner-message tests
- edit_file: tests/test_owner_message_interruption.py — Wait for the endpoint record in the second owner-message helper
- search_files: socket_path|FrameReader|from forgel import|^from tests @ tests/test_owner_message_interruption.py — Find remaining socket references and imports in the owner-message tests
- edit_file: tests/test_owner_message_interruption.py — Import the HTTP response reader in the owner-message tests
- edit_file: tests/test_owner_message_interruption.py — Use the shared HTTP test client in the owner-message tests
- edit_file: tests/test_owner_message_interruption.py — Wait for the daemon endpoint record before reading replies
- search_files: socket_path|server\.path|server\.socket|AF_UNIX|FrameReader|_open_request|_read_reply|daemon\.sock|socket\.socket @ tests/test_command_forwarding.py — Find all socket-era code in the command forwarding tests
- read_file: tests/test_command_forwarding.py
- read_file: tests/test_command_forwarding.py
- read_file: tests/test_command_forwarding.py
- read_file: tests/test_command_forwarding.py
- edit_file: tests/test_command_forwarding.py — Import the HTTP test client in the forwarding tests
- edit_file: tests/test_command_forwarding.py — Move the forwarding protocol helpers onto HTTP
- edit_file: tests/test_command_forwarding.py — Open forwarded requests on the daemon's local HTTP endpoint
- edit_file: tests/test_command_forwarding.py — Wait for forwarded HTTP requests to be accepted before draining
- edit_file: tests/test_command_forwarding.py — Close queued HTTP responses when the server stops
- search_files: socket_path|daemon\.sock @ tests/test_command_forwarding.py — Locate the remaining socket-era references after helper changes
- read_file: tests/test_command_forwarding.py
- read_file: tests/test_command_forwarding.py
- read_file: tests/test_command_forwarding.py
- edit_file: tests/test_command_forwarding.py — Wait for and use the daemon's local HTTP endpoint in the loop test
- edit_file: tests/test_command_forwarding.py — Wait for the endpoint record in the checkpoint test
- edit_file: tests/test_command_forwarding.py — Assert the daemon recorded its HTTP endpoint after auto-start
- edit_file: tests/test_command_forwarding.py — Assert the direct report leaves no daemon endpoint record
- edit_file: tests/test_command_forwarding.py — Assert the read-only report records no daemon endpoint
- edit_file: tests/test_command_forwarding.py — Assert the lifecycle command starts no daemon endpoint
- edit_file: tests/test_command_forwarding.py — Assert lifecycle commands leave no endpoint record and no socket
- read_file: tests/test_daemon_event_stream.py
- search_files: socket_path|_request_once|FrameReader|_StreamClient\(|socketpair|\.connection\.|connection\.close @ tests/test_daemon_event_stream.py — Find all event stream test code that touches the raw socket transport
- edit_file: tests/test_daemon_event_stream.py — Import the HTTP transport and stream test helpers
- edit_file: tests/test_daemon_event_stream.py — Use the shared HTTP test client for event streams
- edit_file: tests/test_daemon_event_stream.py — Open event stream subscriptions over HTTP
- edit_file: tests/test_daemon_event_stream.py — Wait for the endpoint record in the event stream daemon fixture
- edit_file: tests/test_daemon_event_stream.py — Adapt the bounded delivery test to the frame connection interface
- edit_file: tests/test_daemon_event_stream.py — Subscribe the closed-hub test through the frame connection interface
- edit_file: tests/test_daemon_event_stream.py — Read the refused subscriber frames with the line reader
- edit_file: tests/test_daemon_event_stream.py — Subscribe the concurrent hub-close test through the frame interface
- edit_file: tests/test_daemon_event_stream.py — Send event-stream test operations over HTTP
- read_file: tests/test_daemon_lifecycle.py
- edit_file: tests/test_daemon_lifecycle.py — Track the daemon's local HTTP endpoint record in the lifecycle test
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_request_failures', 'tests.test_daemon_lifecycle', '-v'] — Verify request failure handling and daemon lifecycle on the HTTP transport
- edit_file: tests/test_daemon_request_failures.py — Wait for the HTTP request to be accepted before the step boundary drain
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_event_stream'] — Run the event stream tests on the HTTP transport
- edit_file: src/forgel/forwarding.py — Do not send an empty request identifier for stream subscriptions
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_event_stream'] — Re-run the event stream tests after fixing stream request validation
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_questions_interrupt'] — Run the questions and interruption tests on the HTTP transport
- run: ['python3', '-m', 'unittest', 'tests.test_command_forwarding'] — Run the command forwarding tests on the HTTP transport
- run: ['python3', '-m', 'unittest', 'tests.test_owner_message_interruption'] — Run the owner-message interruption tests on the HTTP transport
- read_file: tests/test_owner_message_interruption.py
- edit_file: src/forgel/forwarding.py — Detect freshly accepted HTTP connections at step boundaries
- edit_file: src/forgel/forwarding.py — Track freshly accepted connections for request ordering
- edit_file: src/forgel/forwarding.py — Track accepted connections until their request is accepted
- edit_file: src/forgel/forwarding.py — Take up a request already on the wire at a step boundary
- run: ['python3', '-m', 'unittest', 'tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished', '-v'] — Verify a message already on the wire is taken up at the step boundary
- search_files: class StepClient|hold_role|message_sent @ tests/test_owner_message_interruption.py — Understand how the step client schedules coding steps around owner messages
- read_file: tests/test_owner_message_interruption.py
- read_file: tests/test_owner_message_interruption.py
- read_file: src/forgel/preemption.py
- search_files: preemption\.checkpoint|def _run_step|checkpoint\(\) @ src/forgel/coding_agent.py — See where coding agent checks preemption around model and tool steps
- edit_file: tests/test_owner_message_interruption.py — Report coding calls and transcript when the cancellation order fails
- run: ['python3', '-m', 'unittest', 'tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished', '-v'] — Inspect the ordering of coding calls and the transcript in the failing test
- edit_file: tests/test_owner_message_interruption.py — Ensure the message request is sent before the held step resumes
- run: ['python3', '-m', 'unittest', 'tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished', '-v'] — Verify the cancellation ordering after synchronizing message delivery
- read_file: pyproject.toml
- search_files: third-party|stdlib|dependencies|import @ tests/test_daemon_api.py — Check existing tests about engine runtime dependencies
- search_files: pyproject|dependencies ==|no third-party|stdlib|site-packages|PYTHONNOUSERSITE @ tests — Check existing coverage for the engine's dependency-free runtime
- search_files: forwarding\.(socket_|endpoint_trust|FrameReader|_connect|CONNECT_SECONDS|REPLY_SECONDS|DaemonRequestServer|_Sender|standard_|alternate_)|from forgel\.forwarding import @ . — Find any test still calling removed transport names
- search_files: AF_UNIX|daemon\.sock|socket_path|FrameReader @ tests — Find remaining direct socket transport tests
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py
- edit_file: tests/e2e/run_release_session_e2e.py — Wait for the daemon's local HTTP endpoint in the release session e2e
- edit_file: tests/e2e/run_release_session_e2e.py — Wait for the local HTTP endpoint record in the roadmap e2e
- edit_file: tests/e2e/run_release_session_e2e.py — Wait for the local HTTP endpoint record in the CLI message e2e
- read_file: tests/test_daemon_api_e2e.py
- read_file: tests/test_daemon_api_e2e.py
- search_files: ContractClient|Connection\(|subscribe\(|\.raw\(|\.call\(|endpoint @ tests/test_daemon_api_e2e.py — Check which e2e driver methods the driver unit tests rely on
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- edit_file: tests/e2e/run_daemon_api_e2e.py — Rewrite the contract e2e client on the documented HTTP REST interface
- edit_file: tests/e2e/run_daemon_api_e2e.py — Send raw HTTP request bodies in the contract e2e client
- edit_file: tests/e2e/run_daemon_api_e2e.py — Express malformed requests in the HTTP request form
- edit_file: tests/e2e/run_daemon_api_e2e.py — Omit the version header for the missing-version contract case
- search_files: ^def _long_home|^def _endpoints_for|^def endpoint_rule_facts|^def _observe_forwarded_auto_start|^def _observe_untrusted_listener|^def _observe_silent_listener|^def scenario_endpoint_rule|^# ------------------------------------------------------------------ scenario 2 @ tests/e2e/run_daemon_api_e2e.py — Locate the endpoint rule scenario functions in the rewritten driver
- search_files: def (long_home|endpoints_for|endpoint_rule_facts|observe_forwarded|observe_untrusted|observe_silent|scenario_endpoint_rule) @ tests/e2e/run_daemon_api_e2e.py — Locate endpoint rule scenario functions by name
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- edit_file: tests/e2e/run_daemon_api_e2e.py — Create local HTTP access fixtures instead of socket endpoints
- edit_file: tests/e2e/run_daemon_api_e2e.py — Rewrite the endpoint rule expectations for the local HTTP access model
- edit_file: tests/e2e/run_daemon_api_e2e.py — Check the automatic private local HTTP access in the endpoint rule scenario
- edit_file: tests/e2e/run_daemon_api_e2e.py — Exercise untrusted and silent local HTTP listeners in the endpoint rule scenario
- edit_file: tests/e2e/run_daemon_api_e2e.py — Run the rewritten endpoint rule scenario with fresh homes
- search_files: def _wait_for|hashlib|daemon\.sock|socket endpoint|endpoint @ tests/e2e/run_daemon_api_e2e.py — Check remaining socket-era references and helper availability in the e2e driver
- edit_file: tests/e2e/run_daemon_api_e2e.py — Describe the HTTP contract client in the e2e driver
- edit_file: tests/e2e/run_daemon_api_e2e.py — Drop the unused digest import from the e2e driver
- edit_file: tests/e2e/run_daemon_api_e2e.py — Wait for the daemon's recorded local HTTP endpoint after ensure
- edit_file: tests/test_daemon_api_e2e.py — Update the endpoint rule driver fixture to the local HTTP access observation
- edit_file: tests/test_daemon_api_e2e.py — Update the driver fact regressions for the new endpoint rule
- search_files: standard|alternate|unexpected|socket @ tests/test_daemon_api_e2e.py — Verify the driver unit tests no longer reference the socket endpoint rule
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api_e2e'] — Verify the daemon API e2e driver verdict logic after the HTTP rewrite
- read_file: docs/daemon-api.md
- read_file: docs/daemon-api.md
- edit_file: docs/daemon-api.md — Document the loopback HTTP REST interface and automatic per-user local access
- search_files: socket|input frames|subscribe` request|type` `"request"|request frame|on a connection|newline @ docs/daemon-api.md — Find remaining old transport wording in the contract document
- read_file: docs/daemon-api.md
- read_file: docs/daemon-api.md
- read_file: docs/daemon-api.md
- edit_file: docs/daemon-api.md — Describe NDJSON HTTP responses and the input endpoint in the contract
- edit_file: docs/daemon-api.md — Use the HTTP input wording in the say operation
- edit_file: docs/daemon-api.md — Describe the live event stream over HTTP in the contract
- edit_file: docs/daemon-api.md — Describe stream reconnection over HTTP
- search_files: socket|request frame|input frame|type` `"request"|connection|subscribe` request|frame is not @ docs/daemon-api.md — Check for stale socket-era wording in the contract
- edit_file: docs/daemon-api.md — Use HTTP wording for the input request
- edit_file: docs/daemon-api.md — Describe malformed requests in the HTTP form without changing the error code
- search_files: daemon\.sock|machine-local socket|local stream socket|Unix socket @ . — Find any documentation still presenting the machine-local socket as the interface
- search_files: request frame|reply frame|newline-delimited JSON frames @ docs/daemon-api.md — Review remaining frame wording in the contract
- edit_file: tests/test_daemon_api.py — Test automatic local access, credential refusal, loopback-only binding and dependency-free startup
- read_file: tests/test_daemon_api.py
- edit_file: tests/test_daemon_api.py — Keep imports grouped by package
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api', 'tests.test_daemon_request_failures'] — Run the daemon API and request failure suites including new local access tests
- edit_file: tests/test_daemon_request_failures.py — Import time for the step-boundary request wait
- edit_file: tests/test_daemon_api.py — Give the queued task its required fields in the access test
- search_files: run_daemon_api_e2e|daemon_api_e2e|endpoint_rule @ tests — Check other tests that reference the daemon API e2e script
- search_files: DaemonRequestServer|forwarding\.|daemon\.endpoint|daemon\.token @ tests/test_daemon.py — Check whether the daemon core tests touch the transport
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_request_failures', 'tests.test_daemon_api.HttpLocalAccessTest', 'tests.test_owner_message_interruption'] — Verify the fixed request failure, local access and owner-message suites
- read_file: tests/e2e/README.md
- search_files: daemon\.sock|socket endpoint|standard endpoint|alternate endpoint|Unix socket @ tests/e2e/README.md — Find stale transport wording in the e2e README
- edit_file: tests/e2e/README.md — Describe the HTTP contract client in the e2e README
- edit_file: tests/e2e/README.md — Describe the local HTTP access rule in the e2e README
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- search_files: from forgel import .*forwarding|import forwarding|forgel\.forwarding @ tests — Find every test module that depends on the forwarding transport
- run: ['python3', '-m', 'unittest', 'tests.test_daemon', 'tests.test_daemon_lock', 'tests.test_cli_entry'] — Check daemon core, lock and CLI entry tests after the transport change
- run: ['python3', '-m', 'unittest', 'tests.test_e2e', 'tests.test_e2e_policy', 'tests.test_e2e_layout', 'tests.test_daemon_command_surface_gate', 'tests.test_test_progress'] — Check e2e declaration and test-progress gates that inspect the driver
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api'] — Re-run the complete daemon API module after the final test changes
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=endpoint_rule', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Smoke-check the rewritten endpoint rule scenario against a real daemon
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=protocol_version', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Smoke-check the protocol version scenario over the HTTP contract
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=contract_errors', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Smoke-check the contract errors scenario over the HTTP contract
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=live_delivery', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Smoke-check live streamed delivery over the HTTP contract
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=interrupt_in_flight', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Smoke-check in-flight interruption over the HTTP contract
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=questions_and_answers', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Smoke-check owner questions and answers over the HTTP contract
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=daemon_lifecycle', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Smoke-check the direct daemon lifecycle scenario with HTTP client operations
- run: ['python3', '-m', 'compileall', '-q', 'src/forgel', 'tests'] — Compile product and tests to catch syntax errors after the edits
- run: ['python3', '-m', 'ruff', 'check', 'src/forgel/daemon_http.py', 'src/forgel/forwarding.py', 'src/forgel/event_stream.py', 'tests/http_support.py', 'tests/test_daemon_api.py', 'tests/test_daemon_request_failures.py', 'tests/test_daemon_event_stream.py', 'tests/test_daemon_questions_interrupt.py', 'tests/test_owner_message_interruption.py', 'tests/test_command_forwarding.py', 'tests/e2e/run_daemon_api_e2e.py', 'tests/test_daemon_api_e2e.py'] — Check the changed files for unused imports and lint errors
- search_files: wait_for_endpoint|response_json|endpoint_ready|local_access\( @ tests — Check usage of new test helper functions
- search_files: socket\. @ tests/test_daemon_questions_interrupt.py — Check whether the socket import remains used in the question tests
- search_files: tempfile|hashlib|shutil|stat\. @ tests/e2e/run_daemon_api_e2e.py — Check imports still used in the rewritten e2e driver
- edit_file: src/forgel/daemon_http.py — Remove an unused helper from the HTTP transport
- edit_file: src/forgel/forwarding.py — Remove unused forwarding helpers
- edit_file: tests/http_support.py — Remove an unused test helper
- edit_file: tests/test_daemon_questions_interrupt.py — Drop the unused socket import from the question tests
- search_files: \bsocket\b @ tests/test_daemon_questions_interrupt.py — Confirm no remaining socket references in the question tests
- search_files: \btime\b @ tests/http_support.py — Confirm time import is still used in the HTTP test client
- edit_file: tests/http_support.py — Drop the unused time import from the HTTP test client
- edit_file: src/forgel/daemon_http.py — Derive the daemon instance identifier from the engine home
- edit_file: src/forgel/daemon_http.py — Expose the documented engine-home identifier for handshake verification
- edit_file: src/forgel/forwarding.py — Name the engine-home instance in the daemon handshake
- edit_file: src/forgel/forwarding.py — Verify the daemon belongs to the client's own engine home
- edit_file: src/forgel/forwarding.py — Refuse a listener that answers as a daemon of another engine home
- edit_file: src/forgel/forwarding.py — Check the handshake against the client's own engine home identifier
- edit_file: tests/test_daemon_api.py — Let the fake daemon handshake name its engine home instance
- edit_file: tests/e2e/run_daemon_api_e2e.py — Verify the handshake names the client's own engine home instance
- edit_file: docs/daemon-api.md — Document the handshake engine-home identifier contract
- search_files: "type": "daemon" @ tests/test_daemon_api.py — Locate the fake daemon handshake response in the API tests
- read_file: tests/test_daemon_api.py
- edit_file: tests/test_daemon_api.py — Let the fake daemon handshake name its engine home instance
- search_files: HANDSHAKE|"type": "daemon" @ . — Find all fake handshake responses in tests
- edit_file: tests/test_daemon_api.py — Test that another engine home's daemon is never mistaken for this home's daemon
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api.ContractRejectionTest', 'tests.test_daemon_api.HttpLocalAccessTest', 'tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private', '-v'] — Verify handshake home identity verification and local access tests
- edit_file: tests/test_daemon_api.py — Stop the fake listener before waiting on its thread during cleanup
- edit_file: tests/test_daemon_api.py — Make cleanup signal the fake listener thread before joining it
- search_files: daemon\.sock|stream socket|local socket|Unix socket|machine-local socket @ . — Check all documentation for stale socket interface descriptions
- search_files: socket|endpoint @ README.md — Check the README for interface descriptions
- search_files: malformed frame|subscribe request|request frame|frame is rejected @ tests/e2e/run_daemon_api_e2e.py — Find stale frame wording in e2e fact descriptions
- search_files: malformed frame|subscribe request|request frame @ tests/test_daemon_api_e2e.py — Check driver unit test fact names tied to wording
- search_files: malformed @ tests/test_daemon_api_e2e.py — Check whether the malformed fact name is asserted
- edit_file: tests/e2e/run_daemon_api_e2e.py — Use HTTP request wording in the contract error fact
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api', 'tests.test_command_forwarding'] — Re-run the API and forwarding suites after handshake identity verification
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=endpoint_rule', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Smoke-check the endpoint rule scenario after handshake identity verification
- run: ["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=daemon_lifecycle", "python3", "tests/e2e/run_daemon_api_e2e.py"] — Smoke-check the lifecycle scenario after handshake identity verification
- edit_file: src/forgel/daemon_http.py — Let an aborted reply writer notice the close instead of waiting forever
- read_file: docs/daemon-api.md
- edit_file: src/forgel/daemon_http.py — Report clearly when the local credential cannot be kept private
- edit_file: tests/test_daemon_api.py — Assert the daemon reports why it exposes no interface
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api_e2e', 'tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed', 'tests.test_daemon_api.HttpLocalAccessTest', '-v'] — Verify the final local access and driver unit checks
- edit_file: src/forgel/daemon_http.py — Always create the private local access files fresh
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api.EndpointRuleTest', 'tests.test_daemon_request_failures', '-v'] — Verify local access file creation changes across the endpoint rule tests
- read_file: tests/test_daemon_api.py
- edit_file: tests/test_daemon_api.py — Order the fake listener cleanup so stop runs before join
- edit_file: tests/test_daemon_api.py — Signal the fake listener thread before joining it in cleanup
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start', '-v'] — Confirm the non-daemon listener test finishes promptly
- search_files: import forwarding|from forgel import @ tests/e2e/run_release_session_e2e.py — Confirm the release session e2e imports forwarding for the endpoint path
- read_file: tests/e2e/run_release_session_e2e.py
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_event_stream', 'tests.test_daemon_questions_interrupt'] — Re-verify event stream and question suites after the reply writer change
- edit_file: src/forgel/forwarding.py — Tidy the known request resource check
- search_files: socket_paths|socket_path\(|endpoint_trust|standard_socket|alternate_socket|FrameReader @ src — Confirm no product code still references the removed socket transport helpers
- search_files: AF_UNIX|daemon\.sock|socket_path|FrameReader @ tests — Confirm no unit or e2e code still uses the former socket transport
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api', 'tests.test_command_forwarding', 'tests.test_daemon_event_stream', 'tests.test_daemon_questions_interrupt', 'tests.test_owner_message_interruption', 'tests.test_daemon_request_failures', 'tests.test_daemon_lifecycle', 'tests.test_daemon_api_e2e'] — Run the changed and added unit test modules as the final check
