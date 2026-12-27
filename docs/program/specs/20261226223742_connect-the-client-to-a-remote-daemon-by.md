# Task Spec: Connect the client to a remote daemon by explicit address and access token

## Document Information

| Field | Value |
|-------|-------|
| Feature | Connect the client to a remote daemon by explicit address and access token |
| Project | — |
| Task | `20261226223742_connect-the-client-to-a-remote-daemon-by` |
| Plan | `20261226213635_forgel-code-in-its-existing-repository-c` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-26T22:37:42+00:00 |
| Source | Plan `20261226213635_forgel-code-in-its-existing-repository-c` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Forgel Code can only reach the daemon of the machine it runs on. Now that its client operations are performed over the daemon API, the owner must also be able to point it at a daemon on another machine by an explicit protected address and an access token, with the same visible behaviour on that daemon, without losing the configuration-free same-machine start and without ever starting a local daemon for a remote target.

**Outcome:** Forgel Code accepts an explicit protected remote address and an access token; with both supplied, every client operation — messages, streamed replies, agent questions and answers, interruption, project handling, slash commands with suggestions and the terminal interface — is performed against that daemon and shown as on the same-machine run. With neither supplied, the client still reaches the daemon of the current machine with nothing configured by the owner and still starts it when none is running. Incomplete or unusable remote settings are refused before any connection, any operation and any local action; a remote target never starts, stops or queries a local daemon and never falls back to the same-machine daemon. Every remote refusal or failure — refused or revoked token, unverifiable daemon identity, unprotected channel or disabled remote access, unreachable daemon, incompatible interface version — reaches the owner as a clear statement that never contains the access token. The startup identity block still shows the logo, the engine version taken from the engine's own version report and the client version; the client's direct reliance on the engine stays limited to the local daemon's life cycle (starting a local daemon when none is running, stopping it and reporting its state) and the engine's own version report, and nothing else.

## Product Intent

Forgel is an autonomous software studio whose clients talk to a daemon through one documented API; Forgel Code is its real interactive terminal client. The owner works with the daemon not only on the same machine but also from another machine, over an explicit protected channel with an access token, while same-machine access stays automatic and configuration-free. The product boundary is that the engine remains the engine's own interface, relied on by the client only for the local daemon's life cycle and the engine's version report, while all client operations go through the daemon API.

## User Experience

The owner starts Forgel Code, or runs a one-shot command, with a protected address of a remote daemon and an access token; the client connects there, opens the same terminal interface with the same identity block and performs the same operations, showing the same replies, questions, diffs, live progress and task views as against a local daemon. If the owner supplies only one of the two settings, or gives an unusable address or token, the client says plainly what is missing or wrong and does nothing else — it contacts no daemon and starts nothing locally. If the remote daemon refuses the token, cannot be verified over the protected channel, is reachable only over an unprotected channel, does not answer or speaks an incompatible version of its interface, the owner reads a clear statement of that cause and no work is done. With nothing supplied the client opens against the local daemon exactly as before, with no configuration, starting the daemon when it is not running.

## Roadmap

—

## Goals

- Let the owner direct Forgel Code at a daemon on another machine by an explicit protected address and access token, with every client operation performed there and shown as on the same-machine run.
- Keep the same-machine start free of any configuration, with automatic local access and the local daemon start unchanged.
- Refuse incomplete or unusable remote settings — missing address, missing token, empty value, unprotected address, unusable token — before any connection, any operation and any local action, and never start a local daemon for a remote target.
- State every remote refusal and failure clearly to the owner — refused or revoked token, unverified daemon identity, unprotected channel or disabled remote access, unreachable daemon, incompatible interface version — while keeping the access token out of everything the client shows.
- Keep the startup identity block showing the logo, the engine version from the engine's own version report and the client version, and keep the client's direct reliance on the engine to the local daemon's life cycle and the engine version report only.

## Non-Goals

- Issuing, viewing or revoking remote access tokens, or enabling network access on the daemon
- Terminating the protected channel or managing certificates for the owner
- Any change to the engine, to the daemon API or to the project's client library
- Shipping the client library with the installer, documenting the remote usage, and the real-terminal verification run — each belongs to another task of this release
- Message sending, reply streaming, agent questions and answers, interruption, project modes, slash-command suggestions and the terminal interface themselves, whose behaviour is kept
- New user interfaces or new client commands beyond supplying the remote target
- Changing the same-machine local credential mechanism or adding any configuration step to the same-machine start

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The engine stays for the local daemon's life cycle — starting a local daemon when none is running, stopping it and reporting its state — and for the engine's own version report, and nothing else uses the engine's own interface; every client operation goes through the daemon API. | Recorded owner answer q-24b0d1eda298 in the plan notes of this release ("Engine binary stays for life-cycle and version only") |
| — | Network access to the daemon exists only behind a protected channel the owner terminates in front of the daemon; a remote target is an explicit protected address plus an access token. | Recorded owner answer q-054640e167b9 in the plan notes of this release |
| — | Same-machine access is automatic with an auto-issued per-user local credential, so it needs no configuration by the owner. | Recorded owner answer q-136e7a969092 in the plan notes of this release |
| — | The daemon's own life cycle (start, stop, status) stays a direct operation of the engine; all client operations work through the daemon API. | D-138 and D-112 in the user decision log |
| — | The machine-readable parameterised engine commands are no longer the client's entry point: client operations go through the daemon API, and the engine keeps the daemon's life-cycle operations. | D-127 and D-118 in the user decision log |
| — | On start the client shows a logo together with the engine version and the Forgel Code version. | D-034 and D-030 in the user decision log |
| — | Forgel Code lives in its own repository as a thin client that imports nothing from the engine. | D-119 and D-128 in the user decision log |
| — | End-to-end scenarios have deterministic verifiable outcomes, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | D-142 in the user decision log (this task adds no end-to-end scenario) |

## Functional Requirements

- **FR-1**: With no remote address and no access token supplied, both the interactive session and the one-shot commands reach the daemon of the current machine for the current operating-system user with nothing configured by the owner, and a local daemon is started when none is running, exactly as before this change.
- **FR-2**: The owner supplies a remote target when starting the client — a protected address naming a host with an optional port and carrying no path, query or credentials, plus an access token — and both the interactive session and the one-shot commands honour these settings; where the same setting is supplied in more than one way, the value given directly when starting the client is the one used.
- **FR-3**: With both settings supplied, every client operation — a message, a streamed reply, an agent question with its answer (single choice, multiple choice or typed text), request interruption, project handling, a slash command and the terminal interface itself — is performed against the daemon at that address and shown as on the same-machine run; no local daemon is started, stopped or queried for that run, and the client never falls back to the same-machine daemon when the remote daemon does not answer or refuses access.
- **FR-4**: When only one of the address and the token is supplied, or either is empty, the client refuses the target before any connection attempt, any operation and any local action, with a statement naming which of the two is missing; an address that is not a protected host address, or a token that cannot be used as an access token, is refused the same way with a statement naming what is wrong with it; after such a refusal the client performs no operation and never falls back to the same-machine daemon.
- **FR-5**: On a remote target the compatibility of the connection is decided by the interface version the daemon reports; an incompatible version reaches the owner as a clear statement that the daemon's interface version is incompatible with this client, and no operation is performed against that daemon; the version of a locally installed engine never decides whether the remote target is used.
- **FR-6**: On a remote target a missing, older or unreadable locally installed engine blocks neither the session nor any operation and produces no engine-version refusal; the startup identity block still shows the logo, the client version and the engine version, where that engine version is the one the engine's own version report names when it can be read and is stated as unavailable otherwise.
- **FR-7**: The client's direct reliance on the engine stays limited to the local daemon's life cycle — starting a local daemon when none is running, stopping it and reporting its state — and the engine's own version report, and nothing else; with a remote target supplied the local daemon's life cycle is not exercised at all, and the engine's version report for the startup identity is the only direct use of the engine.
- **FR-8**: When the remote daemon refuses the access token — unknown, wrong or revoked — the owner receives a clear statement that access was refused, carrying the daemon's own reason, and no operation is performed.
- **FR-9**: When the remote daemon's identity cannot be verified over the protected channel, the owner receives a clear statement that the daemon was not verified and that the access token was not sent, and no operation is performed.
- **FR-10**: An address that is not a protected address is refused before any connection with a statement naming that the address is not protected; a refusal reported by the remote daemon for an unprotected channel, or for remote access being disabled, reaches the owner as a clear statement naming that cause; in each case no operation is performed.
- **FR-11**: When no daemon answers at the supplied address, or does not answer within the bounded connection attempt, the owner receives a clear statement that the daemon at that address did not answer and that no local daemon is started for a remote target, and no operation is performed.
- **FR-12**: The access token never appears in what the client shows, in any failure statement, in any report of the client's settings or in anything the client records; a refusal that quotes the token reaches the owner with the token removed.
- **FR-13**: Every remote refusal and failure is stated in the same terms in the interactive session and in the one-shot commands: a one-shot command completes unsuccessfully with the statement, the interactive session states the failure, performs no operation, stays open and states it again on a later request, and successful output keeps the shape it has today.

## User Stories

- As the owner, I want to point Forgel Code at a daemon on another machine by its protected address and an access token, so that I can work with my project from another computer with the same terminal experience.
- As the owner, I want a same-machine start to keep working with nothing configured and to start the local daemon when it is not running, so that automatic local access is not lost when the remote option is added.
- As the owner, I want a missing setting, an unusable address or token, or a refusal from the remote daemon to tell me plainly what happened and what to fix, so that I do not have to read logs or guess.
- As the owner, I want my access token never to appear on screen or in any record of the client, so that it cannot leak.

## Acceptance Criteria

- **AC-1**: With no remote address and no access token supplied, the interactive session and a one-shot command connect to the daemon of the current machine with nothing configured by the owner and start a local daemon when none is running, with results unchanged from before this change.
- **AC-2**: A protected remote address and an access token supplied when starting the client direct the client to the daemon at that address, for both the interactive session and the one-shot commands, with the value given directly at start taking precedence when a different value is supplied in another way.
- **AC-3**: On a remote target, sending a message, receiving a streamed reply, answering an agent question, interrupting a request, reading projects and tasks and running a slash command all act on the remote daemon and are shown as on the same-machine run; no local daemon is started, stopped or queried and no request falls back to the same-machine daemon.
- **AC-4**: Supplying only the address, only the token, an empty value, an address that is not a protected host address or an unusable token fails with a statement naming what is missing or wrong, before any connection, any operation and any local action; a one-shot command completes unsuccessfully and a session performs no operation.
- **AC-5**: An incompatible interface version reported by the remote daemon is stated to the owner as a version incompatibility and no operation is performed, while the version of a locally installed engine never decides whether the remote target is used.
- **AC-6**: On a remote target a missing, older or unreadable local engine neither blocks the session nor any operation, and the startup identity block shows the client version together with the engine version read from the engine's own version report when it is readable, stating the engine version as unavailable otherwise.
- **AC-7**: With a remote target set, no daemon life-cycle action runs on the local machine and no client operation is carried out through the engine's own interface; the engine's version report for the startup identity is the only direct use of the engine.
- **AC-8**: A refusal of the access token by the remote daemon reaches the owner as a clear statement that access was refused, with the daemon's own reason, and no operation is performed.
- **AC-9**: A remote daemon whose identity cannot be verified reaches the owner as a clear statement that the daemon was not verified and the token was not sent, and no operation is performed.
- **AC-10**: An unprotected address is refused before any connection, and a daemon refusal for an unprotected channel or for disabled remote access is stated with that cause; in both cases no operation is performed.
- **AC-11**: An unreachable or silent remote daemon reaches the owner as a clear statement that the daemon at that address did not answer and that no local daemon is started; no operation is performed and no local daemon runs afterwards.
- **AC-12**: No output of the client — session text, failure statements, settings reports or records — contains the access token, including when a refusal quotes it.
- **AC-13**: Every remote failure is stated in the same terms in the interactive session and in the one-shot commands: the one-shot command completes unsuccessfully with the statement, the session stays open, performs no operation and repeats the statement on a later request, and successful output keeps its current shape.

## Work Packages

### 1. Choosing the daemon target
- With no remote address and no access token supplied, both the interactive session and the one-shot commands reach the daemon of the current machine for the current operating-system user with nothing configured by the owner, and a local daemon is started when none is running, exactly as before this change.
- The owner supplies a remote target when starting the client — a protected address naming a host with an optional port and carrying no path, query or credentials, plus an access token — and both the interactive session and the one-shot commands honour these settings; where the same setting is supplied in more than one way, the value given directly when starting the client is the one used.
- With both settings supplied, every client operation — a message, a streamed reply, an agent question with its answer (single choice, multiple choice or typed text), request interruption, project handling, a slash command and the terminal interface itself — is performed against the daemon at that address and shown as on the same-machine run; no local daemon is started, stopped or queried for that run, and the client never falls back to the same-machine daemon when the remote daemon does not answer or refuses access.
- When only one of the address and the token is supplied, or either is empty, the client refuses the target before any connection attempt, any operation and any local action, with a statement naming which of the two is missing; an address that is not a protected host address, or a token that cannot be used as an access token, is refused the same way with a statement naming what is wrong with it; after such a refusal the client performs no operation and never falls back to the same-machine daemon.
- With no remote address and no access token supplied, the interactive session and a one-shot command connect to the daemon of the current machine with nothing configured by the owner and start a local daemon when none is running, with results unchanged from before this change.
- A protected remote address and an access token supplied when starting the client direct the client to the daemon at that address, for both the interactive session and the one-shot commands, with the value given directly at start taking precedence when a different value is supplied in another way.
- On a remote target, sending a message, receiving a streamed reply, answering an agent question, interrupting a request, reading projects and tasks and running a slash command all act on the remote daemon and are shown as on the same-machine run; no local daemon is started, stopped or queried and no request falls back to the same-machine daemon.
- Supplying only the address, only the token, an empty value, an address that is not a protected host address or an unusable token fails with a statement naming what is missing or wrong, before any connection, any operation and any local action; a one-shot command completes unsuccessfully and a session performs no operation.

### 2. Working against a remote daemon
- On a remote target the compatibility of the connection is decided by the interface version the daemon reports; an incompatible version reaches the owner as a clear statement that the daemon's interface version is incompatible with this client, and no operation is performed against that daemon; the version of a locally installed engine never decides whether the remote target is used.
- On a remote target a missing, older or unreadable locally installed engine blocks neither the session nor any operation and produces no engine-version refusal; the startup identity block still shows the logo, the client version and the engine version, where that engine version is the one the engine's own version report names when it can be read and is stated as unavailable otherwise.
- The client's direct reliance on the engine stays limited to the local daemon's life cycle — starting a local daemon when none is running, stopping it and reporting its state — and the engine's own version report, and nothing else; with a remote target supplied the local daemon's life cycle is not exercised at all, and the engine's version report for the startup identity is the only direct use of the engine.
- An incompatible interface version reported by the remote daemon is stated to the owner as a version incompatibility and no operation is performed, while the version of a locally installed engine never decides whether the remote target is used.
- On a remote target a missing, older or unreadable local engine neither blocks the session nor any operation, and the startup identity block shows the client version together with the engine version read from the engine's own version report when it is readable, stating the engine version as unavailable otherwise.
- With a remote target set, no daemon life-cycle action runs on the local machine and no client operation is carried out through the engine's own interface; the engine's version report for the startup identity is the only direct use of the engine.

### 3. Remote refusals and failures stated to the owner
- When the remote daemon refuses the access token — unknown, wrong or revoked — the owner receives a clear statement that access was refused, carrying the daemon's own reason, and no operation is performed.
- When the remote daemon's identity cannot be verified over the protected channel, the owner receives a clear statement that the daemon was not verified and that the access token was not sent, and no operation is performed.
- An address that is not a protected address is refused before any connection with a statement naming that the address is not protected; a refusal reported by the remote daemon for an unprotected channel, or for remote access being disabled, reaches the owner as a clear statement naming that cause; in each case no operation is performed.
- When no daemon answers at the supplied address, or does not answer within the bounded connection attempt, the owner receives a clear statement that the daemon at that address did not answer and that no local daemon is started for a remote target, and no operation is performed.
- A refusal of the access token by the remote daemon reaches the owner as a clear statement that access was refused, with the daemon's own reason, and no operation is performed.
- A remote daemon whose identity cannot be verified reaches the owner as a clear statement that the daemon was not verified and the token was not sent, and no operation is performed.
- An unprotected address is refused before any connection, and a daemon refusal for an unprotected channel or for disabled remote access is stated with that cause; in both cases no operation is performed.
- An unreachable or silent remote daemon reaches the owner as a clear statement that the daemon at that address did not answer and that no local daemon is started; no operation is performed and no local daemon runs afterwards.

### 4. Token secrecy and one reporting on every surface
- The access token never appears in what the client shows, in any failure statement, in any report of the client's settings or in anything the client records; a refusal that quotes the token reaches the owner with the token removed.
- Every remote refusal and failure is stated in the same terms in the interactive session and in the one-shot commands: a one-shot command completes unsuccessfully with the statement, the interactive session states the failure, performs no operation, stays open and states it again on a later request, and successful output keeps the shape it has today.
- No output of the client — session text, failure statements, settings reports or records — contains the access token, including when a refusal quotes it.
- Every remote failure is stated in the same terms in the interactive session and in the one-shot commands: the one-shot command completes unsuccessfully with the statement, the session stays open, performs no operation and repeats the statement on a later request, and successful output keeps its current shape.

## End-to-end Scope

—

## Scope Boundaries

- Explicit remote settings supplied when starting the client — a protected address of a daemon on another machine and an access token — honoured by the interactive session and by the one-shot commands
- Validating the remote settings and refusing incomplete or unusable ones before any connection, any operation and any local action
- Performing every client operation against the remote daemon through the daemon API, with the visible behaviour of the same-machine run
- Deciding connection compatibility on a remote target from the interface version the daemon reports
- Clear owner-facing statements for a refused or revoked token, an unverifiable daemon identity, an unprotected channel or disabled remote access, an unreachable daemon and an incompatible interface version
- Keeping the access token out of every output, failure statement, settings report and record of the client
- Keeping the same-machine start configuration-free and unchanged, and never starting, stopping or querying a local daemon for a remote target
- Keeping the startup identity block showing the logo, the engine version from the engine's own version report and the client version
- Issuing, viewing or revoking remote access tokens, or enabling network access on the daemon
- Terminating the protected channel or managing certificates for the owner
- Any change to the engine, to the daemon API or to the project's client library
- Shipping the client library with the installer, documenting the remote usage, and the real-terminal verification run — each belongs to another task of this release
- Message sending, reply streaming, agent questions and answers, interruption, project modes, slash-command suggestions and the terminal interface themselves, whose behaviour is kept
- New user interfaces or new client commands beyond supplying the remote target
- Changing the same-machine local credential mechanism or adding any configuration step to the same-machine start

## Risks

- Supplying the access token when starting the client may expose it to other users of the same machine; the token must also be supplyable in a way that does not appear to other users, and any echo of the token in a statement, a settings report or a record is a security defect.
- With a remote target and a locally installed engine of a different version, the startup identity block shows the locally reported engine version while operations run on the remote daemon; compatibility must therefore be stated from the reported interface version, and the engine version must read as unavailable when it cannot be read.
- If the remote option demands any setting on the same-machine start, the owner's automatic local access is lost — a regression the existing same-machine coverage must catch.
- Treating every remote failure as one generic error would hide the difference between a refused or revoked token, an unverifiable daemon identity, an unprotected channel or disabled remote access and an unreachable daemon, each needing a different action from the owner.
- The engine boundary can drift again: a remote run that starts, stops or queries a local daemon contradicts the recorded owner answer, and this task must stay consistent with the other tasks of this release.
- A daemon that accepts a connection and never answers must be reported as unavailable within the bounded connection attempt instead of hanging the session.
- The real-terminal proof of the remote experience and the documentation of the remote usage belong to other tasks of this release; this task alone cannot declare the remote user experience verified in a real terminal.

## Open Questions

- None.

## Assumptions

- The client performs its operations through the project's client library over the daemon API introduced earlier in this release; that library is part of this product and already distinguishes automatic same-machine access, remote access by explicit address and token, the kinds of connection failure and the interface-version check, and this task surfaces them to the owner in the client's own statements.
- The remote address and access token are supplied when starting the client, following the pattern of the client's existing explicit engine-location setting; the exact names and the way the value is supplied are a reversible implementation detail.
- The daemon API reports the version of its interface and the identity of the daemon instance but not the engine version, so the engine version in the startup identity block still comes from the engine's own version report on the local machine and a remote target obtains no engine version from the remote daemon; this follows the recorded owner answer that the engine stays for the local daemon's life cycle and the engine's version report.
- Issuing, viewing and revoking remote access tokens and enabling network access on the daemon belong to the engine side already delivered; the client only accepts a token the owner supplies and never administers tokens.
- The interactive session keeps its existing behaviour of stating a startup failure and staying open, and the one-shot commands keep their existing failure reporting with an unsuccessful completion status.
- The real-terminal proof of the remote path is produced by the release's terminal verification and is not part of this task.

## Related Documents

- docs/engine-contract.md
- README.md
- CHANGELOG.md
- releases/0.13.0/plan.md
- releases/0.13.0/release.md

## Revision History

- 1.0.0 — initial specification: explicit remote address and access token for Forgel Code, validation and refusal before any local action, remote operations over the daemon API, compatibility decided from the daemon's interface version on a remote target, clear owner-facing statements for remote refusals and failures, token secrecy, unchanged configuration-free same-machine start, and the engine boundary limited to the local daemon's life cycle and the engine version report.
- 1.1.0 — requirements and acceptance grouped into four cohesive work packages with integer indices, and every implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — every work package given its title, and the remaining implementation wording (protocol naming, logo lettering, the way a setting is supplied) replaced by observable behaviour.
