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
