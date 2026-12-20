# Feature: Documented daemon API contract, SDK, Forgel Code on the SDK, and a new Telegram bot

## Document Information

| Field | Value |
|-------|-------|
| Feature | Documented daemon API contract, SDK, Forgel Code on the SDK, and a new Telegram bot |
| Project | `forgel-1d2bf685` |
| Task | — |
| Plan | `20261218232316_daemon-api-contract-in-the-engine-and-re` |
| Repository | — |
| Status | Planned |
| Version | 1.0.0 |
| Created | 2026-12-18T23:22:41+00:00 |
| Source | Local console request (local) |
| Author | Forgel project agent |

## Research

- None recorded.

## Overview

The owner refactors how clients talk to the daemon: the engine drops its legacy built-in Telegram bot, exposes one documented, versioned daemon API (operations, results, errors, real-time event stream, user questions and answers, request interruption), an SDK over that API is delivered in its own new repository, Forgel Code is rewritten on the SDK instead of invoking the engine CLI and parsing its output while keeping all current behaviour, and a new Telegram bot in its own new repository relays messages and streamed answers through the SDK. The daemon's own start/stop/status stay direct CLI operations; all client operations go through the API.

## Product Intent

Forgel should expose one stable, documented daemon API as the single surface every client builds on: the interactive terminal client Forgel Code, an SDK package, and a standalone Telegram bot. The Telegram bot embedded in the engine is legacy and disappears; the engine keeps the daemon and its own life-cycle commands. Clients stop depending on the engine command line and its text output and instead speak a versioned protocol with live streaming, user questions and interruption. The machine-readable parameterised CLI commands, previously intended as the client's entry point, are superseded for client operations by the daemon API.

## User Experience

The owner runs the daemon and can start, stop and check its status with direct command-line operations. Forgel Code starts in a real terminal and behaves exactly as today — sending messages, seeing streamed replies and live progress, answering agent questions with options or free text, interrupting a running request, switching projects and seeing task and release views — but now through the SDK over the documented daemon API. A third party can build a client from the documented contract alone, without reading engine code. A separate Telegram bot process, started explicitly by the owner, polls Telegram, forwards user messages and commands to the daemon through the SDK and streams the answers back into the chat. The engine no longer contains its own Telegram bot.

## Roadmap

- None stated.

## Goals

- The engine is free of the legacy built-in Telegram bot, including its configuration, secrets, health reporting, deployment references and documentation.
- The daemon exposes one documented, versioned API a third-party client can build on without reading engine code.
- Clients reach the daemon only through the API; the daemon's own start, stop and status stay direct command-line operations.
- An SDK exists as its own new project repository and is the only path clients use to the daemon.
- Forgel Code works through the SDK with its current behaviour unchanged, staying in its existing repository.
- A new Telegram bot exists as its own new repository, polling Telegram and relaying messages, commands and streamed answers through the SDK.

## Non-Goals

- A webhook or push-based Telegram delivery mode.
- New Telegram bot features beyond relaying messages and commands and streaming answers back.
- Changes to the release, planning or review process.
- Adding a web interface or any further client surface.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| D-116 | The built-in Telegram bot in the engine is legacy and must be removed; it is replaced by a new bot living in its own separate repository. | Current request, item 1. |
| D-117 | A separate documented daemon API layer is created from the current client–engine interaction implementation, covering operations, results, errors, a real-time event stream (streaming), user questions and answers, request interruption and protocol versioning. | Current request, item 2. |
| D-112 | The daemon's own life cycle (start, stop, status) stays a direct command-line operation; all client operations work through the daemon API. | Current message, item 2. |
| D-113 | An SDK for the daemon API is delivered in a separate new repository of the project. | Current message, item 3. |
| D-114 | Forgel Code is rewritten to use the SDK instead of calling the command line directly and parsing output, keeping its current behaviour: messages, reply streaming, questions and answers, interruption, project handling and all other client capabilities; it stays in its existing repository. | Current message, item 4. |
| D-115 | A new Telegram bot is delivered in a separate new repository of the project: a simple Python process started explicitly, polling the Telegram API and talking to the daemon through the SDK, forwarding user messages and commands and streaming the reply back to Telegram; the old built-in bot is removed. | Current message, item 5. |
| D-118 | The machine-readable parameterised CLI commands are no longer the client's entry point: client operations go through the daemon API and the SDK, and the CLI is left with the daemon's life-cycle operations. | Current request, items 2 and 4, superseding the earlier decision that the client works through the engine's parameterised commands. |
| D-119 | Forgel Code lives in its own public repository `code` in the organization `forgel-dev`, alongside the engine in `main`; it is a thin client that imports nothing from the engine. | Earlier owner messages on separating the client into a second public repository in the same organization. |
| D-120 | User messages and all CLI commands are processed inside the daemon's single main loop; the CLI only forwards the call. A user message preempts background work after one completed step (a step inside an agent's work, not the whole task) for any agent, and the chat agent decides where to route the request. | Earlier owner message on moving user-message handling and CLI command processing into the daemon. |
| D-121 | The engine may be changed in this work if that is required to achieve the goal. | Earlier owner message allowing engine changes in the Forgel Code work. |
| D-122 | e2e rules are binding on plans, specifications, acceptance criteria, implementation, QA, review and release audit: every scenario has a deterministic verifiable outcome (change the criterion or delete the scenario with justification), and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | Earlier owner message introducing the binding e2e rules. |
| D-123 | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | Earlier owner messages on the rule prohibiting documentation tests. |

## Functional Requirements

- **FR-1**: R1 — The engine no longer contains or runs a built-in Telegram bot: the `forgel telegram` capability and its related logic, Telegram configuration and secret entries, health reporting, deployment and container references, tests and documentation of the built-in bot are removed, with no residual artefact describing one.
- **FR-2**: R2 — The engine exposes one documented daemon API contract defining: the operations a client can invoke, the results each returns, the errors a client can receive, a real-time event stream carrying live progress and replies while work happens, user questions and answers (including several questions at once, option selection, multi-select and free text), interruption of an in-flight request, and protocol versioning.
- **FR-3**: R3 — The contract covers the interactions clients have with the engine today, so every capability current clients rely on remains available through the API.
- **FR-4**: R4 — The daemon's own life cycle — start, stop and status — remains a direct command-line operation of the engine; every client operation goes through the daemon API, and clients no longer invoke the engine command surface and parse its text output.
- **FR-5**: R5 — When a client and the daemon speak incompatible protocol versions, the client is told clearly that the versions are incompatible instead of failing obscurely.
- **FR-6**: R6 — The daemon API contract is documented as a standalone document from which a third-party client author can implement a client without reading engine code.
- **FR-7**: R7 — An SDK for the documented daemon API is delivered in a separate new repository of the project; it uses only the documented contract, depends on no engine internals, and covers every client operation: sending a message, receiving streamed replies and live progress, receiving and answering agent questions with options, multi-select and free text, interrupting a running request, selecting and inspecting projects, and reading task and release state.
- **FR-8**: R8 — Forgel Code is rewritten to work through the SDK instead of invoking the engine command surface directly and parsing its output; it stays in its existing repository and keeps all current user-facing behaviour and experience: messages, streamed replies and live progress, agent questions and answers with option selection and free text, interruption of a running request, project selection and the no-project mode, task and release views, and its real-terminal rendering.
- **FR-9**: R9 — A new Telegram bot is delivered in a separate new repository of the project as a simple Python process the owner starts explicitly: it polls Telegram for updates, forwards user messages and commands to the daemon through the SDK, and streams the daemon's answers back into the Telegram chat. It carries no engine logic of its own and depends only on the SDK and the external Telegram service.
- **FR-10**: R10 — A client implemented from the documented API alone can drive a running daemon: send a message, receive streamed replies and progress, receive and answer agent questions, interrupt a request, and inspect projects, tasks and releases.

## User Stories

- None stated.

## Acceptance Criteria

- **AC-1**: AC1 — The engine offers no built-in Telegram bot behaviour, and no residual Telegram configuration, secret entry, health check, deployment setting, test or documentation describes a built-in bot.
- **AC-2**: AC2 — The daemon API contract is a standalone document covering operations, results, errors, the real-time event stream, user questions and answers, interruption and protocol versioning, and a client author can implement a client from it without reading engine code.
- **AC-3**: AC3 — A client using only the documented API can send a message, receive streamed replies and progress, receive and answer agent questions with options, multi-select and free text, interrupt a request, and inspect projects, tasks and releases against a running daemon.
- **AC-4**: AC4 — Starting, stopping and checking the daemon status remain direct command-line operations of the engine, while every client operation in the contract is performed through the daemon.
- **AC-5**: AC5 — A client and daemon with incompatible protocol versions report the mismatch clearly to the user.
- **AC-6**: AC6 — The SDK lives in its own new repository, works against a running daemon through the documented API only, depends on no engine internals, and is covered by tests for each supported operation.
- **AC-7**: AC7 — Forgel Code is verified in a real terminal against a running daemon through the SDK: sending a message, streamed replies and live progress, answering agent questions with options, multi-select and free text, interruption, project selection and no-project mode, and task and release views all behave as before, and Forgel Code no longer invokes the engine command line and parses its output; the verification scenarios are deterministic and reset state between scenarios, and fail on a regression.
- **AC-8**: AC8 — The new Telegram bot lives in its own new repository, is started explicitly as a separate process, polls the external Telegram service, forwards user messages and commands to the daemon through the SDK, and streams the daemon's answers back to the chat; verified end to end against a real locally running daemon with the external Telegram service stubbed and nothing else stubbed.
- **AC-9**: AC9 — The new Telegram bot contains no engine logic and depends only on the SDK and the external Telegram service.

## Work Packages

—

## End-to-end Scope

—

## Scope Boundaries

- A webhook or push-based Telegram delivery mode.
- New Telegram bot features beyond relaying messages and commands and streaming answers back.
- Changes to the release, planning or review process.
- Adding a web interface or any further client surface.
- The daemon's own start, stop and status stay direct command-line operations of the engine; all client operations go through the daemon API.
- Clients no longer invoke the engine command line and parse its output; the machine-readable CLI command surface is superseded as the client path by the daemon API.
- The SDK and the new Telegram bot each live in their own new repository of the project; Forgel Code stays in its existing repository.
- The new Telegram bot is a simple process the owner starts explicitly; it carries no engine logic and communicates with the daemon only through the SDK.
- A stub is allowed only for the external Telegram service; the daemon in the end-to-end check is the real locally running one.
- Real-terminal end-to-end verification of Forgel Code stays mandatory and must fail on a regression.
- Binding e2e rules apply: every e2e scenario must have a deterministic, verifiable outcome (change the criterion to something checkable, or delete the scenario with justification), and state must be fully reset between scenarios or related groups so execution order does not affect the outcome, with reset cost proportionate to the goal.
- No automated test may read documentation files: correctness of the API documentation and of installation instructions is established by review of the text.
- This request builds on the in-flight work that makes the daemon the single command surface (all CLI commands and user messages handled inside the daemon's main loop, with step-level preemption) rather than reverting it.

## Risks

- Removing the built-in Telegram bot leaves Telegram support absent until the new bot repository is delivered; the owner accepted this by labelling the old bot legacy.
- The daemon API must express every capability Forgel Code uses today; a missing operation would force Forgel Code back onto the command line.
- Protocol versioning must be enforced from the start, otherwise the SDK and the daemon drift silently.
- Creating the two new project repositories requires repository creation rights in the organization, and their names and visibility are not yet stated.
- End-to-end verification of the new Telegram bot needs the external Telegram service stubbed while the daemon runs locally, which limits how much of the real Telegram path is exercised.
- The API contract overlaps with in-flight daemon work (single command surface, step-level preemption, native tool calling, live progress tracking); designing the contract without accounting for it risks rework or conflicting changes.

## Open Questions

- Names, organization and visibility of the two new repositories (SDK and Telegram bot) are not stated; the engine is in `forgel-dev/forgel` and Forgel Code in the public `forgel-dev/code`.
- Whether the engine's own interactive console and chat mode are removed in the same step as the Forgel Code SDK switch, or left in place until a later task.

## Assumptions

- The daemon API is exposed over the local machine in a way a client process on the same machine can use; the exact transport is left to the planner.
- The SDK is a Python package matching the engine and Forgel Code stacks and uses only the documented daemon API.
- The new Telegram bot is configured by the owner directly (token and allowed chats) and is started as an ordinary Python process; it does not install or manage the daemon.
- Removing the built-in Telegram bot also removes the Telegram-related configuration, secret entries, health checks, deployment references, tests and documentation that describe it.
- Documentation of the daemon API is prose describing the stable contract, verified by review, with no automated test reading documentation files.
- The engine may be changed where required to expose the documented API, but only Forgel Code is rewritten on the client side in this work; the SDK and the bot are new repositories.
- The earlier separation stays in force: the engine lives in `main` (`forgel-dev/forgel`) and Forgel Code lives in the public repository `code` in the same organization, as a thin client that imports nothing from the engine.

## Related Documents

- `docs/program/decisions.md`
- `docs/program/state.md`

## Revision History

- 1.0.0 — 2026-12-18 — Initial request recorded.
