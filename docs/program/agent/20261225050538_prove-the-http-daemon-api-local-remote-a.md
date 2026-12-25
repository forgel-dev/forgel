# Agent Run: Prove the HTTP daemon API local, remote and revoked-token behaviour in a declared end-to-end run

- Task: `20261225050538_prove-the-http-daemon-api-local-remote-a`
- Status: `done`
- Repository: `main`
- Steps: 141
- Finished: 2026-12-25T11:54:52+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- A genuinely non-local peer cannot exist on one machine, so remote access is proved through a real TLS-terminating reverse proxy whose forwarded headers name a non-local origin, and the direct plaintext attempt sends the daemon a request claiming a non-local origin without the protected channel; both outcomes are the daemon's own observable behaviour over the real transport.
- The TLS-terminating proxy in the run is a test-side real TLS listener that forwards to the daemon's recorded loopback interface, reusing the repository's existing end-to-end certificate fixture rather than generating certificates at run time.
- The four scenarios are declared under the already existing daemon API end-to-end gate command, matching the names this task introduces.
- Reset cost is measured as the fresh-state setup and teardown of each scenario's own engine home, the same measure the gate already uses for its other scenarios.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 141
- Estimated input tokens (all calls): 21144534
- Provider input/output tokens: 26328140 / 113670
- Provider cache hit/miss tokens: 25948800 / 379340
- Estimated prompt at the end: 224554 tokens
- State: not needed

## Specification (`docs/program/specs/20261225050538_prove-the-http-daemon-api-local-remote-a.md`)

# Task Spec: Prove the HTTP daemon API local, remote and revoked-token behaviour in a declared end-to-end run

## Document Information

| Field | Value |
|-------|-------|
| Feature | Prove the HTTP daemon API local, remote and revoked-token behaviour in a declared end-to-end run |
| Project | — |
| Task | `20261225050538_prove-the-http-daemon-api-local-remote-a` |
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

The daemon API has been migrated from a local Unix socket to a public HTTP REST API within this release: the HTTP endpoint and the one-shot client operations, the real-time channel, owner-created revocable access tokens with explicit network exposure, remote client connection handling and the documented contract. None of this is yet proven by a declared real end-to-end run. Without it, the properties that matter — a same-machine client reaching the daemon with no token configured, a client on another machine being served only through an owner-created token over the protected channel, revoked or missing credentials and plaintext remote attempts being refused with clear errors, and a remote target missing its address or token failing cleanly instead of starting a local daemon — exist only in the implementation and can regress unnoticed.

**Outcome:** The program's declared end-to-end gate for the daemon API contains named scenarios that drive the finished stack over HTTP: a local client gets automatic trusted access with nothing configured by the owner and receives, in real time, the streamed output and progress of a running operation, an owner question and its answer, an interruption, the operation result and the live work-event stream; a client framed as arriving from another machine through a TLS-terminating reverse proxy authenticates with an owner-created token and receives the same service; a revoked token, a missing token and a direct remote plaintext attempt are refused with clear structured errors; a remote target with no address or no token yields the documented clear error and starts nothing locally; and any regression of those properties turns the run red with the broken property named.

## Product Intent

Clients — Forgel Code, a future Telegram bot, a web interface, an SDK and third-party clients — must be able to work with the daemon from another machine over a public HTTP REST API, not only on the same machine. Access stays safe by default: the same-machine trust boundary is unchanged and needs no token configured by the owner, while remote access requires an explicitly created, revocable token carried only over a protected channel, and the daemon never terminates TLS itself. This task delivers the evidence that the finished stack behaves exactly as the documented contract describes.

## User Experience

The owner keeps starting, stopping and checking the daemon with the engine's own direct commands. A client on the same machine simply works over HTTP with nothing configured by the owner, on the same trust boundary as before: only the current OS user. A client on another machine is given the daemon's address and a token the owner explicitly created; the owner sees the token's secret only at creation and afterwards only its name, creation time and last use, and can revoke it at any moment. A revoked or missing token, and any attempt to reach the daemon directly over plaintext from outside the machine, are answered with a clear structured error instead of service. A client pointed at a remote target but missing the address or the token reports clearly what is missing and starts nothing on the local machine.

## Roadmap

—

## Goals

- Give the release a declared real end-to-end proof that the finished HTTP daemon API serves a same-machine client with automatic trusted access and nothing configured, serves a remote client through the TLS-terminating reverse proxy with an owner-created token, refuses revoked, missing and plaintext remote access with clear structured errors, and reports a clear error without starting a local daemon when a remote target lacks its address or token.
- Prove the real-time character of the HTTP API in the same run: streamed output and progress of a running operation, the live work-event stream, an owner question and its answer, interruption of an in-flight request and the operation result, delivered without polling.
- Keep the proof deterministic, order-independent and red on regression, so the behaviour cannot silently break again.
- Preserve every already declared end-to-end scenario and every existing local behaviour; nothing about the local trust boundary, the direct daemon life-cycle operations or the documented contract is weakened.

## Non-Goals

- Rewriting the interactive client, building the SDK, the new Telegram bot or a web interface — later releases
- Adding TLS termination to the daemon itself: TLS is terminated by the reverse proxy in front of it
- Adding new client operations, new error codes or new protocol behaviour beyond what the release's documented contract already defines
- Replacing the real-time channel with polling, or weakening a real-time requirement into a polling check
- Removing, replacing or weakening the already declared end-to-end scenarios of the daemon API or of any other gate
- Introducing external runtime libraries or rewriting the daemon to an asynchronous model in order to make the proof pass
- Writing or changing user documentation for the HTTP API; the contract text is the concern of its own task and is judged by review
- Parallel work on several projects, SQLite version requirements or any other roadmap release

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Trusted same-machine access is one HTTP listener on the loopback interface with an engine-generated per-user local credential stored where only the current OS user can read it, picked up by local clients automatically, so the owner configures no token. | Owner decision q-136e7a969092 recorded in the plan notes |
| — | The protected channel for token transfer over the network is provided only behind a TLS-terminating reverse proxy: the daemon never terminates TLS, network mode binds the loopback interface, and any direct remote plaintext request is refused. | Owner decision q-054640e167b9 recorded in the plan notes |
| — | A token's full secret is shown only at creation; afterwards the owner lists tokens with name, creation time and last use and the secret cannot be retrieved again. | Owner decision q-a22cce43658b recorded in the plan notes |
| — | The daemon's own start, stop and status stay direct CLI operations, and a missing daemon is started for a forwarded command on the same machine; this local auto-start must not apply to a remote address. | Already-recorded owner answer q-8399274988fb cited in the plan notes |
| — | The daemon API is a separate documented layer covering operations, results, errors, a real-time event stream, owner questions and answers, request interruption and protocol versioning; the daemon life cycle stays direct CLI and all client operations go through the API. | D-111, D-112, D-117, D-138 in the recorded user decision log |
| — | Every end-to-end scenario has a deterministic, reliably verifiable outcome and state is fully reset between scenarios or groups with a reset cost proportionate to the goal; these rules bind plans, specifications, acceptance, implementation, QA, review and release audit. | D-122, D-142 in the recorded user decision log |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review. | D-123, D-143 in the recorded user decision log |
| — | A missing real end-to-end verification blocks the work; user behaviour is never replaced by a stub, fake listener, recorded transcript or simulated input, and stubs are allowed only for genuinely external calls. | Binding project end-to-end verification rules; D-019, D-020, D-071 |

## Functional Requirements

- **FR-1**: The program's declared end-to-end gate for the daemon API includes named scenarios covering the HTTP access behaviour: trusted same-machine access, remote access through the protected channel with an owner-created token, refusal of a revoked token, of a missing token and of a direct remote plaintext attempt, and a remote target configured without an address or without a token. Each scenario is selectable by its name and is part of the declared end-to-end contract of the program.
- **FR-2**: Every scenario starts from freshly reset state — the running daemon and its access configuration, its stored credentials, its token records and the project state — so the outcome of any scenario does not depend on which scenarios ran before it, and the cost of that reset stays proportionate to the goal the scenario serves. Every scenario has a deterministic outcome that can be verified reliably.
- **FR-3**: The scenarios drive the real product stack over the real network transport: a real daemon started and stopped by the daemon's own life-cycle operations, its real listener, its real credential and token storage and its real state storage. No substitute listener, fake daemon, in-process call or recorded transcript stands in for any of them, and user behaviour is never simulated. Only the genuinely external model provider is answered deterministically.
- **FR-4**: The run fails, naming the property that stopped holding, when any proved property regresses: a revoked token, a missing token or an unauthenticated request being served; the token secret becoming retrievable again after creation; streamed output, progress or live work events arriving only after the operation ended; an owner question, its answer or an interruption being lost; a default daemon being reachable from outside the machine; a local daemon being started for a remote target; or state leaking between scenarios. A scenario that cannot reach the daemon or exceeds its bounded wait fails; it is never reported as passed or skipped.
- **FR-5**: A client on the same machine reaches the daemon over HTTP with nothing configured by the owner. The daemon issues a local credential automatically into a location only the current OS user can read, and the client picks it up with no owner action in between, so same-machine access needs no setup.
- **FR-6**: Trusted same-machine access is granted only to the current OS user, on the same trust boundary as the former local socket: an access presenting no local credential, or a credential not belonging to the current OS user, is not served as trusted local access.
- **FR-7**: Over HTTP an operation delivers its output and progress while the operation is still running, delivers the daemon's live work-event stream as events appear, delivers an owner question to the client, applies the answer the client gives, honours the client's interruption of the in-flight request, and delivers the operation result when the work ends. None of these is obtained by the client polling.
- **FR-8**: The operations a same-machine client performs over HTTP return the results the documented contract describes for them, and the client never falls back to another transport or to reading human-readable command output.
- **FR-9**: A client arriving from another machine through the protected channel provided by a TLS-terminating reverse proxy in front of the daemon is treated as remote. The daemon itself never terminates TLS, and the forwarded remote request is served only after the presented owner-created token is verified.
- **FR-10**: The owner creates the access token through the owner's own token operation; the full secret is shown only at creation and cannot be retrieved again. Afterwards the owner can list tokens with their name, creation time and last use, and no secret appears in that listing.
- **FR-11**: With a valid owner-created token the remote client receives the same service as a local client over HTTP: the same results, the same streamed output and progress while the operation runs, the same live work-event stream, an owner question with its answer, interruption of the in-flight request and the operation result, all in real time and without polling.
- **FR-12**: The two access types coexist: a same-machine client with no token keeps being served while the remote token is in use and after that token is revoked.
- **FR-13**: An access presenting a revoked token is refused with a clear structured error naming the refusal, before any work for the requested operation starts and without disclosing any work, project or session information. The same token was served before the revocation, and the revocation takes effect for access attempts after it.
- **FR-14**: An access presenting no token from a remote origin is refused with a clear structured error. A request that claims a non-local origin but did not arrive through the protected channel of the trusted reverse proxy is refused with a clear structured error, serves nothing and produces no access token.
- **FR-15**: With its default configuration the daemon listens only on the local interface and accepts no connection from a non-local address; network exposure is switched on only by an explicit owner action, and a remote client is refused until it is.
- **FR-16**: A client configured with a remote address but no token, and a client configured with a token but no remote address, each fail with the documented clear error naming what is missing, and neither starts a local daemon, opens a local listener or starts any background process on the local machine.
- **FR-17**: The program's end-to-end contract declares the new scenarios under the daemon API gate, and the repository's own gate keeps that declaration present.

## User Stories

- As an owner on my own machine, I want my client to reach the daemon over HTTP with nothing configured, so that same-machine work continues exactly as before with no setup.
- As an owner who works from another machine, I want to create, inspect and revoke access tokens and reach the daemon only over a protected channel, so that remote access is possible without exposing the daemon in the clear or changing its safe defaults.
- As an owner whose remote client is pointed at a daemon but misses the address or the token, I want a clear error telling me what is missing and nothing started on my local machine, so that a misconfiguration never leaves a stray local daemon behind.
- As a maintainer, I want a declared real end-to-end run that turns red with the broken property named when any of these access rules regresses, so that the behaviour cannot silently break again.

## Acceptance Criteria

- **AC-1**: Running the declared daemon API gate with the new scenario names runs exactly those scenarios against the finished stack and they pass, and a full run of that gate produces no skipped scenario. (judged by the declared end-to-end run)
- **AC-2**: Running the scenario set in a different order yields the same outcome for every scenario, and the reset of state between scenarios stays a limited share of each scenario's own run time. (judged by the declared end-to-end run and review)
- **AC-3**: The run's recorded evidence shows a real daemon process, its real listener, its real credential and token storage and its real state storage being exercised over the real network transport, with only the external model provider answered deterministically and no in-process call, substitute listener or recorded transcript standing in for the product. (judged by review of the run's evidence)
- **AC-4**: Each proved property is judged so that a passing observation keeps the scenario green and a single regressed value — a revoked or missing token served, unauthenticated access served, a secret retrievable after creation, streamed data only after completion, a lost question, answer or interruption, a default daemon reachable from outside the machine, a local daemon started for a remote target, leaked state between scenarios — turns it red with the property named; an unreachable daemon or an exceeded bounded wait produces a failure, never a pass or a skip. (judged by review of the run's judgement over passing and regressed observations)
- **AC-5**: In the local scenario a client with no token in its configuration performs a client operation over HTTP against a running daemon and receives the documented result, with no owner action in between. (judged by the declared end-to-end run)
- **AC-6**: In the local scenario the operation's output and progress and the daemon's live work events are observed arriving while the operation is still in flight and before its result, with the client issuing no repeated request to obtain them. (judged by the declared end-to-end run)
- **AC-7**: In the local scenario an owner question is delivered to the client, the client's answer is applied, an in-flight request is interrupted at the client's request, and the operation result is delivered when the work ends. (judged by the declared end-to-end run)
- **AC-8**: The local credential exists only where the current OS user can read it, appears in no client output and in no project record, and an access without it or from another OS user is not served as trusted local access. (judged by the declared end-to-end run and review)
- **AC-9**: In the remote scenario the request reaches the daemon through a TLS-terminating reverse proxy, the daemon itself terminates no TLS connection, and the forwarded remote request presented with a valid owner-created token is served. (judged by the declared end-to-end run)
- **AC-10**: The token's full secret is observed only at creation; a later listing shows the token's name, creation time and last use and contains no secret, and no operation returns the secret again. (judged by the declared end-to-end run)
- **AC-11**: The remote client receives the same result, the same streamed output and live work events arriving in flight, the same owner question with its answer, the same interruption and the same operation result as the local client, obtained without polling. (judged by the declared end-to-end run)
- **AC-12**: A same-machine client with no token is still served while the remote token is used and after it is revoked. (judged by the declared end-to-end run)
- **AC-13**: The run shows the same token served before revocation and refused with a structured error naming the refusal after it, with the refusal happening before any work for the requested operation starts and disclosing no work, project or session information. (judged by the declared end-to-end run)
- **AC-14**: A remote request with no token is refused with a clear structured error, and a direct plaintext request claiming a non-local origin without the protected channel is refused with a clear structured error, serving nothing and producing no token. (judged by the declared end-to-end run)
- **AC-15**: A daemon started with the default configuration accepts connections only on the local interface and refuses access from a non-local address until the owner explicitly enables network access. (judged by the declared end-to-end run)
- **AC-16**: A remote target with the address missing and a remote target with the token missing each produce the documented clear error naming the missing piece, and in both cases no local daemon, local listener or background process is started. (judged by the declared end-to-end run)
- **AC-17**: The repository's own gate confirms that the program's end-to-end contract declares the new scenarios under the daemon API gate. (judged by the repository test gate)

## Work Packages

### 1. Declared scenarios and their deterministic, real-stack proof
- The program's declared end-to-end gate for the daemon API includes named scenarios covering the HTTP access behaviour: trusted same-machine access, remote access through the protected channel with an owner-created token, refusal of a revoked token, of a missing token and of a direct remote plaintext attempt, and a remote target configured without an address or without a token. Each scenario is selectable by its name and is part of the declared end-to-end contract of the program.
- Every scenario starts from freshly reset state — the running daemon and its access configuration, its stored credentials, its token records and the project state — so the outcome of any scenario does not depend on which scenarios ran before it, and the cost of that reset stays proportionate to the goal the scenario serves. Every scenario has a deterministic outcome that can be verified reliably.
- The scenarios drive the real product stack over the real network transport: a real daemon started and stopped by the daemon's own life-cycle operations, its real listener, its real credential and token storage and its real state storage. No substitute listener, fake daemon, in-process call or recorded transcript stands in for any of them, and user behaviour is never simulated. Only the genuinely external model provider is answered deterministically.
- Running the declared daemon API gate with the new scenario names runs exactly those scenarios against the finished stack and they pass, and a full run of that gate produces no skipped scenario. (judged by the declared end-to-end run)
- Running the scenario set in a different order yields the same outcome for every scenario, and the reset of state between scenarios stays a limited share of each scenario's own run time. (judged by the declared end-to-end run and review)
- The run's recorded evidence shows a real daemon process, its real listener, its real credential and token storage and its real state storage being exercised over the real network transport, with only the external model provider answered deterministically and no in-process call, substitute listener or recorded transcript standing in for the product. (judged by review of the run's evidence)

### 2. The run turns red on any regression of the proved properties
- The run fails, naming the property that stopped holding, when any proved property regresses: a revoked token, a missing token or an unauthenticated request being served; the token secret becoming retrievable again after creation; streamed output, progress or live work events arriving only after the operation ended; an owner question, its answer or an interruption being lost; a default daemon being reachable from outside the machine; a local daemon being started for a remote target; or state leaking between scenarios. A scenario that cannot reach the daemon or exceeds its bounded wait fails; it is never reported as passed or skipped.
- Each proved property is judged so that a passing observation keeps the scenario green and a single regressed value — a revoked or missing token served, unauthenticated access served, a secret retrievable after creation, streamed data only after completion, a lost question, answer or interruption, a default daemon reachable from outside the machine, a local daemon started for a remote target, leaked state between scenarios — turns it red with the property named; an unreachable daemon or an exceeded bounded wait produces a failure, never a pass or a skip. (judged by review of the run's judgement over passing and regressed observations)

### 3. Trusted same-machine access over HTTP with nothing configured
- A client on the same machine reaches the daemon over HTTP with nothing configured by the owner. The daemon issues a local credential automatically into a location only the current OS user can read, and the client picks it up with no owner action in between, so same-machine access needs no setup.
- Trusted same-machine access is granted only to the current OS user, on the same trust boundary as the former local socket: an access presenting no local credential, or a credential not belonging to the current OS user, is not served as trusted local access.
- The operations a same-machine client performs over HTTP return the results the documented contract describes for them, and the client never falls back to another transport or to reading human-readable command output.
- In the local scenario a client with no token in its configuration performs a client operation over HTTP against a running daemon and receives the documented result, with no owner action in between. (judged by the declared end-to-end run)
- The local credential exists only where the current OS user can read it, appears in no client output and in no project record, and an access without it or from another OS user is not served as trusted local access. (judged by the declared end-to-end run and review)

### 4. Real-time delivery over HTTP without polling
- Over HTTP an operation delivers its output and progress while the operation is still running, delivers the daemon's live work-event stream as events appear, delivers an owner question to the client, applies the answer the client gives, honours the client's interruption of the in-flight request, and delivers the operation result when the work ends. None of these is obtained by the client polling.
- In the local scenario the operation's output and progress and the daemon's live work events are observed arriving while the operation is still in flight and before its result, with the client issuing no repeated request to obtain them. (judged by the declared end-to-end run)
- In the local scenario an owner question is delivered to the client, the client's answer is applied, an in-flight request is interrupted at the client's request, and the operation result is delivered when the work ends. (judged by the declared end-to-end run)

### 5. Remote access through the protected channel with an owner-created token
- A client arriving from another machine through the protected channel provided by a TLS-terminating reverse proxy in front of the daemon is treated as remote. The daemon itself never terminates TLS, and the forwarded remote request is served only after the presented owner-created token is verified.
- The owner creates the access token through the owner's own token operation; the full secret is shown only at creation and cannot be retrieved again. Afterwards the owner can list tokens with their name, creation time and last use, and no secret appears in that listing.
- With a valid owner-created token the remote client receives the same service as a local client over HTTP: the same results, the same streamed output and progress while the operation runs, the same live work-event stream, an owner question with its answer, interruption of the in-flight request and the operation result, all in real time and without polling.
- In the remote scenario the request reaches the daemon through a TLS-terminating reverse proxy, the daemon itself terminates no TLS connection, and the forwarded remote request presented with a valid owner-created token is served. (judged by the declared end-to-end run)
- The token's full secret is observed only at creation; a later listing shows the token's name, creation time and last use and contains no secret, and no operation returns the secret again. (judged by the declared end-to-end run)
- The remote client receives the same result, the same streamed output and live work events arriving in flight, the same owner question with its answer, the same interruption and the same operation result as the local client, obtained without polling. (judged by the declared end-to-end run)

### 6. Coexistence of the two access types
- The two access types coexist: a same-machine client with no token keeps being served while the remote token is in use and after that token is revoked.
- A same-machine client with no token is still served while the remote token is used and after it is revoked. (judged by the declared end-to-end run)

### 7. Refusal of revoked, missing and plaintext remote access and safe default exposure
- An access presenting a revoked token is refused with a clear structured error naming the refusal, before any work for the requested operation starts and without disclosing any work, project or session information. The same token was served before the revocation, and the revocation takes effect for access attempts after it.
- An access presenting no token from a remote origin is refused with a clear structured error. A request that claims a non-local origin but did not arrive through the protected channel of the trusted reverse proxy is refused with a clear structured error, serves nothing and produces no access token.
- With its default configuration the daemon listens only on the local interface and accepts no connection from a non-local address; network exposure is switched on only by an explicit owner action, and a remote client is refused until it is.
- The run shows the same token served before revocation and refused with a structured error naming the refusal after it, with the refusal happening before any work for the requested operation starts and disclosing no work, project or session information. (judged by the declared end-to-end run)
- A remote request with no token is refused with a clear structured error, and a direct plaintext request claiming a non-local origin without the protected channel is refused with a clear structured error, serving nothing and producing no token. (judged by the declared end-to-end run)
- A daemon started with the default configuration accepts connections only on the local interface and refuses access from a non-local address until the owner explicitly enables network access. (judged by the declared end-to-end run)

### 8. A remote target without address or token fails clearly and starts nothing locally
- A client configured with a remote address but no token, and a client configured with a token but no remote address, each fail with the documented clear error naming what is missing, and neither starts a local daemon, opens a local listener or starts any background process on the local machine.
- A remote target with the address missing and a remote target with the token missing each produce the documented clear error naming the missing piece, and in both cases no local daemon, local listener or background process is started. (judged by the declared end-to-end run)

### 9. The declaration is kept by the repository gate
- The program's end-to-end contract declares the new scenarios under the daemon API gate, and the repository's own gate keeps that declaration present.
- The repository's own gate confirms that the program's end-to-end contract declares the new scenarios under the daemon API gate. (judged by the repository test gate)

## End-to-end Scope

—

## Scope Boundaries

- Declaring the new named end-to-end scenarios of the HTTP access behaviour in the program's end-to-end contract and driving them to completion in the daemon API end-to-end gate of the engine repository
- Proving trusted same-machine HTTP access with an automatically issued local credential and nothing configured by the owner, within the same trust boundary as before (only the current OS user)
- Proving the real-time channel over HTTP: streamed output and progress of a running operation, the live work-event stream, an owner question and its answer, interruption of an in-flight request and the operation result, without polling
- Proving remote access through the protected channel provided by a TLS-terminating reverse proxy with an owner-created token, including the once-only token secret and the metadata listing
- Proving refusals: revoked token, missing token, direct remote plaintext attempt, and a remote target with no address or no token
- Proving that a default daemon listens only on the local interface and becomes reachable from outside only when the owner explicitly enables network access
- Any behaviour inside the engine repository needed so the proved access rules hold as documented, staying within the contract of this release
- Rewriting the interactive client, building the SDK, the new Telegram bot or a web interface — later releases
- Adding TLS termination to the daemon itself: TLS is terminated by the reverse proxy in front of it
- Adding new client operations, new error codes or new protocol behaviour beyond what the release's documented contract already defines
- Replacing the real-time channel with polling, or weakening a real-time requirement into a polling check
- Removing, replacing or weakening the already declared end-to-end scenarios of the daemon API or of any other gate
- Introducing external runtime libraries or rewriting the daemon to an asynchronous model in order to make the proof pass
- Writing or changing user documentation for the HTTP API; the contract text is the concern of its own task and is judged by review
- Parallel work on several projects, SQLite version requirements or any other roadmap release

## Risks

- The proof depends on earlier tasks of this release having delivered the HTTP listener, the token operations and the ability to tell a proxied remote request from a direct remote plaintext attempt; if that distinction is not expressible, the refusal cannot be proved as real end-to-end behaviour and the task is blocked rather than weakened.
- Simulating a non-local origin on one machine risks degenerating into an in-process assertion; the specification requires the daemon's own observable refusal over the real transport, so the run must not quietly fall back to a unit-level check.
- A TLS-terminating proxy in the run needs certificate material, and generating it at run time would add a third-party tooling dependency; material prepared with the end-to-end assets is assumed.
- If the already declared daemon API scenarios still speak the former local transport, the gate is red for unrelated reasons and the new scenarios cannot be judged; that would be a gap in the earlier work of this release, not in this task.
- Each scenario starts a real daemon process, so state reset and daemon start-up can dominate the run; the reset share must stay proportionate instead of growing with the scenario set.
- The run's own judgement of facts (passing versus regressed observations) is a second place where these properties are encoded; if it is not updated together with the driver, the gate can stay green while the property is broken.
- Any behaviour change needed to make the proved rules hold could drift beyond the documented contract of this release; such a change must stay inside that contract and be visible in review.

## Open Questions

- None.

## Assumptions

- The HTTP daemon endpoint and one-shot client operations, the real-time channel, owner-created tokens with explicit network exposure, remote client connection handling and the documented contract are delivered by earlier tasks of the same release; this task adds the declared proof of the finished stack.
- The new scenarios are added to the already declared daemon API end-to-end gate, because that gate already drives the daemon API contract against a real local daemon; the four scenario names declared here are the names this task introduces.
- The protected channel in the run is a real TLS-terminating reverse proxy in front of the daemon, since the daemon itself never terminates TLS; the certificate material it needs belongs to the repository's end-to-end assets.
- Only the external model provider is answered deterministically by the run's scripted provider stand-in, as the already declared daemon API gate does; the daemon, its listener, its storage and its credentials are real.
- A genuinely non-local peer cannot be produced on one machine, so the run exercises the trusted-proxy path for remote access and sends the direct-plaintext attempt as a request claiming a non-local origin that did not arrive through the protected channel; both outcomes are the daemon's own observable behaviour over the real transport and are judged by it, not by a unit-level shortcut.
- Resetting state between scenarios means a fresh daemon, fresh access configuration, fresh credential and token records and fresh project state per scenario, keeping the reset cost small compared with the scenario's own work.
- The remaining already declared scenarios of the daemon API gate and the other declared gates are re-run once by the release audit, not by this task.

## Related Documents

- docs/daemon-api.md
- docs/engine-behaviour.md
- docs/install.md
- tests/e2e/README.md
- environment.yaml
- FORGEL.md
- AGENTS.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification of the declared end-to-end proof for the HTTP daemon API access behaviour (local trusted access, remote token access behind a TLS-terminating reverse proxy, refusals, remote target without address or token), declared under the daemon API end-to-end gate with four named scenarios.
- 1.1.0 — grouped all requirements and acceptance criteria into bounded work packages; removed implementation detail (commands, repository and runtime wording, tooling) from requirements, acceptance, constraints, goals, user stories, risks and assumptions; documentation correctness kept as a review matter only.
- 1.2.0 — every work package now carries its title.


## Summary

Added the declared end-to-end proof of the HTTP daemon API access behaviour to the existing daemon API gate.

The daemon API end-to-end driver (`tests/e2e/run_daemon_api_e2e.py`) gained four named, selectable scenarios, each with its own fresh engine home (own daemon, its own generated local credential and endpoint record, its own token store and project state) and each judged by fact functions that name the broken property when a single observation regresses:

- `http_local_access` — a same-machine client with nothing configured performs the documented client operations over HTTP, its generated credential and endpoint stay private to the current user on the loopback interface and appear in no reply, command output or project record; an access with no credential, with a foreign credential, or through a non-private access file is refused and the daemon keeps serving; the same scenario exercises the real-time channel over HTTP (streamed reply text and live work events arriving while the operation is still in flight and before its result, an owner question with its options and the applied answer, the continuing work, an interruption of an in-flight request and the operation result) with no repeated client request.
- `http_remote_token_access` — the owner creates a named token through the product's own token operation (secret shown only at creation and stored in no readable form), lists name/creation time/last use with no secret; a client from another machine reaches the daemon through a real TLS-terminating reverse proxy (a real TLS listener over the repository's end-to-end certificate material) while a direct TLS handshake against the daemon's own listener fails, and receives the same service in real time as a local client, which keeps being served.
- `http_access_refusals` — the same token is served before revocation and refused afterwards with the documented structured error, before any work starts and disclosing no project, work or session information; a remote request with no token is refused the same way; a direct plaintext request claiming a non-local origin (and one reporting plaintext) is refused, serves nothing and produces no token; a daemon with its default configuration stays local-only and refuses remote access until the owner enables network access; the local client keeps being served after revocation.
- `remote_target_validation` — a remote target with an address but no token, and one with a token but no address, each fail with the documented clear error naming what is missing, leak no supplied token, and start no daemon, no endpoint record and no process; the same invocation with nothing configured still uses the same-machine path.

The driver's HTTP client was extended minimally so a client of another machine can supply its own transport and handshake headers (adding a TLS-terminating proxy and a remote client built on the documented contract alone), and a response stream now stops safely before its connection is closed so a reader thread cannot misread a reused descriptor. `environment.yaml` declares the four new scenarios under the daemon API gate, and `tests/e2e/README.md` describes them. `tests/test_daemon_api_e2e.py` gained a test class that feeds each new judgement a passing observation and then a single regressed value (revoked or missing token served, secret in the store or listing, TLS terminated by the daemon, lost progress, events only after completion, lost interruption or answer, default daemon reachable, local daemon started for a remote target, reset state leaking) and confirms it turns red with the property named, plus a check that the four scenarios are declared under the daemon API gate.

Verification: the four new scenarios were run individually and together (the gate replays the set in reverse order and checks the reset share, which came out at 0.05s against a 34.48s limit); the existing `live_delivery` and `interrupt_in_flight` scenarios were re-run to confirm the shared client change keeps them green; `python3 -m unittest tests.test_daemon_api_e2e` (29 tests) and `tests.test_e2e_policy`/`tests.test_e2e` pass.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `environment.yaml`
- `tests/e2e/README.md`
- `tests/e2e/run_daemon_api_e2e.py`
- `tests/test_daemon_api_e2e.py`

## Commands

- `["wc", "-l", "tests/e2e/run_daemon_api_e2e.py", "tests/test_daemon_api_e2e.py", "environment.yaml", "tests/e2e/README.md", "src/forgel/daemon_http.py", "src/forgel/remote_client.py", "src/forgel/access_tokens.py"]` → exit 2
- `["wc", "-l", "docs/daemon-api.md", "src/forgel/api_questions.py", "src/forgel/questions.py", "src/forgel/daemon_api.py", "src/forgel/daemon_questions.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_MODEL_MODE=script", "FORGEL_E2E_SCENARIOS=remote_target_validation", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_MODEL_MODE=script", "FORGEL_E2E_SCENARIOS=http_local_access", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_MODEL_MODE=script", "FORGEL_E2E_SCENARIOS=http_remote_token_access", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_MODEL_MODE=script", "FORGEL_E2E_SCENARIOS=http_remote_token_access", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_MODEL_MODE=script", "FORGEL_E2E_SCENARIOS=http_access_refusals", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_MODEL_MODE=script", "FORGEL_E2E_SCENARIOS=http_access_refusals", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_MODEL_MODE=script", "FORGEL_E2E_SCENARIOS=http_remote_token_access", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_MODEL_MODE=script", "FORGEL_E2E_SCENARIOS=http_remote_token_access", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_MODEL_MODE=script", "FORGEL_E2E_SCENARIOS=http_remote_token_access", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_MODEL_MODE=script", "FORGEL_E2E_SCENARIOS=http_remote_token_access", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_MODEL_MODE=script", "FORGEL_E2E_SCENARIOS=http_remote_token_access", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_MODEL_MODE=script", "FORGEL_E2E_SCENARIOS=http_remote_token_access", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_MODEL_MODE=script", "FORGEL_E2E_SCENARIOS=http_remote_token_access", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_MODEL_MODE=script", "FORGEL_E2E_SCENARIOS=http_remote_token_access", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_MODEL_MODE=script", "FORGEL_E2E_SCENARIOS=http_remote_token_access", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_MODEL_MODE=script", "FORGEL_E2E_SCENARIOS=http_remote_token_access", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_MODEL_MODE=script", "FORGEL_E2E_SCENARIOS=http_remote_token_access", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_daemon_api_e2e"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_MODEL_MODE=script", "FORGEL_E2E_SCENARIOS=http_local_access,http_remote_token_access,http_access_refusals,remote_target_validation", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_e2e_policy", "tests.test_e2e"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_MODEL_MODE=script", "FORGEL_E2E_SCENARIOS=http_local_access,http_remote_token_access,http_access_refusals,remote_target_validation", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_daemon_api_e2e"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_MODEL_MODE=script", "FORGEL_E2E_SCENARIOS=live_delivery,interrupt_in_flight", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api_e2e", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api_e2e"]` → exit 0

## Final Test Output

```
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation (0.001s)
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared
FORGEL_TEST_EVENT {"duration": 0.000624, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared (0.108s)
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour
FORGEL_TEST_EVENT {"duration": 0.107907, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054903, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out
FORGEL_TEST_EVENT {"duration": 0.001582, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out (0.055s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.054751, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055902, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression (0.051s)
FORGEL_TEST_EVENT {"duration": 0.051217, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression (0.050s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.050431, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051638, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression (0.050s)
FORGEL_TEST_EVENT {"duration": 0.050131, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression (0.055s)
FORGEL_TEST_EVENT {"duration": 0.0548, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression (0.050s)
FORGEL_TEST_EVENT {"duration": 0.049594, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression (0.050s)
FORGEL_TEST_EVENT {"duration": 0.050469, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression (0.049s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate
FORGEL_TEST_EVENT {"duration": 0.048748, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate (0.048s)
FORGEL_TEST_EVENT {"duration": 0.047539, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression (0.045s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.045391, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression (0.048s)
FORGEL_TEST_EVENT {"duration": 0.047629, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression (0.046s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails
FORGEL_TEST_EVENT {"duration": 0.046282, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails (0.050s)
FORGEL_TEST_EVENT {"duration": 0.049637, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails (0.050s)
FORGEL_TEST_EVENT {"duration": 0.049817, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds (0.045s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails
FORGEL_TEST_EVENT {"duration": 0.045139, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails (0.047s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed
FORGEL_TEST_EVENT {"duration": 0.046555, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed (0.045s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour
FORGEL_TEST_EVENT {"duration": 0.044888, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour (0.050s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour
FORGEL_TEST_EVENT {"duration": 0.049601, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour (0.047s)
FORGEL_TEST_EVENT {"duration": 0.046539, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out (0.051s)
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for
FORGEL_TEST_EVENT {"duration": 0.051044, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for (0.048s)
FORGEL_TEST_EVENT {"duration": 0.047934, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused (0.049s)
FORGEL_TEST_EVENT {"duration": 0.048826, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario (0.046s)
FORGEL_TEST_EVENT {"duration": 0.046251, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_finish"}

----------------------------------------------------------------------
Ran 29 tests in 1.398s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 29, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- run: ['wc', '-l', 'tests/e2e/run_daemon_api_e2e.py', 'tests/test_daemon_api_e2e.py', 'environment.yaml', 'tests/e2e/README.md', 'src/forgel/daemon_http.py', 'src/forgel/remote_client.py', 'src/forgel/access_tokens.py'] — size up the relevant files
- read_file: tests/test_daemon_api_e2e.py
- read_file: environment.yaml
- read_file: tests/test_daemon_api_e2e.py
- read_file: environment.yaml
- search_files: SCENARIO_ORDER|def scenario_|SCENARIOS @ tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/http_support.py
- read_file: src/forgel/daemon_http.py
- read_file: src/forgel/access_tokens.py
- read_file: src/forgel/daemon_http.py
- search_files: forwarded|proxy|remote|X-Forwarded|NetworkExposure|network @ src/forgel/daemon_http.py
- search_files: proxy|forwarded|remote|network|expose|token @ src/forgel/daemon.py
- read_file: src/forgel/daemon_http.py
- read_file: src/forgel/remote_client.py
- search_files: request_from_another_machine|confirmed_protected_channel|authenticate_token|remote_unauthorized|network_access|access_refused|unauthorized @ src/forgel
- read_file: tests/fixtures/remote_tls.json
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- search_files: ssl\.|SSLContext|wrap_socket|remote_tls @ tests
- read_file: tests/test_client_remote_access.py
- read_file: src/forgel/remote_client.py
- search_files: remote_client|resolve_remote|FORGEL_DAEMON_ADDRESS @ src/forgel
- read_file: src/forgel/forwarding.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- search_files: "ask|tool_calls|question_id|answer_question|ask_owner|kind.*question @ tests/e2e/run_daemon_api_e2e.py
- run: ['wc', '-l', 'docs/daemon-api.md', 'src/forgel/api_questions.py', 'src/forgel/questions.py', 'src/forgel/daemon_api.py', 'src/forgel/daemon_questions.py'] — size contract docs and question modules
- search_files: ^#{1,3}  @ docs/daemon-api.md
- read_file: docs/daemon-api.md
- read_file: docs/daemon-api.md
- read_file: docs/daemon-api.md
- read_file: docs/daemon-api.md
- read_file: tests/e2e/run_daemon_api_e2e.py
- search_files: forwarding\.forward|def forward|cli_entry|FORWARDED @ src/forgel
- read_file: src/forgel/entry.py
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- search_files: token @ src/forgel/cli.py
- search_files: network_access|token @ src/forgel/chat.py
- read_file: src/forgel/daemon_config.py
- search_files: def should_forward|DIRECT @ src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- search_files: _operation_names @ src/forgel/cli.py
- read_file: src/forgel/cli.py
- read_file: src/forgel/cli.py
- read_file: src/forgel/forwarding.py
- search_files: "config"|def cmd_config|daemon\.network_access @ src/forgel
- read_file: src/forgel/cli.py
- search_files: def test_|remote_access_disabled|unprotected_channel|untrusted_peer @ tests/test_daemon_remote_access.py
- read_file: tests/test_daemon_remote_access.py
- read_file: tests/test_daemon_api_e2e.py
- read_file: tests/test_daemon_api_e2e.py
- search_files: "ask_question"|question|ask_owner @ src/forgel/coding_agent.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/scenario_progress.py
- search_files: endpoint_rule|progress_reaches_watchdog @ tests
- search_files: cli_daemon_network|cli_daemon_status_running|cli_token_ @ src/forgel/locales/en.json
- read_file: src/forgel/daemon_http.py
- search_files: def request_from_argv|COMMAND_OPERATION|def command_operation @ src/forgel/daemon_api.py
- read_file: src/forgel/daemon_api.py
- search_files: LIVE_MESSAGE|LIVE_ANSWER|LIVE_PARTS|def _text_progress|def live_facts @ tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- read_file: src/forgel/cli.py
- search_files: def _settings @ src/forgel/cli.py
- edit_file: tests/e2e/run_daemon_api_e2e.py — add the imports the HTTP access scenarios need
- edit_file: tests/e2e/run_daemon_api_e2e.py — declare the four new HTTP access scenarios
- edit_file: tests/e2e/run_daemon_api_e2e.py — let a client choose the Host of its request for the protected channel
- edit_file: tests/e2e/run_daemon_api_e2e.py — open the connection through the client so a remote client can use the protected channel
- edit_file: tests/e2e/run_daemon_api_e2e.py — use the client connection for raw operation bodies too
- edit_file: tests/e2e/run_daemon_api_e2e.py — let a client of another machine implement its transport and handshake headers
- search_files: def send_json|def send_frames|def send_http_request|Content-Length @ src/forgel/daemon_http.py
- edit_file: tests/e2e/run_daemon_api_e2e.py — add the HTTP access proof tools, proxy, remote client and shared exercises
- edit_file: tests/e2e/run_daemon_api_e2e.py — add the local trusted HTTP access scenario and its judged facts
- edit_file: tests/e2e/run_daemon_api_e2e.py — add the remote token, refusal and remote-target scenarios with their facts
- edit_file: tests/e2e/run_daemon_api_e2e.py — clean up the refusal observations
- edit_file: tests/e2e/run_daemon_api_e2e.py — compute the default daemon refusal facts directly
- edit_file: tests/e2e/run_daemon_api_e2e.py — register the four new scenarios in the runner table
- edit_file: environment.yaml — declare the new scenarios in the program's end-to-end contract
- edit_file: environment.yaml — name the new scenarios under the daemon API gate
- run: ['env', 'PYTHONPATH=src', 'FORGEL_MODEL_MODE=script', 'FORGEL_E2E_SCENARIOS=remote_target_validation', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — verify the remote target scenario works end to end
- run: ['env', 'PYTHONPATH=src', 'FORGEL_MODEL_MODE=script', 'FORGEL_E2E_SCENARIOS=http_local_access', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — verify the local trusted HTTP access scenario end to end
- run: ['env', 'PYTHONPATH=src', 'FORGEL_MODEL_MODE=script', 'FORGEL_E2E_SCENARIOS=http_remote_token_access', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — verify the remote token access scenario end to end
- bash: cd /Users/okalistratov/Documents/sites/metaharness && python3 - <<'EOF'
from pathlib import Path
p = Path("tests/e2e/run_daemon_api_e2e.py")
s = p.read_text()
s = s.replace("        self._context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)\n        self._context.load_cert_chain(str(certificate), str(key))", "        self._ssl_context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)\n        self._ssl_context.load_cert_chain(str(certificate), str(key))")
s = s.replace("            connection = self._context.wrap_socket(raw, server_side=True)", "            connection = self._ssl_context.wrap_socket(raw, server_side=True)")
p.write_text(s)
EOF — rename the proxy's TLS context so it does not shadow the thread attribute
- edit_file: tests/e2e/run_daemon_api_e2e.py — avoid shadowing the thread's own context attribute
- edit_file: tests/e2e/run_daemon_api_e2e.py — use the renamed TLS context in the proxy
- run: ['env', 'PYTHONPATH=src', 'FORGEL_MODEL_MODE=script', 'FORGEL_E2E_SCENARIOS=http_remote_token_access', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — re-verify the remote token access scenario
- run: ['env', 'PYTHONPATH=src', 'FORGEL_MODEL_MODE=script', 'FORGEL_E2E_SCENARIOS=http_access_refusals', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — verify the refusal and default exposure scenario
- bash: cd /Users/okalistratov/Documents/sites/metaharness && PYTHONPATH=src FORGEL_MODEL_MODE=script python3 - <<'EOF'
import importlib.util, sys, json, tempfile
from pathlib import Path
spec = importlib.util.spec_from_file_location("drv", "tests/e2e/run_daemon_api_e2e.py")
drv = importlib.util.module_from_spec(spec); sys.modules["drv"]=drv; spec.loader.exec_module(drv)
state = drv.ScenarioState("probe")
material = Path(tempfile.mkdtemp(prefix="f-probe-"))
try:
    drv.daemon_config.set_value(state.home, "daemon.network_access", "true")
    state.start_daemon(paused=True)
    project = state.add_project("demo", "A small local tool.")
    address, port, cred = state.client.establish()
    cert, key = drv._tls_material(material)
    created = drv._client_operation(state.home, ["token", "create", "laptop", "--json"])
    secret = (created.get("payload") or {}).get("secret")
    print("create:", created["code"], bool(secret))
    proxy = drv.TlsTerminatingProxy((address, port), cert, key); proxy.start()
    ok = drv.RemoteContractClient(proxy.address, proxy.port, secret, state.home, cert).call("projects")
    print("served before:", ok.ok, ok.payload.get("kind"))
    rev = drv._client_operation(state.home, ["token", "revoke", "laptop", "--json"])
    print("revoke:", rev["code"], (rev.get("payload") or {}).get("ok"))
    req = {"params": {"text": "hi", "project": project["id"], "actor": "owner"}, "request_id": "x1"}
    st, pl = drv._protected_operation(proxy.address, proxy.port, cert, "say", req, token=secret)
    print("revoked:", st, json.dumps(pl))
    st2, pl2 = drv._protected_operation(proxy.address, proxy.port, cert, "say", req)
    print("missing:", st2, json.dumps(pl2))
    st3, pl3 = drv._plain_operation(address, port, "say", req, token=secret, headers={"X-Forwarded-For": drv.REMOTE_ORIGIN})
    print("plaintext:", st3, json.dumps(pl3))
    print("tls to daemon:", drv._daemon_tls_handshake(address, port))
    print("proxy records:", proxy.records["handshakes"], proxy.records["tls_versions"])
    proxy.stop()
finally:
    import shutil
    shutil.rmtree(material, ignore_errors=True)
    state.close()
EOF — confirm the refusal payloads are the documented ones
- run: ['python3', '-c', "import importlib.util,sys,json,tempfile,shutil\nfrom pathlib import Path\nsys.path.insert(0,'src')\nspec=importlib.util.spec_from_file_location('drv','tests/e2e/run_daemon_api_e2e.py')\ndrv=importlib.util.module_from_spec(spec);sys.modules['drv']=drv;spec.loader.exec_module(drv)\nstate=drv.ScenarioState('probe')\nmaterial=Path(tempfile.mkdtemp(prefix='f-probe-'))\ntry:\n    drv.daemon_config.set_value(state.home,'daemon.network_access','true')\n    state.start_daemon(paused=True)\n    project=state.add_project('demo','A small local tool.')\n    address,port,cred=state.client.establish()\n    cert,key=drv._tls_material(material)\n    created=drv._client_operation(state.home,['token','create','laptop','--json'])\n    secret=(created.get('payload') or {}).get('secret')\n    print('create:',created['code'],bool(secret))\n    proxy=drv.TlsTerminatingProxy((address,port),cert,key);proxy.start()\n    ok=drv.RemoteContractClient(proxy.address,proxy.port,secret,state.home,cert).call('projects')\n    print('served before:',ok.ok,ok.payload.get('kind'))\n    rev=drv._client_operation(state.home,['token','revoke','laptop','--json'])\n    print('revoke:',rev['code'],(rev.get('payload') or {}).get('ok'))\n    req={'params':{'text':'hi','project':project['id'],'actor':'owner'},'request_id':'x1'}\n    print('revoked:',drv._protected_operation(proxy.address,proxy.port,cert,'say',req,token=secret))\n    print('missing:',drv._protected_operation(proxy.address,proxy.port,cert,'say',req))\n    print('plaintext:',drv._plain_operation(address,port,'say',req,token=secret,headers={'X-Forwarded-For':drv.REMOTE_ORIGIN}))\n    print('tls to daemon:',drv._daemon_tls_handshake(address,port))\n    print('proxy:',proxy.records['handshakes'],proxy.records['tls_versions'])\n    proxy.stop()\nfinally:\n    shutil.rmtree(material,ignore_errors=True)\n    state.close()\n"] — inspect the real refusal payloads and TLS observations
- edit_file: tests/e2e/run_daemon_api_e2e.py — temporarily print the observed evidence to inspect the real values
- run: ['env', 'PYTHONPATH=src', 'FORGEL_MODEL_MODE=script', 'FORGEL_E2E_SCENARIOS=http_access_refusals', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — inspect the real refusal observations
- edit_file: tests/e2e/run_daemon_api_e2e.py — remove the temporary evidence print
- edit_file: tests/e2e/run_daemon_api_e2e.py — temporarily inspect the remote scenario evidence
- run: ['env', 'PYTHONPATH=src', 'FORGEL_MODEL_MODE=script', 'FORGEL_E2E_SCENARIOS=http_remote_token_access', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — inspect the remote scenario evidence
- edit_file: tests/e2e/run_daemon_api_e2e.py — temporarily include the traceback to locate the TLS failure
- run: ['env', 'PYTHONPATH=src', 'FORGEL_MODEL_MODE=script', 'FORGEL_E2E_SCENARIOS=http_remote_token_access', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — reproduce the TLS failure with a traceback
- edit_file: tests/e2e/run_daemon_api_e2e.py — report the failing protected-channel peer while diagnosing
- run: ['env', 'PYTHONPATH=src', 'FORGEL_MODEL_MODE=script', 'FORGEL_E2E_SCENARIOS=http_remote_token_access', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — see which peer answers the protected channel in plaintext
- edit_file: tests/e2e/run_daemon_api_e2e.py — trace protected-channel connections and failures
- edit_file: tests/e2e/run_daemon_api_e2e.py — trace the proxy's accepted TLS channels
- run: ['env', 'PYTHONPATH=src', 'FORGEL_MODEL_MODE=script', 'FORGEL_E2E_SCENARIOS=http_remote_token_access', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — trace both sides of the protected channel
- run: ['env', 'PYTHONPATH=src', 'FORGEL_MODEL_MODE=script', 'FORGEL_E2E_SCENARIOS=http_remote_token_access', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — run again to observe the intermittent protected-channel failure
- edit_file: tests/e2e/run_daemon_api_e2e.py — trace the proxy handshake failures
- run: ['env', 'PYTHONPATH=src', 'FORGEL_MODEL_MODE=script', 'FORGEL_E2E_SCENARIOS=http_remote_token_access', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — catch the intermittent protected-channel handshake failure
- edit_file: tests/e2e/run_daemon_api_e2e.py — trace every accepted proxy connection
- run: ['env', 'PYTHONPATH=src', 'FORGEL_MODEL_MODE=script', 'FORGEL_E2E_SCENARIOS=http_remote_token_access', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — record accepted connections to catch the intermittent failure
- run: ['env', 'PYTHONPATH=src', 'FORGEL_MODEL_MODE=script', 'FORGEL_E2E_SCENARIOS=http_remote_token_access', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — repeat to catch the intermittent protected-channel failure with accept traces
- search_files: class HttpReply @ src/forgel/daemon_http.py
- read_file: src/forgel/daemon_http.py
- read_file: src/forgel/daemon_http.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- edit_file: tests/e2e/run_daemon_api_e2e.py — let a response stream stop safely before its connection is closed
- edit_file: tests/e2e/run_daemon_api_e2e.py — stop a response reader from blocking forever when it is told to stop
- read_file: tests/e2e/run_daemon_api_e2e.py
- edit_file: tests/e2e/run_daemon_api_e2e.py — track a stop request so the reader ends before the socket is closed
- edit_file: tests/e2e/run_daemon_api_e2e.py — share the stop flag with the response stream of an operation
- edit_file: tests/e2e/run_daemon_api_e2e.py — let the reader notice a stop request promptly
- edit_file: tests/e2e/run_daemon_api_e2e.py — end the reader before closing the connection it reads
- run: ['python3', '-c', "import pathlib\np=pathlib.Path('tests/e2e/run_daemon_api_e2e.py')\ns=p.read_text()\nlines=[l for l in s.splitlines(True) if 'PROBE' not in l]\np.write_text(''.join(lines))"] — strip the temporary diagnostic lines
- search_files: PROBE @ tests/e2e/run_daemon_api_e2e.py
- edit_file: tests/e2e/run_daemon_api_e2e.py — remove the accept diagnostic
- edit_file: tests/e2e/run_daemon_api_e2e.py — remove the handshake failure diagnostic
- edit_file: tests/e2e/run_daemon_api_e2e.py — remove the handshake success diagnostic
- edit_file: tests/e2e/run_daemon_api_e2e.py — remove the protected-channel connection diagnostic
- edit_file: tests/e2e/run_daemon_api_e2e.py — remove the temporary evidence print
- edit_file: tests/e2e/run_daemon_api_e2e.py — restore the original failure detail
- run: ['env', 'PYTHONPATH=src', 'FORGEL_MODEL_MODE=script', 'FORGEL_E2E_SCENARIOS=http_remote_token_access', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — verify the safe close removes the intermittent TLS failure
- run: ['env', 'PYTHONPATH=src', 'FORGEL_MODEL_MODE=script', 'FORGEL_E2E_SCENARIOS=http_remote_token_access', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — repeat for stability
- run: ['env', 'PYTHONPATH=src', 'FORGEL_MODEL_MODE=script', 'FORGEL_E2E_SCENARIOS=http_remote_token_access', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — third stability run of the remote token scenario
- read_file: tests/test_daemon_api_e2e.py
- edit_file: tests/test_daemon_api_e2e.py — add unit tests judging the new HTTP access facts and their declaration
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_daemon_api_e2e'] — run the daemon API e2e unit tests
- run: ['env', 'PYTHONPATH=src', 'FORGEL_MODEL_MODE=script', 'FORGEL_E2E_SCENARIOS=http_local_access,http_remote_token_access,http_access_refusals,remote_target_validation', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — run all four new scenarios together to check order-independence and reset share
- search_files: daemon|endpoint_rule|progress_reaches_watchdog @ tests/e2e/README.md
- read_file: tests/e2e/README.md
- edit_file: tests/e2e/README.md — describe the four new scenarios in the e2e documentation
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_e2e_policy', 'tests.test_e2e'] — check the e2e policy and declaration tests still hold
- search_files: _error_payload|_secret_in_tree|_file_text|_processes_for|_json_body|_error_message|_refusal_summary @ tests/e2e/run_daemon_api_e2e.py
- read_file: tests/e2e/run_daemon_api_e2e.py
- edit_file: tests/e2e/run_daemon_api_e2e.py — drop an unused helper
- search_files: PROBE @ tests/e2e/run_daemon_api_e2e.py
- run: ['env', 'PYTHONPATH=src', 'FORGEL_MODEL_MODE=script', 'FORGEL_E2E_SCENARIOS=http_local_access,http_remote_token_access,http_access_refusals,remote_target_validation', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — re-run the four new scenarios after the final cleanup
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_daemon_api_e2e'] — final run of the changed unit test module
- run: ['env', 'PYTHONPATH=src', 'FORGEL_MODEL_MODE=script', 'FORGEL_E2E_SCENARIOS=live_delivery,interrupt_in_flight', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — confirm the shared HTTP client change keeps existing scenarios green
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api_e2e', '-q'] — check the test module runs without an explicit PYTHONPATH
