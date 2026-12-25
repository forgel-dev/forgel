# Agent Run: Serve daemon client operations over HTTP on the loopback interface with automatic local access

- Task: `20261225050538_serve-daemon-client-operations-over-http`
- Status: `done`
- Repository: `main`
- Steps: 257
- Finished: 2026-12-25T10:21:25+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The waiting operation is released by end of input (the same outcome the previous socket transport produced on client close) rather than by cancelling it, so existing operation behaviour is unchanged.
- Liveness of an accepted operation that never touches answer input remains governed by the existing interruption path; only the answer-input wait was wedged by a disconnecting client.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 257
- Estimated input tokens (all calls): 60005172
- Provider input/output tokens: 81101191 / 254995
- Provider cache hit/miss tokens: 80655488 / 445703
- Estimated prompt at the end: 99412 tokens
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

Fixed the blocking liveness defect from the previous review and kept the rest of the HTTP transport work as delivered.

Defect and fix:
- `src/forgel/daemon_http.py`: `HttpReply._write_loop` now checks `peer_gone()` on each idle poll of its frame queue (the same mechanism the event-stream sender already uses), so a client that closes its connection while an accepted operation waits for answer input ends the response and runs the finish hook; the hook therefore closes the request's `RequestInput`, and the waiting operation sees end of input instead of blocking the daemon's single work loop forever. `HttpReply` now takes the finish hook in its constructor (`on_finish=None`) and stores it before starting the writer thread, removing the race where the writer could end before the hook was attached.
- `src/forgel/forwarding.py`: `DaemonRequestServer._accept_operation` passes `input_channel.close` as the reply's finish hook at construction.

Tests added in `tests/test_daemon_api.py` (`HttpLocalAccessTest`):
- `test_a_gone_peer_ends_the_wait_for_answer_input`: a real loopback connection with `HttpReply` + `RequestInput`; after a `need_stdin` frame the client closes and the pending input wait ends promptly with end of input (confirmed to fail when `peer_gone` is disabled).
- `test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon`: a real daemon serves a `command` request (`secret set`) that blocks at an interactive prompt; the client disconnects after `need_stdin`, and a following `projects` request completes within a bounded time and the abandoned prompt stored no secret (confirmed to wedge the daemon and time out when `peer_gone` is disabled).

Testing: `python3 -m unittest tests.test_daemon_api tests.test_command_forwarding tests.test_daemon_event_stream tests.test_daemon_questions_interrupt tests.test_owner_message_interruption tests.test_daemon_request_failures tests.test_daemon_lifecycle tests.test_daemon_api_e2e` (165 tests passed), plus `tests.test_daemon tests.test_daemon_lock tests.test_cli_entry` (49 tests passed).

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
- `["python3", "-m", "unittest", "tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input", "tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon", "-v"]` → exit 0
- `["python3", "-c", "import unittest\nfrom forgel import daemon_http\ndaemon_http.HttpReply.peer_gone = lambda self: False\nsuite = unittest.TestLoader().loadTestsFromName('tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon')\nresult = unittest.TextTestRunner(verbosity=2).run(suite)\nprint('failures:', len(result.failures), 'errors:', len(result.errors))"]` → exit 0
- `["python3", "-m", "ruff", "check", "src/forgel/daemon_http.py", "src/forgel/forwarding.py", "tests/test_daemon_api.py"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_daemon_api", "tests.test_command_forwarding", "tests.test_daemon_event_stream", "tests.test_daemon_questions_interrupt", "tests.test_owner_message_interruption", "tests.test_daemon_request_failures", "tests.test_daemon_lifecycle", "tests.test_daemon_api_e2e"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon", "tests.test_daemon_lock", "tests.test_cli_entry"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api", "tests.test_command_forwarding", "tests.test_daemon_event_stream", "tests.test_daemon_questions_interrupt", "tests.test_owner_message_interruption", "tests.test_daemon_request_failures", "tests.test_daemon_lifecycle", "tests.test_daemon_api_e2e"]` → exit 0

## Final Test Output

```
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once (0.524s)
FORGEL_TEST_EVENT {"duration": 0.524408, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract (0.379s)
FORGEL_TEST_EVENT {"duration": 0.378703, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract (0.410s)
FORGEL_TEST_EVENT {"duration": 0.410136, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract (0.121s)
FORGEL_TEST_EVENT {"duration": 0.120853, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract (0.109s)
FORGEL_TEST_EVENT {"duration": 0.109128, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_finish"}
running tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing (0.099s)
FORGEL_TEST_EVENT {"duration": 0.099389, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result
passed tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result (0.109s)
FORGEL_TEST_EVENT {"duration": 0.108742, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result", "type": "test_finish"}
running tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result (0.418s)
FORGEL_TEST_EVENT {"duration": 0.41782, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_finish"}
running tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads (0.110s)
FORGEL_TEST_EVENT {"duration": 0.110052, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_finish"}
running tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result (0.100s)
FORGEL_TEST_EVENT {"duration": 0.09984, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch
passed tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch (0.220s)
FORGEL_TEST_EVENT {"duration": 0.219845, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used
passed tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used (0.219s)
FORGEL_TEST_EVENT {"duration": 0.219293, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client
passed tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client (0.114s)
FORGEL_TEST_EVENT {"duration": 0.114053, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_finish"}
running tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving", "type": "test_start"}
passed tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving (0.109s)
FORGEL_TEST_EVENT {"duration": 0.10862, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving", "type": "test_finish"}
running tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_start"}
passed tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured (0.119s)
FORGEL_TEST_EVENT {"duration": 0.118646, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_finish"}
running tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_start"}
passed tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly (0.103s)
FORGEL_TEST_EVENT {"duration": 0.102998, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_start"}
running tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line
passed tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010043, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000103, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.1e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_start"}
running tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract
passed tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract (0.000s)
running tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one
passed tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one (0.000s)
running tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it (5.558s)
FORGEL_TEST_EVENT {"duration": 5.557769, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_finish"}
running tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_start"}
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017185, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_finish"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object", "type": "test_start"}
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object (0.351s)
FORGEL_TEST_EVENT {"duration": 0.350786, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object", "type": "test_finish"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer", "type": "test_start"}
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer (0.279s)
FORGEL_TEST_EVENT {"duration": 0.278744, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text", "type": "test_start"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text (0.353s)
FORGEL_TEST_EVENT {"duration": 0.353458, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text", "type": "test_finish"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout", "type": "test_start"}
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout (0.147s)
FORGEL_TEST_EVENT {"duration": 0.146789, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint (4.661s)
FORGEL_TEST_EVENT {"duration": 4.660756, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused (0.204s)
running tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener
FORGEL_TEST_EVENT {"duration": 0.203507, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener (0.209s)
running tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start
FORGEL_TEST_EVENT {"duration": 0.209344, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start (0.205s)
FORGEL_TEST_EVENT {"duration": 0.205283, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short
passed tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short (1.000s)
FORGEL_TEST_EVENT {"duration": 0.999537, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed (0.003s)
FORGEL_TEST_EVENT {"duration": 0.00326, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon
passed tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon (20.230s)
FORGEL_TEST_EVENT {"duration": 20.230051, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time (0.511s)
running tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing
FORGEL_TEST_EVENT {"duration": 0.510691, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing (0.204s)
FORGEL_TEST_EVENT {"duration": 0.203972, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused
passed tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused (0.204s)
FORGEL_TEST_EVENT {"duration": 0.204119, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.118563, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private (0.119s)
running tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait
passed tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait (0.504s)
FORGEL_TEST_EVENT {"duration": 0.503687, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait", "type": "test_finish"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon (0.311s)
running tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one
FORGEL_TEST_EVENT {"duration": 0.310803, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one (0.216s)
FORGEL_TEST_EVENT {"duration": 0.215992, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input (0.418s)
running tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused
FORGEL_TEST_EVENT {"duration": 0.417899, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012193, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused", "type": "test_finish"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing (0.134s)
running tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface
FORGEL_TEST_EVENT {"duration": 0.134095, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012297, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library
passed tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library (0.333s)
FORGEL_TEST_EVENT {"duration": 0.333344, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon (3.434s)
FORGEL_TEST_EVENT {"duration": 3.434408, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_broken_local_environment_fails_the_same_way_through_the_daemon", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine (3.618s)
FORGEL_TEST_EVENT {"duration": 3.617677, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_daemon_started_with_a_relative_pythonpath_runs_the_same_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged (3.342s)
FORGEL_TEST_EVENT {"duration": 3.342248, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_failure_inside_the_daemon_is_handed_back_unchanged", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input (3.013s)
FORGEL_TEST_EVENT {"duration": 3.012762, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_a_forwarded_request_needing_no_answer_does_not_wait_for_input", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it (3.675s)
FORGEL_TEST_EVENT {"duration": 3.675222, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_an_existing_daemon_is_served_by_it", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it (5.435s)
FORGEL_TEST_EVENT {"duration": 5.435433, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_an_operation_with_no_daemon_starts_one_and_completes_through_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline
passed tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline (30.476s)
FORGEL_TEST_EVENT {"duration": 30.476091, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen (2.118s)
FORGEL_TEST_EVENT {"duration": 2.118279, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002095, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_forwarded_outcome_carries_the_daemon_envelope_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing
passed tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing (0.568s)
FORGEL_TEST_EVENT {"duration": 0.568215, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_lifecycle_commands_with_no_daemon_start_nothing", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged (0.537s)
FORGEL_TEST_EVENT {"duration": 0.537386, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_read_only_report_stays_direct_and_leaves_state_unchanged", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon (0.283s)
FORGEL_TEST_EVENT {"duration": 0.282833, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_the_version_report_stays_direct_and_leaves_no_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure", "type": "test_start"}
running tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure
passed tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure (2.675s)
FORGEL_TEST_EVENT {"duration": 2.674663, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_unreachable_or_unstartable_daemon_reports_a_stated_failure", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order (0.046s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message
FORGEL_TEST_EVENT {"duration": 0.045899, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_a_request_deferred_during_a_message_keeps_acceptance_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message (0.031s)
FORGEL_TEST_EVENT {"duration": 0.030995, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_close_closes_connections_queued_for_another_message", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019164, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_defer_and_take_keep_every_request", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state (3.515s)
FORGEL_TEST_EVENT {"duration": 3.515203, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_forwarded_operations_leave_sequential_state", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.111748, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_concurrent_take_deferred_returns_each_request_once (0.112s)
running tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop
passed tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop (1.913s)
FORGEL_TEST_EVENT {"duration": 1.912653, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_every_non_lifecycle_operation_runs_inside_the_daemon_loop", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order
passed tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order (0.221s)
FORGEL_TEST_EVENT {"duration": 0.220515, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_operations_are_taken_one_after_another_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps
passed tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps (0.081s)
FORGEL_TEST_EVENT {"duration": 0.080823, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_forwarded_requests_are_served_between_background_steps", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021619, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_lifecycle_operations_stay_direct_and_never_start_a_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs", "type": "test_start"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs
passed tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011095, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_relayed_output_reaches_the_caller_while_the_operation_runs", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one (0.397s)
FORGEL_TEST_EVENT {"duration": 0.397153, "status": "passed", "test": "tests.test_command_forwarding.ForwardingProtocolTest.test_the_daemon_loop_serves_between_iterations_and_not_during_one", "type": "test_finish"}
running tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest", "type": "test_start"}
passed tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000869, "status": "passed", "test": "tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers", "type": "test_start"}
running tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers
passed tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers (0.039s)
FORGEL_TEST_EVENT {"duration": 0.038965, "status": "passed", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers", "type": "test_finish"}
running tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang", "type": "test_start"}
passed tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013948, "status": "passed", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang", "type": "test_finish"}
running tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion", "type": "test_start"}
passed tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion (0.451s)
FORGEL_TEST_EVENT {"duration": 0.451, "status": "passed", "test": "tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion", "type": "test_finish"}
running tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every", "type": "test_start"}
passed tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every (0.891s)
FORGEL_TEST_EVENT {"duration": 0.890926, "status": "passed", "test": "tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every", "type": "test_finish"}
running tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events", "type": "test_start"}
passed tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events (0.334s)
FORGEL_TEST_EVENT {"duration": 0.334217, "status": "passed", "test": "tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events", "type": "test_finish"}
running tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events", "type": "test_start"}
passed tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events (0.329s)
FORGEL_TEST_EVENT {"duration": 0.329044, "status": "passed", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events", "type": "test_finish"}
running tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client", "type": "test_start"}
passed tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client (0.530s)
FORGEL_TEST_EVENT {"duration": 0.529678, "status": "passed", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running", "type": "test_start"}
running tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running
passed tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running (0.468s)
FORGEL_TEST_EVENT {"duration": 0.468385, "status": "passed", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running", "type": "test_finish"}
running tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly", "type": "test_start"}
passed tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly (0.172s)
FORGEL_TEST_EVENT {"duration": 0.172221, "status": "passed", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream", "type": "test_start"}
running tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream
passed tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream (0.518s)
FORGEL_TEST_EVENT {"duration": 0.518405, "status": "passed", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_client_issued_request_carries_an_id_and_is_interrupted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_client_issued_request_carries_an_id_and_is_interrupted", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_client_issued_request_carries_an_id_and_is_interrupted (0.351s)
FORGEL_TEST_EVENT {"duration": 0.35059, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_client_issued_request_carries_an_id_and_is_interrupted", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it (0.773s)
FORGEL_TEST_EVENT {"duration": 0.772738, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_message_accepted_after_an_interrupted_request_waits_for_it", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted (0.335s)
FORGEL_TEST_EVENT {"duration": 0.334771, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_partially_delivered_answer_is_kept_and_marked_interrupted", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused (0.338s)
FORGEL_TEST_EVENT {"duration": 0.338241, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_a_request_identifier_already_in_flight_is_refused", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session (0.380s)
FORGEL_TEST_EVENT {"duration": 0.380091, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_a_running_request_stops_it_and_keeps_the_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing", "type": "test_start"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing (0.997s)
FORGEL_TEST_EVENT {"duration": 0.996518, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interrupting_unknown_finished_or_other_project_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes", "type": "test_start"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes (0.621s)
FORGEL_TEST_EVENT {"duration": 0.620967, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_leaves_a_pending_question_and_never_resumes", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_outcomes_are_distinct_and_only_accepted_stops
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_outcomes_are_distinct_and_only_accepted_stops", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_outcomes_are_distinct_and_only_accepted_stops (0.015s)
FORGEL_TEST_EVENT {"duration": 0.01522, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_interruption_outcomes_are_distinct_and_only_accepted_stops", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing", "type": "test_start"}
running tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing
passed tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing (0.087s)
FORGEL_TEST_EVENT {"duration": 0.086626, "status": "passed", "test": "tests.test_daemon_questions_interrupt.InterruptionTest.test_structured_errors_and_version_mismatch_change_nothing", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_declined_planner_question_resumes_the_plan_when_answered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_declined_planner_question_resumes_the_plan_when_answered", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_declined_planner_question_resumes_the_plan_when_answered (0.128s)
FORGEL_TEST_EVENT {"duration": 0.128401, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_declined_planner_question_resumes_the_plan_when_answered", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles (0.095s)
FORGEL_TEST_EVENT {"duration": 0.095203, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_a_group_of_questions_delivers_only_after_every_one_settles", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once (0.114s)
FORGEL_TEST_EVENT {"duration": 0.113858, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answer_forms_record_the_decision_and_deliver_it_once", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue (0.090s)
FORGEL_TEST_EVENT {"duration": 0.089708, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_answering_through_the_api_lets_a_waiting_agent_continue", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open (0.152s)
FORGEL_TEST_EVENT {"duration": 0.151634, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_invalid_answers_are_refused_and_leave_the_question_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_settled_answers_and_declines_keep_their_existing_semantics", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_settled_answers_and_declines_keep_their_existing_semantics
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_settled_answers_and_declines_keep_their_existing_semantics (0.115s)
FORGEL_TEST_EVENT {"duration": 0.114815, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_settled_answers_and_declines_keep_their_existing_semantics", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once (0.098s)
FORGEL_TEST_EVENT {"duration": 0.098263, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionAnswerTest.test_simultaneous_answers_settle_a_question_exactly_once", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope (0.141s)
FORGEL_TEST_EVENT {"duration": 0.140886, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionCommandSurfaceTest.test_the_questions_command_keeps_its_project_scope", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions (0.084s)
FORGEL_TEST_EVENT {"duration": 0.083735, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_listing_is_read_only_and_gates_are_never_questions", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content (0.092s)
FORGEL_TEST_EVENT {"duration": 0.091888, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_questions_are_listed_in_scope_oldest_first_with_full_content", "type": "test_finish"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_reading_an_empty_scope_succeeds_and_says_there_are_none
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_reading_an_empty_scope_succeeds_and_says_there_are_none", "type": "test_start"}
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_reading_an_empty_scope_succeeds_and_says_there_are_none (0.081s)
FORGEL_TEST_EVENT {"duration": 0.080706, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_reading_an_empty_scope_succeeds_and_says_there_are_none", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_the_active_project_never_decides_the_question_scope", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_the_active_project_never_decides_the_question_scope
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_the_active_project_never_decides_the_question_scope (0.084s)
FORGEL_TEST_EVENT {"duration": 0.084429, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_the_active_project_never_decides_the_question_scope", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors", "type": "test_start"}
running tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors
passed tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors (0.114s)
FORGEL_TEST_EVENT {"duration": 0.114436, "status": "passed", "test": "tests.test_daemon_questions_interrupt.QuestionListingTest.test_unknown_project_and_unknown_question_are_structured_errors", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues (1.391s)
FORGEL_TEST_EVENT {"duration": 1.391324, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_command_agent_yields_after_its_step_and_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once", "type": "test_start"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once (0.459s)
FORGEL_TEST_EVENT {"duration": 0.459244, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_message_sent_while_nothing_runs_is_handled_at_once", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap (0.922s)
FORGEL_TEST_EVENT {"duration": 0.922381, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_new_request_during_a_release_is_recorded_on_the_roadmap", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action (0.861s)
FORGEL_TEST_EVENT {"duration": 0.860948, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_carries_out_only_the_decided_action", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing (0.760s)
FORGEL_TEST_EVENT {"duration": 0.760406, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_non_question_message_that_needs_no_operation_changes_nothing", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues (0.795s)
FORGEL_TEST_EVENT {"duration": 0.794969, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_is_handled_after_one_step_and_work_continues", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state (0.970s)
FORGEL_TEST_EVENT {"duration": 0.970372, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_question_taken_up_mid_work_is_answered_from_live_state", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_release_change_message_replans_the_running_release_at_the_boundary
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_release_change_message_replans_the_running_release_at_the_boundary", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_release_change_message_replans_the_running_release_at_the_boundary (1.184s)
FORGEL_TEST_EVENT {"duration": 1.183721, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_release_change_message_replans_the_running_release_at_the_boundary", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements (1.119s)
FORGEL_TEST_EVENT {"duration": 1.11869, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_respecified_queued_task_runs_under_its_new_requirements", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled (0.740s)
FORGEL_TEST_EVENT {"duration": 0.740292, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_a_tool_call_step_finishes_before_the_message_is_handled", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported (0.756s)
FORGEL_TEST_EVENT {"duration": 0.755544, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_ambiguous_task_reference_changes_nothing_and_is_reported", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported (0.785s)
FORGEL_TEST_EVENT {"duration": 0.785146, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_an_unmatched_task_reference_changes_nothing_and_is_reported", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues (0.804s)
FORGEL_TEST_EVENT {"duration": 0.80385, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_another_agent_yields_after_its_step_and_continues", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished (0.705s)
FORGEL_TEST_EVENT {"duration": 0.705188, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_cancelling_the_current_task_is_carried_out_and_not_finished", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task (0.924s)
FORGEL_TEST_EVENT {"duration": 0.9245, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_current_task_requirements_change_continues_the_same_task", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order (0.860s)
FORGEL_TEST_EVENT {"duration": 0.859907, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_messages_are_handled_one_at_a_time_in_arrival_order", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes (0.941s)
FORGEL_TEST_EVENT {"duration": 0.941291, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_queued_task_requirements_change_leaves_it_queued_and_resumes", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state (0.981s)
FORGEL_TEST_EVENT {"duration": 0.981274, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_next_message_is_answered_from_the_changed_work_state", "type": "test_finish"}
running tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles", "type": "test_start"}
passed tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles (0.887s)
FORGEL_TEST_EVENT {"duration": 0.886677, "status": "passed", "test": "tests.test_owner_message_interruption.OwnerMessageInterruptionTest.test_the_suspended_work_stays_suspended_while_the_chat_agent_handles", "type": "test_finish"}
running tests.test_daemon_request_failures.DaemonIterationFailureTest.test_a_failed_iteration_is_reported_and_the_loop_keeps_serving
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_request_failures.DaemonIterationFailureTest.test_a_failed_iteration_is_reported_and_the_loop_keeps_serving", "type": "test_start"}
passed tests.test_daemon_request_failures.DaemonIterationFailureTest.test_a_failed_iteration_is_reported_and_the_loop_keeps_serving (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022442, "status": "passed", "test": "tests.test_daemon_request_failures.DaemonIterationFailureTest.test_a_failed_iteration_is_reported_and_the_loop_keeps_serving", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_request_failures.RequestFailureTest.test_a_ledger_failure_while_tracking_still_serves_the_request", "type": "test_start"}
running tests.test_daemon_request_failures.RequestFailureTest.test_a_ledger_failure_while_tracking_still_serves_the_request
passed tests.test_daemon_request_failures.RequestFailureTest.test_a_ledger_failure_while_tracking_still_serves_the_request (0.034s)
FORGEL_TEST_EVENT {"duration": 0.034204, "status": "passed", "test": "tests.test_daemon_request_failures.RequestFailureTest.test_a_ledger_failure_while_tracking_still_serves_the_request", "type": "test_finish"}
running tests.test_daemon_request_failures.RequestFailureTest.test_a_request_served_at_a_step_boundary_is_answered_on_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_request_failures.RequestFailureTest.test_a_request_served_at_a_step_boundary_is_answered_on_failure", "type": "test_start"}
passed tests.test_daemon_request_failures.RequestFailureTest.test_a_request_served_at_a_step_boundary_is_answered_on_failure (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008392, "status": "passed", "test": "tests.test_daemon_request_failures.RequestFailureTest.test_a_request_served_at_a_step_boundary_is_answered_on_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_request_failures.RequestFailureTest.test_an_internal_failure_is_reported_and_the_loop_keeps_serving", "type": "test_start"}
running tests.test_daemon_request_failures.RequestFailureTest.test_an_internal_failure_is_reported_and_the_loop_keeps_serving
passed tests.test_daemon_request_failures.RequestFailureTest.test_an_internal_failure_is_reported_and_the_loop_keeps_serving (0.041s)
FORGEL_TEST_EVENT {"duration": 0.041074, "status": "passed", "test": "tests.test_daemon_request_failures.RequestFailureTest.test_an_internal_failure_is_reported_and_the_loop_keeps_serving", "type": "test_finish"}
running tests.test_daemon_request_failures.RequestFailureTest.test_an_os_error_while_serving_is_reported_not_dropped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_request_failures.RequestFailureTest.test_an_os_error_while_serving_is_reported_not_dropped", "type": "test_start"}
passed tests.test_daemon_request_failures.RequestFailureTest.test_an_os_error_while_serving_is_reported_not_dropped (0.031s)
FORGEL_TEST_EVENT {"duration": 0.030506, "status": "passed", "test": "tests.test_daemon_request_failures.RequestFailureTest.test_an_os_error_while_serving_is_reported_not_dropped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_a_stop_that_cannot_end_the_worker_fails_with_its_reason", "type": "test_start"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_a_stop_that_cannot_end_the_worker_fails_with_its_reason
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_a_stop_that_cannot_end_the_worker_fails_with_its_reason (1.181s)
FORGEL_TEST_EVENT {"duration": 1.18095, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_a_stop_that_cannot_end_the_worker_fails_with_its_reason", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_all_three_lifecycle_operations_are_recognised
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_all_three_lifecycle_operations_are_recognised", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_all_three_lifecycle_operations_are_recognised (1.713s)
FORGEL_TEST_EVENT {"duration": 1.712638, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_all_three_lifecycle_operations_are_recognised", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_failures_carry_their_reason_and_a_non_success_outcome", "type": "test_start"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_failures_carry_their_reason_and_a_non_success_outcome
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_failures_carry_their_reason_and_a_non_success_outcome (0.030s)
FORGEL_TEST_EVENT {"duration": 0.029778, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_failures_carry_their_reason_and_a_non_success_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_start_after_stop_starts_a_fresh_worker", "type": "test_start"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_start_after_stop_starts_a_fresh_worker
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_start_after_stop_starts_a_fresh_worker (1.479s)
FORGEL_TEST_EVENT {"duration": 1.478637, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_start_after_stop_starts_a_fresh_worker", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_and_stop_answer_in_a_completely_empty_home
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_and_stop_answer_in_a_completely_empty_home", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_and_stop_answer_in_a_completely_empty_home (0.566s)
FORGEL_TEST_EVENT {"duration": 0.565768, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_and_stop_answer_in_a_completely_empty_home", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_does_not_start_a_worker_when_none_runs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_does_not_start_a_worker_when_none_runs", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_does_not_start_a_worker_when_none_runs (0.754s)
FORGEL_TEST_EVENT {"duration": 0.753921, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_does_not_start_a_worker_when_none_runs", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_reports_running_with_unknown_version_for_an_older_worker
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_reports_running_with_unknown_version_for_an_older_worker", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_reports_running_with_unknown_version_for_an_older_worker (0.585s)
FORGEL_TEST_EVENT {"duration": 0.584772, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_reports_running_with_unknown_version_for_an_older_worker", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_with_no_worker_is_a_successful_not_running_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_with_no_worker_is_a_successful_not_running_answer", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_with_no_worker_is_a_successful_not_running_answer (0.581s)
FORGEL_TEST_EVENT {"duration": 0.581257, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_with_no_worker_is_a_successful_not_running_answer", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_with_running_worker_names_version_and_leaves_it_running
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_with_running_worker_names_version_and_leaves_it_running", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_with_running_worker_names_version_and_leaves_it_running (0.870s)
FORGEL_TEST_EVENT {"duration": 0.86973, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_state_with_running_worker_names_version_and_leaves_it_running", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_an_unrelated_process
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_an_unrelated_process", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_an_unrelated_process (0.324s)
FORGEL_TEST_EVENT {"duration": 0.324221, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_an_unrelated_process", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_another_engine_worker
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_another_engine_worker", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_another_engine_worker (1.199s)
FORGEL_TEST_EVENT {"duration": 1.198834, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_another_engine_worker", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_the_process_that_issued_the_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_the_process_that_issued_the_request", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_the_process_that_issued_the_request (0.025s)
FORGEL_TEST_EVENT {"duration": 0.024669, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_does_not_end_the_process_that_issued_the_request", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_removes_only_the_endpoint_of_the_worker_it_ends
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_removes_only_the_endpoint_of_the_worker_it_ends", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_removes_only_the_endpoint_of_the_worker_it_ends (0.939s)
FORGEL_TEST_EVENT {"duration": 0.939391, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_removes_only_the_endpoint_of_the_worker_it_ends", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_skips_cleanup_that_would_hold_the_worker_past_its_limit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_skips_cleanup_that_would_hold_the_worker_past_its_limit", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_skips_cleanup_that_would_hold_the_worker_past_its_limit (0.588s)
FORGEL_TEST_EVENT {"duration": 0.588199, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_skips_cleanup_that_would_hold_the_worker_past_its_limit", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_with_no_worker_succeeds_repeats_and_starts_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_with_no_worker_succeeds_repeats_and_starts_nothing", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_with_no_worker_succeeds_repeats_and_starts_nothing (1.056s)
FORGEL_TEST_EVENT {"duration": 1.055945, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_with_no_worker_succeeds_repeats_and_starts_nothing", "type": "test_finish"}
running tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_with_running_worker_ends_it_and_status_reports_none
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_with_running_worker_ends_it_and_status_reports_none", "type": "test_start"}
passed tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_with_running_worker_ends_it_and_status_reports_none (1.146s)
FORGEL_TEST_EVENT {"duration": 1.146059, "status": "passed", "test": "tests.test_daemon_lifecycle.DaemonLifecycleTest.test_stop_with_running_worker_ends_it_and_status_reports_none", "type": "test_finish"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001009, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006476, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_finish"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002196, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_finish"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00199, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out (0.003s)
FORGEL_TEST_EVENT {"duration": 0.00339, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001175, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002194, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001118, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001212, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002522, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00135, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002602, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001951, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002115, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001102, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_finish"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001167, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00242, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_finish"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001549, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_finish"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002389, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_finish"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001395, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_finish"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002371, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_finish"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for (0.001s)
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused
FORGEL_TEST_EVENT {"duration": 0.00142, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002045, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003104, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_finish"}

----------------------------------------------------------------------
Ran 165 tests in 144.131s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 165, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- read_file: src/forgel/daemon_http.py — inspect reply writer and input channel implementation
- search_files: class (HttpReply|RequestInput|HttpListener)|def peer_gone|def _write_loop|def read\(|def close\(|def on_finish|def post\( @ src/forgel/daemon_http.py — locate reply writer and input channel
- read_file: src/forgel/daemon_http.py — read the RequestInput implementation
- read_file: src/forgel/daemon_http.py — read the HttpReply implementation
- search_files: class _ReplyInput|class DaemonRequestServer|def _execute_request|input_channel|on_finish|RequestInput|peer_gone|def _pull @ src/forgel/forwarding.py — locate input bridge and request execution in forwarding
- read_file: src/forgel/forwarding.py — read the input bridge
- read_file: src/forgel/forwarding.py — read request acceptance and queue wiring
- read_file: src/forgel/forwarding.py — read request execution path
- search_files: peer_gone|shutdown\( @ src/forgel — check where peer_gone and socket shutdown are used
- read_file: src/forgel/forwarding.py — read the rest of request execution and cleanup
- search_files: send_http_request|def _open|def open_operation|HttpResponseReader @ src/forgel/forwarding.py — see how the client writes requests and reads replies
- read_file: src/forgel/forwarding.py — read the client-side request path
- read_file: src/forgel/forwarding.py — read accept loop and queueing
- search_files: class _Sender|def send\(|def finish\(|def _run_loop|def _enqueue|def _next_request @ src/forgel/forwarding.py — find sender and queue loop
- read_file: src/forgel/forwarding.py — read the sender wrapper
- read_file: src/forgel/forwarding.py — read enqueue and the main loop consuming requests
- read_file: src/forgel/event_stream.py — see existing gone-peer detection in the event stream
- search_files: HttpReply|RequestInput|on_finish|peer_gone @ tests — find tests exercising reply and input classes
- search_files: \.finish\(|\.abort\(|\.close\(\) @ src/forgel/forwarding.py — find where the reply is finished after execution
- search_files: shutdown|HTTPConnection|close\( @ tests/e2e/run_daemon_api_e2e.py — check the e2e contract client connection behaviour
- read_file: tests/http_support.py — see shared HTTP test helpers
- read_file: tests/test_daemon_questions_interrupt.py — see how daemon question/interrupt tests set up the server
- search_files: need_stdin|stdin_eof|def test_.*stdin|def test_.*interactive|def test_.*disconnect|def test_.*prompt @ tests — find existing tests around stdin-driven operations
- search_files: "present"|"answerable"|"isatty"|context=\{"stdin"|stdin_context @ tests — find how tests mark a request as interactive
- read_file: tests/test_daemon_api.py — read the interactive operation test around line 854
- read_file: tests/http_support.py — read exchange helper
- read_file: tests/test_daemon_api.py — see test module setup, imports and daemon helper in test_daemon_api
- search_files: def _running_daemon|^class |def _script_env|def _request\(|def _exchange\( @ tests/test_daemon_api.py — locate test helpers and classes in test_daemon_api
- read_file: tests/test_daemon_api.py — read _running_daemon and request helpers
- read_file: tests/test_daemon_api.py — read ContractBehaviourTest setup
- search_files: stdin\.readline|input\(|sys\.stdin\.read @ src/forgel — find interactive stdin reads in operations
- read_file: src/forgel/cli.py — see the interactive stdin read in cli
- search_files: DIRECT_COMMANDS|"secret"|'secret' @ src/forgel/forwarding.py — check whether secret is a forwarded operation
- search_files: RESULT_FIELDS|OPERATIONS\b|"secret"|argv_for_operation @ src/forgel/daemon_api.py — check documented operation set includes secret
- read_file: src/forgel/daemon_api.py — read the operation set
- read_file: src/forgel/forwarding.py — read direct commands set
- read_file: src/forgel/daemon_api.py — read argv_for_operation for the command operation
- search_files: "secret" @ src/forgel/cli.py — find the secret command argument layout
- read_file: src/forgel/cli.py — read the secret subparser
- read_file: src/forgel/daemon_api.py — read remaining operation params including command
- edit_file: src/forgel/daemon_http.py — register the finish hook before the writer starts so it never races a detected disconnect
- edit_file: src/forgel/daemon_http.py — detect a closed client while the operation waits for input and end the response
- edit_file: src/forgel/forwarding.py — wire the disconnect hook at construction so the input channel closes on a gone client
- read_file: tests/test_daemon_api.py — read HttpLocalAccessTest structure and style
- read_file: tests/test_daemon_api.py — read _base_env helper
- search_files: def read_line|def read_body @ src/forgel/daemon_http.py — check response reader methods for timeout handling
- read_file: src/forgel/daemon_http.py — read read_body and read_line
- search_files: ^def |^SECRETS|_PATH|store @ src/forgel/secrets.py — check the secrets store layout for a test assertion
- read_file: tests/test_daemon_api.py — read the end of HttpLocalAccessTest for insertion
- search_files: ^def _settings @ src/forgel/cli.py — check how cli resolves the home when --home is absent
- read_file: src/forgel/cli.py — read cli settings resolution
- edit_file: tests/test_daemon_api.py — import the secret store to assert a disconnected prompt stores nothing
- edit_file: tests/test_daemon_api.py — add unit and integration coverage for a client disconnecting while an operation waits for input
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input', 'tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon', '-v'] — verify the new disconnect fix with the new tests
- bash: python3 - <<'EOF'
import unittest
from forgel import daemon_http

daemon_http.HttpReply.peer_gone = lambda self: False
loader = unittest.TestLoader()
suite = loader.loadTestsFromName(
    "tests.test_daemon_api.HttpLocalAccessTest."
    "test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon"
)
result = unittest.TextTestRunner(verbosity=2).run(suite)
print("failures:", len(result.failures), "errors:", len(result.errors))
EOF — verify the new integration test fails when peer-gone detection is disabled
- run: ['python3', '-c', "import unittest\nfrom forgel import daemon_http\ndaemon_http.HttpReply.peer_gone = lambda self: False\nsuite = unittest.TestLoader().loadTestsFromName('tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon')\nresult = unittest.TextTestRunner(verbosity=2).run(suite)\nprint('failures:', len(result.failures), 'errors:', len(result.errors))"] — verify the new test fails when peer-gone detection is disabled
- run: ['python3', '-m', 'ruff', 'check', 'src/forgel/daemon_http.py', 'src/forgel/forwarding.py', 'tests/test_daemon_api.py'] — lint the changed source and test files
- edit_file: src/forgel/forwarding.py — keep the changed line within the project line length
- search_files: HttpReply\(|on_finish @ . *.py — check all HttpReply constructions use the hook safely
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api', 'tests.test_command_forwarding', 'tests.test_daemon_event_stream', 'tests.test_daemon_questions_interrupt', 'tests.test_owner_message_interruption', 'tests.test_daemon_request_failures', 'tests.test_daemon_lifecycle', 'tests.test_daemon_api_e2e'] — run the task test command over all affected suites
- run: ['python3', '-m', 'unittest', 'tests.test_daemon', 'tests.test_daemon_lock', 'tests.test_cli_entry'] — check remaining daemon suites that touch the transport
- read_file: src/forgel/daemon_http.py — review the final HttpReply implementation
