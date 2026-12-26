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
