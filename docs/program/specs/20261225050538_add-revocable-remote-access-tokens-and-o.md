# Task Spec: Add revocable remote access tokens and opt-in network exposure behind a TLS-terminating reverse proxy

## Document Information

| Field | Value |
|-------|-------|
| Feature | Add revocable remote access tokens and opt-in network exposure behind a TLS-terminating reverse proxy |
| Project | — |
| Task | `20261225050538_add-revocable-remote-access-tokens-and-o` |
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

The daemon API can only be used on the machine that runs the daemon, so a client on another machine cannot work with it at all, and there is no owner-controlled way to grant remote access. Before remote clients can be served, the owner needs an explicit, revocable grant of remote access — a named access token whose secret is shown once and whose revocation takes effect at once — and an explicit, safe way to expose the API on the network: the daemon keeps accepting connections only on its own machine, never provides encryption itself, takes its protected channel from a terminator of encrypted connections placed in front of it, and refuses every request that reaches it from another machine without that protected channel. Trusted access from the same machine has to keep working with no token for the owner to configure.

**Outcome:** The owner can create, view and revoke named remote access tokens on the machine that runs the daemon; the secret appears only in the creation outcome, and afterwards only the token's name, creation time and last use are visible. By default the daemon exposes no path from another machine. When the owner explicitly enables network access, the daemon still accepts connections only on its own machine, serves a request from another machine only when it arrives over the protected channel confirmed by the terminator of encrypted connections in front of it and carries an active token, and refuses every other request from another machine — no token, unknown token, revoked token, or an unprotected channel — with a clear structured refusal, performing nothing of it. The daemon itself never provides encryption, adds no third-party runtime dependency and stays synchronous, and existing same-machine commands and the current Forgel Code client need no token and no setting change.

## Product Intent

The daemon API becomes a network-reachable, contract-governed surface that clients on other machines can use, without weakening the trust boundary of the local access path and without the owner ever handing out credentials implicitly. Remote access is an explicit owner act: a named token that can be listed and revoked, valid only over a protected channel that a terminator of encrypted connections in front provides, while the daemon stays a self-contained synchronous process that never terminates encryption itself.

## User Experience

On the machine that runs the daemon the owner creates a named access token and receives the secret once; later the owner lists tokens and sees each name, creation time and last use, and revokes a token, after which the client holding that token is refused immediately without restarting anything. A client on another machine reaches the daemon only through the terminator of encrypted connections in front of it, which forwards to the daemon over the local machine together with an active token; an attempt to reach the daemon from another machine without a protected channel is refused with a clear structured failure whether or not it carries a token. By default nothing on the network can reach the daemon; the owner turns network access on explicitly and can read in the daemon's status whether it is on or off. Local users and the current Forgel Code client notice nothing: no token, no new setting, the same results and the same live stream.

## Roadmap

—

## Goals

- Give the owner an explicit, revocable remote access path: named tokens created locally with the secret shown only once, listed with metadata, and revoked with immediate effect.
- Serve a request from another machine only when it carries an active token and arrives over a protected channel confirmed by the terminator of encrypted connections in front; refuse every other request from another machine with a structured refusal and perform nothing of it.
- Keep network exposure off by default and make enabling it an explicit owner act that never opens the daemon to other machines and never makes the daemon terminate encryption itself.
- Keep trusted same-machine access, existing local commands, the current Forgel Code client and the daemon's own life-cycle operations unchanged.
- Add no third-party runtime dependency and keep the daemon core synchronous, while never exposing a token secret outside its creation outcome.

## Non-Goals

- Remote client behaviour and its clear failures when a remote address or token is not set (delivered by the release's remote client connection task)
- Recording the token and exposure rules in the public API contract document (delivered by the release's contract documentation task)
- Per-token scopes, limited permissions or role separation: every active token grants the full set of client operations in this change
- Token administration from another machine, or from any client running on another machine
- The daemon terminating encryption, holding certificates or serving any encrypted listener of its own
- Rewriting Forgel Code, the SDK, the Telegram bot or a web interface
- Changing start, stop and status of the daemon from direct engine operations into contract operations
- Introducing third-party runtime dependencies or moving the daemon core to an asynchronous model

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Trusted same-machine access is one listener on the loopback interface with an engine-generated per-user local credential stored where only the current OS user can read it and picked up automatically by local clients, so the owner configures no token. | Recorded owner answer q-136e7a969092 (question: how must trusted access from the same machine keep the 'only the current OS user' boundary once the daemon API is HTTP), option 'Loopback HTTP with an auto-issued local credential', recorded in the release plan notes. |
| — | The protected channel is provided only behind a TLS-terminating reverse proxy: the daemon never terminates TLS; network mode expects a TLS-terminating reverse proxy in front, binds the loopback interface and refuses any direct remote plaintext request. | Recorded owner answer q-054640e167b9 (question: how must the protected channel for token transfer over the network be provided), option 'Only behind a TLS-terminating reverse proxy', recorded in the release plan notes. |
| — | Viewing a token shows metadata after creation: the full token value is shown only when it is created; afterwards the owner can list tokens with their name, creation time and last use, and the secret cannot be retrieved again. | Recorded owner answer q-a22cce43658b (question: what must 'view' of an access token show), option 'Secret once, metadata afterwards', recorded in the release plan notes. |
| — | The daemon's own start, stop and status stay direct operations, and a missing daemon is started for a forwarded command on the same machine; this local automatic start is preserved and must not apply to a remote address. | Already-recorded owner answer q-8399274988fb, cited in the release plan notes. |
| — | External remote access works through revocable access tokens the owner explicitly creates (create, view, revoke); by default the daemon listens only on the local interface, network access is enabled explicitly, and token transfer over the network happens only over a protected channel (encrypted transport or a reverse proxy), never exposed in the clear. | Owner's request recorded as roadmap release 'Daemon API migration from a local Unix socket to a public HTTP REST API', item 4. |
| — | No external dependencies: the engine keeps using only the Python standard library, with no third-party runtime libraries; external frameworks such as FastAPI are not used. The daemon core stays synchronous — no rewrite of the engine to an asynchronous model. | Owner's request recorded as roadmap release 'Daemon API migration from a local Unix socket to a public HTTP REST API', item 3. |
| — | The daemon's own life cycle (start, stop, status) stays a direct command-line operation; all client operations work through the daemon API. | User decision log D-138 / D-112. |
| — | User messages and all CLI commands are processed inside the daemon's single main loop; the CLI only forwards the call. | User decision log D-140 / D-120. |
| — | Every declared end-to-end scenario has a deterministic verifiable outcome and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | User decision log D-142 / D-122. |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | User decision log D-143 / D-123. |

## Functional Requirements

- **FR-1**: The owner creates a named access token on the machine that runs the daemon; the full secret of that token is delivered only in the outcome of the creation and cannot be obtained again by any later operation.
- **FR-2**: The owner can view the set of active tokens; for each token the view shows its name, its creation time and the time it was last used, or states that it has not been used yet, and never shows the secret.
- **FR-3**: The owner revokes a token by its name; revocation takes effect without restarting the daemon, the revoked secret stops being accepted from that moment, and other active tokens keep working. An active token stays valid across daemon restarts until it is revoked.
- **FR-4**: Token administration is available only as a trusted operation on the machine that runs the daemon: no request arriving from another machine can create, view or revoke a token, and creating a token whose name is already used by an active token is refused with a clear structured failure that leaves the existing token working.
- **FR-5**: A request that does not come from the trusted same-machine access path is served only when it presents an active, valid token; a request with no token, an unknown token or a revoked token is refused in the contract's structured error form, and no part of the requested operation is performed or streamed to it.
- **FR-6**: A refusal for a missing, unknown or revoked token leaves the daemon running and serving, does not disturb work already in progress, and reveals nothing about the owner's other tokens.
- **FR-7**: A token-authenticated request gets exactly the behaviour of a trusted same-machine request: the same operations, protocol versioning and version-mismatch reporting, structured errors, operation ordering, streamed output and progress, owner questions and answers, request interruption, step-level interruption of background work and the live work-event stream.
- **FR-8**: Trusted access from the same machine works without the owner configuring any token: same-machine clients keep the automatic access they have today and are never asked for a token, whether tokens exist, have been revoked or were never created.
- **FR-9**: By default the daemon exposes no path from another machine: it accepts connections only on its own machine and no request from another machine can reach the API. Network access exists only after the owner explicitly enables it and can be disabled again the same way; the setting applies when the daemon starts.
- **FR-10**: When network access is enabled the daemon still accepts connections only on its own machine: it exposes nothing to other machines, provides no encryption itself and serves no encrypted listener of its own; the protected channel exists only because a terminator of encrypted connections stands in front of the daemon.
- **FR-11**: When network access is enabled, a request originating on another machine is served only when the terminator of encrypted connections in front confirms that the request arrived over a protected channel, and that confirmation is accepted only on a connection made on the daemon's own machine; any other request from another machine is refused in the contract's structured error form and nothing of it is performed, whether or not it carries a valid token.
- **FR-12**: The daemon's status report states whether network access is currently enabled or disabled, so the owner can verify the exposure without inspecting the system.
- **FR-13**: Existing same-machine behaviour is unchanged: local commands and the current Forgel Code client keep working with no token, no exposure setting and no additional configuration, with the same operations, results, errors and live event stream.
- **FR-14**: Start, stop and status of the daemon remain direct engine operations, and a missing daemon is still started automatically for a same-machine client operation, unaffected by the token and exposure settings.
- **FR-15**: Token secrets never appear in logs, reports, event streams, stored records or refusal messages: the only place a secret is ever shown is the creation outcome delivered to the owner.

## User Stories

- As the owner I want to create a named access token and see its secret exactly once, so that I can hand it to a client on another machine without the secret ever being recoverable afterwards.
- As the owner I want to list my tokens with name, creation time and last use, so that I can tell which credential is in use and when it was last used.
- As the owner I want to revoke a token and have it stop working at once without restarting the daemon, so that a leaked credential can be cut off immediately.
- As the owner I want the daemon to expose nothing to other machines until I explicitly enable it, and then only behind a terminator of encrypted connections that keeps it on its own machine, so that no unprotected path from another machine can exist.
- As a client on another machine with a valid token I want the same operations, streaming, questions, interruption and errors as a local client, so that I can work against a daemon running on another machine.
- As a local user or Forgel Code user I want to keep working without configuring any token or exposure setting, so that the migration does not change my daily work.

## Acceptance Criteria

- **AC-1**: Creating a token shows its secret once; viewing the tokens afterwards lists only name, creation time and last use, and neither the stored state nor any operation can reproduce the secret.
- **AC-2**: A newly created token is listed without a last use; once a request authenticates with it the last use is shown; after a daemon restart the same token still authenticates and its creation time and last use are unchanged.
- **AC-3**: After revocation a request presenting the revoked secret is refused while another active token keeps authenticating, with no daemon restart in between.
- **AC-4**: A token creation, token view or token revocation attempt arriving from another machine is refused with a structured error and leaves the token set unchanged, and creating a token named like an active token is refused while the active token keeps working.
- **AC-5**: A request from another machine with no token, with an unknown token and with a revoked token is each refused in the contract's structured error form, performs nothing of the requested operation, and receives no streamed output, question or event.
- **AC-6**: Each of those refusals leaves the daemon serving valid requests and leaves work already in progress untouched.
- **AC-7**: A request carrying a valid token behaves exactly like a trusted same-machine request across the contract — version-mismatch reporting, structured errors, streamed output and progress, owner questions and answers, request interruption, step-level interruption of background work and the live work-event stream.
- **AC-8**: Same-machine clients keep working with no token at all: before any token is created, while tokens exist, and after all tokens are revoked.
- **AC-9**: With the default settings the daemon serves same-machine requests, its status report says network access is disabled, and no request from another machine reaches the API.
- **AC-10**: After the owner enables network access and the daemon starts, the status report says enabled, nothing is reachable from another machine, and a request from another machine without a confirmed protected channel is refused with a structured error and performs nothing, with or without a valid token.
- **AC-11**: With network access enabled, a request from another machine that arrives over the protected channel confirmed by the terminator of encrypted connections and carries a valid token is served with the same streaming, results, questions and interruption as a same-machine request.
- **AC-12**: The daemon completes no encrypted connection of its own; disabling network access and restarting the daemon returns it to serving only same-machine requests, and the status report says disabled.
- **AC-13**: Local commands and the current Forgel Code client perform the same operations with the same results, errors and live event stream, with no token and no exposure setting.
- **AC-14**: Start, stop and status of the daemon remain direct engine operations, and a same-machine client operation still starts a missing daemon automatically, with tokens present or absent and with network access enabled or disabled.
- **AC-15**: No log, report, event stream, stored record or refusal message produced while creating, using or revoking a token contains that token's secret; the secret appears only in the creation outcome.

## Work Packages

### 1. Token life cycle owned on the daemon's own machine
- The owner creates a named access token on the machine that runs the daemon; the full secret of that token is delivered only in the outcome of the creation and cannot be obtained again by any later operation.
- The owner can view the set of active tokens; for each token the view shows its name, its creation time and the time it was last used, or states that it has not been used yet, and never shows the secret.
- The owner revokes a token by its name; revocation takes effect without restarting the daemon, the revoked secret stops being accepted from that moment, and other active tokens keep working. An active token stays valid across daemon restarts until it is revoked.
- Token administration is available only as a trusted operation on the machine that runs the daemon: no request arriving from another machine can create, view or revoke a token, and creating a token whose name is already used by an active token is refused with a clear structured failure that leaves the existing token working.
- Creating a token shows its secret once; viewing the tokens afterwards lists only name, creation time and last use, and neither the stored state nor any operation can reproduce the secret.
- A newly created token is listed without a last use; once a request authenticates with it the last use is shown; after a daemon restart the same token still authenticates and its creation time and last use are unchanged.
- After revocation a request presenting the revoked secret is refused while another active token keeps authenticating, with no daemon restart in between.
- A token creation, token view or token revocation attempt arriving from another machine is refused with a structured error and leaves the token set unchanged, and creating a token named like an active token is refused while the active token keeps working.

### 2. Token authentication of remote requests
- A request that does not come from the trusted same-machine access path is served only when it presents an active, valid token; a request with no token, an unknown token or a revoked token is refused in the contract's structured error form, and no part of the requested operation is performed or streamed to it.
- A refusal for a missing, unknown or revoked token leaves the daemon running and serving, does not disturb work already in progress, and reveals nothing about the owner's other tokens.
- A token-authenticated request gets exactly the behaviour of a trusted same-machine request: the same operations, protocol versioning and version-mismatch reporting, structured errors, operation ordering, streamed output and progress, owner questions and answers, request interruption, step-level interruption of background work and the live work-event stream.
- Trusted access from the same machine works without the owner configuring any token: same-machine clients keep the automatic access they have today and are never asked for a token, whether tokens exist, have been revoked or were never created.
- A request from another machine with no token, with an unknown token and with a revoked token is each refused in the contract's structured error form, performs nothing of the requested operation, and receives no streamed output, question or event.
- Each of those refusals leaves the daemon serving valid requests and leaves work already in progress untouched.
- A request carrying a valid token behaves exactly like a trusted same-machine request across the contract — version-mismatch reporting, structured errors, streamed output and progress, owner questions and answers, request interruption, step-level interruption of background work and the live work-event stream.
- Same-machine clients keep working with no token at all: before any token is created, while tokens exist, and after all tokens are revoked.

### 3. Explicit network exposure behind a terminator of encrypted connections
- By default the daemon exposes no path from another machine: it accepts connections only on its own machine and no request from another machine can reach the API. Network access exists only after the owner explicitly enables it and can be disabled again the same way; the setting applies when the daemon starts.
- When network access is enabled the daemon still accepts connections only on its own machine: it exposes nothing to other machines, provides no encryption itself and serves no encrypted listener of its own; the protected channel exists only because a terminator of encrypted connections stands in front of the daemon.
- When network access is enabled, a request originating on another machine is served only when the terminator of encrypted connections in front confirms that the request arrived over a protected channel, and that confirmation is accepted only on a connection made on the daemon's own machine; any other request from another machine is refused in the contract's structured error form and nothing of it is performed, whether or not it carries a valid token.
- The daemon's status report states whether network access is currently enabled or disabled, so the owner can verify the exposure without inspecting the system.
- With the default settings the daemon serves same-machine requests, its status report says network access is disabled, and no request from another machine reaches the API.
- After the owner enables network access and the daemon starts, the status report says enabled, nothing is reachable from another machine, and a request from another machine without a confirmed protected channel is refused with a structured error and performs nothing, with or without a valid token.
- With network access enabled, a request from another machine that arrives over the protected channel confirmed by the terminator of encrypted connections and carries a valid token is served with the same streaming, results, questions and interruption as a same-machine request.
- The daemon completes no encrypted connection of its own; disabling network access and restarting the daemon returns it to serving only same-machine requests, and the status report says disabled.

### 4. Continuity of local access and secrecy of tokens
- Existing same-machine behaviour is unchanged: local commands and the current Forgel Code client keep working with no token, no exposure setting and no additional configuration, with the same operations, results, errors and live event stream.
- Start, stop and status of the daemon remain direct engine operations, and a missing daemon is still started automatically for a same-machine client operation, unaffected by the token and exposure settings.
- Token secrets never appear in logs, reports, event streams, stored records or refusal messages: the only place a secret is ever shown is the creation outcome delivered to the owner.
- Local commands and the current Forgel Code client perform the same operations with the same results, errors and live event stream, with no token and no exposure setting.
- Start, stop and status of the daemon remain direct engine operations, and a same-machine client operation still starts a missing daemon automatically, with tokens present or absent and with network access enabled or disabled.
- No log, report, event stream, stored record or refusal message produced while creating, using or revoking a token contains that token's secret; the secret appears only in the creation outcome.

## End-to-end Scope

—

## Scope Boundaries

- Owner-facing creation, viewing and revocation of named remote access tokens on the machine that runs the daemon, with the secret delivered only in the creation outcome
- Token metadata after creation: name, creation time and last use
- Immediate effect of revocation without restarting the daemon, and tokens staying active across daemon restarts until revoked
- Token authentication of every request that does not come from the trusted same-machine access path, and structured refusal of requests with a missing, unknown or revoked token
- Explicit opt-in network exposure that is off by default
- Accepting connections only on the local machine in network mode, with the protected channel provided only by a terminator of encrypted connections in front of the daemon
- Refusal of every request from another machine that does not arrive over that protected channel, with or without a token, performing nothing of it
- Reporting the current network exposure state in the daemon's status
- Preservation of trusted same-machine access without any token configured, and of the existing operations, contract behaviour and live work-event stream for local clients
- Remote client behaviour and its clear failures when a remote address or token is not set (delivered by the release's remote client connection task)
- Recording the token and exposure rules in the public API contract document (delivered by the release's contract documentation task)
- Per-token scopes, limited permissions or role separation: every active token grants the full set of client operations in this change
- Token administration from another machine, or from any client running on another machine
- The daemon terminating encryption, holding certificates or serving any encrypted listener of its own
- Rewriting Forgel Code, the SDK, the Telegram bot or a web interface
- Changing start, stop and status of the daemon from direct engine operations into contract operations
- Introducing third-party runtime dependencies or moving the daemon core to an asynchronous model

## Risks

- This task depends on the earlier tasks of the release that provide the network-reachable endpoint and the real-time channel; without them the token and exposure rules have nothing to protect.
- The origin and protocol information supplied by a terminator of encrypted connections can be added, modified or removed along the path, and any process on the daemon's machine can set it; the daemon must accept it only on connections made on its own machine, otherwise an unprotected request could present itself as protected.
- A misconfigured terminator of encrypted connections that forwards without confirming a protected channel makes every request from another machine refused; that is the intended behaviour, but the refusal must name the unprotected channel clearly so the owner can diagnose it.
- Active tokens must survive restarts while being kept in a form from which the secret cannot be recovered; losing a secret means the owner creates a new token, which matches the recorded decision but must be visible in the owner-facing behaviour rather than silent.
- A client that keeps an authenticated stream open while its token is revoked continues to receive it under the chosen assumption; if the owner expects established streams to drop at revocation, that assumption must be revisited.
- Restricting token administration to the same-machine surface depends on that surface staying trusted; if the local trust boundary changes, token administration inherits the change.
- Refusals must not leak whether a token exists or which tokens the owner holds; a check that asserts only the refusal code could miss a leak in the refusal message.
- The status report must reflect the exposure setting actually in force at start rather than the configured value, otherwise the owner can be shown an exposure that is not active.
- The daemon's own life-cycle operations and automatic start of a missing daemon are preserved by this task but are also exercised by the release's client-side work; a change there can mask a regression in remote access.

## Open Questions

- None.

## Assumptions

- Every active token grants the full set of contract operations; no per-token scopes or limited permissions are introduced in this change.
- Token administration is performed by the owner on the machine that runs the daemon, and active tokens survive daemon restarts while being kept in a form from which the secret cannot be recovered — which is what makes the once-only secret true by construction.
- Token names are unique among active tokens; a revoked token no longer appears in the token view and its name becomes available again.
- The confirmation of the protected channel and of the originating machine comes from the standard origin and protocol information the terminator of encrypted connections in front supplies, and the daemon trusts that information only on a connection made on its own machine.
- Revocation governs requests authenticated after it; a request already authenticated and running when its token is revoked runs to completion.
- The network access setting is read when the daemon starts accepting connections, so changing it takes effect on the next daemon start or restart, while token revocation takes effect without a restart.
- Refusals use the contract's existing structured error shape; this change adds no token administration operation reachable from another machine.
- The earlier tasks of this release, which provide the network-reachable endpoint and the real-time channel, are in place before this task runs, so the token and exposure rules attach to that endpoint and its stream.
- The per-user local credential that gives trusted same-machine access, as settled by owner answer q-136e7a969092, stays in force unchanged and is not replaced by a token.
- The public contract document is updated by the release's separate documentation task; this task changes observable behaviour only.

## Related Documents

- docs/daemon-api.md
- docs/install.md
- docs/deploy.md
- PLAN.md
- FORGEL.md
- AGENTS.md
- environment.yaml

## Revision History

- 1.0.0 — Initial specification: owner-managed revocable access tokens, token authentication of remote requests, explicit opt-in network exposure behind a terminator of encrypted connections with refusal of unprotected remote requests, and continuity of trusted same-machine access.
- 1.1.0 — Grouped requirements and acceptance criteria into four cohesive work packages, removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions, and narrowed the declared end-to-end entry to the named scenarios this task touches.
- 1.2.0 — Gave every work package its title.
