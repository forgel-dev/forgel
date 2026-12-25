# Agent Run: Document the HTTP REST daemon API contract, its access model and remote setup

- Task: `20261225050538_document-the-http-rest-daemon-api-contra`
- Status: `done`
- Repository: `main`
- Steps: 52
- Finished: 2026-12-25T11:36:06+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Enabling network access is documented through the delivered console command `/config set daemon.network_access true` and the documented daemon setting `daemon.network_access`, taking effect on daemon restart as the engine reports.
- The reverse-proxy contract is taken from the delivered engine: the proxy reports the originating address and HTTPS scheme in standard forwarded headers (`Forwarded` or `X-Forwarded-For`/`X-Forwarded-Proto`).
- The token administration commands are the delivered engine commands `forgel token create|list|revoke`, and the remote client settings are the delivered `FORGEL_DAEMON_ADDRESS` and `FORGEL_DAEMON_TOKEN` variables.
- docs/install.md was left unchanged because it contains no statement about how clients reach the daemon API.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 52
- Estimated input tokens (all calls): 6018139
- Provider input/output tokens: 7067131 / 39523
- Provider cache hit/miss tokens: 6920192 / 146939
- Estimated prompt at the end: 157392 tokens
- State: not needed

## Specification (`docs/program/specs/20261225050538_document-the-http-rest-daemon-api-contra.md`)

# Task Spec: Document the HTTP REST daemon API contract, its access model and remote setup

## Document Information

| Field | Value |
|-------|-------|
| Feature | Document the HTTP REST daemon API contract, its access model and remote setup |
| Project | — |
| Task | `20261225050538_document-the-http-rest-daemon-api-contra` |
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

The standalone daemon API contract and the user documentation still describe the daemon API as reachable only through a local Unix socket. Once the daemon API becomes a public HTTP REST interface with its own access model and remote exposure, a client author or the owner reading the public documentation would be told the wrong transport, the wrong access rules and nothing about remote setup, so the SDK, the future Telegram bot, a web interface and third-party clients could not be built or configured from the public text.

**Outcome:** The public daemon API contract and the related user documentation describe the API in its HTTP REST form: how a client reaches each operation over HTTP and what a request and a reply contain, protocol versioning, the one-to-one operation catalogue with its parameters and result fields, the result envelope and structured failures, and real-time delivery of running-operation output, progress, input requests, results and the live work-event stream without polling. They document the two access types — automatic same-machine access through a per-user local credential on the loopback listener with no token configured by the owner, and remote access through owner-created revocable tokens whose secret is shown only at creation — together with the loopback-only default, the explicit enabling of network access, remote access only behind a TLS-terminating reverse proxy, and the clear failure a remote client reports when its address or token is missing. The text stays behaviour- and contract-oriented, carries no volatile implementation detail, and no automated check reads it.

## Product Intent

Forgel exposes one documented, versioned daemon API that every client builds on. This release moves that API from a local Unix socket to a public HTTP REST surface so clients — Forgel Code, the future Telegram bot and web interface, the SDK and third-party clients — can work with the daemon from another machine, while same-machine access stays automatic on the same trust boundary as the local socket and remote access stays an explicit, revocable owner decision over a protected channel. The public contract and the user documentation are the only source a client author and the owner have; they must state the HTTP shape, the streaming channel, the access model and the remote setup accurately and stay oriented to stable interfaces.

## User Experience

The owner keeps starting, stopping and checking the daemon with direct engine operations and keeps working locally with no token to configure: local clients obtain access automatically on the same trust boundary as before. To let another machine in, the owner explicitly enables network access, places the daemon behind a TLS-terminating reverse proxy, creates a token, copies the secret shown once, configures the remote client with the address and the token, and can later list tokens as metadata and revoke one. A client author reads one document and learns how to reach each operation over HTTP, what each request and reply contain, which structured failures exist, how streaming, questions, answers and interruption behave, and how to connect locally or remotely; when a remote client has no address or no token it reports a clear error instead of quietly starting a local daemon.

## Roadmap

—

## Goals

- The public daemon API contract describes the HTTP REST form of the API and stays a standalone document sufficient for a client author.
- The contract preserves the operation catalogue, result envelope, structured failures and protocol versioning one-to-one with the contract before the migration.
- Real-time delivery over HTTP is documented as delivery without polling for running operations and for the work-event stream.
- The two access types, the loopback-only default and remote access behind a TLS-terminating reverse proxy are documented as the owner decided.
- The remote setup and the clear failure of a remote client missing its address or token are documented in the user documentation.
- No public document still describes the client interface as local-connection-only, and no automated check reads the documentation.

## Non-Goals

- Changing the daemon's behaviour, its transport or its access enforcement in any way; this is a documentation change.
- Adding, removing or changing any automated check that reads documentation text.
- Writing the SDK, rewriting Forgel Code, adding a Telegram bot or a web interface; those are later releases.
- Documenting access surfaces or token management capabilities the delivered engine does not offer.
- Prescribing volatile implementation details such as internal structure, timings, size or duration bounds, or specific local environment facts.
- Adding, removing or changing declared end-to-end scenarios; the real end-to-end proof of the migrated API belongs to another task of this release.
- Re-deciding the access model, the protected channel or what viewing a token shows; those are recorded owner answers.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Trusted same-machine access works through one HTTP listener on the loopback interface with an engine-generated per-user local credential kept where only the current OS user can read it and picked up automatically by local clients, so the owner configures no token; the trust boundary stays that of the local connection before the migration. | Recorded planner question q-136e7a969092 and the owner's recorded answer 'Loopback HTTP with an auto-issued local credential' (plan notes of the daemon API migration release). |
| — | The protected channel for token transfer over the network is provided only behind a TLS-terminating reverse proxy: the daemon never terminates TLS, network mode binds the loopback interface and refuses any direct remote plaintext request. | Recorded planner question q-054640e167b9 and the owner's recorded answer 'Only behind a TLS-terminating reverse proxy' (plan notes). |
| — | Viewing a token shows the secret only once, at creation; afterwards the owner can list tokens with name, creation time and last use, and the secret cannot be retrieved again. | Recorded planner question q-a22cce43658b and the owner's recorded answer 'Secret once, metadata afterwards' (plan notes). |
| — | The daemon's own start, stop and status stay direct engine operations and a missing daemon is started for a forwarded client operation on the same machine; this local automatic start must not apply to a remote address. | Recorded owner answer q-8399274988fb, restated in the plan notes of the daemon API migration release. |
| — | The daemon's own life cycle — start, stop and status — stays a direct command-line operation while all client operations go through the daemon API. | D-138 (and D-112) in the recorded user decision log. |
| — | Documentation states behaviour and contracts and never volatile implementation details such as internal structure, timings, runtime bounds or local environment specifics. | D-109 in the recorded user decision log and the project documentation rules. |
| — | Automated tests, guards or checks that read documentation text are forbidden; documentation correctness is established by review of the text. | D-143 (also D-023) in the recorded user decision log. |
| — | A separate documented daemon API layer exists as the contract all clients build on, covering operations, results, errors, a real-time event stream, user questions and answers, request interruption and protocol versioning. | D-137 / D-124 and D-111 / D-117 in the recorded user decision log. |

## Functional Requirements

- **FR-1**: The standalone daemon API contract presents the daemon's public interface in its HTTP REST form: for every client operation it states how a client addresses that operation over HTTP and what a request and a reply contain, including how a successful outcome and a structured failure are carried, and it stays sufficient for a client author to implement a client from that document alone without reading engine code.
- **FR-2**: The contract states the protocol compatibility rule in the HTTP form: the contract version a request carries, the versions the daemon supports, the structured version-mismatch outcome naming the version the request carried and the versions the daemon supports, and the rule that a published version is never extended in place but replaced by a new version.
- **FR-3**: The contract carries the same one-to-one operation set as before the migration — every client operation with its parameters, defaults and result fields, the common result envelope and the same stable failure outcomes in their HTTP form — with no operation, parameter, result field or failure outcome dropped or renamed.
- **FR-4**: The contract keeps the daemon's own start, stop and status outside the API as direct engine operations, and keeps the rule that a client operation invoked while no daemon is running starts one first and completes through it.
- **FR-5**: The contract describes real-time delivery over HTTP: the output and progress of a running operation, the operation's input requests, its terminal result and the daemon's live work-event stream are delivered to the client on one open response as they appear, without polling and without the client asking again, and the contract defines how that response is framed, how its pieces are separated and how it ends.
- **FR-6**: The contract keeps owner questions and answers in the HTTP form: pending questions with the options offered, free-text answers, single-select and multi-select rules, answering and declining, the structured failures for an invalid, unknown or already settled question, and that an answer reaches the waiting work exactly once.
- **FR-7**: The contract keeps request interruption in the HTTP form: naming an in-flight request, the interruption taking effect at the boundary of the step in progress without completing later steps, the structured interrupted outcome carrying the text already delivered, the defined reasons for an interruption that stops nothing, and the guarantee that an interruption never answers, declines or withdraws a pending question.
- **FR-8**: The contract states the ordering and preemption guarantees in the HTTP form: operations served in arrival order without overlapping, an owner message suspending background work after the step in progress with that work resuming from the step it reached, several clients sharing one question state and one set of running requests, and the live work-event stream's event kinds, attribution, ordering, gap and reconnection behaviour.
- **FR-9**: The contract describes trusted same-machine access as the owner decided: one HTTP listener on the loopback interface serves local clients, the engine issues a per-user local credential kept where only the current OS user can read it, local clients pick it up automatically, the owner configures no token for local use, and the trust boundary is the same as the local connection had — only the current OS user.
- **FR-10**: The contract describes remote access through access tokens the owner explicitly creates, views and revokes, as the owner decided: the full secret is shown only when a token is created, afterwards tokens are listed with their name, creation time and last use and the secret cannot be retrieved again, a revoked token no longer grants access, and a request carrying an absent, unknown or revoked token is refused with a defined structured outcome and is never served.
- **FR-11**: The contract and the user documentation state that the daemon listens only on the local interface by default, that network access is enabled explicitly, that the daemon never terminates TLS itself, and, as the owner decided, that remote access works only behind a TLS-terminating reverse proxy with any direct plaintext request from a non-local peer refused.
- **FR-12**: The user documentation describes how the owner exposes the daemon to another machine and connects a remote client: enabling network access explicitly, placing the daemon behind a TLS-terminating reverse proxy, creating a token and taking the secret shown once, configuring the remote client with the remote address and the token, and revoking a token that is no longer needed, with no undocumented or manual repair step required from the owner.
- **FR-13**: The documentation states that automatic starting of a missing daemon applies only to a client on the same machine, and that a client given a remote address reports a clear error naming the missing address or token when either is not set, without starting a local daemon in place of the remote one.
- **FR-14**: The documentation is consistent throughout: no public contract or user document still describes the client interface as available only through a local connection on the same machine, while the daemon's start, stop and status remain documented as direct engine operations.
- **FR-15**: The documentation stays behaviour- and contract-oriented: it describes interfaces, access rules and user-visible behaviour only, and carries no volatile implementation detail such as internal structure, timings, size or duration bounds, measurements or specific local environment facts.
- **FR-16**: The documentation is accepted on review of its text alone: the change adds no automated check that reads documentation text, removes no such check and weakens no existing behaviour check.

## User Stories

- As a client author building the SDK, the future Telegram bot or a third-party client, I want one contract document that describes how to reach each operation over HTTP, what requests and replies contain, how streaming, questions and interruption behave and which access rules apply, so that I can implement a client without reading engine code.
- As the owner, I want local clients to work with the daemon without configuring any token, so that same-machine use stays as frictionless and as private as it was before the migration.
- As the owner, I want remote access to be an explicit decision I take by creating a token and enabling network access, and to be revocable, so that the daemon stays closed to my machine unless I open it deliberately.
- As the owner configuring a client on another machine, I want a documented remote setup with the protected channel and the token, and a clear error when I forget the address or the token, so that I do not have to read engine code to make it work.
- As a reviewer, I want the contract and the user documentation to describe only stable interfaces and user-visible behaviour, so that the documents do not go stale with the next behaviour change.

## Acceptance Criteria

- **AC-1**: Review of the contract finds how a client addresses every client operation over HTTP and what each request and reply contain, so a reader can implement a client from the document without consulting engine code.
- **AC-2**: Review finds the compatibility rule and the structured version-mismatch outcome stated for the HTTP form, including what that outcome names and the rule against extending a published version in place.
- **AC-3**: Review finds the operations, parameters, defaults, result fields, result envelope and failure outcomes in the contract matching what the daemon serves, one to one, with none dropped or renamed.
- **AC-4**: Review finds the daemon's start, stop and status still outside the API as direct engine operations, and the rule that a client operation with no running daemon starts one and completes through it.
- **AC-5**: Review finds running-operation output and progress, operation input requests, the terminal result and the live work-event stream documented as delivered on one open response as they appear, without polling, with the framing and termination defined.
- **AC-6**: Review finds questions, answers and declines documented with the same behaviours, single- and multi-select and free-text rules, settlement failures and exactly-once delivery as before the migration.
- **AC-7**: Review finds interruption documented with the step-boundary rule, the structured interrupted outcome, the reasons for stopping nothing, and the guarantee that a pending question is untouched.
- **AC-8**: Review finds the ordering, owner-message preemption, shared question state and event-stream ordering, gap and reconnection guarantees documented consistently in the HTTP form.
- **AC-9**: Review finds the contract stating that local clients get access automatically through a per-user local credential readable only by the current OS user on the loopback listener, on the same trust boundary as the local connection before the migration, with no token configured by the owner.
- **AC-10**: Review finds token creation, listing after creation and revocation documented, the secret shown only at creation and later listings limited to name, creation time and last use, and a missing, unknown or revoked token refused with a defined structured outcome.
- **AC-11**: Review finds the loopback-only default, the explicit enabling of network access, the daemon never terminating TLS, and remote access only behind a TLS-terminating reverse proxy with direct non-local plaintext requests refused.
- **AC-12**: Review finds a complete remote setup and token revocation procedure in the user documentation, consistent with the access rules and requiring no undocumented or manual step from the owner.
- **AC-13**: Review finds the documentation stating that automatic starting of a missing daemon is same-machine only, and that a remote client missing its address or token reports a clear error and starts no local daemon.
- **AC-14**: Review finds no public contract or user document describing the client interface as available only through a local connection on the same machine, while start, stop and status stay documented as direct engine operations.
- **AC-15**: Review finds the documentation describing stable interfaces, access rules and user-visible behaviour only, with no internal structure, timings, size or duration bounds, measurements or local environment specifics.
- **AC-16**: Review of the change finds no automated check that reads documentation text added and no existing behaviour check removed or weakened.

## Work Packages

### 1. HTTP REST contract surface and versioned operation catalogue
- The standalone daemon API contract presents the daemon's public interface in its HTTP REST form: for every client operation it states how a client addresses that operation over HTTP and what a request and a reply contain, including how a successful outcome and a structured failure are carried, and it stays sufficient for a client author to implement a client from that document alone without reading engine code.
- The contract states the protocol compatibility rule in the HTTP form: the contract version a request carries, the versions the daemon supports, the structured version-mismatch outcome naming the version the request carried and the versions the daemon supports, and the rule that a published version is never extended in place but replaced by a new version.
- The contract carries the same one-to-one operation set as before the migration — every client operation with its parameters, defaults and result fields, the common result envelope and the same stable failure outcomes in their HTTP form — with no operation, parameter, result field or failure outcome dropped or renamed.
- The contract keeps the daemon's own start, stop and status outside the API as direct engine operations, and keeps the rule that a client operation invoked while no daemon is running starts one first and completes through it.
- Review of the contract finds how a client addresses every client operation over HTTP and what each request and reply contain, so a reader can implement a client from the document without consulting engine code.
- Review finds the compatibility rule and the structured version-mismatch outcome stated for the HTTP form, including what that outcome names and the rule against extending a published version in place.
- Review finds the operations, parameters, defaults, result fields, result envelope and failure outcomes in the contract matching what the daemon serves, one to one, with none dropped or renamed.
- Review finds the daemon's start, stop and status still outside the API as direct engine operations, and the rule that a client operation with no running daemon starts one and completes through it.

### 2. Real-time delivery, questions, interruption and ordering semantics
- The contract describes real-time delivery over HTTP: the output and progress of a running operation, the operation's input requests, its terminal result and the daemon's live work-event stream are delivered to the client on one open response as they appear, without polling and without the client asking again, and the contract defines how that response is framed, how its pieces are separated and how it ends.
- The contract keeps owner questions and answers in the HTTP form: pending questions with the options offered, free-text answers, single-select and multi-select rules, answering and declining, the structured failures for an invalid, unknown or already settled question, and that an answer reaches the waiting work exactly once.
- The contract keeps request interruption in the HTTP form: naming an in-flight request, the interruption taking effect at the boundary of the step in progress without completing later steps, the structured interrupted outcome carrying the text already delivered, the defined reasons for an interruption that stops nothing, and the guarantee that an interruption never answers, declines or withdraws a pending question.
- The contract states the ordering and preemption guarantees in the HTTP form: operations served in arrival order without overlapping, an owner message suspending background work after the step in progress with that work resuming from the step it reached, several clients sharing one question state and one set of running requests, and the live work-event stream's event kinds, attribution, ordering, gap and reconnection behaviour.
- Review finds running-operation output and progress, operation input requests, the terminal result and the live work-event stream documented as delivered on one open response as they appear, without polling, with the framing and termination defined.
- Review finds questions, answers and declines documented with the same behaviours, single- and multi-select and free-text rules, settlement failures and exactly-once delivery as before the migration.
- Review finds interruption documented with the step-boundary rule, the structured interrupted outcome, the reasons for stopping nothing, and the guarantee that a pending question is untouched.
- Review finds the ordering, owner-message preemption, shared question state and event-stream ordering, gap and reconnection guarantees documented consistently in the HTTP form.

### 3. Access model: automatic local credential and owner-created revocable tokens
- The contract describes trusted same-machine access as the owner decided: one HTTP listener on the loopback interface serves local clients, the engine issues a per-user local credential kept where only the current OS user can read it, local clients pick it up automatically, the owner configures no token for local use, and the trust boundary is the same as the local connection had — only the current OS user.
- The contract describes remote access through access tokens the owner explicitly creates, views and revokes, as the owner decided: the full secret is shown only when a token is created, afterwards tokens are listed with their name, creation time and last use and the secret cannot be retrieved again, a revoked token no longer grants access, and a request carrying an absent, unknown or revoked token is refused with a defined structured outcome and is never served.
- The contract and the user documentation state that the daemon listens only on the local interface by default, that network access is enabled explicitly, that the daemon never terminates TLS itself, and, as the owner decided, that remote access works only behind a TLS-terminating reverse proxy with any direct plaintext request from a non-local peer refused.
- Review finds the contract stating that local clients get access automatically through a per-user local credential readable only by the current OS user on the loopback listener, on the same trust boundary as the local connection before the migration, with no token configured by the owner.
- Review finds token creation, listing after creation and revocation documented, the secret shown only at creation and later listings limited to name, creation time and last use, and a missing, unknown or revoked token refused with a defined structured outcome.
- Review finds the loopback-only default, the explicit enabling of network access, the daemon never terminating TLS, and remote access only behind a TLS-terminating reverse proxy with direct non-local plaintext requests refused.

### 4. Remote exposure and the same-machine limit of automatic start
- The user documentation describes how the owner exposes the daemon to another machine and connects a remote client: enabling network access explicitly, placing the daemon behind a TLS-terminating reverse proxy, creating a token and taking the secret shown once, configuring the remote client with the remote address and the token, and revoking a token that is no longer needed, with no undocumented or manual repair step required from the owner.
- The documentation states that automatic starting of a missing daemon applies only to a client on the same machine, and that a client given a remote address reports a clear error naming the missing address or token when either is not set, without starting a local daemon in place of the remote one.
- Review finds a complete remote setup and token revocation procedure in the user documentation, consistent with the access rules and requiring no undocumented or manual step from the owner.
- Review finds the documentation stating that automatic starting of a missing daemon is same-machine only, and that a remote client missing its address or token reports a clear error and starts no local daemon.

### 5. Documentation coherence and documentation discipline
- The documentation is consistent throughout: no public contract or user document still describes the client interface as available only through a local connection on the same machine, while the daemon's start, stop and status remain documented as direct engine operations.
- The documentation stays behaviour- and contract-oriented: it describes interfaces, access rules and user-visible behaviour only, and carries no volatile implementation detail such as internal structure, timings, size or duration bounds, measurements or specific local environment facts.
- The documentation is accepted on review of its text alone: the change adds no automated check that reads documentation text, removes no such check and weakens no existing behaviour check.
- Review finds no public contract or user document describing the client interface as available only through a local connection on the same machine, while start, stop and status stay documented as direct engine operations.
- Review finds the documentation describing stable interfaces, access rules and user-visible behaviour only, with no internal structure, timings, size or duration bounds, measurements or local environment specifics.
- Review of the change finds no automated check that reads documentation text added and no existing behaviour check removed or weakened.

## End-to-end Scope

—

## Scope Boundaries

- The standalone public daemon API contract, rewritten from the local-socket form to the HTTP REST form and remaining usable by a client author without reading engine code.
- The user-facing engine documentation that describes how the daemon is reached and used, including the access model and the remote setup.
- Documenting protocol versioning, the complete one-to-one operation catalogue with parameters and result fields, the result envelope and the structured failure outcomes in the HTTP form.
- Documenting real-time delivery over HTTP of running-operation output and progress, operation input requests, the terminal result and the daemon's live work-event stream, without polling.
- Documenting owner questions and answers, request interruption, operation ordering and step-level preemption in the HTTP form.
- Documenting trusted same-machine access with the automatically issued local credential, and remote access with owner-created revocable tokens whose secret is shown only at creation.
- Documenting the loopback-only default, the explicit enabling of network access, remote access only behind a TLS-terminating reverse proxy, and the clear failure of a remote client when its address or token is not set.
- Keeping the daemon's own start, stop and status documented as direct engine operations outside the API, and local automatic start documented as same-machine only.
- Changing the daemon's behaviour, its transport or its access enforcement in any way; this is a documentation change.
- Adding, removing or changing any automated check that reads documentation text.
- Writing the SDK, rewriting Forgel Code, adding a Telegram bot or a web interface; those are later releases.
- Documenting access surfaces or token management capabilities the delivered engine does not offer.
- Prescribing volatile implementation details such as internal structure, timings, size or duration bounds, or specific local environment facts.
- Adding, removing or changing declared end-to-end scenarios; the real end-to-end proof of the migrated API belongs to another task of this release.
- Re-deciding the access model, the protected channel or what viewing a token shows; those are recorded owner answers.

## Risks

- The text could drift from the delivered HTTP behaviour if a later task of the release changes addressing, naming or access enforcement after it is written; the release's real end-to-end verification against the running daemon is what shows the contract matches reality.
- Fragments of the old local-socket description may survive in secondary documents such as usage, installation and process texts, leaving a public reader with contradictory instructions; review must sweep every public surface.
- The token management surface is delivered by another task of this release; if its naming is not yet stable the text could describe a capability that does not exist, so the wording must be aligned with the delivered behaviour.
- Volatile details such as stream framing sizes, timeouts or bounds could creep back into the text; those belong to the behaviour, not to the contract, and must be removed rather than matched by changing behaviour.
- Any automated check that reads documentation text would re-create the forbidden loop the project explicitly rejected in its recorded rules.
- Reviewers might accept a partial migration where the transport is updated but the access model, the remote setup or the remote client failure is described vaguely; each of those is an explicit acceptance criterion.

## Open Questions

- None.

## Assumptions

- The earlier tasks of this release — the HTTP REST interface with its one-shot operations, the real-time streaming channel, the owner-created revocable tokens with explicit network exposure, and the remote client connection handling — are delivered before this documentation task runs, and the documentation describes their delivered behaviour.
- Concrete addressing details, request and response naming, and the name of the owner's token management capability are taken from the delivered behaviour when the text is written; they are deliberately not fixed by this specification.
- Real-time delivery over HTTP is described as delivery on one open response without polling (planner assumption recorded in the plan notes); the precise framing is whatever the delivered behaviour uses.
- The public surfaces to update are the standalone daemon API contract and the user-facing engine documentation that describes how the daemon is reached and used.
- The TLS-terminating reverse proxy is operator-provided infrastructure outside the engine; the documentation explains the arrangement without the engine terminating TLS itself.
- Statements elsewhere that merely describe direct engine operations on the local machine stay as they are; only statements about how clients reach the daemon API change.
- This task is judged by review of its text, with no automated check reading the documentation.

## Related Documents

- docs/daemon-api.md
- docs/install.md
- README.md
- FORGEL.md
- AGENTS.md
- docs/program/decisions.md

## Revision History

- 1.0.0 — initial specification for the task that documents the HTTP REST daemon API contract, its access model and remote setup.
- 1.1.0 — split the single work package into five cohesive packages of at most four acceptance criteria each; restated requirements, acceptance, constraints, goals, risks and assumptions as observable behaviour with no interface naming, paths or implementation detail.
- 1.2.0 — gave each work package its title and removed remaining identifiers from requirements, risks and decisions wording.
- 1.3.0 — removed the last implementation wording from the constraints so the document states functional behaviour only.


## Summary

Documented the HTTP REST daemon API contract, its access model and remote setup in the public documentation. docs/daemon-api.md now has a unified HTTP interface and access section with automatic same-machine access (loopback listener, per-user local credential, no owner-configured token, same trust boundary), a new Remote access section covering the disabled-by-default daemon.network_access setting, loopback-only binding, the daemon never terminating TLS, remote access only behind a TLS-terminating reverse proxy with forwarded-address/HTTPS confirmation, structured refusals (untrusted_peer, remote_access_disabled, unprotected_channel, unauthorized, forbidden), owner-created revocable access tokens whose secret is shown only once and whose listings carry name, creation time and last use, and remote-client behaviour (HTTPS-only address, certificate/host-name verification before sending the token, clear error naming a missing address or token, never starting or falling back to a local daemon). The Error section gained the `forbidden` outcome and an HTTP request-refusal table, and the compatibility/versioning, operation catalogue, streaming, questions, interruption and ordering sections stay intact one-to-one with the delivered daemon. README.md gained a "Daemon API and Remote Access" section with a complete remote setup and token revocation procedure (enable network access with `/config set daemon.network_access true` and restart the daemon, place it behind a TLS-terminating reverse proxy, `forgel token create`, configure FORGEL_DAEMON_ADDRESS and FORGEL_DAEMON_TOKEN, `forgel token revoke`), states that automatic daemon start applies only same-machine and that a remote client missing its address or token reports a clear error and starts no local daemon, notes network access in the daemon configuration description, and links the contract. No engine code, tests or automated checks were changed; documentation correctness is for review.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `README.md`
- `docs/daemon-api.md`

## Commands

- none

## Final Test Output

```
not run
```

## Actions

- read_file: docs/daemon-api.md
- search_files: Unix socket|unix socket|AF_UNIX|local connection @ . *.md
- search_files: daemon-api|daemon API|daemon api @ . *.md
- read_file: docs/daemon-api.md
- read_file: docs/daemon-api.md
- read_file: src/forgel/daemon_http.py
- read_file: src/forgel/access_tokens.py
- read_file: src/forgel/remote_client.py
- read_file: src/forgel/daemon_config.py
- search_files: network_access|access.token|access_token|FORGEL_DAEMON_ADDRESS|FORGEL_DAEMON_TOKEN|token @ src/forgel/cli.py
- read_file: docs/daemon-api.md
- read_file: docs/install.md
- read_file: README.md
- search_files: socket|daemon\.sock @ docs
- search_files: socket|daemon\.sock @ README.md
- search_files: network_access|non-local|non_local|Forbidden|TLS|plaintext|token @ src/forgel/daemon_http.py
- read_file: src/forgel/remote_client.py
- search_files: network_access|network access|non-local|loopback|403|Forbidden|remote access @ src/forgel
- read_file: docs/daemon-api.md
- search_files: loopback|daemon\.token|daemon\.endpoint|network access @ docs
- search_files: loopback|daemon\.token|daemon\.endpoint|network access|forgel token @ README.md
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- read_file: docs/daemon-api.md
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- search_files: `forgel daemon`|daemon --ensure|daemon --status|daemon --stop|forgel daemon @ docs
- search_files: forgel daemon|daemon --ensure|daemon --status|daemon --stop|forgel token @ README.md
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/daemon_http.py
- read_file: src/forgel/cli.py
- read_file: src/forgel/cli.py
- search_files: cli_token|cli_daemon_network|network_access|remote|token @ src/forgel/locales/en.json
- read_file: src/forgel/cli.py
- search_files: config set|daemon\.network_access|forgel config|set_value @ src/forgel
- search_files: network_access @ src/forgel/chat.py
- search_files: forgel config|daemon\.network_access|network_access @ README.md
- read_file: src/forgel/chat.py
- search_files: network_access|token create|remote_access|unprotected_channel|untrusted_peer @ tests
- read_file: docs/install.md
- search_files: ^## |^###  @ README.md
- search_files: daemon-api|docs/daemon|Daemon API|HTTP interface|client interface @ README.md
- search_files: daemon @ docs/engine-behaviour.md
- search_files: daemon-api|daemon API|HTTP|loopback|remote @ docs/agent-context.md
- read_file: README.md
- read_file: README.md
- read_file: docs/engine-behaviour.md
- read_file: docs/engine-behaviour.md
- read_file: src/forgel/daemon_api.py
- search_files: remote|token|network|loopback|endpoint|credential @ docs/engine-behaviour.md
- search_files: daemon @ docs/agent-context.md
- search_files: remote|access token|network access|loopback @ README.md
- read_file: tests/test_daemon_remote_access.py
- search_files: chat_config_restart|chat_config_set_daemon @ src/forgel/locales/en.json
- read_file: README.md
- search_files: daemon @ docs/install.md
- read_file: tests/test_client_remote_access.py
- search_files: FORGEL_DAEMON_ADDRESS|FORGEL_DAEMON_TOKEN|remote daemon address|remote daemon access token @ tests/test_client_remote_access.py
- read_file: tests/test_client_remote_access.py
- read_file: tests/test_client_remote_access.py
- search_files: def send_frames|def send_json|def error_frame|status @ src/forgel/daemon_http.py
- search_files: def error_frame|def result_frame|FORBIDDEN|INTERRUPTED|def validate_version @ src/forgel/daemon_api.py
- search_files: token|remote_access|unprotected|untrusted @ tests/e2e/run_daemon_api_e2e.py
- read_file: src/forgel/daemon_api.py
- read_file: src/forgel/daemon_http.py
- read_file: src/forgel/cli.py
- read_file: tests/test_daemon_remote_access.py
- search_files: token administration|forbidden|secret|revok|last_used|remote address|missing @ tests/test_daemon_remote_access.py
- read_file: docs/daemon-api.md
- read_file: src/forgel/daemon_api.py
- search_files: docs/[a-z-]+\.md @ README.md
- search_files: docs/daemon-api|daemon-api @ FORGEL.md
- search_files: docs/daemon-api|daemon-api @ AGENTS.md
- search_files: remote|network access|token @ docs/daemon-api.md
- search_files: same machine|same-machine|local connection|local socket|Unix domain|on the same host @ .
- read_file: README.md
- read_file: README.md
- search_files: daemon API|client API|HTTP interface|loopback|access token @ docs
- search_files: daemon API|client interface|client API @ README.md
- search_files: daemon API|HTTP interface|loopback @ PLAN.md
- read_file: src/forgel/daemon_http.py
- read_file: src/forgel/forwarding.py
- search_files: need_stdin|RequestInput @ src/forgel
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- read_file: docs/daemon-api.md
- edit_file: docs/daemon-api.md
- read_file: docs/daemon-api.md
- edit_file: docs/daemon-api.md
- edit_file: docs/daemon-api.md
- read_file: docs/daemon-api.md
- edit_file: docs/daemon-api.md
- edit_file: docs/daemon-api.md
- search_files: local credential|loopback|same machine|the credential @ docs/daemon-api.md
- edit_file: docs/daemon-api.md
- read_file: README.md
- edit_file: README.md
- edit_file: README.md
- edit_file: README.md
- search_files: "token"|cmd_token|token @ src/forgel *.py
- read_file: tests/test_daemon_remote_access.py
- search_files: token|cmd_token @ src/forgel/entry.py
- search_files: token|_DIRECT|DIRECT_|forward @ src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- edit_file: docs/daemon-api.md
- edit_file: docs/daemon-api.md
- edit_file: docs/daemon-api.md
- edit_file: README.md
- search_files: same machine only|local only|only through a local|local connection only @ .
- search_files: daemon|client interface|loopback|HTTP @ docs/install.md
- read_file: docs/daemon-api.md
- edit_file: docs/daemon-api.md
- read_file: docs/daemon-api.md
- edit_file: docs/daemon-api.md
- edit_file: docs/daemon-api.md
- read_file: docs/daemon-api.md
- search_files: HttpProtocolError\( @ src/forgel/daemon_http.py
- read_file: src/forgel/daemon_http.py
- edit_file: docs/daemon-api.md
- read_file: README.md
- search_files: local-http-interface|Local HTTP interface|#remote-access|#http-interface|#errors @ .
- search_files: same machine had before|access model|Remote access @ docs/daemon-api.md
- search_files: daemon\.network_access|FORGEL_DAEMON_ADDRESS|forgel token @ .
- edit_file: docs/daemon-api.md
