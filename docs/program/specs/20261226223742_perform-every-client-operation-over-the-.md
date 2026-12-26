# Task Spec: Perform every client operation over the daemon HTTP API through the SDK

## Document Information

| Field | Value |
|-------|-------|
| Feature | Perform every client operation over the daemon HTTP API through the SDK |
| Project | — |
| Task | `20261226223742_perform-every-client-operation-over-the-` |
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

Forgel Code still obtains every result by running the engine's own interface as a separate process and reading the text it prints. That interface belongs to the engine, while the daemon that owns every operation publishes its own documented API and the project ships a client library over it. The client therefore depends on an interface that is not its own and bypasses the daemon that actually carries out every operation.

**Outcome:** The installed Forgel Code client performs every client operation — the state of the work, the task list and one task's detail, accepting a task, sending it back for rework, retrying it, decomposing a goal, pausing and resuming work, the project list, choosing the active project, the short session history, resolving which project a folder belongs to, and the commands the owner enters after a slash — through the daemon's published API by means of the project's client library, and the text the owner types starts its request in the daemon the same way, producing the results and the clear structured failures the owner saw before. The engine's own interface serves the client only for the local daemon's life cycle — starting a local daemon when none is running, stopping it and reporting its state, as the client's own installation and update flow uses — and for the engine's own version report, and for nothing else. A same-machine caller still configures nothing and performs no separate start step, an unavailable daemon still fails clearly, the client declares the client library for the daemon API as its one new runtime requirement and contains no engine code, and the client's verification proves the same behaviours against the daemon channel instead of a simulated engine interface, without losing coverage.

## Product Intent

Forgel Code is the real interactive terminal client of the Forgel daemon and stays a thin client (D-002, D-012, D-119, D-128). The recorded product decisions require it to be rewritten onto the daemon API and its client library instead of calling the engine's interface directly and parsing what it prints, keeping its current behaviour, while the engine's interface remains the engine's own and keeps the daemon's life-cycle operations (D-114, D-125, D-138, D-139).

## User Experience

The owner opens Forgel Code and works with the daemon exactly as before: messages and replies, the work section, project selection from the folder or by command, the task list and a task's detail, accepting a task or sending it back, planning, pausing and resuming, the project list, the short session history and the slash commands with their suggestions. Nothing in that experience changes, and the failures the owner already knows — a task that is not there, an operation the daemon does not offer for the requested action, invalid arguments, a daemon that is not answering, an engine older than the supported minimum — read as clearly as before. On the owner's own machine nothing is configured and no daemon is started by hand: when none is running, the client brings one up through the engine's life-cycle operation. The engine's interface is visible to the owner only there and in the version shown at startup.

## Roadmap

—

## Goals

- Every client operation reaches the daemon through its published API by means of the project's client library, with the same results the owner saw before.
- The owner's typed text starts its request in the daemon, without the client using the engine's interface to carry it.
- The engine's interface serves only the local daemon's life cycle (starting a local daemon when none is running, stopping it and reporting its state) and the engine's own version report, and nothing else.
- A same-machine caller needs no configuration and no separate start step, and an unavailable daemon still fails clearly.
- The clear structured failures the owner knew survive the move.
- The client declares the client library for the daemon API as its one new runtime requirement and contains no engine code.
- The client's verification proves the same behaviours against the daemon channel without losing coverage.

## Non-Goals

- Connecting the client to a daemon on another machine by an explicit address and access token, and the protocol-version compatibility rule for a remote target.
- The installer shipping the client library, and the isolation of the installed engine and client dependency environment.
- Writing the documentation that describes the client's new channel.
- Any change to the daemon's API, to its published contract, or to the engine repository.
- Creating a new repository, or changing any repository other than the client repository.
- Keeping the engine interface as a fallback or alternative channel for any client operation.
- New client features beyond the behaviour the owner already has.
- The engine's own interface itself: it stays untouched and keeps the daemon's life-cycle operations.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The engine binary stays for the local daemon's life cycle and the engine's own version report, and nothing else: the client may run the engine's direct life-cycle command for the local daemon's life cycle (starting a local daemon when none is running, stopping it and reporting its state) and read the engine's version report for the startup block, while every client operation goes through the client library over the daemon API. | Recorded owner answer to planning question q-24b0d1eda298 — chosen option: "Engine binary stays for life-cycle and version only" (cited in this release's plan notes). |
| — | A daemon on the same machine is reachable over the loopback interface with an automatically issued per-user local credential, so same-machine access needs no configuration from the owner. | Recorded owner answer to planning question q-136e7a969092, cited in this release's plan notes. |
| — | Network access to a daemon is allowed only behind a TLS-terminating reverse proxy: a target on another machine is an explicit protected address plus an access token. | Recorded owner answer to planning question q-054640e167b9, cited in this release's plan notes (bounds the out-of-scope remote target). |
| — | Forgel Code is rewritten on the client library for the daemon API instead of calling the engine interface directly and parsing its output, keeping its current behaviour (messages, reply streaming, questions and answers, interruption, project handling and all other client capabilities); it stays in its existing repository. | User decisions D-114, D-125. |
| — | The machine-readable parameterised commands are no longer the client's entry point: client operations go through the daemon API, and the engine's interface keeps the daemon's life-cycle operations. | User decisions D-118, D-127, D-139. |
| — | The daemon's own life cycle (start, stop, status) stays a direct operation of the engine's interface; all client operations work through the daemon API. | User decisions D-112, D-138. |
| — | Forgel Code is a thin UI client that does not call the model, read project files or run checks, imports nothing from the engine, and lives in its own public repository in the same organisation as the engine. | User decisions D-002, D-004, D-012, D-119, D-128. |
| — | Exactly two project modes: an explicit project (by command or from the folder) where only its messages are shown and everything is attributed to it, or no project where every daemon message is shown unfiltered; inheriting the project from the engine's current project is removed. | User decisions D-047, D-048, D-052. |
| — | The engine and client installers install all dependencies into a separate isolated environment they create and switch every installed executable and launcher to it, so the client's runtime requirements are satisfied by the installation without manual steps. | User decision D-105 (the installer work belongs to a sibling task of this release). |
| — | Automated checks that read documentation text are forbidden; documentation correctness is established by review of the text. | User decisions D-123, D-143. |
| — | End-to-end rules are binding on plans, specifications, acceptance criteria, implementation, QA, review and release audit: every scenario has a deterministic verifiable outcome and state is fully reset between scenarios or groups with a proportionate reset cost. | User decisions D-122, D-142. |

## Functional Requirements

- **FR-1**: R1 — Every client operation — the state of the work, the task list, one task's detail, accepting a task, sending a task back for rework with remarks, retrying a task, decomposing a goal, pausing and resuming work, the project list, choosing the active project, the short session history, resolving which project a folder belongs to, and the commands the owner enters after a slash — is carried out by the daemon through its published API by means of the project's client library, in both the scripted use and the interactive session, and yields the results the owner saw before.
- **FR-2**: R2 — Each of those operations fails the way the owner saw before, as a clear structured failure rather than an unreadable answer or a silent stop: a task that is not in the daemon's list, an operation the daemon does not offer for the requested action, invalid arguments, a daemon that is not answering, and an engine older than the supported minimum. Each failure names what failed and the next action.
- **FR-3**: R3 — The scripted use keeps its output contract: human-readable text by default, and on request exactly one structured report per use naming the requested operation, the active project, whether it succeeded and, on failure, the reason, with a failing outcome signalled as a failure rather than as a success.
- **FR-4**: R4 — The text the owner types is handed to the daemon and starts the request there, and the client takes the outcome of that request from the daemon; for that message the client neither runs the engine's interface nor reads text the engine prints.
- **FR-5**: R5 — The owner-visible behaviour of the client stays as it is: the terminal interface with its regions, the two project modes (an explicit project, chosen by command or from the folder, shows only its own work and attributes unattributed work to it; with no project the daemon's messages are shown unfiltered), slash commands with their suggestion list, and the replies the owner sees.
- **FR-6**: R6 — The engine's interface is used by the client only for the local daemon's life cycle — starting a local daemon when none is running, stopping it and reporting its state, as the client's own installation and update flow uses — and for the engine's own version report; for nothing else, and no client operation obtains its result by reading text the engine prints.
- **FR-7**: R7 — A caller on the same machine needs no configuration and no separate start step: when no daemon answers, the client makes a local daemon available and continues; when no daemon answers and none can be made available, the client reports a clear structured failure promptly instead of waiting indefinitely.
- **FR-8**: R8 — For a run on the same machine the identity shown at startup carries the client version and the engine version taken from the engine's own version report, and an engine older than the minimum supported version is refused with the clear report as before. Compatibility of a protocol version with a daemon on another machine is not decided by this task.
- **FR-9**: R9 — The client declares the project's client library for the daemon API as its one new runtime requirement, adds no other third-party runtime requirement, and contains no engine code: it neither imports the engine nor reproduces the engine's behaviour.
- **FR-10**: R10 — The client's verification proves the same behaviours against the daemon channel as it proved before; no behaviour covered before loses its coverage, no existing check is removed, skipped or weakened, and no check proves a client behaviour by simulating the engine interface instead of the daemon.

## User Stories

- As the owner, I want every client action to reach the daemon over its published API so that the client stops depending on the engine's own interface.
- As a same-machine user, I want the client to find or bring up a local daemon without configuring anything or starting it myself, so that my first action just works.
- As the owner, I want the failures I already know — task not found, operation not offered, invalid arguments, daemon unavailable, engine too old — to stay as clear as they are, so nothing becomes harder to diagnose.
- As a maintainer, I want the engine's interface to stay the engine's own, so the client and the engine can change without breaking each other.

## Acceptance Criteria

- **AC-1**: AC1 — Each operation of R1 returns, through the daemon channel, the same result the owner saw before, in both the scripted use and the interactive session. Check: the client's own verification.
- **AC-2**: AC2 — Each failure of R2 is reported as a clear structured failure naming what failed and the next action, including a daemon that does not answer and an operation the daemon refuses. Check: the client's own verification; the wording is judged by review.
- **AC-3**: AC3 — On request the scripted use reports exactly one structured object per use, and a failure is signalled as a failure; without that request the output is human-readable text. Check: the client's own verification.
- **AC-4**: AC4 — The text the owner types reaches the daemon and starts the request there, with no use of the engine's interface to carry that message and no reading of text the engine prints for it, while a local daemon that is not running is still brought up as part of the life cycle. Check: the client's own verification.
- **AC-5**: AC5 — The terminal interface, the two project modes and the slash-command suggestions behave as before on the new channel. Check: the client's own verification; presentation details are judged by review.
- **AC-6**: AC6 — No client operation is carried out by using the engine's interface or by reading text it prints; the engine's interface is exercised only for the local daemon's life cycle and the engine's own version report. Check: the client's own verification, and review.
- **AC-7**: AC7 — With no daemon running, a same-machine operation makes a local daemon available and succeeds without configuration or a separate start step; with no daemon reachable and none makeable available, the client reports the failure promptly instead of hanging. Check: the client's own verification.
- **AC-8**: AC8 — On a same-machine run the identity shown at startup carries the client version and the engine version taken from the engine's own version report, and an engine below the supported minimum is refused with the clear report as before. Check: the client's own verification; the rendered identity is judged by review.
- **AC-9**: AC9 — The client's declared runtime requirements name the project's client library for the daemon API as the only new requirement and no other third-party package, and the client neither imports the engine nor reproduces its behaviour. Check: the client's own verification, and review.
- **AC-10**: AC10 — The client's verification suites pass and prove the same behaviours against the daemon channel, and review confirms that no behaviour previously covered lost its coverage and that no check was removed, skipped or weakened. Check: the client's own verification, and review.

## Work Packages

### 1. Client operations over the daemon channel
- R1 — Every client operation — the state of the work, the task list, one task's detail, accepting a task, sending a task back for rework with remarks, retrying a task, decomposing a goal, pausing and resuming work, the project list, choosing the active project, the short session history, resolving which project a folder belongs to, and the commands the owner enters after a slash — is carried out by the daemon through its published API by means of the project's client library, in both the scripted use and the interactive session, and yields the results the owner saw before.
- R2 — Each of those operations fails the way the owner saw before, as a clear structured failure rather than an unreadable answer or a silent stop: a task that is not in the daemon's list, an operation the daemon does not offer for the requested action, invalid arguments, a daemon that is not answering, and an engine older than the supported minimum. Each failure names what failed and the next action.
- R3 — The scripted use keeps its output contract: human-readable text by default, and on request exactly one structured report per use naming the requested operation, the active project, whether it succeeded and, on failure, the reason, with a failing outcome signalled as a failure rather than as a success.
- AC1 — Each operation of R1 returns, through the daemon channel, the same result the owner saw before, in both the scripted use and the interactive session. Check: the client's own verification.
- AC2 — Each failure of R2 is reported as a clear structured failure naming what failed and the next action, including a daemon that does not answer and an operation the daemon refuses. Check: the client's own verification; the wording is judged by review.
- AC3 — On request the scripted use reports exactly one structured object per use, and a failure is signalled as a failure; without that request the output is human-readable text. Check: the client's own verification.

### 2. The owner's message, the unchanged experience and the local daemon
- R4 — The text the owner types is handed to the daemon and starts the request there, and the client takes the outcome of that request from the daemon; for that message the client neither runs the engine's interface nor reads text the engine prints.
- R5 — The owner-visible behaviour of the client stays as it is: the terminal interface with its regions, the two project modes (an explicit project, chosen by command or from the folder, shows only its own work and attributes unattributed work to it; with no project the daemon's messages are shown unfiltered), slash commands with their suggestion list, and the replies the owner sees.
- R6 — The engine's interface is used by the client only for the local daemon's life cycle — starting a local daemon when none is running, stopping it and reporting its state, as the client's own installation and update flow uses — and for the engine's own version report; for nothing else, and no client operation obtains its result by reading text the engine prints.
- R7 — A caller on the same machine needs no configuration and no separate start step: when no daemon answers, the client makes a local daemon available and continues; when no daemon answers and none can be made available, the client reports a clear structured failure promptly instead of waiting indefinitely.
- AC4 — The text the owner types reaches the daemon and starts the request there, with no use of the engine's interface to carry that message and no reading of text the engine prints for it, while a local daemon that is not running is still brought up as part of the life cycle. Check: the client's own verification.
- AC5 — The terminal interface, the two project modes and the slash-command suggestions behave as before on the new channel. Check: the client's own verification; presentation details are judged by review.
- AC6 — No client operation is carried out by using the engine's interface or by reading text it prints; the engine's interface is exercised only for the local daemon's life cycle and the engine's own version report. Check: the client's own verification, and review.
- AC7 — With no daemon running, a same-machine operation makes a local daemon available and succeeds without configuration or a separate start step; with no daemon reachable and none makeable available, the client reports the failure promptly instead of hanging. Check: the client's own verification.

### 3. Startup identity, dependency boundary and proof on the new channel
- R8 — For a run on the same machine the identity shown at startup carries the client version and the engine version taken from the engine's own version report, and an engine older than the minimum supported version is refused with the clear report as before. Compatibility of a protocol version with a daemon on another machine is not decided by this task.
- R9 — The client declares the project's client library for the daemon API as its one new runtime requirement, adds no other third-party runtime requirement, and contains no engine code: it neither imports the engine nor reproduces the engine's behaviour.
- R10 — The client's verification proves the same behaviours against the daemon channel as it proved before; no behaviour covered before loses its coverage, no existing check is removed, skipped or weakened, and no check proves a client behaviour by simulating the engine interface instead of the daemon.
- AC8 — On a same-machine run the identity shown at startup carries the client version and the engine version taken from the engine's own version report, and an engine below the supported minimum is refused with the clear report as before. Check: the client's own verification; the rendered identity is judged by review.
- AC9 — The client's declared runtime requirements name the project's client library for the daemon API as the only new requirement and no other third-party package, and the client neither imports the engine nor reproduces its behaviour. Check: the client's own verification, and review.
- AC10 — The client's verification suites pass and prove the same behaviours against the daemon channel, and review confirms that no behaviour previously covered lost its coverage and that no check was removed, skipped or weakened. Check: the client's own verification, and review.

## End-to-end Scope

—

## Scope Boundaries

- Every client operation listed in R1, in both the scripted use and the interactive terminal session, moved onto the daemon's published API through the project's client library.
- Submitting the owner's typed text and receiving that request's outcome from the daemon.
- The engine interface's boundary: the local daemon's life cycle (starting a local daemon when none is running, stopping it, reporting its state) and the engine's own version report only.
- Automatic same-machine access without configuration and without a separate start step, and a clear bounded failure when no daemon answers and none can be made available.
- The identity shown at startup with the client and engine versions, and the minimum supported engine version for a same-machine run.
- The client library for the daemon API as the client's one new runtime requirement, and no engine code in the client.
- Rebuilding the client's verification onto the daemon channel.
- Connecting the client to a daemon on another machine by an explicit address and access token, and the protocol-version compatibility rule for a remote target.
- The installer shipping the client library, and the isolation of the installed engine and client dependency environment.
- Writing the documentation that describes the client's new channel.
- Any change to the daemon's API, to its published contract, or to the engine repository.
- Creating a new repository, or changing any repository other than the client repository.
- Keeping the engine interface as a fallback or alternative channel for any client operation.
- New client features beyond the behaviour the owner already has.
- The engine's own interface itself: it stays untouched and keeps the daemon's life-cycle operations.

## Risks

- The real-terminal verification of the whole product lives with the engine repository and is updated by sibling tasks; until that update the client's new channel can leave that verification failing, and this task cannot prove the real owner experience on its own.
- A simulated daemon in the client's own verification can mirror the client's assumptions instead of the daemon's published contract and hide a drift between the two, exactly as a simulated engine interface once did; the verification must follow the daemon's published contract.
- Moving the channel can silently drop the minimum-version refusal or the automatic local daemon start, leaving a same-machine owner facing a failure where no start step was ever needed.
- The installation and update flow relies on the engine's life-cycle operations to stop the daemon and report its state; an over-narrow reading of the engine boundary would break that flow.
- The minimum engine version refusal must stay scoped to the same-machine run, otherwise it collides with the protocol-version rule of the later work for a remote target.
- The client's questions, interruption and live progress rest today on reading the engine's streamed text; a partial move can leave those paths silently broken while the operation channel already speaks only to the daemon.
- The interactive surface is large; converting only part of it leaves some operations on the engine interface and keeps the reading of printed engine text alive.
- A daemon that does not answer must produce a bounded, clear failure; an unbounded wait would look to the owner like the client hanging.
- Any further third-party runtime requirement would break the client's dependency-free packaging promise.

## Open Questions

- None.

## Assumptions

- The released client library for the daemon API already covers every operation the client performs, with structured results and structured errors, including resolving the project a folder belongs to, forwarding the owner's commands, choosing the session and showing its history, planning, pausing and resuming, the task decisions, the project list, and receiving the streamed output of a running request.
- The daemon reports the same structured failure information the engine's own machine-readable answers reported, so the client's failures keep their form.
- Same-machine access to the daemon is automatic, with nothing for the caller to configure (recorded owner answer q-136e7a969092).
- The engine's life-cycle operations include starting a local daemon when none is running, stopping it and reporting its state, and the client's own installation and update flow already relies on them (D-106).
- The engine's own version report remains the source of the engine version shown at startup and of the minimum-version refusal.
- Delivering the client library inside an installed client is the installer task's acceptance; this task only makes the client declare it as its requirement.
- A simulated daemon is acceptable inside the client's own verification; the real owner experience is proven in the real-terminal run that belongs to the sibling work.

## Related Documents

- docs/engine-contract.md
- README.md
- AGENTS.md
- FORGEL.md
- CHANGELOG.md

## Revision History

- 1.0.0 — initial specification for this task.
- 1.0.1 — applied the release review findings: restated the outcome and the engine-interface requirement consistently so the engine's interface serves the local daemon's whole life cycle (starting a local daemon when none is running, stopping it and reporting its state, as the installation and update flow uses) and the engine's own version report, and nothing else; restated the dependency requirement to what this task delivers (the client library for the daemon API as the client's one new runtime requirement, no other third-party runtime requirement, no engine code) instead of claiming that installing the client provides it; scoped the engine-version requirement and its acceptance to a same-machine run, leaving a remote target's protocol-version rule to the remote-target task; gave the owner's typed message its own requirement and acceptance criterion; cited the recorded owner answers (q-24b0d1eda298, q-136e7a969092, q-054640e167b9) in the user decisions.
- 1.0.2 — restructured the specification into three titled work packages with integer indices so no package covers more than four acceptance criteria; rewrote requirements, acceptance, constraints, goals, risks, assumptions and user stories as observable behaviour only, without naming commands, files, packages, tools or runtime steps.
