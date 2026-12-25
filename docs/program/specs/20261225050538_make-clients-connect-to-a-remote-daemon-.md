# Task Spec: Make clients connect to a remote daemon with an explicit address and token and fail clearly when one is missing

## Document Information

| Field | Value |
|-------|-------|
| Feature | Make clients connect to a remote daemon with an explicit address and token and fail clearly when one is missing |
| Project | — |
| Task | `20261225050538_make-clients-connect-to-a-remote-daemon-` |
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

With the daemon API moving to a public network API, a client can reach the daemon from another machine, but the client side of the engine still has only same-machine addressing: it always looks for the local daemon, trusts the current operating-system user without a token, and starts a daemon when none runs. A client cannot be told to use a daemon at an explicit network address with an owner-created access token, and nothing tells the caller clearly when that remote connection information is incomplete, unusable, unprotected, unverifiable, refused or unreachable. This task adds that client-side addressing without changing same-machine use.

**Outcome:** A client operation can be pointed at a daemon on another machine by an explicitly supplied network address and an explicitly supplied access token, and then performs every client operation against that daemon with the same documented behaviour as locally. Without those settings the client behaves exactly as today: same-machine automatic trusted access with no token configured by the owner, local auto-start of a missing daemon, identical outputs, outcomes and failure messages. For a network address the client never starts, stops or reconfigures a local daemon, never silently falls back to the local daemon, presents the token only to the addressed daemon and only over a protected channel, never reveals the token, and fails quickly and clearly when the address or token is missing, unusable, unprotected, unverifiable, refused or unreachable.

## Product Intent

Clients — Forgel Code, a future Telegram bot, a web interface, an SDK and third-party clients — must be able to work with the daemon from another machine over the network, not only on the same machine. Same-machine experience stays configuration-free: the owner configures no token, local clients get trusted access automatically on the current operating-system user boundary. Remote access is gated by owner-created revocable tokens that travel only over a protected channel provided in front of the daemon, never in the clear.

## User Experience

On the same machine the owner notices nothing: commands work with no token configured, the local daemon is reached automatically, and a missing local daemon is still started for the operation. A client configured for a daemon on another machine performs the same operations against it — results, structured failures, real-time output and work events, owner questions and answers, request interruption — presenting the token the owner supplied. If only one of the two remote settings is supplied, or the address is empty or malformed, the client answers at once with a clear message naming what is missing and how it is supplied, sends nothing anywhere and starts nothing. A channel that would carry the token unprotected, a peer whose identity cannot be verified, a refused or revoked token, and an unreachable host each produce a clear, actionable failure; no local daemon is started in place of the remote one and the local daemon is never silently used instead.

## Roadmap

—

## Goals

- Let a client be pointed explicitly at a daemon on another machine with an owner-created access token and use the full documented client behaviour against it.
- Keep every same-machine client behaviour unchanged, including automatic trusted access with no token configured by the owner and auto-start of a missing local daemon.
- Never start, stop or reconfigure a local daemon for a network address and never silently fall back to the local daemon.
- Fail quickly and clearly when the network address or the token is missing, unusable, unprotected, unverifiable, refused or the daemon unreachable, with no indefinite wait and no token revealed.
- Keep the engine free of third-party runtime dependencies and its daemon core synchronous.

## Non-Goals

- Creating, listing or revoking access tokens and their metadata — delivered by an earlier task of the same release.
- The daemon's listening and network-exposure settings and the server-side enforcement of trusted same-machine access versus token access — delivered by earlier tasks of the same release.
- The public network transport of the daemon and its real-time delivery channel themselves — delivered by earlier tasks of the same release.
- Encryption terminated inside the daemon; the protected channel exists only in front of it (owner decision q-054640e167b9).
- Any client-side token store, token editor, credential manager or token administration.
- Documentation of the daemon API contract and of client remote access — delivered by a later task of this release.
- The real end-to-end proof of the finished stack — delivered by the last task of this release.
- Rewriting Forgel Code, the SDK, the Telegram bot or a web interface — later releases after the migration.
- Parallel work of several projects inside one daemon — a later release.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Trusted same-machine access keeps the current trust boundary of only the current operating-system user and needs no token configured by the owner: local clients get access automatically through an engine-generated per-user local credential that local clients pick up themselves. | Planner question q-136e7a969092, owner's recorded answer in the plan notes. |
| — | The protected channel for token transfer over the network is provided only in front of the daemon: the daemon never terminates encryption, network exposure is explicit, and a direct plaintext remote request is refused. | Planner question q-054640e167b9, owner's recorded answer in the plan notes. |
| — | The full token secret is shown only when it is created; afterwards the owner can list tokens with their name, creation time and last use, but the secret cannot be retrieved again. | Planner question q-a22cce43658b, owner's recorded answer in the plan notes. |
| — | The daemon's own start, stop and status stay direct engine operations and a missing daemon is started for an operation addressed to the same machine; all client operations work through the daemon API. | Recorded owner answer q-8399274988fb in the plan notes; decisions D-112 and D-138. |
| — | Every end-to-end scenario has a deterministic, reliably verifiable outcome and state is fully reset between scenarios or related groups of scenarios with a reset cost proportionate to the goal. | Recorded decisions D-122 and D-142. |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | Recorded decisions D-123 and D-143. |
| — | The engine may be changed where that is required to reach the goal. | Recorded decision D-121. |

## Functional Requirements

- **FR-1**: A client operation can be given, at the moment it is invoked, an explicit network address of a daemon on another machine and an explicit access token created by the owner; both settings apply to that invocation only.
- **FR-2**: When a network address and an access token are both supplied, every client operation available against the same-machine daemon is performed against the daemon at that address with the same operations, results and structured failures, the same ordering of operations, the same real-time delivery of output, progress and work events, the same owner questions and answers, the same interruption of a request in flight, the same step-level interruption of background work and the same reporting of incompatible protocol versions.
- **FR-3**: When no network address is supplied, the client reaches the daemon exactly as before: the same choice of where the local daemon is expected, automatic trusted access for the current operating-system user with no token configured by the owner, auto-start of a missing local daemon for the operation, and the same outcomes, outputs and failure messages of every client operation.
- **FR-4**: A supplied token is presented only to the daemon at the supplied address and never to a local daemon or any other address, and an invocation that supplied remote settings changes neither the default local addressing nor the token-free local access of any later invocation.
- **FR-5**: When a network address is supplied without an access token, the client fails immediately with a clear, actionable message stating that the token is missing and how it is supplied; it sends no request to any daemon and starts none.
- **FR-6**: When an access token is supplied without a network address, the client fails immediately with a clear, actionable message stating that the address is missing and how it is supplied; it sends no request to any daemon, starts none and does not fall back to the local daemon.
- **FR-7**: When a supplied network address is empty, of whitespace only, malformed or not an address a client can connect to, the client fails immediately with a clear, actionable message naming the problem with the address; it sends no request to any daemon and starts none.
- **FR-8**: For a network address the client sends requests and the access token only over a channel that protects the token in transit; when the supplied address does not provide such a channel, the client refuses before sending any request or token and reports clearly that a protected channel is required, because encryption is never provided by the daemon itself.
- **FR-9**: For a network address the client relies on the protected channel's own verification of the peer's identity and never bypasses or weakens that verification to make a connection succeed; when the peer's identity cannot be verified the client refuses, sends no token and reports the identity failure clearly.
- **FR-10**: When the remote daemon refuses the client's access — the token is absent, unknown, revoked or not accepted — the client reports a clear, actionable access failure naming the refusal rather than a generic connection, protocol or operation failure; it does not retry indefinitely, does not fall back to the local daemon and starts no local daemon.
- **FR-11**: The client never writes the supplied token value into its output, its messages, its structured failure payloads or the error records it leaves behind; the token it was given is used for authentication only.
- **FR-12**: For a network address the client never starts, stops, restarts or reconfigures a daemon on the local machine, whatever the state of the remote daemon; local auto-start applies only when the client addresses a daemon on the same machine.
- **FR-13**: When the remote daemon cannot be reached — an unknown host, a refused connection, or no answer within a bounded time — the client fails within that bounded time with a clear message naming the address and the cause, without starting a local daemon and without silently using the local daemon instead.
- **FR-14**: The bounded wait applies only to establishing the connection to a remote daemon; once a remote daemon has accepted the operation, the operation is not cut short and delivers its real-time output, questions, interruption and result however long the work takes, exactly as with a same-machine daemon.
- **FR-15**: Every existing same-machine client behaviour is preserved unchanged: the same choice of where the local daemon is expected, the refusal of a local location that is not private to the current operating-system user, the bounded wait for a local listener that does not answer as the daemon, auto-start of a missing local daemon, and the same outcomes, outputs and failure messages of every client operation.
- **FR-16**: The client-side remote addressing adds no third-party runtime dependency: the engine keeps using only its language's standard library and its daemon core stays synchronous.
- **FR-17**: A correctly configured daemon on another machine and a same-machine daemon yield the same outcome for the same client operation, while each missing, unusable, unprotected, unverifiable, refused or unreachable case yields its own distinct, clearly worded failure outcome rather than a silent fallback.

## User Stories

- As the owner, I want to point a client at a daemon on another machine with an access token I created, so that I can work with the daemon from that machine without setting anything up locally.
- As the owner working on the same machine, I want my commands to keep working exactly as before with no token to configure and a missing daemon still started, so that the move to a network API changes nothing for me.
- As the owner, I want a clear, actionable error when the network address or the token is missing or unusable, so that I know what to supply instead of waiting or silently talking to the wrong daemon.
- As a client author, I want a remote daemon that refuses my token to be reported as a clear access failure, so that I can tell a credential problem from a connection or protocol problem.

## Acceptance Criteria

- **AC-1**: Invoked with a network address and a valid token, a client operation completes against a daemon on another machine and returns the same kind of result and the same real-time output as the same operation against the local daemon; invoked with neither setting, a same-machine operation still needs no token.
- **AC-2**: With no network address supplied, every existing same-machine behaviour keeps its current outcome: an operation with no local daemon starts one and completes through it, an operation with a local daemon already running is served by it without a second daemon appearing, and the local refusal and bounded-wait outcomes are unchanged.
- **AC-3**: The supplied token appears in no request sent to the local daemon and in no output, message or structured failure the client produces.
- **AC-4**: After an operation performed with remote settings, a later operation with no remote settings reaches the local daemon and behaves exactly as before, needing no token.
- **AC-5**: An operation given a network address and no token fails at once with a message naming the missing token, sends nothing to the local daemon, starts no daemon and ends in a failure outcome.
- **AC-6**: An operation given a token and no network address fails at once with a message naming the missing address, contacts no daemon, starts none and does not fall back to the local daemon.
- **AC-7**: An operation given an empty, whitespace-only or malformed network address fails at once with a message about the address, sends no request and starts no daemon.
- **AC-8**: A network address whose channel would not protect the token is refused before any request or token leaves the client, with a message stating that a protected channel is required.
- **AC-9**: A remote peer whose identity cannot be verified is refused with a clear message and no token is sent.
- **AC-10**: A remote daemon's refusal of a missing, wrong or revoked token is reported as a clear access failure naming the refusal, within a bounded time, with no fallback to the local daemon and no local daemon started.
- **AC-11**: The token value appears in no output, message, structured failure or record the client leaves behind, both when authentication succeeds and when it fails.
- **AC-12**: For a network address where no daemon answers, no daemon process is started on the local machine and no local daemon is used; the client reports the unreachable address clearly within a bounded time.
- **AC-13**: With a local daemon already running and a network address supplied, the operation completes only against the remote address; the local daemon receives no request and no token.
- **AC-14**: For a remote daemon accepting an operation that takes longer than the connection wait, the client keeps receiving the real-time output and receives the final result intact.
- **AC-15**: Every existing same-machine client behaviour produces the same outcome as before, with no existing expectation removed or weakened.
- **AC-16**: The engine keeps using only its language's standard library, with no third-party runtime dependency added, and the daemon core remains synchronous.
- **AC-17**: A correctly configured remote daemon and a same-machine daemon yield the same outcome for the same client operation, while each missing, unusable, unprotected, unverifiable, refused or unreachable case yields its own distinct, clearly worded failure outcome.

## Work Packages

### 1. Explicit remote address and access token
- A client operation can be given, at the moment it is invoked, an explicit network address of a daemon on another machine and an explicit access token created by the owner; both settings apply to that invocation only.
- When a network address and an access token are both supplied, every client operation available against the same-machine daemon is performed against the daemon at that address with the same operations, results and structured failures, the same ordering of operations, the same real-time delivery of output, progress and work events, the same owner questions and answers, the same interruption of a request in flight, the same step-level interruption of background work and the same reporting of incompatible protocol versions.
- When no network address is supplied, the client reaches the daemon exactly as before: the same choice of where the local daemon is expected, automatic trusted access for the current operating-system user with no token configured by the owner, auto-start of a missing local daemon for the operation, and the same outcomes, outputs and failure messages of every client operation.
- A supplied token is presented only to the daemon at the supplied address and never to a local daemon or any other address, and an invocation that supplied remote settings changes neither the default local addressing nor the token-free local access of any later invocation.
- Invoked with a network address and a valid token, a client operation completes against a daemon on another machine and returns the same kind of result and the same real-time output as the same operation against the local daemon; invoked with neither setting, a same-machine operation still needs no token.
- With no network address supplied, every existing same-machine behaviour keeps its current outcome: an operation with no local daemon starts one and completes through it, an operation with a local daemon already running is served by it without a second daemon appearing, and the local refusal and bounded-wait outcomes are unchanged.
- The supplied token appears in no request sent to the local daemon and in no output, message or structured failure the client produces.
- After an operation performed with remote settings, a later operation with no remote settings reaches the local daemon and behaves exactly as before, needing no token.

### 2. Incomplete or unusable remote settings fail clearly
- When a network address is supplied without an access token, the client fails immediately with a clear, actionable message stating that the token is missing and how it is supplied; it sends no request to any daemon and starts none.
- When an access token is supplied without a network address, the client fails immediately with a clear, actionable message stating that the address is missing and how it is supplied; it sends no request to any daemon, starts none and does not fall back to the local daemon.
- When a supplied network address is empty, of whitespace only, malformed or not an address a client can connect to, the client fails immediately with a clear, actionable message naming the problem with the address; it sends no request to any daemon and starts none.
- An operation given a network address and no token fails at once with a message naming the missing token, sends nothing to the local daemon, starts no daemon and ends in a failure outcome.
- An operation given a token and no network address fails at once with a message naming the missing address, contacts no daemon, starts none and does not fall back to the local daemon.
- An operation given an empty, whitespace-only or malformed network address fails at once with a message about the address, sends no request and starts no daemon.

### 3. Protected channel and credential handling
- For a network address the client sends requests and the access token only over a channel that protects the token in transit; when the supplied address does not provide such a channel, the client refuses before sending any request or token and reports clearly that a protected channel is required, because encryption is never provided by the daemon itself.
- For a network address the client relies on the protected channel's own verification of the peer's identity and never bypasses or weakens that verification to make a connection succeed; when the peer's identity cannot be verified the client refuses, sends no token and reports the identity failure clearly.
- When the remote daemon refuses the client's access — the token is absent, unknown, revoked or not accepted — the client reports a clear, actionable access failure naming the refusal rather than a generic connection, protocol or operation failure; it does not retry indefinitely, does not fall back to the local daemon and starts no local daemon.
- The client never writes the supplied token value into its output, its messages, its structured failure payloads or the error records it leaves behind; the token it was given is used for authentication only.
- A network address whose channel would not protect the token is refused before any request or token leaves the client, with a message stating that a protected channel is required.
- A remote peer whose identity cannot be verified is refused with a clear message and no token is sent.
- A remote daemon's refusal of a missing, wrong or revoked token is reported as a clear access failure naming the refusal, within a bounded time, with no fallback to the local daemon and no local daemon started.
- The token value appears in no output, message, structured failure or record the client leaves behind, both when authentication succeeds and when it fails.

### 4. Remote addresses never auto-start and never fall back
- For a network address the client never starts, stops, restarts or reconfigures a daemon on the local machine, whatever the state of the remote daemon; local auto-start applies only when the client addresses a daemon on the same machine.
- When the remote daemon cannot be reached — an unknown host, a refused connection, or no answer within a bounded time — the client fails within that bounded time with a clear message naming the address and the cause, without starting a local daemon and without silently using the local daemon instead.
- The bounded wait applies only to establishing the connection to a remote daemon; once a remote daemon has accepted the operation, the operation is not cut short and delivers its real-time output, questions, interruption and result however long the work takes, exactly as with a same-machine daemon.
- For a network address where no daemon answers, no daemon process is started on the local machine and no local daemon is used; the client reports the unreachable address clearly within a bounded time.
- With a local daemon already running and a network address supplied, the operation completes only against the remote address; the local daemon receives no request and no token.
- For a remote daemon accepting an operation that takes longer than the connection wait, the client keeps receiving the real-time output and receives the final result intact.

### 5. Unchanged same-machine behaviour and dependency freedom
- Every existing same-machine client behaviour is preserved unchanged: the same choice of where the local daemon is expected, the refusal of a local location that is not private to the current operating-system user, the bounded wait for a local listener that does not answer as the daemon, auto-start of a missing local daemon, and the same outcomes, outputs and failure messages of every client operation.
- The client-side remote addressing adds no third-party runtime dependency: the engine keeps using only its language's standard library and its daemon core stays synchronous.
- A correctly configured daemon on another machine and a same-machine daemon yield the same outcome for the same client operation, while each missing, unusable, unprotected, unverifiable, refused or unreachable case yields its own distinct, clearly worded failure outcome rather than a silent fallback.
- Every existing same-machine client behaviour produces the same outcome as before, with no existing expectation removed or weakened.
- The engine keeps using only its language's standard library, with no third-party runtime dependency added, and the daemon core remains synchronous.
- A correctly configured remote daemon and a same-machine daemon yield the same outcome for the same client operation, while each missing, unusable, unprotected, unverifiable, refused or unreachable case yields its own distinct, clearly worded failure outcome.

## End-to-end Scope

—

## Scope Boundaries

- Explicit network address and explicit access token supplied by a client caller for a daemon on another machine.
- Selecting between the unchanged same-machine path and the remote path, with the same-machine path kept as the default when no remote settings are supplied.
- Refusing incomplete, empty, malformed or unprotected remote connection settings with clear, actionable failures and no request sent.
- Never starting, stopping or reconfiguring a local daemon for a network address, and never silently falling back to the local daemon.
- Reporting a remote daemon's refusal of access (missing, wrong, revoked or unaccepted token) clearly as an access failure.
- Carrying the token only over a protected channel with the channel's identity verification intact, and never revealing the token.
- Preserving every existing same-machine client behaviour, outcome, output and failure message unchanged.
- Deterministic, verifiable outcomes for every behaviour stated, so a regression becomes visible as a failing repository check.
- Creating, listing or revoking access tokens and their metadata — delivered by an earlier task of the same release.
- The daemon's listening and network-exposure settings and the server-side enforcement of trusted same-machine access versus token access — delivered by earlier tasks of the same release.
- The public network transport of the daemon and its real-time delivery channel themselves — delivered by earlier tasks of the same release.
- Encryption terminated inside the daemon; the protected channel exists only in front of it (owner decision q-054640e167b9).
- Any client-side token store, token editor, credential manager or token administration.
- Documentation of the daemon API contract and of client remote access — delivered by a later task of this release.
- The real end-to-end proof of the finished stack — delivered by the last task of this release.
- Rewriting Forgel Code, the SDK, the Telegram bot or a web interface — later releases after the migration.
- Parallel work of several projects inside one daemon — a later release.

## Risks

- This task depends on the shapes fixed by sibling tasks of the same release — how a caller supplies the address and the token, and how the daemon expresses a refusal; a mismatch forces rework.
- The named connection scenario of the daemon API verification set covers the same-machine endpoint rules and connection outcomes this task must not change; it does not itself exercise a client reaching a daemon on another machine through the protected channel, so a regression confined to the remote path would only be caught by the later task of this release that delivers network exposure and tokens and by this task's own checks.
- A deployment whose protected channel is not trusted by the machine will be refused; because identity verification may never be weakened, trusting that channel is an explicit deployment step, not a silent fallback.
- Changing the existing same-machine connection path while adding remote addressing could regress local auto-start, the refusal of a local location not private to the current operating-system user, or the bounded wait for a listener that does not answer.
- A supplied token could leak through process listings or logs outside the client; the requirement that the client never reveals it covers the client's own output, but a caller supplying it visibly elsewhere remains exposed.
- Treating an empty or whitespace-only address or token as set would allow an unauthenticated or unprotected attempt; missing detection must be strict.
- If remote settings leak into the default path, a later same-machine operation would silently change behaviour or start needing a token.
- Applying the bounded wait to a whole operation would cut short long remote work and break real-time output, questions and interruption.
- The named scenarios of the daemon API verification set may change before this task runs, so the declared connection scenario must still exist and still exercise endpoint selection and client connection when the task is executed.

## Open Questions

- None.

## Assumptions

- The network endpoint of the daemon, its real-time delivery channel and the owner-managed revocable tokens are delivered by earlier tasks of the same release; this task builds only the client side on top of them and does not redefine how they are expressed.
- The client referred to here is the engine's own client path that performs client operations against the daemon; the separate Forgel Code client is untouched in this release.
- Explicit remote settings are supplied for one client invocation or session and are never persisted into daemon state, project records or the later local default.
- A network address must name a daemon reached over a protected, encrypted channel placed in front of it; a clear-text address is treated as unprotected and refused.
- A remote daemon answers an unauthenticated or invalidly authenticated request with a structured refusal that the client turns into a clear access failure.
- For the declared end-to-end regression surface this task names only the single scenario of the daemon API verification set that exercises how a client selects where the daemon is, auto-starts a missing local daemon for a same-machine operation, refuses an untrusted local location and waits a bounded time for a silent listener — the client connection path this task changes; the other named scenarios of that set exercise contract, streaming, question, interruption and protocol behaviour that this task preserves rather than changes.
- The real end-to-end proof of a client reaching a daemon on another machine through the protected channel in front of it is delivered by the task of this release that provides network exposure and tokens, together with the scenarios it declares; this task proves the remote addressing behaviour deterministically through the engine's own checks.
- The bounded connect wait reuses the bounded-wait behaviour already in force for the same-machine path and applies only to connection establishment, not to an operation a daemon has already accepted.
- An empty or whitespace-only value supplied for the network address or the token counts as not set.

## Related Documents

- docs/daemon-api.md
- environment.yaml
- FORGEL.md
- AGENTS.md
- PLAN.md

## Revision History

- 1.0.0 — initial specification for the client-side remote daemon addressing task of the daemon API migration release.
- 1.1.0 — regrouped requirements and acceptance into five cohesive work packages of at most four acceptance criteria each, and removed implementation wording from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — gave every work package an explicit title.
- 1.3.0 — narrowed the end-to-end declaration from the whole daemon API verification set to the single named connection scenario this client-side remote-addressing change affects, and aligned the assumptions and risks with that narrowed declaration.
- 1.4.0 — restored the work package grouping so every requirement and acceptance index appears in exactly one cohesive package of at most four acceptance criteria.
