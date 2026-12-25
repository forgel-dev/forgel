# Agent Run: Make clients connect to a remote daemon with an explicit address and token and fail clearly when one is missing

- Task: `20261225050538_make-clients-connect-to-a-remote-daemon-`
- Status: `done`
- Repository: `main`
- Steps: 100
- Finished: 2026-12-25T11:28:35+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Remote settings are supplied for one invocation through FORGEL_DAEMON_ADDRESS and FORGEL_DAEMON_TOKEN, also loadable from the client's existing local FORGEL_* environment files, and are never persisted into daemon or project state.
- Empty or whitespace-only remote values count as not set; a non-empty address without a token and a non-empty token without an address each fail immediately with an actionable message.
- The protected channel is a TLS-terminating reverse proxy addressed by an https URL; the client verifies the peer with the standard trust store and never disables certificate or host-name verification.
- tests/fixtures/remote_tls.json holds a throwaway self-signed localhost certificate and key used only by the new tests; the client trusts it in tests through the standard SSL_CERT_FILE trust-store setting, not by weakening verification.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 100
- Estimated input tokens (all calls): 16160351
- Provider input/output tokens: 21426940 / 128888
- Provider cache hit/miss tokens: 21199360 / 227580
- Estimated prompt at the end: 253115 tokens
- State: not needed

## Specification (`docs/program/specs/20261225050538_make-clients-connect-to-a-remote-daemon-.md`)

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


## Summary

Implemented client-side remote daemon addressing over a verified TLS protected channel. A client invocation can now be configured with explicit one-invocation remote settings through the environment (FORGEL_DAEMON_ADDRESS and FORGEL_DAEMON_TOKEN, including via the existing local FORGEL_* env-file loading); with neither supplied the same-machine path is unchanged.

Changes:
- Added src/forgel/remote_client.py: validates the supplied address and token, requires an https address (the daemon never terminates encryption), parses host/port, resolves with a bounded wait, opens TLS connections with default certificate and host-name verification, sends HTTP requests with the token only over that verified connection, and classifies identity, channel, unreachable and refused-access failures.
- Updated src/forgel/forwarding.py: routes remote invocations through the verified remote channel for operations and answer input, verifies the remote daemon before sending the token, never starts or contacts a local daemon for a remote address, applies the existing connect-wait setting only to connection establishment, reports remote refusals clearly, strips the token from the request context, and redacts it from relayed output, structured results and failure messages. Same-machine behaviour and messages are preserved.
- Added tests/test_client_remote_access.py and tests/fixtures/remote_tls.json covering: incomplete/malformed/unprotected settings failing without contact or local start; remote operation against a real daemon behind a real TLS proxy with no local daemon contact; real-time streaming and long operations past the connect wait; wrong and revoked token access failures without token leakage; unverified peer identity refusing before any HTTP request; unreachable, refused, silent and unknown-host failures bounded without local start; preserved later local invocation; remote protocol version mismatch; and a remote owner-question answer round trip.

Verification run: new test module passes (13 tests). Also ran the existing command-forwarding, daemon API, daemon remote-access, CLI-entry, client and daemon question/interrupt suites; all passed.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `src/forgel/forwarding.py`
- `src/forgel/remote_client.py`
- `tests/fixtures/remote_tls.json`
- `tests/test_client_remote_access.py`

## Commands

- `["ls", "-la", "docs/program"]` → exit 0
- `["ls", "-la", "docs/program/specs"]` → exit 0
- `["grep", "-rn", "-E", "FORGEL_DAEMON|daemon-address|daemon-token|remote address", "docs/program/specs"]` → exit 0
- `["ls", "docs/program/plans"]` → exit 0
- `["grep", "-rn", "-E", "address|token|remote client|environment", "docs/program/plans"]` → exit 0
- `["grep", "-rn", "-E", "FORGEL_DAEMON|daemon_address|daemon_token|--daemon|remote_address|remote_token", "tests", "docs", "src"]` → exit 0
- `["python3", "-c", "import importlib.util; print(importlib.util.find_spec('cryptography') is not None)"]` → exit 0
- `["python3", "-c", "import ssl; print(ssl.OPENSSL_VERSION)"]` → exit 0
- `["python3", "-c", "from cryptography import x509; from cryptography.x509.oid import NameOID, ExtendedKeyUsageOID; from cryptography.hazmat.primitives import hashes, serialization; from cryptography.hazmat.primitives.asymmetric import rsa; import datetime, ipaddress; key = rsa.generate_private_key(public_exponent=65537, key_size=2048); name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, 'localhost')]); now = datetime.datetime.now(datetime.timezone.utc); cert = x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(key.public_key()).serial_number(x509.random_serial_number()).not_valid_before(now - datetime.timedelta(days=1)).not_valid_after(now + datetime.timedelta(days=36500)).add_extension(x509.BasicConstraints(ca=True, path_length=None), critical=True).add_extension(x509.KeyUsage(digital_signature=True, content_commitment=False, key_encipherment=True, data_encipherment=False, key_agreement=False, key_cert_sign=True, crl_sign=True, encipher_only=False, decipher_only=False), critical=True).add_extension(x509.ExtendedKeyUsage([ExtendedKeyUsageOID.SERVER_AUTH]), critical=False).add_extension(x509.SubjectAlternativeName([x509.DNSName('localhost'), x509.IPAddress(ipaddress.IPv4Address('127.0.0.1')), x509.IPAddress(ipaddress.IPv6Address('::1'))]), critical=False).sign(key, hashes.SHA256()); print(cert.public_bytes(serialization.Encoding.PEM).decode()); print(key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.TraditionalOpenSSL, serialization.NoEncryption()).decode())"]` → exit 0
- `["python3", "-c", "import shutil; print(shutil.which('openssl'))"]` → exit 0
- `["python3", "-c", "import sys; sys.path.insert(0, 'src'); import forgel.remote_client as r, forgel.forwarding as f; print('ok')"]` → exit 0
- `["python3", "-c", "print('hello')"]` → exit 0
- `["python3", "-c", "from cryptography import x509; from cryptography.x509.oid import NameOID, ExtendedKeyUsageOID; from cryptography.hazmat.primitives import hashes, serialization; from cryptography.hazmat.primitives.asymmetric import rsa; import datetime, ipaddress, base64; key = rsa.generate_private_key(public_exponent=65537, key_size=2048); name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, 'localhost')]); now = datetime.datetime.now(datetime.timezone.utc); cert = x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(key.public_key()).serial_number(x509.random_serial_number()).not_valid_before(now - datetime.timedelta(days=1)).not_valid_after(now + datetime.timedelta(days=36500)).add_extension(x509.BasicConstraints(ca=True, path_length=None), critical=True).add_extension(x509.KeyUsage(digital_signature=True, content_commitment=False, key_encipherment=True, data_encipherment=False, key_agreement=False, key_cert_sign=True, crl_sign=True, encipher_only=False, decipher_only=False), critical=True).add_extension(x509.ExtendedKeyUsage([ExtendedKeyUsageOID.SERVER_AUTH]), critical=False).add_extension(x509.SubjectAlternativeName([x509.DNSName('localhost'), x509.IPAddress(ipaddress.IPv4Address('127.0.0.1')), x509.IPAddress(ipaddress.IPv6Address('::1'))]), critical=False).sign(key, hashes.SHA256()); c = cert.public_bytes(serialization.Encoding.PEM); k = key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.TraditionalOpenSSL, serialization.NoEncryption()); print('CERT64=' + base64.b64encode(c).decode()); print('KEY64=' + base64.b64encode(k).decode())"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_remote_access"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_client_remote_access"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_client_remote_access.RemoteClientTest.test_remote_question_answer_round_trip"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_remote_access", "tests.test_command_forwarding"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_remote_access", "tests.test_cli_entry"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client", "tests.test_daemon_questions_interrupt"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_remote_access"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_remote_access"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_client_remote_access.RemoteSettingsTest"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_remote_access"]` → exit 0
- `["python3", "-c", "from cryptography import x509; from cryptography.x509.oid import NameOID, ExtendedKeyUsageOID; from cryptography.hazmat.primitives import hashes, serialization; from cryptography.hazmat.primitives.asymmetric import rsa; import datetime, ipaddress, base64; key=rsa.generate_private_key(public_exponent=65537,key_size=2048); name=x509.Name([x509.NameAttribute(NameOID.COMMON_NAME,'localhost')]); cert=x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(key.public_key()).serial_number(x509.random_serial_number()).not_valid_before(datetime.datetime(2000,1,1,tzinfo=datetime.timezone.utc)).not_valid_after(datetime.datetime(2100,1,1,tzinfo=datetime.timezone.utc)).add_extension(x509.BasicConstraints(ca=True,path_length=None),critical=True).add_extension(x509.ExtendedKeyUsage([ExtendedKeyUsageOID.SERVER_AUTH]),critical=False).add_extension(x509.SubjectAlternativeName([x509.DNSName('localhost'),x509.IPAddress(ipaddress.IPv4Address('127.0.0.1')),x509.IPAddress(ipaddress.IPv6Address('::1'))]),critical=False).sign(key,hashes.SHA256()); c=cert.public_bytes(serialization.Encoding.PEM); k=key.private_bytes(serialization.Encoding.PEM,serialization.PrivateFormat.TraditionalOpenSSL,serialization.NoEncryption()); print(base64.b64encode(c).decode()); print(base64.b64encode(k).decode())"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_remote_access.RemoteClientTest.test_remote_operation_uses_only_the_addressed_daemon", "tests.test_client_remote_access.RemoteClientTest.test_unverified_peer_identity_is_refused_without_a_token"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_remote_access"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_remote_access"]` → exit 0

## Final Test Output

```
running tests.test_client_remote_access.RemoteClientTest.test_a_silent_remote_endpoint_fails_within_the_bounded_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_remote_access.RemoteClientTest.test_a_silent_remote_endpoint_fails_within_the_bounded_wait", "type": "test_start"}
passed tests.test_client_remote_access.RemoteClientTest.test_a_silent_remote_endpoint_fails_within_the_bounded_wait (0.673s)
FORGEL_TEST_EVENT {"duration": 0.672626, "status": "passed", "test": "tests.test_client_remote_access.RemoteClientTest.test_a_silent_remote_endpoint_fails_within_the_bounded_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_remote_access.RemoteClientTest.test_remote_incompatible_version_is_reported_clearly", "type": "test_start"}
running tests.test_client_remote_access.RemoteClientTest.test_remote_incompatible_version_is_reported_clearly
passed tests.test_client_remote_access.RemoteClientTest.test_remote_incompatible_version_is_reported_clearly (0.495s)
FORGEL_TEST_EVENT {"duration": 0.495161, "status": "passed", "test": "tests.test_client_remote_access.RemoteClientTest.test_remote_incompatible_version_is_reported_clearly", "type": "test_finish"}
running tests.test_client_remote_access.RemoteClientTest.test_remote_operation_streams_past_the_connect_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_remote_access.RemoteClientTest.test_remote_operation_streams_past_the_connect_wait", "type": "test_start"}
passed tests.test_client_remote_access.RemoteClientTest.test_remote_operation_streams_past_the_connect_wait (1.754s)
FORGEL_TEST_EVENT {"duration": 1.75395, "status": "passed", "test": "tests.test_client_remote_access.RemoteClientTest.test_remote_operation_streams_past_the_connect_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_remote_access.RemoteClientTest.test_remote_operation_uses_only_the_addressed_daemon", "type": "test_start"}
running tests.test_client_remote_access.RemoteClientTest.test_remote_operation_uses_only_the_addressed_daemon
passed tests.test_client_remote_access.RemoteClientTest.test_remote_operation_uses_only_the_addressed_daemon (0.727s)
FORGEL_TEST_EVENT {"duration": 0.727447, "status": "passed", "test": "tests.test_client_remote_access.RemoteClientTest.test_remote_operation_uses_only_the_addressed_daemon", "type": "test_finish"}
running tests.test_client_remote_access.RemoteClientTest.test_remote_question_answer_round_trip
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_remote_access.RemoteClientTest.test_remote_question_answer_round_trip", "type": "test_start"}
passed tests.test_client_remote_access.RemoteClientTest.test_remote_question_answer_round_trip (0.774s)
FORGEL_TEST_EVENT {"duration": 0.774452, "status": "passed", "test": "tests.test_client_remote_access.RemoteClientTest.test_remote_question_answer_round_trip", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_remote_access.RemoteClientTest.test_remote_refusals_are_access_failures_without_token_leak", "type": "test_start"}
running tests.test_client_remote_access.RemoteClientTest.test_remote_refusals_are_access_failures_without_token_leak
passed tests.test_client_remote_access.RemoteClientTest.test_remote_refusals_are_access_failures_without_token_leak (0.799s)
FORGEL_TEST_EVENT {"duration": 0.799252, "status": "passed", "test": "tests.test_client_remote_access.RemoteClientTest.test_remote_refusals_are_access_failures_without_token_leak", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_remote_access.RemoteClientTest.test_remote_settings_do_not_change_a_later_local_operation", "type": "test_start"}
running tests.test_client_remote_access.RemoteClientTest.test_remote_settings_do_not_change_a_later_local_operation
passed tests.test_client_remote_access.RemoteClientTest.test_remote_settings_do_not_change_a_later_local_operation (3.539s)
FORGEL_TEST_EVENT {"duration": 3.538921, "status": "passed", "test": "tests.test_client_remote_access.RemoteClientTest.test_remote_settings_do_not_change_a_later_local_operation", "type": "test_finish"}
running tests.test_client_remote_access.RemoteClientTest.test_unreachable_remote_address_fails_bounded_without_local_start
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_remote_access.RemoteClientTest.test_unreachable_remote_address_fails_bounded_without_local_start", "type": "test_start"}
passed tests.test_client_remote_access.RemoteClientTest.test_unreachable_remote_address_fails_bounded_without_local_start (0.458s)
FORGEL_TEST_EVENT {"duration": 0.457562, "status": "passed", "test": "tests.test_client_remote_access.RemoteClientTest.test_unreachable_remote_address_fails_bounded_without_local_start", "type": "test_finish"}
running tests.test_client_remote_access.RemoteClientTest.test_unverified_peer_identity_is_refused_without_a_token
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_remote_access.RemoteClientTest.test_unverified_peer_identity_is_refused_without_a_token", "type": "test_start"}
passed tests.test_client_remote_access.RemoteClientTest.test_unverified_peer_identity_is_refused_without_a_token (0.489s)
FORGEL_TEST_EVENT {"duration": 0.488671, "status": "passed", "test": "tests.test_client_remote_access.RemoteClientTest.test_unverified_peer_identity_is_refused_without_a_token", "type": "test_finish"}
running tests.test_client_remote_access.RemoteSettingsTest.test_an_unknown_remote_host_fails_within_the_bounded_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_remote_access.RemoteSettingsTest.test_an_unknown_remote_host_fails_within_the_bounded_wait", "type": "test_start"}
passed tests.test_client_remote_access.RemoteSettingsTest.test_an_unknown_remote_host_fails_within_the_bounded_wait (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010429, "status": "passed", "test": "tests.test_client_remote_access.RemoteSettingsTest.test_an_unknown_remote_host_fails_within_the_bounded_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_remote_access.RemoteSettingsTest.test_an_unprotected_address_is_refused_before_connecting", "type": "test_start"}
running tests.test_client_remote_access.RemoteSettingsTest.test_an_unprotected_address_is_refused_before_connecting
passed tests.test_client_remote_access.RemoteSettingsTest.test_an_unprotected_address_is_refused_before_connecting (0.211s)
FORGEL_TEST_EVENT {"duration": 0.210784, "status": "passed", "test": "tests.test_client_remote_access.RemoteSettingsTest.test_an_unprotected_address_is_refused_before_connecting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_remote_access.RemoteSettingsTest.test_incomplete_or_malformed_remote_settings_fail_without_contact", "type": "test_start"}
running tests.test_client_remote_access.RemoteSettingsTest.test_incomplete_or_malformed_remote_settings_fail_without_contact
passed tests.test_client_remote_access.RemoteSettingsTest.test_incomplete_or_malformed_remote_settings_fail_without_contact (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013686, "status": "passed", "test": "tests.test_client_remote_access.RemoteSettingsTest.test_incomplete_or_malformed_remote_settings_fail_without_contact", "type": "test_finish"}
running tests.test_client_remote_access.RemoteSettingsTest.test_remote_settings_validation_and_address_shape
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_remote_access.RemoteSettingsTest.test_remote_settings_validation_and_address_shape", "type": "test_start"}
passed tests.test_client_remote_access.RemoteSettingsTest.test_remote_settings_validation_and_address_shape (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000571, "status": "passed", "test": "tests.test_client_remote_access.RemoteSettingsTest.test_remote_settings_validation_and_address_shape", "type": "test_finish"}

----------------------------------------------------------------------
Ran 13 tests in 9.945s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 13, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- bash: ls -la && ls src/forgel | head -100 — Inspect repository structure and current state
- bash: cat docs/program/specs/20261225050538_make-clients-connect-to-a-remote-daemon-.md 2>/dev/null | head -20; ls docs/program/specs | tail -30 — Check spec file and sibling specs
- list_files — List repository root
- search_files: remote|access_token|FORGEL_DAEMON|protected channel @ src/forgel/client.py — Find existing remote client code
- search_files: remote|Authorization|Bearer|token|https|ssl|address @ src/forgel/daemon_http.py — Check daemon HTTP transport support
- search_files: remote|--address|--token|FORGEL_DAEMON_ADDRESS|FORGEL_DAEMON_TOKEN|https @ . src/forgel/*.py — Find existing remote client addressing code
- read_file: tests/test_daemon_remote_access.py — Inspect existing remote access tests
- read_file: src/forgel/client.py — Read engine client module
- read_file: src/forgel/daemon_http.py — Read daemon HTTP client connection helpers
- read_file: src/forgel/daemon_api.py — Read daemon API client entry points
- read_file: src/forgel/daemon_http.py — Read local access and client connection code
- read_file: src/forgel/daemon_http.py — Read HTTP client functions
- search_files: def |class  @ src/forgel/client_cli.py — List client_cli functions
- search_files: connect_tcp|read_local_access|auto_start|ensure_daemon|start_daemon @ . src/forgel/*.py — Find client connection code
- search_files: def |class  @ src/forgel/forwarding.py — Inspect forwarding client/server connection module
- search_files: daemon_http\.|HttpResponseReader|send_http_request @ . src/forgel/*.py — Find client HTTP request sites
- read_file: src/forgel/forwarding.py — Read client connect/forward path
- read_file: src/forgel/forwarding.py — Read forward operation and error handling
- search_files: remote|FORGEL_DAEMON|address|token @ . docs/daemon-api.md — Inspect documented daemon API client remote rules
- search_files: FORGEL_DAEMON_(ADDRESS|URL|TOKEN|REMOTE)|--daemon-address|daemon-address|--token|remote-address|remote_address @ . — Find fixed shape for remote settings
- read_file: docs/daemon-api.md — Read daemon API contract documentation
- read_file: src/forgel/access_tokens.py — Read access token module
- list_files — List sibling task specifications
- search_files: access token|network address|remote|FORGEL_DAEMON|environment variable|command-line @ docs/program — Search control docs for remote settings shape
- read_file: .forgelpaths — Check configured control paths
- search_files: token|remote|network_access|protected channel @ src/forgel/cli.py — Check CLI shape for token and remote operations
- search_files: def test_|class  @ tests/test_command_forwarding.py — List forwarding tests
- read_file: src/forgel/forwarding.py — Read server-side remote access enforcement
- read_file: src/forgel/daemon_http.py — Read auth and remote helper functions
- read_file: tests/test_daemon_remote_access.py — Read remote access tests for shapes
- read_file: src/forgel/entry.py — Read CLI entry dispatch
- read_file: src/forgel/forwarding.py — Read connect, verify and operation channel
- read_file: src/forgel/forwarding.py — Read forwarding module header and endpoint definitions
- run: ['ls', '-la', 'docs/program'] — List control program directory
- run: ['ls', '-la', 'docs/program/specs'] — List task specifications
- search_files: FORGEL_DAEMON|daemon-address|daemon-token|remote address|--address|--token @ docs/program/specs — Find fixed shape of remote address and token across sibling specs
- search_files: FORGEL_DAEMON|remote access|remote address|protected channel|https @ docs/program/plans — Find plan notes about remote client settings
- run: ['grep', '-rn', '-E', 'FORGEL_DAEMON|daemon-address|daemon-token|remote address', 'docs/program/specs'] — Search sibling specs for remote settings shape
- run: ["ls", "docs/program/plans"] — List plan documents
- run: ["sh", "-c", "ls docs/program/plans"] — List plan files
- run: ["grep", "-rn", "-E", "FORGEL_|address|token|remote client|environment variable|flag", "docs/program/plans/"] — Find plan notes on client remote configuration shape
- run: ['ls', 'docs/program/plans'] — List plan files
- run: ['grep', '-rn', '-E', 'address|token|remote client|environment', 'docs/program/plans'] — Search plan notes for client remote configuration
- read_file: docs/program/plans/20261225005630_migrate-the-daemon-api-from-a-local-unix.md — Read this release's plan notes
- read_file: docs/program/specs/20261225050538_document-the-http-rest-daemon-api-contra.md — Read sibling documentation task spec for contract names
- read_file: docs/program/specs/20261225050538_prove-the-http-daemon-api-local-remote-a.md — Read end-to-end proof task spec for client configuration expectations
- run: ['grep', '-rn', '-E', 'FORGEL_DAEMON|daemon_address|daemon_token|--daemon|remote_address|remote_token', 'tests', 'docs', 'src'] — Search tree for any existing remote client configuration names
- read_file: .env.example — Check environment variable conventions
- run: ["grep", "-rn", "-E", "FORGEL_[A-Z_]+", ".env.example", "forgel.toml", "docs/engine-behaviour.md", "README.md"] — Inspect documented environment settings
- run: ["grep", "-rn", "-E", "environment|client|remote|address|token", "docs/program/specs/20261225050538_document-the-http-rest-daemon-api-contra.md"] — Check documentation task expectations
- search_files: FORGEL_[A-Z_]+|daemon @ docs/engine-behaviour.md — Check documented client configuration conventions
- search_files: address|token|environment|client|remote @ docs/program/specs/20261225050538_document-the-http-rest-daemon-api-contra.md — Check documentation spec for configuration shape references
- search_files: remote|token|address|daemon @ docs/program/requests — Check release request for configuration shape
- search_files: def _operation_names|CLIENT_COMMANDS|maybe_dispatch|def main @ src/forgel/cli.py — Find CLI operation dispatch wiring
- read_file: src/forgel/client.py — Read client maybe_dispatch
- read_file: src/forgel/forwarding.py — Read rest of forward operation
- read_file: src/forgel/local_env.py — Check whether loading env files mutates process environment
- read_file: tests/test_command_forwarding.py — Read forwarding entry tests for local behaviour preservation
- read_file: tests/http_support.py — Read HTTP test support helpers
- read_file: tests/test_daemon_remote_access.py — Read remote access server fixture and exposure tests
- read_file: src/forgel/forwarding.py — Read DaemonRequestServer init and access files
- search_files: network_access @ . src/forgel/*.py — Find network access configuration mechanism
- read_file: src/forgel/client_cli.py — Inspect live command to see whether it uses daemon API
- search_files: def subscribe|STREAM_OPERATION|EVENTS_PATH|event_stream @ src/forgel/forwarding.py — Check how streaming is forwarded from client
- read_file: src/forgel/forwarding.py — Read forwarding operation channel rest and input flow
- search_files: subscribe|STREAM_OPERATION|EVENTS_PATH|open_stream|event stream @ . src/forgel/*.py — Find client callers of event stream
- search_files: subscribe|events|remote|token|address @ src/forgel/chat.py — Check whether chat client uses daemon API directly
- read_file: src/forgel/live.py — Inspect live session implementation
- search_files: daemon_http|connect_tcp|EVENTS_PATH|subscribe @ src/forgel/live.py — Check whether live uses daemon HTTP API
- run: ["grep", "-rn", "interrupt", "src/forgel/cli.py", "src/forgel/client.py", "src/forgel/client_cli.py"] — Check whether a client interrupt operation exists in CLI
- run: ["grep", "-rn", "FORGEL_DAEMON_CONNECT", "src", "tests"] — See bounded connect setting usage
- search_files: interrupt @ src/forgel/cli.py — Check CLI interrupt command
- search_files: FORGEL_DAEMON_CONNECT @ src/forgel — See bounded connect setting usage
- search_files: interrupt|subscribe|events @ src/forgel/client.py — Check client commands for interrupt or stream
- search_files: def request_from_argv|interrupt @ src/forgel/daemon_api.py — Inspect argv mapping for client operations
- read_file: src/forgel/daemon_api.py — Read request_from_argv mapping
- read_file: src/forgel/forwarding.py — Inspect how request context env is used by daemon
- search_files: context|env @ src/forgel/api_requests.py — Check request context handling
- search_files: handshake|HANDSHAKE @ tests/test_daemon_remote_access.py — See remote handshake expectations in sibling tests
- search_files: handshake|_verify_daemon @ tests/test_command_forwarding.py — See local handshake test expectations
- read_file: src/forgel/daemon_http.py — Read send_json and response reading helpers
- search_files: LocalEndpoint|_connect_or_start|_verify_daemon|_OperationChannel @ . — Find usages of local endpoint classes in code and tests
- search_files: forwarding\.forward|forwarding\._ @ tests — Find test references to forwarding internals
- run: ["grep", "-rn", "FORGEL_DAEMON_ADDRESS", "docs/program"] — Check whether plan or decisions fix the remote settings names
- run: ["grep", "-rn", "remote address", "docs/program/decisions.md"] — Check recorded decisions for remote client configuration wording
- run: ['openssl', 'version'] — Check whether openssl is available to generate test certificates
- run: ['python3', '-c', "import importlib.util; print(importlib.util.find_spec('cryptography') is not None)"] — Check whether a certificate library is available for generating test fixtures
- run: ['python3', '-c', 'import ssl; print(ssl.OPENSSL_VERSION)'] — Check OpenSSL capabilities in Python
- run: ["grep", "-n", "model-script\\|scripted\\|FORGEL_MODEL_MODE\\|say\\|stream", "tests/test_daemon_api.py"] — Find test patterns for streaming operations via daemon
- run: ["grep", "-n", "def test_", "tests/test_daemon_api.py"] — List daemon API forwarding tests
- search_files: def test_|model-script|FORGEL_MODEL_MODE @ tests/test_daemon_api.py — List daemon API test names and model script usage
- search_files: stream|output|handle|client @ tests/test_daemon_api.py — Find streaming patterns in daemon API tests
- read_file: tests/test_daemon_api.py — Read streaming client and daemon fixture setup
- read_file: tests/test_daemon_api.py — Read long-operation and silent-listener tests
- read_file: tests/test_daemon_api.py — Read local HTTP endpoint tests and fake listeners
- read_file: src/forgel/daemon_http.py — Read HttpRequest construction and response helpers
- read_file: tests/test_daemon_api.py — Read model-script streaming test setup
- read_file: tests/test_daemon_api.py — Read incompatible daemon version tests
- read_file: tests/test_daemon_api.py — Read bounded local listener tests
- read_file: src/forgel/daemon_api.py — Read request_from_argv to ensure it does not start or touch local daemon
- read_file: src/forgel/forwarding.py — Read _Sender and response input helpers
- search_files: token|remote|address @ src/forgel/locales/en.json — Check user-facing token messages and remote wording
- search_files: FORGEL_ @ src/forgel/locales/en.json — Check env variable conventions in messages
- read_file: src/forgel/forwarding.py — Check sender error handling for input connection failures
- read_file: tests/test_daemon_questions_interrupt.py — Read question-answer forwarding test pattern
- read_file: tests/test_daemon_api.py — Read input request contract test
- run: ['python3', '-c', "from cryptography import x509; from cryptography.x509.oid import NameOID, ExtendedKeyUsageOID; from cryptography.hazmat.primitives import hashes, serialization; from cryptography.hazmat.primitives.asymmetric import rsa; import datetime, ipaddress; key = rsa.generate_private_key(public_exponent=65537, key_size=2048); name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, 'localhost')]); now = datetime.datetime.now(datetime.timezone.utc); cert = x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(key.public_key()).serial_number(x509.random_serial_number()).not_valid_before(now - datetime.timedelta(days=1)).not_valid_after(now + datetime.timedelta(days=36500)).add_extension(x509.BasicConstraints(ca=True, path_length=None), critical=True).add_extension(x509.KeyUsage(digital_signature=True, content_commitment=False, key_encipherment=True, data_encipherment=False, key_agreement=False, key_cert_sign=True, crl_sign=True, encipher_only=False, decipher_only=False), critical=True).add_extension(x509.ExtendedKeyUsage([ExtendedKeyUsageOID.SERVER_AUTH]), critical=False).add_extension(x509.SubjectAlternativeName([x509.DNSName('localhost'), x509.IPAddress(ipaddress.IPv4Address('127.0.0.1')), x509.IPAddress(ipaddress.IPv6Address('::1'))]), critical=False).sign(key, hashes.SHA256()); print(cert.public_bytes(serialization.Encoding.PEM).decode()); print(key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.TraditionalOpenSSL, serialization.NoEncryption()).decode())"] — Generate a static self-signed localhost certificate for TLS integration tests
- write_file: tests/fixtures/remote_tls_cert.pem — Store the test-only localhost certificate fixture
- write_file: tests/fixtures/remote_tls_key.pem — Store the test-only matching private key fixture
- read_file: pyproject.toml — Check test dependencies and whether a certificate library is available
- run: ['python3', '-c', "import shutil; print(shutil.which('openssl'))"] — Check whether openssl is installed for runtime test certificate generation
- search_files: openssl|ssl\.|SSLContext|certfile|create_default_context|_create_unverified @ . — Check existing TLS or certificate test patterns
- search_files: x509|ssl @ environment/Dockerfile — Check whether test environment installs openssl
- read_file: environment/Dockerfile — Check available system packages in test environment
- read_file: Dockerfile — Check main image packages
- write_file: src/forgel/remote_client.py — Add the client-side remote daemon addressing and protected-channel transport
- edit_file: src/forgel/forwarding.py — Import the remote client transport into the client path
- edit_file: src/forgel/forwarding.py — Keep remote input failures from escaping a relay thread
- edit_file: src/forgel/forwarding.py — Support verified remote connections for operations and answer input
- edit_file: src/forgel/forwarding.py — Verify the remote daemon over the verified channel before sending the token
- edit_file: src/forgel/forwarding.py — Expose the structured refusal code alongside its message
- search_files: ^def forward|^def _forward_stdin @ src/forgel/forwarding.py — Locate forward function after edits
- read_file: src/forgel/forwarding.py — Read current forward function top half for precise edits
- edit_file: src/forgel/forwarding.py — Route client operations to an explicit remote daemon with clear validation and refusal failures
- read_file: src/forgel/forwarding.py — Read forward exception handling for remote error classification
- edit_file: src/forgel/forwarding.py — Never write the supplied remote token into relayed output
- edit_file: src/forgel/forwarding.py — Report remote connection errors clearly and keep the token out of failures
- edit_file: src/forgel/forwarding.py — Keep a failed remote input relay from escaping its thread
- edit_file: src/forgel/forwarding.py — Keep the remote token out of every relayed failure message
- edit_file: src/forgel/forwarding.py — Pass the remote token to the result relay for redaction
- edit_file: src/forgel/forwarding.py — Redact the token from relayed structured results and failures
- run: ['python3', '-c', "import sys; sys.path.insert(0, 'src'); import forgel.remote_client as r, forgel.forwarding as f; print('ok')"] — Check the new module imports cleanly
- run: ['python3', '-c', "from pathlib import Path; import base64, json; cert = Path('/tmp/forgel-cert-placeholder')"] — Placeholder check
- run: ["python3", "-c", "from cryptography import x509; from cryptography.x509.oid import NameOID, ExtendedKeyUsageOID; from cryptography.hazmat.primitives import hashes, serialization; from cryptography.hazmat.primitives.asymmetric import rsa; import datetime, ipaddress, base64; key = rsa.generate_private_key(public_exponent=65537, key_size=2048); name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, 'localhost')]); now = datetime.datetime.now(datetime.timezone.utc); cert = x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(key.public_key()).serial_number(x509.random_serial_number()).not_valid_before(now - datetime.timedelta(days=1)).not_valid_after(now + datetime.timedelta(days=36500)).add_extension(x509.BasicConstraints(ca=True, path_length=None), critical=True).add_extension(x509.KeyUsage(digital_signature=True, content_commitment=False, key_encipherment=True, data_encipherment=False, key_agreement=False, key_cert_sign=True, crl_sign=True, encipher_only=False, decipher_only=False), critical=True).add_extension(x509.ExtendedKeyUsage([ExtendedKeyUsageOID.SERVER_AUTH]), critical=False).add_extension(x509.SubjectAlternativeName([x509.DNSName('localhost'), x509.IPAddress(ipaddress.IPv4Address('127.0.0.1')), x509.IPAddress(ipaddress.IPv6Address('::1'))]), critical=False).sign(key, hashes.SHA256()); c = cert.public_bytes(serialization.Encoding.PEM); k = key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.TraditionalOpenSSL, serialization.NoEncryption()); print(base64.b64encode(c).decode()); print(base64.b64encode(k).decode())"] — Generate base64 test certificate material that is not committed as a key file
- run: ['python3', '-c', "print('hello')"] — Verify the command runner is available
- run: ['python3', '-c', "from cryptography import x509; from cryptography.x509.oid import NameOID, ExtendedKeyUsageOID; from cryptography.hazmat.primitives import hashes, serialization; from cryptography.hazmat.primitives.asymmetric import rsa; import datetime, ipaddress, base64; key = rsa.generate_private_key(public_exponent=65537, key_size=2048); name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, 'localhost')]); now = datetime.datetime.now(datetime.timezone.utc); cert = x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(key.public_key()).serial_number(x509.random_serial_number()).not_valid_before(now - datetime.timedelta(days=1)).not_valid_after(now + datetime.timedelta(days=36500)).add_extension(x509.BasicConstraints(ca=True, path_length=None), critical=True).add_extension(x509.KeyUsage(digital_signature=True, content_commitment=False, key_encipherment=True, data_encipherment=False, key_agreement=False, key_cert_sign=True, crl_sign=True, encipher_only=False, decipher_only=False), critical=True).add_extension(x509.ExtendedKeyUsage([ExtendedKeyUsageOID.SERVER_AUTH]), critical=False).add_extension(x509.SubjectAlternativeName([x509.DNSName('localhost'), x509.IPAddress(ipaddress.IPv4Address('127.0.0.1')), x509.IPAddress(ipaddress.IPv6Address('::1'))]), critical=False).sign(key, hashes.SHA256()); c = cert.public_bytes(serialization.Encoding.PEM); k = key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.TraditionalOpenSSL, serialization.NoEncryption()); print('CERT64=' + base64.b64encode(c).decode()); print('KEY64=' + base64.b64encode(k).decode())"] — Generate base64 test certificate material for the TLS integration fixture
- write_file: tests/fixtures/remote_tls.json — Store encoded test-only TLS certificate material as a fixture
- read_file: src/forgel/daemon.py — Check run_daemon parameters for starting a networked test daemon
- search_files: def run_daemon|DaemonRequestServer @ src/forgel/daemon.py — Find daemon server creation
- read_file: tests/test_daemon_api.py — Read daemon API test imports and helpers
- run: ["python3", "-c", "from cryptography import x509; from cryptography.x509.oid import NameOID, ExtendedKeyUsageOID; from cryptography.hazmat.primitives import hashes, serialization; from cryptography.hazmat.primitives.asymmetric import rsa; import datetime, ipaddress, base64; key = rsa.generate_private_key(public_exponent=65537, key_size=2048); name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, 'localhost')]); cert = x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(key.public_key()).serial_number(x509.random_serial_number()).not_valid_before(datetime.datetime(2000,1,1,tzinfo=datetime.timezone.utc)).not_valid_after(datetime.datetime(2100,1,1,tzinfo=datetime.timezone.utc)).add_extension(x509.BasicConstraints(ca=True, path_length=None), critical=True).add_extension(x509.KeyUsage(digital_signature=True, content_commitment=False, key_encipherment=True, data_encipherment=False, key_agreement=False, key_cert_sign=True, crl_sign=True, encipher_only=False, decipher_only=False), critical=True).add_extension(x509.ExtendedKeyUsage([ExtendedKeyUsageOID.SERVER_AUTH]), critical=False).add_extension(x509.SubjectAlternativeName([x509.DNSName('localhost'), x509.IPAddress(ipaddress.IPv4Address('127.0.0.1')), x509.IPAddress(ipaddress.IPv6Address('::1'))]), critical=False).sign(key, hashes.SHA256()); c = cert.public_bytes(serialization.Encoding.PEM); k = key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.TraditionalOpenSSL, serialization.NoEncryption()); print('CERT64=' + base64.b64encode(c).decode()); print('KEY64=' + base64.b64encode(k).decode())"] — Generate test certificate material with broad validity dates
- write_file: tests/test_client_remote_access.py — Add tests covering remote client addressing, failures, no local fallback and preserved local behaviour
- edit_file: tests/test_client_remote_access.py — Correct the address validation test expectations
- edit_file: tests/test_client_remote_access.py — Split the closed-port and silent-listener cases into separate fixtures
- edit_file: tests/test_client_remote_access.py — Remove a leftover test line
- run: ['python3', '-m', 'unittest', 'tests.test_client_remote_access'] — Run the new remote client tests
- context_page: obs-146 page 4 — Read detailed test failures from the observation
- context_page: obs-146 page 5 — Read remaining test failure details
- context_page: obs-146 page 2 — Read earlier test failures
- context_page: obs-146 page 3 — Read middle test failures
- edit_file: src/forgel/remote_client.py — Expose the remote token through the common endpoint credential attribute
- edit_file: tests/test_client_remote_access.py — Test an internal control character as an unusable token value
- edit_file: tests/test_client_remote_access.py — Keep the test proxy quiet when a client drops its connection
- edit_file: tests/test_client_remote_access.py — Snapshot the home before the failing invocations
- edit_file: tests/test_client_remote_access.py — Assert the failing invocation changed no local daemon state
- edit_file: tests/test_client_remote_access.py — Add a helper to compare local home state before and after a failing invocation
- edit_file: tests/test_client_remote_access.py — Close the subprocess pipes deterministically
- run: ['python3', '-m', 'unittest', 'tests.test_client_remote_access'] — Rerun the remote client tests after fixing endpoint credentials and test assertions
- edit_file: tests/test_client_remote_access.py — Read the closing structured outcome line of the remote answer
- run: ['python3', '-m', 'unittest', 'tests.test_client_remote_access.RemoteClientTest.test_remote_question_answer_round_trip'] — Verify the remote owner-question round trip test
- edit_file: src/forgel/forwarding.py — Keep the same-machine input response wait exactly as before
- run: ['python3', '-m', 'unittest', 'tests.test_client_remote_access', 'tests.test_command_forwarding'] — Run the new tests and the existing command-forwarding suite
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api'] — Run the daemon API tests to check same-machine behaviour is unchanged
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_remote_access', 'tests.test_cli_entry'] — Run the remote access and CLI entry tests for regressions
- read_file: Makefile — Check repository lint command
- search_files: remote_client|RemoteEndpoint|_verify_remote_daemon|RemoteConnectionError @ src/forgel/forwarding.py — Review remote integration points for consistency
- run: ['python3', '-m', 'unittest', 'tests.test_client', 'tests.test_daemon_questions_interrupt'] — Run client and daemon question/interrupt tests for regressions
- edit_file: src/forgel/remote_client.py — Validate a supplied address before reporting a missing token and support local env configuration consistently
- edit_file: src/forgel/forwarding.py — Keep the remote verification within one bounded wait
- edit_file: src/forgel/forwarding.py — Allow the client's existing local env files to supply remote settings for one invocation
- run: ['python3', '-m', 'unittest', 'tests.test_client_remote_access'] — Verify the remote client tests after settings order changes
- edit_file: src/forgel/remote_client.py — Let the remote connection wait reuse the existing bounded-wait setting
- edit_file: src/forgel/forwarding.py — Use the shared connect-wait constant as the remote default
- edit_file: src/forgel/forwarding.py — Bound remote verification by the shared connect wait
- edit_file: tests/test_client_remote_access.py — Check that a malformed address alone reports the address problem
- edit_file: tests/test_client_remote_access.py — Cover an unknown remote host with the bounded wait
- run: ['python3', '-m', 'unittest', 'tests.test_client_remote_access'] — Verify all remote client tests including unknown host
- edit_file: src/forgel/remote_client.py — Report any host resolution failure clearly with the address
- edit_file: tests/test_client_remote_access.py — Exercise the unknown-host failure without an external DNS call
- run: ['python3', '-m', 'unittest', 'tests.test_client_remote_access.RemoteSettingsTest'] — Verify remote settings validation tests
- edit_file: src/forgel/remote_client.py — Close the connected socket when the trust store cannot be loaded
- edit_file: src/forgel/forwarding.py — Turn a failed handshake write into a clear bounded listener failure
- run: ['python3', '-m', 'unittest', 'tests.test_client_remote_access'] — Run the complete new remote client test module after final fixes
- read_file: src/forgel/forwarding.py — Review final forward exception handling
- read_file: src/forgel/forwarding.py — Review final forward setup and local path preservation
- run: ['python3', '-c', "from cryptography import x509; from cryptography.x509.oid import NameOID, ExtendedKeyUsageOID; from cryptography.hazmat.primitives import hashes, serialization; from cryptography.hazmat.primitives.asymmetric import rsa; import datetime, ipaddress, base64; key=rsa.generate_private_key(public_exponent=65537,key_size=2048); name=x509.Name([x509.NameAttribute(NameOID.COMMON_NAME,'localhost')]); cert=x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(key.public_key()).serial_number(x509.random_serial_number()).not_valid_before(datetime.datetime(2000,1,1,tzinfo=datetime.timezone.utc)).not_valid_after(datetime.datetime(2100,1,1,tzinfo=datetime.timezone.utc)).add_extension(x509.BasicConstraints(ca=True,path_length=None),critical=True).add_extension(x509.ExtendedKeyUsage([ExtendedKeyUsageOID.SERVER_AUTH]),critical=False).add_extension(x509.SubjectAlternativeName([x509.DNSName('localhost'),x509.IPAddress(ipaddress.IPv4Address('127.0.0.1')),x509.IPAddress(ipaddress.IPv6Address('::1'))]),critical=False).sign(key,hashes.SHA256()); c=cert.public_bytes(serialization.Encoding.PEM); k=key.private_bytes(serialization.Encoding.PEM,serialization.PrivateFormat.TraditionalOpenSSL,serialization.NoEncryption()); print(base64.b64encode(c).decode()); print(base64.b64encode(k).decode())"] — Generate test certificate material valid across any clock for fixture robustness
- write_file: tests/fixtures/remote_tls.json — Replace the test certificate fixture with one valid across any clock
- run: ['python3', '-m', 'unittest', 'tests.test_client_remote_access.RemoteClientTest.test_remote_operation_uses_only_the_addressed_daemon', 'tests.test_client_remote_access.RemoteClientTest.test_unverified_peer_identity_is_refused_without_a_token'] — Verify the refreshed TLS fixture works for trusted and untrusted paths
- run: ['python3', '-m', 'unittest', 'tests.test_client_remote_access'] — Final run of the new remote client test module
