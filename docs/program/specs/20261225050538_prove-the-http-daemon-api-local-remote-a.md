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
