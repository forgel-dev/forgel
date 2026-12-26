# Agent Run: Establish an authorized connection to a local or a remote daemon

- Task: `20261226141929_establish-an-authorized-connection-to-a-`
- Status: `done`
- Repository: `sdk`
- Steps: 80
- Finished: 2026-12-26T14:33:06+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The default engine home resolves FORGEL_HOME when set, otherwise ~/.forgel, matching the engine's default home; an explicit engine_home overrides it.
- Empty remote settings are treated as absent so the default local path applies; a non-empty but unusable token has its own invalid_remote_token category to keep all connection failures distinguishable.
- Local access material privacy is evaluated with the current POSIX user identity and ownership/permission bits, accepting a private file or a file inside a private folder as the contract states; when ownership cannot be verified on a platform, local access is refused rather than accepted.
- The returned Connection carries the verified endpoint, daemon instance and authorization material for later operation tasks; the bounded timeout applies only to establishing the connection and is not retained as a deadline for later work.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 80
- Estimated input tokens (all calls): 7231071
- Provider input/output tokens: 10372344 / 111030
- Provider cache hit/miss tokens: 10249600 / 122744
- Estimated prompt at the end: 137610 tokens
- State: not needed

## Specification (`docs/program/specs/20261226141929_establish-an-authorized-connection-to-a-.md`)

# Task Spec: Establish an authorized connection to a local or a remote daemon

## Document Information

| Field | Value |
|-------|-------|
| Feature | Establish an authorized connection to a local or a remote daemon |
| Project | — |
| Task | `20261226141929_establish-an-authorized-connection-to-a-` |
| Plan | `20261226135237_a-thin-client-library-in-a-separate-new-` |
| Repository | `sdk` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-26T14:19:29+00:00 |
| Source | Plan `20261226135237_a-thin-client-library-in-a-separate-new-` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The SDK must be able to reach a Forgel daemon at all before it can call any operation, and the daemon's access model differs sharply between the two places a daemon can be. On the same machine the owner configures nothing: the daemon issues a per-user local credential and listens only on the loopback interface. On another machine the owner enables network access behind a TLS-terminating reverse proxy and issues an access token. The SDK has to obtain the local credential automatically, refuse any local access material that falls outside the current operating-system user's boundary or that names a non-loopback address, prove that the listener really is the daemon of that engine home before presenting the credential, and accept a remote daemon only with an explicit protected-channel address and an access token sent exclusively over a verified protected channel. It must never start, stop or reconfigure a daemon, never call the engine's command line and never depend on engine internals.

**Outcome:** A caller of the SDK can open an authorized connection either to the daemon running for the current user's engine home on the same machine with no token configured, or to a remote daemon with an explicit protected-channel address and an access token. In every case the caller either gets an authorized connection or a clear, categorized failure explaining why it was not granted — daemon unavailable, refused local access, invalid remote address, missing remote setting, unverified peer, or the daemon's own refusal — and no credential or token is ever disclosed, sent to an unverified peer, or used to start or stop a daemon.

## Product Intent

The SDK is a thin client library over the published Forgel daemon API contract, delivered in its own public repository with no runtime dependency beyond the Python standard library and no dependence on engine internals. Connecting is its first capability: later clients (Forgel Code, a Telegram bot and third-party clients) will reach the daemon locally or remotely through the SDK instead of the engine's command line, so the connection layer must carry the full access boundary of the published contract on its own.

## User Experience

A developer using the library configures nothing to reach the daemon on their own computer: the library finds the daemon of their engine home and connects automatically. To reach a daemon on another machine they pass an explicit protected-channel address and an access token, and the library refuses a malformed address, a missing address or token, an unusable token, or an unverified peer before the token travels anywhere. When no daemon answers, when the local access material is not private to the current user or names a non-loopback address, or when the listener does not answer as that daemon, the developer receives a clear failure that names the reason within a bounded time — the library never starts a daemon, never falls back from a remote target to a local one, and never discloses a secret.

## Roadmap

—

## Goals

- Give the SDK's callers an authorized connection to the daemon on their own machine with no token they configure.
- Give the SDK's callers an authorized connection to a daemon on another machine with an explicit protected-channel address and an access token, over a verified protected channel.
- Hold the access boundary exactly as the published contract states it: never use local access material outside the current user's boundary, never connect to a non-loopback local address, never send the credential before the daemon is confirmed, never send the token over an unverified channel.
- Report every connection failure clearly and with a stable category, and never perform daemon life-cycle actions.

## Non-Goals

- Invoking the contract's operations and returning structured results and structured errors — delivered by another task of this release.
- Streaming an operation's partial output, the daemon's live work-event stream, reconnection and a fresh subscription with a snapshot.
- Owner questions and answers, and interrupting a request in flight.
- Protocol version compatibility checking and the version-incompatibility error.
- Packaging and installation of the library, and its written documentation.
- The real-daemon end-to-end verification — delivered by a separate task in the engine repository.
- Starting, stopping, restarting, reporting the status of, or reconfiguring a daemon on any machine, and automatic starting of a missing local daemon.
- Creating, listing or revoking remote access tokens on the daemon machine.
- Forgel Code, a Telegram bot, a web interface or any other user interface.
- Any change to the engine or to the published daemon API contract.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The daemon's own life cycle (start, stop, status) stays a direct command-line operation of the engine; all client operations work through the daemon API. | D-112 / D-138 (recorded owner decision) |
| — | An SDK for the daemon API is delivered in a separate new repository of the project. | D-113 / D-124 (recorded owner decision) |
| — | The machine-readable parameterised command line is no longer the client's entry point: client operations go through the daemon API and the SDK. | D-118 / D-127 / D-139 (recorded owner decision) |
| — | End-to-end rules are binding on plans, specifications and acceptance criteria: deterministic verifiable outcomes, and full state reset between scenarios or scenario groups with a proportionate reset cost. | D-122 / D-142 (recorded owner decision) |
| — | Automated tests that read documentation are forbidden; documentation correctness is established by review of the text. | D-123 / D-143 (recorded owner decision) |
| — | Local same-machine access uses loopback HTTP with a credential the engine auto-issues per user; the owner configures no token for local use and the trust boundary stays the current operating-system user only. | Recorded owner answer to planning question q-136e7a969092, "Loopback HTTP with an auto-issued local credential" |
| — | Remote access exists only behind an owner-placed TLS-terminating reverse proxy; the daemon never terminates TLS itself, so a remote client verifies the peer certificate before sending its access token and never sends it over plaintext. | Recorded owner answer to planning question q-054640e167b9, "Only behind a TLS-terminating reverse proxy" |
| — | Remote access token administration (secret shown once, metadata afterwards) is an engine-side concern on the daemon machine and is out of the SDK's scope. | Recorded owner answer to planning question q-a22cce43658b, "Secret once, metadata afterwards" |

## Functional Requirements

- **FR-1**: With no token configured by the caller, the library establishes an authorized connection to the daemon that runs for the current user's engine home on the same machine, obtaining the per-user local access credential of that engine home automatically.
- **FR-2**: The caller may name the engine home to connect to; when no engine home is named, the current user's engine home is used.
- **FR-3**: Local access material that is not private to the current operating-system user is never used: when the recorded local interface or the local access credential exists and is not private to the current user, the library opens no connection to the recorded interface and reports a daemon-unavailable failure that names the refusal.
- **FR-4**: When the recorded local interface names an address that is not a loopback address, the library opens no connection to that address and reports a daemon-unavailable failure that names the refusal.
- **FR-5**: Before the local access credential is sent, the library confirms, without presenting the credential, that the listener answers as the daemon of that engine home; the credential is sent only after that confirmation succeeds, and a listener that answers as another daemon, as something that is not the daemon, or not at all never receives the credential.
- **FR-6**: When no daemon answers for the engine home — nothing accepts a connection there, or no local access material is recorded for it — the library reports a clear daemon-unavailable failure to the caller.
- **FR-7**: The library never starts, stops, restarts or reconfigures a daemon and never reports a daemon's life-cycle state; a missing daemon is a failure reported to the caller and never a reason for the library to act.
- **FR-8**: Establishing a connection is bounded in time: a peer that accepts a connection and never answers, or answers as something other than the daemon, yields a daemon-unavailable failure within the bounded wait, no daemon is started in place of that listener, and the call never waits indefinitely; the caller may set the bounded wait, and the wait applies to establishing the connection and never truncates work performed after it.
- **FR-9**: The library connects to a daemon on another machine only when the caller supplies an explicit protected-channel address of the daemon behind its TLS-terminating reverse proxy and an access token for that connection, and it sends the token only over a channel whose peer identity it has verified through that channel's own certificate and host-name verification.
- **FR-10**: A remote address that is not a protected-channel address naming a host and an optional port is refused with a clear failure naming the address problem before any connection is opened: another scheme, a path, a query, a fragment, an embedded user name or password, a missing or unusable host and an unusable port are each refused.
- **FR-11**: A remote address supplied without a token fails with a failure naming the missing token, and a token supplied without an address fails with a failure naming the missing address; in both cases no connection is opened and no local daemon is addressed, used or started.
- **FR-12**: An access token whose value cannot be carried safely as a bearer credential — because it contains whitespace, control characters or non-ASCII characters — is refused with a clear failure before any connection is opened.
- **FR-13**: When the peer's identity cannot be verified through the protected channel's certificate and host-name verification, the access token is never sent, the failure is reported to the caller, and the library does not retry over an unverified channel.
- **FR-14**: A remote access attempt the daemon refuses is reported to the caller with the daemon's own error code and message, including disabled network access, an unconfirmed protected channel and a refused token.
- **FR-15**: When a remote target is used, the library never addresses a local daemon, never falls back to one, and never starts, stops or reconfigures a daemon on either machine.
- **FR-16**: Every connection failure reaches the caller with a stable machine-readable category that distinguishes daemon unavailable, refused local access, invalid remote address, missing remote setting, unverified peer and the daemon's own refusal, together with a human-readable message; no connection failure is silent, and no failed attempt is reported as an authorized connection.
- **FR-17**: The local access credential, the access token and any user name or password carried in a rejected address never appear in a message, rendered text, exception description or record the library produces.
- **FR-18**: The library is a thin client over the published daemon API contract: it never invokes the engine's command line, never imports or reads engine internals, and uses no runtime dependency beyond the Python standard library.

## User Stories

- As an application developer working on the daemon machine, I want the SDK to find the local daemon's access automatically, so that I configure no token for local use.
- As a developer on another machine, I want to reach the daemon with an explicit protected-channel address and an access token, so that my client works through the owner's protected endpoint.
- As the owner, I want the SDK to refuse any local access material that is not private to the current operating-system user and any non-loopback local target, so that the trust boundary stays the current user only.
- As the owner, I want the SDK to refuse a malformed remote address, a missing address or token, or an unverified peer before the token travels anywhere, so that a token is never exposed.
- As a developer whose machine has no daemon running, I want a clear daemon-unavailable failure, so that I know the daemon's life cycle is a separate engine operation.

## Acceptance Criteria

- **AC-1**: A caller who configures no token obtains an authorized connection to a running daemon for the current user's engine home on the same machine, and the same call succeeds when the caller names the engine home explicitly.
- **AC-2**: When the recorded local interface or the local access credential exists and is not private to the current operating-system user, the listener on the recorded interface receives no connection at all and the caller receives a daemon-unavailable failure naming the refusal.
- **AC-3**: When the recorded local interface names a non-loopback address, no connection is opened to that address and the caller receives a daemon-unavailable failure naming the refusal.
- **AC-4**: Against a listener that answers as another daemon, answers as something that is not the daemon, or never answers, the local credential is never transmitted in any request and the caller receives a failure identifying the attempt as daemon unavailable.
- **AC-5**: With no daemon running for the engine home, the attempt fails as daemon unavailable and no daemon is started as a side effect of the call.
- **AC-6**: A listener that accepts a connection and never answers yields a daemon-unavailable failure within the bounded wait the caller set, and the call returns instead of hanging.
- **AC-7**: A remote connection with a valid protected-channel address and a valid access token is established over a channel whose peer certificate and host name were verified, and the token is transmitted only over that channel, including in the identity-confirmation request that precedes further use of the connection.
- **AC-8**: Each malformed remote address — a scheme other than the protected one, a path, a query, a fragment, an embedded user name or password, a missing or unusable host, an unusable port — is refused before any connection to the target is opened, with a message naming the address problem.
- **AC-9**: A token without an address fails naming the missing address and an address without a token fails naming the missing token; neither opens a connection, neither addresses a local daemon and neither starts one; a token containing whitespace, control characters or non-ASCII characters is refused before any connection is opened.
- **AC-10**: When the peer certificate or host name cannot be verified, no token is transmitted in any request and the caller receives a clear failure; and a remote attempt the daemon refuses — disabled network access, an unconfirmed protected channel, a refused token — is reported with the daemon's own error code and message.
- **AC-11**: While a remote connection attempt runs, no local access material is read or used and no local daemon is contacted, started or stopped.
- **AC-12**: Each distinct connection failure produces a distinguishable, stable failure category plus a human-readable message, and no failed attempt is reported as an authorized connection.
- **AC-13**: No local credential, access token or user name and password taken from a rejected address appears in any message, rendered text or record the library produces.
- **AC-14**: The library establishes a local and a remote connection in an environment where no engine executable exists and no engine component is loadable, and it adds no runtime dependency beyond the Python standard library.

## Work Packages

### 1. Automatic same-machine connection with the per-user local credential
- With no token configured by the caller, the library establishes an authorized connection to the daemon that runs for the current user's engine home on the same machine, obtaining the per-user local access credential of that engine home automatically.
- The caller may name the engine home to connect to; when no engine home is named, the current user's engine home is used.
- Local access material that is not private to the current operating-system user is never used: when the recorded local interface or the local access credential exists and is not private to the current user, the library opens no connection to the recorded interface and reports a daemon-unavailable failure that names the refusal.
- When the recorded local interface names an address that is not a loopback address, the library opens no connection to that address and reports a daemon-unavailable failure that names the refusal.
- Before the local access credential is sent, the library confirms, without presenting the credential, that the listener answers as the daemon of that engine home; the credential is sent only after that confirmation succeeds, and a listener that answers as another daemon, as something that is not the daemon, or not at all never receives the credential.
- A caller who configures no token obtains an authorized connection to a running daemon for the current user's engine home on the same machine, and the same call succeeds when the caller names the engine home explicitly.
- When the recorded local interface or the local access credential exists and is not private to the current operating-system user, the listener on the recorded interface receives no connection at all and the caller receives a daemon-unavailable failure naming the refusal.
- When the recorded local interface names a non-loopback address, no connection is opened to that address and the caller receives a daemon-unavailable failure naming the refusal.
- Against a listener that answers as another daemon, answers as something that is not the daemon, or never answers, the local credential is never transmitted in any request and the caller receives a failure identifying the attempt as daemon unavailable.

### 2. Local unavailability, bounded waits and no daemon life cycle
- When no daemon answers for the engine home — nothing accepts a connection there, or no local access material is recorded for it — the library reports a clear daemon-unavailable failure to the caller.
- The library never starts, stops, restarts or reconfigures a daemon and never reports a daemon's life-cycle state; a missing daemon is a failure reported to the caller and never a reason for the library to act.
- Establishing a connection is bounded in time: a peer that accepts a connection and never answers, or answers as something other than the daemon, yields a daemon-unavailable failure within the bounded wait, no daemon is started in place of that listener, and the call never waits indefinitely; the caller may set the bounded wait, and the wait applies to establishing the connection and never truncates work performed after it.
- With no daemon running for the engine home, the attempt fails as daemon unavailable and no daemon is started as a side effect of the call.
- A listener that accepts a connection and never answers yields a daemon-unavailable failure within the bounded wait the caller set, and the call returns instead of hanging.

### 3. Remote connection with an explicit protected address and access token
- The library connects to a daemon on another machine only when the caller supplies an explicit protected-channel address of the daemon behind its TLS-terminating reverse proxy and an access token for that connection, and it sends the token only over a channel whose peer identity it has verified through that channel's own certificate and host-name verification.
- A remote address that is not a protected-channel address naming a host and an optional port is refused with a clear failure naming the address problem before any connection is opened: another scheme, a path, a query, a fragment, an embedded user name or password, a missing or unusable host and an unusable port are each refused.
- A remote address supplied without a token fails with a failure naming the missing token, and a token supplied without an address fails with a failure naming the missing address; in both cases no connection is opened and no local daemon is addressed, used or started.
- An access token whose value cannot be carried safely as a bearer credential — because it contains whitespace, control characters or non-ASCII characters — is refused with a clear failure before any connection is opened.
- A remote connection with a valid protected-channel address and a valid access token is established over a channel whose peer certificate and host name were verified, and the token is transmitted only over that channel, including in the identity-confirmation request that precedes further use of the connection.
- Each malformed remote address — a scheme other than the protected one, a path, a query, a fragment, an embedded user name or password, a missing or unusable host, an unusable port — is refused before any connection to the target is opened, with a message naming the address problem.
- A token without an address fails naming the missing address and an address without a token fails naming the missing token; neither opens a connection, neither addresses a local daemon and neither starts one; a token containing whitespace, control characters or non-ASCII characters is refused before any connection is opened.

### 4. Remote peer verification and the daemon's own refusals
- When the peer's identity cannot be verified through the protected channel's certificate and host-name verification, the access token is never sent, the failure is reported to the caller, and the library does not retry over an unverified channel.
- A remote access attempt the daemon refuses is reported to the caller with the daemon's own error code and message, including disabled network access, an unconfirmed protected channel and a refused token.
- When a remote target is used, the library never addresses a local daemon, never falls back to one, and never starts, stops or reconfigures a daemon on either machine.
- When the peer certificate or host name cannot be verified, no token is transmitted in any request and the caller receives a clear failure; and a remote attempt the daemon refuses — disabled network access, an unconfirmed protected channel, a refused token — is reported with the daemon's own error code and message.
- While a remote connection attempt runs, no local access material is read or used and no local daemon is contacted, started or stopped.

### 5. Failure reporting, secret protection and library boundaries
- Every connection failure reaches the caller with a stable machine-readable category that distinguishes daemon unavailable, refused local access, invalid remote address, missing remote setting, unverified peer and the daemon's own refusal, together with a human-readable message; no connection failure is silent, and no failed attempt is reported as an authorized connection.
- The local access credential, the access token and any user name or password carried in a rejected address never appear in a message, rendered text, exception description or record the library produces.
- The library is a thin client over the published daemon API contract: it never invokes the engine's command line, never imports or reads engine internals, and uses no runtime dependency beyond the Python standard library.
- Each distinct connection failure produces a distinguishable, stable failure category plus a human-readable message, and no failed attempt is reported as an authorized connection.
- No local credential, access token or user name and password taken from a rejected address appears in any message, rendered text or record the library produces.
- The library establishes a local and a remote connection in an environment where no engine executable exists and no engine component is loadable, and it adds no runtime dependency beyond the Python standard library.

## End-to-end Scope

—

## Scope Boundaries

- Establishing an authorized local connection to the daemon running for the current user's engine home with no token configured by the caller.
- Choosing the engine home to connect to: the home named by the caller, otherwise the current user's engine home.
- Refusing local access material that is not private to the current operating-system user, and refusing a recorded local interface that names a non-loopback address, without opening any connection to it.
- Confirming, without presenting the local credential, that the listener answers as the daemon of that engine home, and sending the credential only after that confirmation succeeds.
- Reporting daemon unavailable when nothing answers, when the listener does not answer as that daemon, or when the bounded wait for the connection elapses.
- Establishing an authorized remote connection only when the caller supplies an explicit protected-channel address and an access token, sending the token only over a channel whose peer certificate and host name have been verified.
- Validating the remote address and the token's usability, and reporting a missing address or a missing token, before any connection is opened and without any local fallback.
- Reporting the daemon's own refusal of a remote access attempt with the daemon's own error code, and reporting every connection failure with a stable category and a human-readable message.
- Keeping the local credential and the access token out of every message, rendering and record the library produces.
- Invoking the contract's operations and returning structured results and structured errors — delivered by another task of this release.
- Streaming an operation's partial output, the daemon's live work-event stream, reconnection and a fresh subscription with a snapshot.
- Owner questions and answers, and interrupting a request in flight.
- Protocol version compatibility checking and the version-incompatibility error.
- Packaging and installation of the library, and its written documentation.
- The real-daemon end-to-end verification — delivered by a separate task in the engine repository.
- Starting, stopping, restarting, reporting the status of, or reconfiguring a daemon on any machine, and automatic starting of a missing local daemon.
- Creating, listing or revoking remote access tokens on the daemon machine.
- Forgel Code, a Telegram bot, a web interface or any other user interface.
- Any change to the engine or to the published daemon API contract.

## Risks

- The published contract allows a same-machine client to start a missing daemon, while the owner's constraint and the recorded decisions keep daemon life cycle out of the SDK; a caller who expects automatic starting will receive a daemon-unavailable failure instead, so that failure must be explicit enough that the caller knows the daemon is a separate engine operation.
- This task's own checks prove the behaviour against a locally served peer that speaks the contract; if that peer diverges from the real daemon, the divergence surfaces only in the real-daemon end-to-end task of the engine repository, which is a separate task and could be rejected or dropped.
- A naive remote client may be written with certificate verification disabled or without host-name checking, which would silently break the requirement that the token travels only over a verified channel; acceptance must fail on that.
- The bounded wait for establishing a connection could be applied to the whole session instead of only to connection establishment, which would later truncate long-running streamed operations.
- A stale local interface record could name a location that a listener unrelated to the daemon has meanwhile acquired; only the identity confirmation prevents the local credential from being handed to it, so that confirmation must precede any credentialed request.
- Permission and ownership semantics differ across platforms; an implementation that assumes one platform's semantics may accept access material that is not private to the current user.
- A failure message that embeds the rejected address or the token could disclose a secret; redaction must cover every produced message, exception description and record.
- The connection layer is a prerequisite of every later capability of this release; if it is rejected, the operations, streaming and question tasks have nothing to build on.

## Open Questions

- None.

## Assumptions

- The package and its public entry surface are delivered by the preceding task of this release; this task adds the connection behaviour inside that package.
- The SDK mirrors the access rules published in the daemon API contract — privacy of the local access material, loopback-only local addressing, identity confirmation of the daemon of the engine home, the accepted form of a remote address and the usable character set of a token — without depending on engine code.
- The engine home may be named by the caller; when it is not named, the current user's engine home is used, being the home the engine itself uses by default.
- Establishing a connection performs all of its checks and the identity confirmation eagerly and reports the failure at that point, rather than deferring the failure to a later operation.
- The bounded wait for establishing a connection has a sensible default and may be set by the caller; it applies to connection establishment only, so a long-running operation served afterwards is not cut short.
- The privacy rule of the local access material is evaluated with the current operating-system user's identity and the permission semantics of the platform the library runs on.
- The task's own checks use a locally served peer that speaks the published contract, because the daemon is a separate program of the project and the real-daemon verification belongs to the end-to-end scenario of the engine repository.
- Remote token administration (create, list, revoke) stays on the daemon machine and is not part of the SDK, per the recorded owner answer that a token secret is shown once and metadata afterwards (question q-a22cce43658b).
- Remote access on the daemon side exists only behind the owner's TLS-terminating reverse proxy; the SDK never expects the daemon itself to terminate encryption.

## Related Documents

- README.md
- FORGEL.md
- AGENTS.md
- docs/daemon-api.md

## Revision History

- 1.0.0 — Initial specification of the connection task: automatic same-machine connection with the per-user local credential and its refusals, remote connection with an explicit protected address and access token over a verified channel, no daemon life cycle, and clear categorized failures.
- 1.1.0 — Requirements and acceptance grouped into five cohesive work packages of at most four acceptance criteria each, with integer package indices; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks, open questions and assumptions; the standard-library TLS support moved out of the external dependency list because it ships with the language.
- 1.2.0 — Work packages given explicit titles; the out-of-scope entry about packaging and documentation no longer names a documentation file.


## Summary

Implemented the SDK connection layer: `sdk.connect()` establishes either an automatic same-machine connection to a daemon using the engine home's private loopback endpoint and per-user local credential, or an explicit remote connection over certificate- and host-name-verified TLS with an access token. Local access material is validated for ownership/privacy before any connection, non-loopback endpoints are refused, and the daemon is confirmed by the contract handshake before the local credential is used. Remote addresses, missing address/token settings, and unusable tokens are validated before any socket is opened; the token is sent only after peer verification. Every failure raises a categorized, stable exception (`daemon_unavailable`, `refused_local_access`, `invalid_remote_address`, `missing_remote_setting`, `invalid_remote_token`, `unverified_peer`, `daemon_refused`) with redaction of credentials, tokens and rejected-address userinfo. No engine imports, command invocation or daemon life-cycle actions are used. Added 25 unit tests against locally served contract-speaking HTTP/TLS peers covering local success and refusals, identity confirmation, bounded waits, remote validation, TLS verification, daemon refusals, secret redaction, no local fallback, and engine independence.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `sdk/__init__.py`
- `sdk/connection.py`
- `tests/fixtures/remote_tls.json`
- `tests/test_connection.py`

## Commands

- `["pwd"]` → exit 0
- `["ls", "-la", ".."]` → exit 0
- `["find", "/Users/okalistratov/Documents/sites", "-maxdepth", "5", "-name", "daemon-api.md"]` → exit 0
- `["cat", "/Users/okalistratov/Documents/sites/metaharness/docs/daemon-api.md"]` → exit 0
- `["ls", "-1", "/Users/okalistratov/Documents/sites/metaharness/docs/program/specs"]` → exit 0
- `["ls", "-1", "/Users/okalistratov/Documents/sites/metaharness/docs/program/plans"]` → exit 0
- `["cat", "/Users/okalistratov/Documents/sites/metaharness/docs/program/plans/20261226135237_a-thin-client-library-in-a-separate-new-.md"]` → exit 0
- `["cat", "/Users/okalistratov/Documents/sites/metaharness/docs/program/specs/20261226141929_make-the-sdk-an-installable-dependency-f.md"]` → exit 0
- `["cat", "/Users/okalistratov/Documents/sites/metaharness/docs/program/specs/20261226141929_invoke-every-contract-operation-with-str.md"]` → exit 0
- `["grep", "-rn", "--include=*.py", "daemon.endpoint\\|daemon.token", "/Users/okalistratov/Documents/sites/metaharness/src"]` → exit 0
- `["grep", "-rn", "--include=*.py", "def .*engine_home\\|FORGEL_HOME\\|\\.forgel", "/Users/okalistratov/Documents/sites/metaharness/src/forgel"]` → exit 0
- `["cat", "/Users/okalistratov/Documents/sites/metaharness/src/forgel/daemon_http.py"]` → exit 0
- `["grep", "-n", "handshake\\|instance\\|API_VERSION\\|version_mismatch", "/Users/okalistratov/Documents/sites/metaharness/src/forgel/daemon_http.py"]` → exit 0
- `["grep", "-rn", "handshake", "/Users/okalistratov/Documents/sites/metaharness/src/forgel"]` → exit 0
- `["grep", "-rn", "HANDSHAKE_PATH", "/Users/okalistratov/Documents/sites/metaharness/src/forgel"]` → exit 0
- `["grep", "-n", "-B", "10", "-A", "50", "request.path == daemon_http.HANDSHAKE_PATH", "/Users/okalistratov/Documents/sites/metaharness/src/forgel/forwarding.py"]` → exit 0
- `["grep", "-n", "-A", "30", "def _send_handshake", "/Users/okalistratov/Documents/sites/metaharness/src/forgel/forwarding.py"]` → exit 0
- `["grep", "-n", "-B", "15", "-A", "25", "version_mismatch", "/Users/okalistratov/Documents/sites/metaharness/src/forgel/forwarding.py"]` → exit 0
- `["grep", "-n", "-B", "8", "-A", "25", "VERSION_HEADER", "/Users/okalistratov/Documents/sites/metaharness/src/forgel/forwarding.py"]` → exit 0
- `["grep", "-n", "-A", "70", "not isinstance(payload, dict)", "/Users/okalistratov/Documents/sites/metaharness/src/forgel/forwarding.py"]` → exit 0
- `["grep", "-n", "def \\|https\\|ssl\\|hostname\\|whitespace\\|ascii\\|port", "/Users/okalistratov/Documents/sites/metaharness/src/forgel/remote_client.py"]` → exit 0
- `["grep", "-n", "-A", "115", "def _check_token", "/Users/okalistratov/Documents/sites/metaharness/src/forgel/remote_client.py"]` → exit 0
- `["find", "/Users/okalistratov/Documents/sites/metaharness", "-maxdepth", "5", "-type", "f", "-name", "*.pem"]` → exit 0
- `["grep", "-r", "-l", "BEGIN CERTIFICATE", "/Users/okalistratov/Documents/sites/metaharness"]` → exit 0
- `["grep", "-r", "-n", "SSLContext", "/Users/okalistratov/Documents/sites/metaharness/tests"]` → exit 0
- `["grep", "-n", "-B", "30", "-A", "60", "SSLContext", "/Users/okalistratov/Documents/sites/metaharness/tests/test_client_remote_access.py"]` → exit 0
- `["grep", "-n", "-B", "5", "-A", "25", "certificate", "/Users/okalistratov/Documents/sites/metaharness/tests/test_client_remote_access.py"]` → exit 0
- `["grep", "-n", "TLS_FIXTURE", "/Users/okalistratov/Documents/sites/metaharness/tests/test_client_remote_access.py"]` → exit 0
- `["cat", "/Users/okalistratov/Documents/sites/metaharness/tests/fixtures/remote_tls.json"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_connection", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_connection", "-v"]` → exit 0
- `["python3", "-c", "import socket\nfor host in ('127.0.0.1','127.0.0.2','127.0.0.3','0.0.0.0','::1'):\n    s=socket.socket(socket.AF_INET if ':' not in host else socket.AF_INET6, socket.SOCK_STREAM)\n    try:\n        s.bind((host,0)); print(host,'ok',s.getsockname())\n    except OSError as e:\n        print(host,'fail',repr(e))\n    finally:\n        s.close()"]` → exit 0
- `["python3", "-c", "import socket, threading\nsrv=socket.socket(); srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR,1); srv.bind(('0.0.0.0',0)); srv.listen(1); port=srv.getsockname()[1]\ndef acc():\n    c,a=srv.accept(); print('accepted',a); c.close()\nt=threading.Thread(target=acc); t.start()\nfor host in ('127.0.0.1','127.0.0.2','localhost'):\n    try:\n        c=socket.create_connection((host,port),timeout=1); print(host,'connect ok'); c.close()\n    except OSError as e:\n        print(host,'connect fail',repr(e))\nt.join(2); srv.close()"]` → exit 0
- `["python3", "-c", "import socket\nnames=['localhost.localdomain','ip6-localhost','ip6-loopback','localhost4','localhost6','localhost.',socket.gethostname()]\nfor n in names:\n    try:\n        print(n, sorted({(a[0].name, a[4][0]) for a in socket.getaddrinfo(n, 443, type=socket.SOCK_STREAM)}))\n    except OSError as e:\n        print(n,'fail',repr(e))"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token", "-v"]` → exit 1
- `["python3", "-c", "import ipaddress\nfor value in ('::ffff:127.0.0.1','127.0.0.1','::1','127.1','2130706433','0:0:0:0:0:ffff:7f00:1'):\n    try:\n        address=ipaddress.ip_address(value); print(value, address, address.is_loopback)\n    except ValueError:\n        print(value,'invalid')"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_connection", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_connection", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_connection", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_connection", "-v"]` → exit 0

## Final Test Output

```
running tests.test_connection.BoundaryTests.test_categories_are_distinguishable_and_stable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.BoundaryTests.test_categories_are_distinguishable_and_stable", "type": "test_start"}
passed tests.test_connection.BoundaryTests.test_categories_are_distinguishable_and_stable (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000325, "status": "passed", "test": "tests.test_connection.BoundaryTests.test_categories_are_distinguishable_and_stable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.BoundaryTests.test_connections_need_no_engine_and_invoke_no_command", "type": "test_start"}
running tests.test_connection.BoundaryTests.test_connections_need_no_engine_and_invoke_no_command
passed tests.test_connection.BoundaryTests.test_connections_need_no_engine_and_invoke_no_command (0.112s)
FORGEL_TEST_EVENT {"duration": 0.111919, "status": "passed", "test": "tests.test_connection.BoundaryTests.test_connections_need_no_engine_and_invoke_no_command", "type": "test_finish"}
running tests.test_connection.LocalConnectionTests.test_accepts_private_access_files_inside_a_private_folder
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_accepts_private_access_files_inside_a_private_folder", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_accepts_private_access_files_inside_a_private_folder (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053167, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_accepts_private_access_files_inside_a_private_folder", "type": "test_finish"}
running tests.test_connection.LocalConnectionTests.test_configured_engine_home_environment_is_used_by_default
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_configured_engine_home_environment_is_used_by_default", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_configured_engine_home_environment_is_used_by_default (0.053s)
FORGEL_TEST_EVENT {"duration": 0.05294, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_configured_engine_home_environment_is_used_by_default", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_without_configuring_a_token", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_without_configuring_a_token
passed tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_without_configuring_a_token (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053536, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_without_configuring_a_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_default_engine_home_is_the_users_engine_home", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_default_engine_home_is_the_users_engine_home
passed tests.test_connection.LocalConnectionTests.test_default_engine_home_is_the_users_engine_home (0.055s)
running tests.test_connection.LocalConnectionTests.test_explicit_engine_home_overrides_the_default
FORGEL_TEST_EVENT {"duration": 0.054953, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_default_engine_home_is_the_users_engine_home", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_explicit_engine_home_overrides_the_default", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_explicit_engine_home_overrides_the_default (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053354, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_explicit_engine_home_overrides_the_default", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_identity_is_confirmed_before_the_credential_is_ever_sent", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_identity_is_confirmed_before_the_credential_is_ever_sent
passed tests.test_connection.LocalConnectionTests.test_identity_is_confirmed_before_the_credential_is_ever_sent (0.207s)
FORGEL_TEST_EVENT {"duration": 0.206893, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_identity_is_confirmed_before_the_credential_is_ever_sent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_missing_or_unusable_local_material_reports_unavailable", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_missing_or_unusable_local_material_reports_unavailable
passed tests.test_connection.LocalConnectionTests.test_missing_or_unusable_local_material_reports_unavailable (0.255s)
FORGEL_TEST_EVENT {"duration": 0.255024, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_missing_or_unusable_local_material_reports_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_no_daemon_reports_unavailable_without_starting_one", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_no_daemon_reports_unavailable_without_starting_one
passed tests.test_connection.LocalConnectionTests.test_no_daemon_reports_unavailable_without_starting_one (0.001s)
running tests.test_connection.LocalConnectionTests.test_refuses_local_material_not_private_to_the_current_user
FORGEL_TEST_EVENT {"duration": 0.001479, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_no_daemon_reports_unavailable_without_starting_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_refuses_local_material_not_private_to_the_current_user", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_refuses_local_material_not_private_to_the_current_user (0.459s)
FORGEL_TEST_EVENT {"duration": 0.458953, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_refuses_local_material_not_private_to_the_current_user", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_refuses_non_loopback_recorded_address_without_connecting", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_refuses_non_loopback_recorded_address_without_connecting
passed tests.test_connection.LocalConnectionTests.test_refuses_non_loopback_recorded_address_without_connecting (0.610s)
running tests.test_connection.LocalConnectionTests.test_silent_listener_fails_within_the_bounded_wait
FORGEL_TEST_EVENT {"duration": 0.610207, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_refuses_non_loopback_recorded_address_without_connecting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_silent_listener_fails_within_the_bounded_wait", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_silent_listener_fails_within_the_bounded_wait (0.255s)
running tests.test_connection.LocalConnectionTests.test_timeout_must_be_a_positive_finite_number
FORGEL_TEST_EVENT {"duration": 0.254983, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_silent_listener_fails_within_the_bounded_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_timeout_must_be_a_positive_finite_number", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_timeout_must_be_a_positive_finite_number (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001473, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_timeout_must_be_a_positive_finite_number", "type": "test_finish"}
running tests.test_connection.RemoteTlsTests.test_daemon_message_cannot_disclose_the_access_token
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_daemon_message_cannot_disclose_the_access_token", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_daemon_message_cannot_disclose_the_access_token (0.052s)
running tests.test_connection.RemoteTlsTests.test_daemon_refusals_report_the_daemons_own_code_and_message
FORGEL_TEST_EVENT {"duration": 0.052448, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_daemon_message_cannot_disclose_the_access_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_daemon_refusals_report_the_daemons_own_code_and_message", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_daemon_refusals_report_the_daemons_own_code_and_message (0.205s)
running tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token
FORGEL_TEST_EVENT {"duration": 0.205145, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_daemon_refusals_report_the_daemons_own_code_and_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token (0.105s)
FORGEL_TEST_EVENT {"duration": 0.104766, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_plaintext_peer_is_never_given_the_token", "type": "test_start"}
running tests.test_connection.RemoteTlsTests.test_plaintext_peer_is_never_given_the_token
passed tests.test_connection.RemoteTlsTests.test_plaintext_peer_is_never_given_the_token (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052622, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_plaintext_peer_is_never_given_the_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_remote_attempt_never_reads_local_material_or_addresses_a_local_daemon", "type": "test_start"}
running tests.test_connection.RemoteTlsTests.test_remote_attempt_never_reads_local_material_or_addresses_a_local_daemon
passed tests.test_connection.RemoteTlsTests.test_remote_attempt_never_reads_local_material_or_addresses_a_local_daemon (0.204s)
running tests.test_connection.RemoteTlsTests.test_remote_connection_verifies_peer_and_sends_token_over_tls
FORGEL_TEST_EVENT {"duration": 0.20378, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_remote_attempt_never_reads_local_material_or_addresses_a_local_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_remote_connection_verifies_peer_and_sends_token_over_tls", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_remote_connection_verifies_peer_and_sends_token_over_tls (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052405, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_remote_connection_verifies_peer_and_sends_token_over_tls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_silent_tls_peer_fails_within_the_bounded_wait", "type": "test_start"}
running tests.test_connection.RemoteTlsTests.test_silent_tls_peer_fails_within_the_bounded_wait
passed tests.test_connection.RemoteTlsTests.test_silent_tls_peer_fails_within_the_bounded_wait (0.255s)
FORGEL_TEST_EVENT {"duration": 0.254823, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_silent_tls_peer_fails_within_the_bounded_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_untrusted_peer_certificate_refuses_without_sending_the_token", "type": "test_start"}
running tests.test_connection.RemoteTlsTests.test_untrusted_peer_certificate_refuses_without_sending_the_token
passed tests.test_connection.RemoteTlsTests.test_untrusted_peer_certificate_refuses_without_sending_the_token (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062118, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_untrusted_peer_certificate_refuses_without_sending_the_token", "type": "test_finish"}
running tests.test_connection.RemoteValidationTests.test_malformed_remote_addresses_refused_before_connecting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteValidationTests.test_malformed_remote_addresses_refused_before_connecting", "type": "test_start"}
passed tests.test_connection.RemoteValidationTests.test_malformed_remote_addresses_refused_before_connecting (0.153s)
running tests.test_connection.RemoteValidationTests.test_missing_remote_settings_refused_without_any_connection
FORGEL_TEST_EVENT {"duration": 0.152818, "status": "passed", "test": "tests.test_connection.RemoteValidationTests.test_malformed_remote_addresses_refused_before_connecting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteValidationTests.test_missing_remote_settings_refused_without_any_connection", "type": "test_start"}
passed tests.test_connection.RemoteValidationTests.test_missing_remote_settings_refused_without_any_connection (0.305s)
FORGEL_TEST_EVENT {"duration": 0.305028, "status": "passed", "test": "tests.test_connection.RemoteValidationTests.test_missing_remote_settings_refused_without_any_connection", "type": "test_finish"}
running tests.test_connection.RemoteValidationTests.test_unusable_token_refused_before_connecting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteValidationTests.test_unusable_token_refused_before_connecting", "type": "test_start"}
passed tests.test_connection.RemoteValidationTests.test_unusable_token_refused_before_connecting (0.152s)
FORGEL_TEST_EVENT {"duration": 0.152076, "status": "passed", "test": "tests.test_connection.RemoteValidationTests.test_unusable_token_refused_before_connecting", "type": "test_finish"}

----------------------------------------------------------------------
Ran 25 tests in 3.775s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 25, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- list_files — See the repository layout before implementing the connection layer.
- read_file: sdk/__init__.py — Check the existing package surface the task builds on.
- read_file: pyproject.toml — Check package metadata and dependencies.
- read_file: README.md — Check documented behaviour and contracts.
- read_file: tests/test_packaging.py — See existing tests and conventions in this repository.
- read_file: _build_backend.py — Understand packaging before adding modules.
- read_file: .gitignore — Know repository ignore rules.
- bash: ls -la /Users/okalistratov/Documents/sites — Check whether the sibling main repository holding the published daemon API contract is available locally.
- run: ['pwd'] — Determine the working directory of the sandbox.
- run: ['ls', '-la', '..'] — See whether the sibling main repository with the daemon API contract is available in the sandbox.
- search_files: daemon|loopback|engine home|local interface @ . — Find any contract reference already present in the repository.
- run: ['find', '/Users/okalistratov/Documents/sites', '-maxdepth', '5', '-name', 'daemon-api.md'] — Locate the published daemon API contract referenced by the specification so the SDK mirrors its real rules instead of inventing them.
- read_file: /Users/okalistratov/Documents/sites/metaharness/docs/daemon-api.md — Read the authoritative published daemon API contract the SDK must mirror.
- run: ['cat', '/Users/okalistratov/Documents/sites/metaharness/docs/daemon-api.md'] — Read the authoritative published daemon API contract the task specification names as a related document.
- context_page: obs-14 page 2 — Read the rest of the daemon API contract.
- context_page: obs-14 page 3 — Read the rest of the daemon API contract.
- context_page: obs-14 page 4 — Read the rest of the daemon API contract.
- context_page: obs-14 page 5 — Read the rest of the daemon API contract.
- context_page: obs-14 page 6 — Read the rest of the daemon API contract.
- context_page: obs-14 page 7 — Read the rest of the daemon API contract.
- run: ['ls', '-1', '/Users/okalistratov/Documents/sites/metaharness/docs/program/specs'] — Inspect the release's other task specifications to align the SDK's connection entry surface.
- run: ['ls', '-1', '/Users/okalistratov/Documents/sites/metaharness/docs/program/plans'] — Find the plan document for the SDK release.
- run: ["cat", "/Users/okalistratov/Documents/sites/metaharness/docs/program/plans/20261226135237_a-thin-client-library-in-a-separate-new-.md"] — Read the SDK release plan to align the connection API with the release's task sequence.
- run: ["cat", "/Users/okalistratov/Documents/sites/metaharness/docs/program/specs/20261226141929_make-the-sdk-an-installable-dependency-f.md"] — Check the preceding packaging task's public entry surface.
- run: ["cat", "/Users/okalistratov/Documents/sites/metaharness/docs/program/specs/20261226141929_invoke-every-contract-operation-with-str.md"] — Check how the next task expects to use the connection established by this task.
- run: ['cat', '/Users/okalistratov/Documents/sites/metaharness/docs/program/plans/20261226135237_a-thin-client-library-in-a-separate-new-.md'] — Read the SDK release plan to align the connection API.
- run: ['cat', '/Users/okalistratov/Documents/sites/metaharness/docs/program/specs/20261226141929_make-the-sdk-an-installable-dependency-f.md'] — Confirm the delivered package name and public surface the preceding task fixed.
- run: ["cat", "/Users/okalistratov/Documents/sites/metaharness/docs/program/specs/20261226141929_invoke-every-contract-operation-with-str.md"] — Understand how the next task builds on the connection surface.
- run: ["cat", "/Users/okalistratov/Documents/sites/metaharness/docs/program/specs/20261226141929_stream-a-running-operation-s-output-and-.md"] — Understand expected connection reuse by later streaming tasks.
- run: ['cat', '/Users/okalistratov/Documents/sites/metaharness/docs/program/specs/20261226141929_invoke-every-contract-operation-with-str.md'] — Understand how the next task builds on the connection surface.
- run: ['grep', '-rn', '--include=*.py', 'daemon.endpoint\\|daemon.token', '/Users/okalistratov/Documents/sites/metaharness/src'] — Find where the engine writes and reads the local interface files so the SDK mirrors the real format and default location.
- run: ['grep', '-rn', '--include=*.py', 'def .*engine_home\\|FORGEL_HOME\\|\\.forgel', '/Users/okalistratov/Documents/sites/metaharness/src/forgel'] — Find the engine's default engine home path the SDK must use.
- run: ["sed", "-n", "1,320p", "/Users/okalistratov/Documents/sites/metaharness/src/forgel/daemon_http.py"] — Read the engine's implementation of the documented local access inspection so the SDK mirrors the contract exactly.
- run: ['cat', '/Users/okalistratov/Documents/sites/metaharness/src/forgel/daemon_http.py'] — Read the engine's local access inspection implementation to mirror the contract privacy, loopback and handshake rules exactly.
- context_page: obs-28 page 2 — Read the rest of read_local_access and the handshake server behaviour.
- context_page: obs-28 page 3 — Read the handshake server behaviour and request validation.
- run: ['grep', '-n', 'handshake\\|instance\\|API_VERSION\\|version_mismatch', '/Users/okalistratov/Documents/sites/metaharness/src/forgel/daemon_http.py'] — See how the daemon answers the handshake and treats the API version header.
- run: ["grep", "-n", "API_VERSION\\|SUPPORTED\\|version_mismatch\\|def error_frame\\|class ApiError", "/Users/okalistratov/Documents/sites/metaharness/src/forgel/daemon_api.py"] — Check the contract's version constant and error envelope shape used by the daemon.
- run: ["grep", "-rn", "handshake\\|instance", "/Users/okalistratov/Documents/sites/metaharness/src/forgel/daemon_server.py"] — Find the server-side handshake handling to confirm the exact reply fields.
- run: ['grep', '-rn', 'handshake', '/Users/okalistratov/Documents/sites/metaharness/src/forgel'] — Find the server-side handshake handling to confirm the exact reply fields.
- run: ['grep', '-rn', 'HANDSHAKE_PATH', '/Users/okalistratov/Documents/sites/metaharness/src/forgel'] — Locate where the daemon serves the handshake endpoint.
- run: ['python3', '-c', "p='/Users/okalistratov/Documents/sites/metaharness/src/forgel/forwarding.py'; lines=open(p, encoding='utf-8').read().splitlines(); print('\\n'.join(f'{i+1}: {lines[i]}' for i in range(759, 835)))"] — Read the handshake serving code to confirm the reply shape and version expectations.
- run: ['grep', '-n', '-B', '10', '-A', '50', 'request.path == daemon_http.HANDSHAKE_PATH', '/Users/okalistratov/Documents/sites/metaharness/src/forgel/forwarding.py'] — Read the handshake serving code to confirm the reply shape and version expectations.
- run: ['grep', '-n', '-A', '30', 'def _send_handshake', '/Users/okalistratov/Documents/sites/metaharness/src/forgel/forwarding.py'] — Read the handshake reply fields produced by the daemon.
- run: ['grep', '-n', '-B', '15', '-A', '25', 'version_mismatch', '/Users/okalistratov/Documents/sites/metaharness/src/forgel/forwarding.py'] — Confirm the version header format the daemon expects on requests, including the handshake.
- run: ['grep', '-n', '-B', '8', '-A', '25', 'VERSION_HEADER', '/Users/okalistratov/Documents/sites/metaharness/src/forgel/forwarding.py'] — See the request headers the engine's own client sends so the SDK matches the contract.
- run: ['grep', '-n', '-A', '70', 'not isinstance(payload, dict)', '/Users/okalistratov/Documents/sites/metaharness/src/forgel/forwarding.py'] — Read the engine client's handshake validation rules to mirror the contract exactly.
- run: ['grep', '-n', 'def \\|https\\|ssl\\|hostname\\|whitespace\\|ascii\\|port', '/Users/okalistratov/Documents/sites/metaharness/src/forgel/remote_client.py'] — Read how the engine validates remote addresses and tokens so the SDK mirrors the contract.
- run: ['grep', '-n', '-A', '115', 'def _check_token', '/Users/okalistratov/Documents/sites/metaharness/src/forgel/remote_client.py'] — Read exact remote address and token validation rules to mirror in the SDK.
- run: ['openssl', 'version'] — Check whether a test TLS certificate fixture can be generated with the standard local tool.
- bash: command -v openssl && openssl version — Check whether openssl is available for generating a test TLS certificate fixture.
- run: ['find', '/Users/okalistratov/Documents/sites/metaharness', '-maxdepth', '5', '-type', 'f', '-name', '*.pem'] — Look for an existing test TLS certificate fixture in the project's main repository.
- run: ["grep", "-rln", "BEGIN CERTIFICATE", "/Users/okalistratov/Documents/sites/metaharness"] — Find an existing embedded test certificate fixture in the main repository.
- run: ['grep', '-r', '-l', 'BEGIN CERTIFICATE', '/Users/okalistratov/Documents/sites/metaharness'] — Find an existing embedded test certificate fixture in the main repository.
- run: ["grep", "-rn", "SSLContext\\|load_cert_chain\\|CERTIFICATE", "/Users/okalistratov/Documents/sites/metaharness/tests"] — See how the engine's tests build a trusted TLS test peer with the standard library.
- run: ['grep', '-r', '-n', 'SSLContext', '/Users/okalistratov/Documents/sites/metaharness/tests'] — See how the engine's tests build a trusted TLS test peer with the standard library.
- run: ['grep', '-n', '-B', '30', '-A', '60', 'SSLContext', '/Users/okalistratov/Documents/sites/metaharness/tests/test_client_remote_access.py'] — Read how the engine's test obtains a TLS certificate and key fixture using only the standard library.
- run: ["grep", "-n", "-B", "5", "-A", "25", "certificate", "/Users/okalistratov/Documents/sites/metaharness/tests/test_client_remote_access.py"] — Find where the engine's test creates or locates its TLS certificate and key.
- run: ['grep', '-n', '-B', '5', '-A', '25', 'certificate', '/Users/okalistratov/Documents/sites/metaharness/tests/test_client_remote_access.py'] — Find where the engine's test creates or locates its TLS certificate and key.
- run: ["grep", "-n", "TLS_FIXTURE", "/Users/okalistratov/Documents/sites/metaharness/tests/test_client_remote_access.py"] — Locate the engine's test TLS fixture file that can be reused for SDK remote TLS tests.
- run: ['grep', '-n', 'TLS_FIXTURE', '/Users/okalistratov/Documents/sites/metaharness/tests/test_client_remote_access.py'] — Locate the engine's test TLS fixture file that can be reused for SDK remote TLS tests.
- run: ['cat', '/Users/okalistratov/Documents/sites/metaharness/tests/fixtures/remote_tls.json'] — Read the project's existing test TLS certificate fixture to reuse for SDK remote TLS tests without a third-party tool.
- read_file: tests/test_packaging.py — Check the remaining packaging proofs so the new module does not break them.
- write_file: sdk/connection.py
- edit_file: sdk/connection.py — Keep the address validator focused and remove an unused parameter.
- edit_file: sdk/connection.py — Mirror the contract's host usability rule rather than rejecting valid international host names.
- edit_file: sdk/connection.py — Keep any credential-derived decode detail out of produced failures.
- edit_file: sdk/connection.py — Match the cleaned-up address validator signature.
- search_files: def _establish_remote @ sdk/connection.py — Inspect the remote establishment block before simplifying its socket cleanup.
- read_file: sdk/connection.py — Read the remote establishment block to simplify its socket cleanup safely.
- edit_file: sdk/connection.py — Keep one socket cleanup block in the remote establishment path.
- write_file: sdk/__init__.py — Expose the connection entry surface from the package while keeping the single version declaration.
- write_file: tests/fixtures/remote_tls.json — Add the project's existing test TLS certificate fixture for locally served remote daemon tests.
- write_file: tests/test_connection.py — Add unit tests covering the connection requirements against local contract-speaking peers.
- edit_file: tests/test_connection.py — Allow a plain-peer responder to answer TLS bytes immediately for the unverified-channel proof.
- edit_file: tests/test_connection.py — Implement the immediate plain-peer response used by the unverified-channel test.
- edit_file: tests/test_connection.py — Make the test TLS fixture available to every connection test class.
- edit_file: tests/test_connection.py — Allow the redaction assertion over both failures and connection representations.
- edit_file: tests/test_connection.py — Remove the now-duplicated TLS fixture setup from the TLS test class.
- edit_file: tests/test_connection.py — Use an immediate plaintext answer so TLS verification fails deterministically on a non-TLS peer.
- run: ['python3', '-m', 'unittest', 'tests.test_connection', '-v'] — Run the new connection tests against local contract-speaking peers.
- read_file: sdk/connection.py — Inspect the broken remote try block before fixing its structure.
- edit_file: sdk/connection.py — Fix the remote try/finally structure and map protected-channel establishment failures to an unverified peer.
- run: ['python3', '-m', 'unittest', 'tests.test_connection', '-v'] — Run the new connection tests after fixing the remote try block.
- run: ["cat", "/etc/hosts"] — Check for a local loopback host name not present in the test certificate to exercise host-name verification.
- run: ["cat", "/etc/hosts"] — Check for a local loopback host name not present in the test certificate to exercise host-name verification.
- run: ['python3', '-c', "import socket\nfor host in ('127.0.0.1','127.0.0.2','127.0.0.3','0.0.0.0','::1'):\n    s=socket.socket(socket.AF_INET if ':' not in host else socket.AF_INET6, socket.SOCK_STREAM)\n    try:\n        s.bind((host,0)); print(host,'ok',s.getsockname())\n    except OSError as e:\n        print(host,'fail',repr(e))\n    finally:\n        s.close()"] — Check which loopback addresses the sandbox allows binding for the host-name mismatch test.
- run: ['python3', '-c', "import socket, threading\nsrv=socket.socket(); srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR,1); srv.bind(('0.0.0.0',0)); srv.listen(1); port=srv.getsockname()[1]\ndef acc():\n    c,a=srv.accept(); print('accepted',a); c.close()\nt=threading.Thread(target=acc); t.start()\nfor host in ('127.0.0.1','127.0.0.2','localhost'):\n    try:\n        c=socket.create_connection((host,port),timeout=1); print(host,'connect ok'); c.close()\n    except OSError as e:\n        print(host,'connect fail',repr(e))\nt.join(2); srv.close()"] — Check whether a wildcard-bound local test server can be reached by a non-certificate loopback address.
- run: ['python3', '-c', "import base64,json,ssl,tempfile,pathlib\nm=json.load(open('tests/fixtures/remote_tls.json'))\nd=pathlib.Path(tempfile.mkdtemp())\nc=d/'c.pem'; c.write_bytes(base64.b64decode(m['certificate']))\nprint(ssl._ssl._test_decode_cert(str(c)))"] — Confirm the test certificate's subject alternative names before choosing a host-name mismatch target.
- run: ["python3", "-c", "import socket\nnames=['localhost.localdomain','ip6-localhost','ip6-loopback','localhost4','localhost6','localhost.',socket.gethostname()]\nfor n in names:\n    try:\n        print(n, sorted({(a[0].name, a[4][0]) for a in socket.getaddrinfo(n, 443, type=socket.SOCK_STREAM)}))\n    except OSError as e:\n        print(n,'fail',repr(e))"] — Find a loopback host name outside the certificate that resolves in the test environment for host-name verification.
- run: ['python3', '-c', "import socket\nnames=['localhost.localdomain','ip6-localhost','ip6-loopback','localhost4','localhost6','localhost.',socket.gethostname()]\nfor n in names:\n    try:\n        print(n, sorted({(a[0].name, a[4][0]) for a in socket.getaddrinfo(n, 443, type=socket.SOCK_STREAM)}))\n    except OSError as e:\n        print(n,'fail',repr(e))"] — Find a loopback host name outside the certificate that resolves in the test environment for host-name verification.
- edit_file: tests/test_connection.py — Use a resolving loopback host name outside the certificate SAN for the host-name mismatch proof.
- edit_file: tests/test_connection.py — Close the listener socket when a test bind fails so no socket is leaked.
- run: ['python3', '-m', 'unittest', 'tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token', '-v'] — Verify the host-name mismatch test with the trailing-dot localhost name.
- run: ["grep", "-n", "-B", "15", "-A", "30", "_getaddrinfo", "/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-test-guard-ki7w0un_/sitecustomize.py"] — Understand which local host names the test sandbox allows so the host-name mismatch test is deterministic.
- run: ["grep", "-n", "-B", "15", "-A", "30", "_getaddrinfo", "/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-test-guard-ki7w0un_/sitecustomize.py"] — Understand which local host names the test sandbox allows so the host-name mismatch test is deterministic.
- edit_file: tests/test_connection.py — Check whether the test certificate covers the loopback IP address for a possible host-name mismatch proof.
- run: ['python3', '-m', 'unittest', 'tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token', '-v'] — Check whether the test certificate covers 127.0.0.1 for host-name verification.
- run: ["python3", "-c", "import ipaddress\nfor value in ('::ffff:127.0.0.1','127.0.0.1','::1','127.1','2130706433','0:0:0:0:0:ffff:7f00:1'):\n    try:\n        address=ipaddress.ip_address(value); print(value, address, address.is_loopback)\n    except ValueError as e:\n        print(value,'invalid')"] — Check how alternative loopback representations are classified before choosing a host-name mismatch target.
- run: ['python3', '-c', "import ipaddress\nfor value in ('::ffff:127.0.0.1','127.0.0.1','::1','127.1','2130706433','0:0:0:0:0:ffff:7f00:1'):\n    try:\n        address=ipaddress.ip_address(value); print(value, address, address.is_loopback)\n    except ValueError:\n        print(value,'invalid')"] — Check how alternative loopback representations are classified before choosing a host-name mismatch target.
- edit_file: tests/test_connection.py — Let the test server bind an IPv6 loopback socket for the host-name mismatch proof.
- edit_file: tests/test_connection.py — Use an IPv4-mapped loopback IPv6 address outside the certificate SAN to exercise host-name verification.
- run: ['python3', '-m', 'unittest', 'tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token', '-v'] — Check the IPv4-mapped loopback host against certificate host-name verification.
- edit_file: tests/test_connection.py — Prove the host-name mismatch reached the TLS peer while the token was still withheld.
- run: ['python3', '-m', 'unittest', 'tests.test_connection', '-v'] — Run the full connection test module after the host-name mismatch change.
- edit_file: tests/test_connection.py — Cover a missing engine home as a daemon-unavailable case as well.
- edit_file: tests/test_connection.py — Prove the connection path loads no engine component and spawns no process.
- edit_file: tests/test_connection.py — Use the builtins module to wrap imports during the engine-independence test.
- edit_file: tests/test_connection.py — Keep the guarded-import helper simple and readable.
- run: ['python3', '-m', 'unittest', 'tests.test_connection', '-v'] — Verify all connection tests pass after the final test additions.
- edit_file: sdk/connection.py — Bound name resolution by the caller's connection wait.
- edit_file: sdk/connection.py — Run name resolution under the same absolute deadline as the rest of connection establishment.
- run: ['python3', '-m', 'unittest', 'tests.test_connection', '-v'] — Verify the connection tests after bounding name resolution.
