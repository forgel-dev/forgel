# Feature: Client-daemon API contract, SDK, Forgel Code on the SDK and a new Telegram bot

## Document Information

| Field | Value |
|-------|-------|
| Feature | Client-daemon API contract, SDK, Forgel Code on the SDK and a new Telegram bot |
| Project | `forgel-1d2bf685` |
| Task | — |
| Plan | — |
| Repository | — |
| Status | New |
| Version | 1.0.0 |
| Created | 2026-12-18T19:40:54+00:00 |
| Source | Local console request (local) |
| Author | Forgel project agent |

## Research

- None recorded.

## Overview

The owner wants the client-to-daemon interaction refactored into a documented API contract. The engine's built-in Telegram bot is legacy and must be removed, replaced by a bot living in its own new repository. The daemon exposes one documented API — operations with their results and errors, a real-time event stream, user questions and answers, request interruption and protocol versioning — and every client operation goes through it, while the daemon's own life cycle (start, stop, status) stays a direct command-line operation. An SDK over that API becomes a separate new project repository, Forgel Code is rewritten on the SDK instead of calling the command line and parsing output while keeping all current behaviour, and a new Telegram bot becomes another new repository: a simple explicitly started Python process that polls Telegram and relays messages and streamed answers through the SDK.

## Product Intent

Forgel should expose one stable, documented daemon API as the single surface every client builds on: the interactive terminal client Forgel Code, an SDK package, and a standalone Telegram bot. The built-in Telegram bot inside the engine is legacy and disappears; the engine keeps only the daemon and its own life-cycle commands. Clients stop depending on the engine's command line and its text output, and instead speak a versioned protocol with streaming, questions and interruption.

## User Experience

The owner runs the daemon and can start, stop and check its status with direct command-line operations. Forgel Code starts in a real terminal and behaves exactly as today — sending messages, seeing streamed replies and live progress, answering agent questions with options or free text, interrupting a running request, switching projects and seeing task and release views — but now through the SDK over the documented daemon API. A third party can build a client against the documented contract alone. A separate Telegram bot process, started explicitly by the owner, polls Telegram, forwards user messages and commands to the daemon through the SDK and streams the answers back into the chat. The engine no longer contains its own Telegram bot.

## Roadmap

- Documented daemon API contract and removal of the legacy built-in Telegram bot from the engine: the engine drops its embedded Telegram gateway together with its configuration, secrets, health reporting, deployment settings and documentation references, and exposes one documented API contract with operations, results, errors, a real-time event stream, user questions and answers, request interruption and protocol versioning; the daemon's own start, stop and status stay direct command-line operations while all client operations go through the API.
- SDK over the documented daemon API in a separate new project repository: a library that speaks only the documented contract, covers every client operation (messages, streamed events and replies, questions and answers, interruption, projects, task and release views), and depends on no engine internals.
- Forgel Code rewritten on the SDK in its existing repository: the interactive terminal client stops invoking the engine command line and parsing its output, keeps all current behaviour and visual experience, and works through the SDK against a running daemon, verified in a real terminal.
- New Telegram bot in a separate new project repository: a simple Python process the owner starts explicitly, polling Telegram and talking to the daemon only through the SDK, forwarding user messages and commands and streaming the daemon's answers back to the Telegram chat.

## Goals

- The engine is free of the legacy built-in Telegram bot.
- The daemon exposes one documented, versioned API a third-party client can build on.
- Clients reach the daemon only through the API; the daemon's own start, stop and status stay direct command-line operations.
- An SDK exists as its own project repository and is the only path clients use to the daemon.
- Forgel Code works through the SDK with its current behaviour unchanged.
- A new Telegram bot exists as its own repository, polling Telegram and relaying messages and streamed answers through the SDK.

## Non-Goals

- A webhook or push-based Telegram delivery mode.
- New Telegram bot features beyond relaying messages and commands and streaming answers back.
- Changes to the release, planning or review process.
- Adding a web interface or any further client surface.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| D-110 | The built-in Telegram bot in the engine is legacy and must be removed; it will be replaced by a new bot living in its own separate repository. | Current message, item 1 and the closing note. |
| D-111 | A separate documented daemon API layer is created from the current client-engine interaction implementation, covering operations, results, errors, a real-time event stream (streaming), user questions and answers, request interruption and protocol versioning. | Current message, item 2. |
| D-112 | The daemon's own life cycle (start, stop, status) stays a direct command-line operation; all client operations work through the daemon API. | Current message, item 2. |
| D-113 | An SDK for the daemon API is delivered in a separate new repository of the project. | Current message, item 3. |
| D-114 | Forgel Code is rewritten to use the SDK instead of calling the command line directly and parsing output, keeping its current behaviour: messages, reply streaming, questions and answers, interruption, project handling and all other client capabilities; it stays in its existing repository. | Current message, item 4. |
| D-115 | A new Telegram bot is delivered in a separate new repository of the project: a simple Python process started explicitly, polling the Telegram API and talking to the daemon through the SDK, forwarding user messages and commands and streaming the reply back to Telegram; the old built-in bot is removed. | Current message, item 5. |

## Functional Requirements

- **FR-1**: The engine no longer contains or runs a built-in Telegram bot: its Telegram gateway capability, its Telegram configuration and secret entries, its Telegram health reporting, its deployment and container references to it, and its documentation of the built-in bot are removed.
- **FR-2**: The engine exposes one documented daemon API contract that defines the operations a client can invoke, the results each returns, the errors a client can receive, a real-time event stream that carries progress and replies while work happens, user questions and answers (including several questions at once and multi-select answers), interruption of an in-flight request, and protocol versioning.
- **FR-3**: The documented daemon API covers the interactions clients have with the engine today, so every capability the current clients rely on remains available through the API.
- **FR-4**: The daemon's own life cycle — start, stop and status — remains a direct command-line operation of the engine; every client operation goes through the daemon API.
- **FR-5**: When a client and the daemon speak incompatible protocol versions, the client is told clearly that the versions are incompatible instead of failing obscurely.
- **FR-6**: An SDK for the documented daemon API is delivered in a separate new repository of the project; it uses only the documented contract and depends on no engine internals.
- **FR-7**: The SDK covers every client operation: sending a message, receiving streamed replies and live progress events, receiving and answering agent questions with options, multi-select and free text, interrupting a running request, selecting and inspecting projects, and reading task and release state.
- **FR-8**: Forgel Code is rewritten to work through the SDK instead of invoking the engine command surface directly and parsing its output, and stays in its existing repository.
- **FR-9**: Forgel Code keeps all of its current user-facing behaviour and experience: sending messages, streamed replies and live progress, agent questions and answers with option selection and free text, interruption of a running request, project selection and the no-project mode, task and release views, and its real-terminal rendering.
- **FR-10**: A new Telegram bot is delivered in a separate new repository of the project as a simple Python process that the owner starts explicitly; it polls Telegram for updates, forwards user messages and commands to the daemon through the SDK, and streams the daemon's answers back into the Telegram chat.
- **FR-11**: The new Telegram bot carries no engine logic of its own: all work is performed by the daemon and reached only through the SDK.
- **FR-12**: The daemon API contract is documented as a standalone document a third-party client author can implement a client from.

## User Stories

- As the owner, I want the engine to no longer carry a Telegram bot, so that the product has one clear Telegram integration in its own repository.
- As a client author, I want a documented daemon API with results, errors, streaming, questions, interruption and versioning, so that I can build a client without reading engine code.
- As a developer, I want an SDK over the daemon API, so that every client speaks the protocol the same way.
- As the owner, I want Forgel Code to work through the SDK with the same behaviour as today, so that the terminal experience does not regress.
- As the owner, I want a small Telegram bot process I start myself that relays my messages and streamed answers through the daemon, so that I can use Forgel from Telegram.

## Acceptance Criteria

- **AC-1**: The engine offers no built-in Telegram bot behaviour, and no residual Telegram configuration, secret entry, health check, deployment setting or documentation describes a built-in bot.
- **AC-2**: The documented daemon API contract is a standalone document covering operations, results, errors, the real-time event stream, user questions and answers, interruption and protocol versioning, and a client author can implement a client from it without reading engine code.
- **AC-3**: A client using only the documented API can send a message, receive streamed replies and progress, receive and answer agent questions, interrupt a request, and inspect projects, tasks and releases against a running daemon.
- **AC-4**: Starting, stopping and checking the daemon status remain direct command-line operations of the engine, while every client operation in the contract is performed through the daemon.
- **AC-5**: A client and daemon with incompatible protocol versions report the mismatch clearly to the user.
- **AC-6**: The SDK lives in its own new repository, works against a running daemon through the documented API only, and is covered by tests for each supported operation.
- **AC-7**: Forgel Code is verified in a real terminal against a running daemon through the SDK: sending a message, streamed replies and live progress, answering agent questions, interruption, project selection and no-project mode, and task and release views all behave as before, and Forgel Code no longer parses engine command-line output.
- **AC-8**: The new Telegram bot lives in its own new repository, is started explicitly as a separate process, polls the external Telegram service, forwards user messages and commands to the daemon through the SDK, and streams the daemon's answers back to the chat; verified end to end against a real locally running daemon with the external Telegram service stubbed.
- **AC-9**: The new Telegram bot contains no engine logic and depends only on the SDK and the external Telegram service.

## Work Packages

—

## End-to-end Scope

—

## Scope Boundaries

- A webhook or push-based Telegram delivery mode.
- New Telegram bot features beyond relaying messages and commands and streaming answers back.
- Changes to the release, planning or review process.
- Adding a web interface or any further client surface.
- The daemon's own start, stop and status stay direct command-line operations of the engine.
- All client operations go through the daemon API; clients no longer invoke the engine command line and parse its output.
- The SDK and the new Telegram bot each live in their own new repository of the project; Forgel Code stays in its existing repository.
- The new Telegram bot is a simple process the owner starts explicitly; it carries no engine logic and communicates with the daemon only through the SDK.
- A stub is allowed only for the external Telegram service; the daemon in the end-to-end check is the real locally running one.
- Real-terminal end-to-end verification of Forgel Code stays mandatory and must fail on a regression.

## Risks

- Removing the built-in Telegram bot in the first release leaves Telegram support absent until the new bot repository is delivered, which the owner called acceptable by labelling the old bot legacy.
- The daemon API must express every capability Forgel Code uses today; a missing operation would force Forgel Code back onto the command line.
- Protocol versioning must be enforced from the start, otherwise SDK and daemon drift silently.
- Creating two new project repositories requires repository creation rights in the organization.
- End-to-end verification of the new Telegram bot needs the external Telegram service stubbed while the daemon runs locally.

## Open Questions

- None.

## Assumptions

- The daemon API is exposed over the local machine in a way a client process on the same machine can use; the exact transport is left to the planner.
- The SDK is a Python package, matching the engine and Forgel Code stacks, and uses only the documented daemon API.
- The new Telegram bot is configured by the owner directly (token and allowed chats) and is started as an ordinary Python process; it does not install or manage the daemon.
- The removal of the built-in Telegram bot also removes the Telegram-related configuration, secret entries, health checks, deployment references and documentation that describe it.
- Documentation of the daemon API is prose describing the stable contract, verified by review, with no automated test reading documentation files.
- The running release that turns the daemon into the single command surface continues; this request builds on that surface rather than reverting it.

## Related Documents

- `docs/program/decisions.md`
- `docs/program/state.md`

## Revision History

- 1.0.0 — 2026-12-18 — Initial request recorded.
