# Feature: Documented daemon API contract, SDK, Forgel Code on the SDK, a new Telegram bot, single test-progress wrapper, and watchdog verdict/response handling

## Document Information

| Field | Value |
|-------|-------|
| Feature | Documented daemon API contract, SDK, Forgel Code on the SDK, a new Telegram bot, single test-progress wrapper, and watchdog verdict/response handling |
| Project | `forgel-1d2bf685` |
| Task | — |
| Plan | `20261220104242_daemon-api-contract-in-the-engine-and-re` |
| Repository | — |
| Status | Planned |
| Version | 1.0.0 |
| Created | 2026-12-20T10:41:58+00:00 |
| Source | Local console request (local) |
| Author | Forgel project agent |

## Research

- None recorded.

## Overview

The engine drops its legacy built-in Telegram bot and exposes one documented, versioned daemon API (operations, results, errors, live event stream, user questions and answers, request interruption). An SDK over that API is delivered in its own new repository, Forgel Code is rewritten on the SDK in its existing repository with all current behaviour preserved, and a new Telegram bot in its own new repository relays messages and streamed answers through the SDK. The daemon's own start/stop/status stay direct CLI operations; all client operations go through the API. In the same release all tests at every stage run through one wrapper that emits structured real-time progress events for the watchdog, with the rule that a test environment is first given an adapter and the project's own test environment is reconfigured to it. The watchdog is corrected so that a model answer without a valid verdict is re-asked until a valid verdict arrives, while a total absence of an answer still uses the attempt counter (stop after 5 calls without any answer), with identical behaviour on the command and the model path.

## Product Intent

Forgel should expose one stable, documented daemon API as the single surface every client builds on: the interactive terminal client Forgel Code, an SDK package, and a standalone Telegram bot. The embedded Telegram bot is legacy and disappears; the engine keeps the daemon and its own life-cycle commands. Clients stop depending on the engine command line and its text output and speak a versioned protocol with live streaming, user questions and interruption. Alongside this, the runtime needs one uniform way to observe test execution — tests at any stage run through a single wrapper that streams structured progress events in real time to the watchdog instead of accumulating buffered output — and the watchdog must distinguish a model answer that carries no valid verdict (re-ask until a verdict is obtained) from no model answer at all (the existing counter stops the process after five calls without an answer), behaving identically whether the check comes from the command path or the model path.

## User Experience

The owner runs the daemon and starts, stops and checks its status with direct command-line operations. Forgel Code starts in a real terminal and behaves as today — sending messages, seeing streamed replies and live progress, answering agent questions with options or free text, interrupting a running request, switching projects, seeing task and release views — now through the SDK over the documented daemon API. A third party can build a client from the documented contract alone, without reading engine code. A separate Telegram bot process, started explicitly by the owner, polls Telegram, forwards user messages and commands to the daemon through the SDK and streams answers back into the chat. The engine no longer contains its own Telegram bot. Every test run at any stage reports live progress as structured events, so the watchdog follows progress as it happens rather than waiting for a finished buffer; a test environment is expected to be given an adapter first, and the project's own test environment is switched to that adapter. When the model answers without a valid verdict the runtime asks again instead of failing the task; when the model does not answer at all the attempt counter ends the process after five such calls, and the owner sees the same behaviour regardless of which path performed the check.

## Roadmap

- None stated.

## Goals

- The engine is free of the legacy built-in Telegram bot, including its configuration, secrets, health reporting, deployment references, tests and documentation.
- The daemon exposes one documented, versioned API a third-party client can build on without reading engine code.
- Clients reach the daemon only through the API; the daemon's own start, stop and status stay direct command-line operations.
- An SDK exists as its own new project repository and is the only path clients use to the daemon.
- Forgel Code works through the SDK with its current behaviour unchanged, staying in its existing repository.
- A new Telegram bot exists as its own new repository, polling Telegram and relaying messages, commands and streamed answers through the SDK.
- Any test at any stage (inside a task, in QA, in audit, in e2e) runs through one wrapper that emits structured real-time progress events suitable for the watchdog.
- The test environment setup rule is fixed in prompts and process: an adapter for the wrapper comes first, tests stream progress to stdout or a file in real time without a buffered accumulation, and the project's own test environment is reconfigured to that adapter.
- Watchdog behaviour is corrected: a model answer without a valid verdict is re-asked until a valid verdict is obtained; no answer at all is handled by the existing attempt counter (stop after five calls without an answer); both the command path and the model path behave identically.

## Non-Goals

- A webhook or push-based Telegram delivery mode.
- New Telegram bot features beyond relaying messages and commands and streaming answers back.
- Adding a web interface or any further client surface.
- Test-environment presets: if no ready test environment exists, the task is to create one in the required form rather than ship presets.
- Introducing a repeat counter or hard limit for answers that lack a valid verdict — the owner requires re-asking until a valid verdict.
- Hard limits or repeat counters that interrupt the development cycle (as stated for native tool calling work).
- Changes to the release, planning or review process beyond the items named in this request (test-progress infrastructure, the adapter-first rule, and the watchdog fix).

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| D-116 | The built-in Telegram bot in the engine is legacy and must be removed; it is replaced by a new bot living in its own separate repository. | Current request, item 1. |
| D-124 | A separate documented daemon API layer is created from the current client–engine interaction, covering operations, results, errors, a real-time event stream (streaming), user questions and answers, request interruption and protocol versioning. | Owner message, refactor request item 2. |
| D-112 | The daemon's own life cycle (start, stop, status) stays a direct command-line operation; all client operations work through the daemon API. | Current message, item 2. |
| D-113 | An SDK for the daemon API is delivered in a separate new repository of the project. | Current message, item 3. |
| D-125 | Forgel Code is rewritten on the SDK instead of calling the command line directly and parsing output, keeping its current behaviour; it stays in its existing repository. | Owner message, refactor request item 4. |
| D-126 | A new Telegram bot is delivered in a separate new repository of the project: a simple Python process started explicitly, polling the Telegram API, talking to the daemon through the SDK, forwarding user messages and commands and streaming answers back; the old built-in bot is removed. | Owner message, refactor request item 5. |
| D-127 | The machine-readable parameterised CLI commands are no longer the client's entry point: client operations go through the daemon API and the SDK; the CLI keeps the daemon's life-cycle operations. | Owner message, refactor request items 2 and 4, superseding the earlier decision that the client works through the engine's parameterised commands. |
| D-128 | Forgel Code lives in its own public repository `code` in the organisation `forgel-dev`, alongside the engine in `main`; it is a thin client that imports nothing from the engine. | Owner message asking for a second public repository in the same organisation as the first. |
| D-120 | User messages and all CLI commands are processed inside the daemon's single main loop; the CLI only forwards the call. A user message preempts background work after one completed step (a step inside an agent's work, not the whole task) for any agent, and the chat agent decides where to route the request. | Earlier owner message on moving user-message handling and CLI command processing into the daemon. |
| D-121 | The engine may be changed in this work if that is required to achieve the goal. | Earlier owner message allowing engine changes in the Forgel Code work. |
| D-122 | e2e rules are binding on plans, specifications, acceptance criteria, implementation, QA, review and release audit: every scenario has a deterministic verifiable outcome (change the criterion or delete the scenario with justification), and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | Earlier owner message introducing the binding e2e rules. |
| D-123 | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | Earlier owner messages on the rule prohibiting documentation tests. |
| D-129 | Any test at any stage (inside a task, QA, audit, e2e) runs only through one internal test-progress wrapper that emits structured real-time progress events suitable for the watchdog. | Owner message, replan request item 1. |
| D-130 | Test environment setup rule: the first step is an adapter for the wrapper, tests stream progress to stdout or a file in real time without a buffered accumulation and are converted into the internal format simultaneously; no presets — a missing test environment is created in the required form. | Owner message, replan request item 2. |
| D-131 | A single wrapper invokes any tests at any stage (task work, QA, audit, e2e), and the project's own test environment is reconfigured to an adapter for it. | Owner message, replan request items 3 and 4. |
| D-132 | All existing tasks of the current release are kept; the watchdog fix is added as a new task rather than replacing existing work. | Owner message, latest replan request. |
| D-133 | When the model returns an invalid answer without a valid verdict, the runtime re-asks the model until a correct verdict is obtained. | Owner message, latest replan request item 1. |
| D-134 | When there is no answer from the model at all (unavailable or hanging, e.g. ten minutes), the existing attempt-counter logic applies: after 5 calls without an answer (specifically without an answer, not without a verdict) the runtime stops the process. | Owner message, latest replan request item 2. |
| D-135 | The watchdog behaviour is identical, fully the same, on the command path and on the model path. | Owner message, latest replan request item 3. |

## Functional Requirements

- **FR-1**: R1 — The engine no longer contains or runs a built-in Telegram bot: the `forgel telegram` capability and its logic, Telegram configuration and secret entries, health reporting, deployment and container references, tests and documentation of the built-in bot are removed with no residual artefact describing one.
- **FR-2**: R2 — The engine exposes one documented daemon API contract defining: invoked operations, results, errors, a real-time event stream carrying live progress and replies, user questions and answers (several questions at once, option selection, multi-select, free text), interruption of an in-flight request, and protocol versioning.
- **FR-3**: R3 — The contract covers the interactions clients have with the engine today, so every capability current clients rely on remains available through the API.
- **FR-4**: R4 — The daemon's own life cycle — start, stop, status — remains a direct CLI operation of the engine; every client operation goes through the daemon API, and clients no longer invoke the engine command surface and parse its text output.
- **FR-5**: R5 — Incompatible client and daemon protocol versions are reported clearly instead of failing obscurely.
- **FR-6**: R6 — The daemon API contract is a standalone document from which a third-party client author can implement a client without reading engine code.
- **FR-7**: R7 — An SDK for the documented daemon API is delivered in a separate new repository; it uses only the documented contract, depends on no engine internals, and covers every client operation: sending a message, streamed replies and live progress, questions with options, multi-select and free text, interruption, project selection and inspection, and reading task and release state.
- **FR-8**: R8 — Forgel Code is rewritten on the SDK instead of invoking the engine command surface and parsing output; it stays in its existing repository and keeps all current user-facing behaviour: messages, streamed replies and live progress, agent questions and answers, interruption, project selection and no-project mode, task and release views, and real-terminal rendering.
- **FR-9**: R9 — A new Telegram bot is delivered in a separate new repository as a simple Python process started explicitly: it polls Telegram, forwards user messages and commands to the daemon through the SDK and streams answers back into the chat; it carries no engine logic and depends only on the SDK and the external Telegram service.
- **FR-10**: R10 — A client implemented from the documented API alone can drive a running daemon: send a message, receive streamed replies and progress, answer agent questions, interrupt a request, and inspect projects, tasks and releases.
- **FR-11**: R11 — A single internal test-progress contract is introduced: tests at any stage (inside a task, in QA, in audit, in e2e) run only through it, emitting structured events about test progress in real time (which test started/finished, status, duration, and similar) suitable for passing to the watchdog.
- **FR-12**: R12 — The test environment setup rule is fixed at prompt and process level: the first step is creating an adapter for this wrapper; tests run in the same thread with progress-friendly output to stdout or a file in real time as progress happens — not as an accumulated buffer — and are simultaneously converted into the internal format; no presets are made, and if no ready test environment exists a task is raised to create it in the required form.
- **FR-13**: R13 — A single wrapper is used to invoke any tests at any stage (task work, QA, audit): the project's own wrapper with the internal format plus the watchdog receiving the progress output; inside the wrapper everything needed is launched and progress is passed through the adapter into the internal format.
- **FR-14**: R14 — For this project, after R11–R13 an adapter for the project's test environment is prepared and the project's test environment is reconfigured to use it.
- **FR-15**: R15 — Watchdog verdict handling: if the model returned an invalid answer without a valid verdict, the runtime re-asks the model until a correct verdict is obtained.
- **FR-16**: R16 — Watchdog response handling: if there is no answer from the model at all (model unavailable or hanging, for example for ten minutes), the existing attempt-counter logic applies — after 5 calls without an answer (specifically without an answer, not without a verdict) the runtime stops the process.
- **FR-17**: R17 — The watchdog behaviour of R15 and R16 is identical, fully the same, on the command path and on the model path.
- **FR-18**: R18 — Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text.

## User Stories

- None stated.

## Acceptance Criteria

- **AC-1**: AC1 — The engine offers no built-in Telegram bot behaviour, and no residual Telegram configuration, secret entry, health check, deployment setting, test or documentation describes a built-in bot.
- **AC-2**: AC2 — The daemon API contract is a standalone document covering operations, results, errors, the real-time event stream, user questions and answers, interruption and protocol versioning, sufficient for a client author without engine code.
- **AC-3**: AC3 — A client using only the documented API can send a message, receive streamed replies and progress, receive and answer questions with options, multi-select and free text, interrupt a request, and inspect projects, tasks and releases against a running daemon.
- **AC-4**: AC4 — Starting, stopping and checking daemon status remain direct CLI operations of the engine, while every client operation in the contract is performed through the daemon.
- **AC-5**: AC5 — Incompatible protocol versions between client and daemon are reported clearly to the user.
- **AC-6**: AC6 — The SDK lives in its own new repository, works against a running daemon through the documented API only, depends on no engine internals, and is covered by tests for each supported operation.
- **AC-7**: AC7 — Forgel Code is verified in a real terminal against a running daemon through the SDK: message sending, streamed replies and live progress, questions with options, multi-select and free text, interruption, project selection and no-project mode, task and release views behave as before; Forgel Code no longer invokes the engine command line and parses output; scenarios are deterministic and reset state between scenarios and fail on regression.
- **AC-8**: AC8 — The new Telegram bot lives in its own new repository, is started explicitly as a separate process, polls the external Telegram service, forwards messages and commands to the daemon through the SDK and streams answers back to the chat; verified end to end against a real locally running daemon with the external Telegram service stubbed and nothing else stubbed.
- **AC-9**: AC9 — The new Telegram bot contains no engine logic and depends only on the SDK and the external Telegram service.
- **AC-10**: AC10 — Tests at any stage run only through the single wrapper and produce structured real-time progress events (test started/finished, status, duration) that are passed to the watchdog as they happen, not after completion; a test environment without an adapter is not accepted, and the project's own test environment is shown to run through its adapter.
- **AC-11**: AC11 — A model answer without a valid verdict does not fail the task: the runtime re-asks the model until a valid verdict is returned, with no counter and no interruption introduced for that case.
- **AC-12**: AC12 — With no answer from the model at all (unavailable or hanging), the existing attempt counter applies and the runtime stops after 5 calls without an answer.
- **AC-13**: AC13 — Both R15 and R16 behave identically on the command path and on the model path, demonstrated by tests that fail on divergence.
- **AC-14**: AC14 — No acceptance run includes a check that reads documentation text; installation and API documentation are accepted or returned by review of the text.

## Work Packages

—

## End-to-end Scope

—

## Scope Boundaries

- A webhook or push-based Telegram delivery mode.
- New Telegram bot features beyond relaying messages and commands and streaming answers back.
- Adding a web interface or any further client surface.
- Test-environment presets: if no ready test environment exists, the task is to create one in the required form rather than ship presets.
- Introducing a repeat counter or hard limit for answers that lack a valid verdict — the owner requires re-asking until a valid verdict.
- Hard limits or repeat counters that interrupt the development cycle (as stated for native tool calling work).
- Changes to the release, planning or review process beyond the items named in this request (test-progress infrastructure, the adapter-first rule, and the watchdog fix).
- The SDK and the new Telegram bot each live in their own new repository of the project; Forgel Code stays in its existing repository; the engine stays in `main` (`forgel-dev/forgel`) and Forgel Code in the public `forgel-dev/code` as a thin client that imports nothing from the engine.
- The daemon's own start, stop and status stay direct CLI operations; all client operations go through the daemon API; the machine-readable parameterised CLI command surface is superseded as the client path available.
- A stub is allowed only for the external Telegram service; the daemon in the end-to-end check is the real locally running one.
- Real-terminal end-to-end verification of Forgel Code stays mandatory and must fail on a regression.
- Binding e2e rules apply to plans, specifications, acceptance criteria, implementation, QA, review and release audit: every scenario has a deterministic verifiable outcome (change the criterion or delete the scenario with justification), and state is fully reset between scenarios or related groups with a reset cost proportionate to the goal.
- No automated test may read documentation files; documentation correctness is established by review of the text.
- The new Telegram bot is a simple process the owner starts explicitly; it carries no engine logic and talks to the daemon only through the SDK.
- The test wrapper's progress output must be streamed live to stdout or a file in real time and converted into the internal format simultaneously; buffered output accumulated until the end is not acceptable.
- No presets for test environments: a missing test environment is created in the required form.
- The watchdog re-asks on a missing or invalid verdict without a counter; the 5-call counter applies only when there is no answer at all.
- The engine may be changed where required to achieve the goal, including the watchdog and test-progress changes.
- This release builds on the in-flight work that makes the daemon the single command surface (CLI commands and user messages handled inside the daemon's main loop, with step-level preemption) rather than reverting it.
- When the current release was replanned, all its existing tasks were kept and the watchdog fix was added as an additional task; existing accepted work is not reopened.

## Risks

- Removing the built-in Telegram bot leaves Telegram support absent until the new bot repository is delivered; the owner accepted this by labelling the old bot legacy.
- The daemon API must express every capability Forgel Code uses today; a missing operation would force Forgel Code back onto the command line.
- Protocol versioning must be enforced from the start, otherwise the SDK and the daemon drift silently.
- Creating the two new project repositories requires repository creation rights in the organisation, and their names and visibility are not yet stated.
- End-to-end verification of the new Telegram bot needs the external Telegram service stubbed while the daemon runs locally, limiting how much of the real Telegram path is exercised.
- The API contract overlaps with in-flight daemon work (single command surface, step-level preemption, native tool calling, live progress tracking); designing it without accounting for that risks rework.
- Re-asking on a missing verdict with no counter could loop indefinitely if a model keeps answering without a verdict; the owner's decision excludes a counter for this case, so only a no-answer timeout would eventually end it.
- The 5-call counter must distinguish 'no answer at all' from 'answer without verdict', which requires the model call layer to report both cases cleanly on both the command and the model path.
- Routing every test at every stage through one wrapper touches task work, QA, audit and e2e at once; an incomplete migration leaves stages silently bypassing the progress contract.
- Streaming progress in real time without buffering may require changes to how existing test runners emit output and may slow or complicate very large suites.
- Binding e2e rules plus full state resets can lengthen end-to-end runs; reset cost must stay proportionate to the goal.

## Open Questions

- Names, organisation and visibility of the two new repositories (SDK and Telegram bot) are not stated; the engine is in `forgel-dev/forgel` and Forgel Code in the public `forgel-dev/code`.
- Whether the engine's own interactive console and chat mode are removed in the same step as the Forgel Code SDK switch, or left in place until a later task.
- Which verification paths exactly count as the 'command path' and the 'model path' in the watchdog, and whether they are the verdict checks reached by command and by model rather than two invocation routes.
- Whether the ten-minute hang example is an existing timeout value that should be reused or a new bound to configure, and what happens when a model keeps returning answers without a verdict for a very long time.
- Where the single test wrapper lives (module, package, CLI entry) and whether progress emits to stdout, a file, or both by stage.
- Whether the structured test-progress format should be visible to clients through the daemon API event stream or remain internal to the runtime and watchdog.

## Assumptions

- The daemon API is exposed over the local machine in a way a client process on the same machine can use; the exact transport is left to the planner.
- The SDK is a Python package matching the engine and Forgel Code stacks and uses only the documented daemon API.
- The new Telegram bot is configured by the owner directly (token and allowed chats) and is started as an ordinary Python process; it does not install or manage the daemon.
- Removing the built-in Telegram bot also removes the Telegram-related configuration, secret entries, health checks, deployment references, tests and documentation that describe it.
- Documentation of the daemon API is prose describing the stable contract, verified by review, with no automated test reading documentation files.
- The earlier separation stays in force: the engine lives in `main` (`forgel-dev/forgel`) and Forgel Code in the public `code` repository of the same organisation.
- The attempt-counter logic the owner refers to already exists for the no-answer case and only needs to be applied consistently on both paths.
- Both the command path and the model path are existing watchdog verification paths in the runtime; their exact identification is left to the planner/implementer.
- The single test wrapper lives inside the engine and is available to every stage that runs tests, including task work, QA, audit and e2e.

## Related Documents

- `docs/program/decisions.md`
- `docs/program/state.md`

## Revision History

- 1.0.0 — 2026-12-20 — Initial request recorded.
