# Agent Run: Forgel Code on the daemon API SDK

- Task: `20261220173108_forgel-code-on-the-daemon-api-sdk`
- Status: `failed`
- Repository: `main`
- Steps: 0
- Finished: 2026-12-20T18:16:51+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- none

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 0
- Estimated input tokens (all calls): 0
- Provider input/output tokens: 0 / 0
- Provider cache hit/miss tokens: 0 / 0
- Estimated prompt at the end: 29560 tokens
- State: not needed

## Specification (`docs/program/specs/20261220173108_forgel-code-on-the-daemon-api-sdk.md`)

# Task Spec: Forgel Code on the daemon API SDK

## Document Information

| Field | Value |
|-------|-------|
| Feature | Forgel Code on the daemon API SDK |
| Project | — |
| Task | `20261220173108_forgel-code-on-the-daemon-api-sdk` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-20T18:16:50+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Forgel Code still reaches the engine through the engine's direct command operations and reads their text output, while the engine now publishes a versioned daemon contract with live streaming, agent questions, interruption and versioning. Until the client performs its operations over that contract, the contract is not proven as the client's only path, the client keeps depending on direct engine commands, and a third-party client cannot be shown to work from the documented contract alone.

**Outcome:** Forgel Code carries out every one of its operations through the daemon via the SDK against a real running daemon and no longer uses the engine's direct command operations, while its user-visible behaviour — submitted input, streamed replies and live progress, agent questions with options, multiple choice and free text, interruption, project selection modes, task and release views, terminal rendering — is unchanged; the running daemon serves every operation the client needs through its published, versioned contract to a client holding the SDK alone, reports version incompatibility explicitly, keeps the daemon's own start, stop and status as direct operations, and the client's behaviour on the new path is proven by real-terminal end-to-end scenarios that reset state and fail on regression.

## Product Intent

Forgel should expose one stable, documented daemon API as the single surface every client builds on: the interactive terminal client Forgel Code, the SDK, and a standalone Telegram bot. The embedded Telegram bot is legacy and disappears; the engine keeps the daemon and its own life-cycle operations. Clients stop depending on the engine's direct commands and their text output and speak a versioned contract with live streaming, user questions and interruption, so a third party can build a client from the documented contract alone without reading engine code.

## User Experience

The owner runs the daemon and starts, stops and checks its status with direct operations. Forgel Code starts in a real terminal and behaves as today — sending messages, seeing streamed replies and live progress, answering agent questions with options, multiple choice or free text, interrupting a running request, switching projects or working with no project, seeing task and release views — now through the SDK over the published daemon contract. When the client and the running daemon speak incompatible protocol versions the owner is told clearly instead of meeting an obscure failure. A third party can implement a client from the documented contract alone.

## Roadmap

—

## Goals

- Forgel Code performs all its operations through the daemon via the SDK with its user-visible behaviour unchanged.
- The daemon serves every operation the client needs through its published, versioned contract, so no client depends on the engine's direct commands.
- The daemon's own start, stop and status stay direct operations, and other parameterised operations stay handled inside the daemon for an operator.
- Incompatible protocol versions between client and daemon are reported clearly to the owner.
- The client's operations on the new path are proven by real-terminal, deterministic, state-resetting end-to-end scenarios that fail on regression.
- The documented daemon contract is sufficient for a third-party client author without engine code.

## Non-Goals

- A new Telegram bot or any Telegram behaviour in this work.
- A web interface or any further client surface.
- New client features beyond preserving current behaviour on the new path.
- Changing planning, review or release policy.
- Introducing any counter or hard limit that interrupts the development cycle.
- Presets for test environments or a new progress-reporting layer for tests.
- Automated checks that read documentation files.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Forgel Code is rewritten on the SDK instead of calling the engine's direct commands and parsing output, keeping its current behaviour; it stays in its existing repository. | D-114 / D-125, owner refactor request item 4 |
| — | A separate documented daemon contract covers operations, results, errors, a real-time event stream, user questions and answers, request interruption and protocol versioning. | D-111 / D-117 / D-124, owner refactor request item 2 |
| — | An SDK for the daemon contract is delivered in a separate new repository of the project. | D-113, owner refactor request item 3 |
| — | The daemon's own life cycle (start, stop, status) stays a direct operation; all client operations work through the daemon contract. | D-112, owner refactor request item 2 |
| — | The machine-readable parameterised command surface is no longer the client's entry point: client operations go through the daemon contract and the SDK; the engine keeps the daemon's life-cycle operations. | D-118 / D-127, owner refactor request items 2 and 4 |
| — | User messages and all engine operations are processed inside the daemon's single main loop; the outer surface only forwards the call. | D-109 / D-120, owner message on moving command processing into the daemon |
| — | The client is a thin interface over the engine; model access, the sandbox, independent checks, review and release approval stay in the engine, and the client depends on no engine internals. | D-002, D-004, D-119 / D-128, owner accepted proposal and repository separation |
| — | Forgel Code lives in its own public repository in the same organisation as the engine. | D-013 / D-128, owner message on a second public repository in the same organisation |
| — | Exactly two project modes: an explicitly set project, by command or from the folder, where only its messages appear, or no project where every daemon message is shown unfiltered; inheriting the project from the engine is removed. | D-047, D-048, D-052, owner message item 4 and the 'Вариант 1' decision |
| — | Agent questions are rendered as option lists with choose-or-type-your-own, multi-question lists, and a multiple-choice variant with a free-text form. | D-044, D-045, D-046, owner message item 3 |
| — | Engine operations are entered through a leading slash with a suggestion list navigable by arrows and accepted with Enter, while hand-typing keeps working. | D-049, D-050, owner message item 5 |
| — | Real-terminal end-to-end verification remains mandatory, does not accept stand-ins or simulated input, must be deterministic, and must reset state between scenarios with a proportionate reset cost; it fails on regression. | D-019, D-020, D-051, D-071, D-122, owner messages and binding e2e rules |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-023 / D-123, owner messages on the documentation-test rule |
| — | The engine may be changed where required to achieve the goal; no hard limits or repeat counters that interrupt the development cycle may be introduced. | D-121, D-085 / D-087, owner messages |

## Functional Requirements

- **FR-1**: Every operation the client performs on the owner's behalf — submitting input, receiving replies and live progress, receiving and answering agent questions, interrupting work in progress, choosing or inspecting a project, and viewing tasks and releases — is carried out through the daemon via the SDK, and the client has no other route to the engine.
- **FR-2**: For the operations carried out on the new path the client's user-visible behaviour is identical to before: the same input, the same visible results in the same screen regions, replies shown as they arrive, questions with single choice, multiple choice and free text, interruption, the two project modes, and the same terminal rendering.
- **FR-3**: The client stays a thin interface: model access, the sandbox, independent checks, review and release approval remain in the engine, and the client depends on no engine internals.
- **FR-4**: While the daemon runs, every operation the client needs is available through the published, versioned daemon contract to a client that holds the SDK alone, so no client operation depends on the engine's direct commands.
- **FR-5**: The engine's direct operations keep the daemon's own life cycle — starting, stopping and reporting status — and every other parameterised operation the engine accepts is handled inside the daemon's single processing loop for an operator; no shipped client uses that surface.
- **FR-6**: A client whose protocol version the running daemon does not accept receives an explicit answer naming the version the daemon supports, and the client shows that condition to the owner instead of an obscure failure, a hang or a partial result.
- **FR-7**: The client is exercised as a real interactive session in a real terminal against a real locally running daemon reached through the SDK, with no stand-in, simulated input, recorded transcript or bypass of the client's own interface standing in for either side.
- **FR-8**: The client's operations are covered by end-to-end scenarios with deterministic, verifiable outcomes — typed input and commands with suggestions, streamed replies and live progress, questions with options, multiple choice and free text, interruption, project selection and no project, task and release views, session exit — with state fully reset between scenarios or related groups and any regression failing the run.
- **FR-9**: The documentation of the daemon contract and of the client describes the operations, results, errors, live events, questions and answers, interruption and versioning, and describes the client working over that contract through the SDK rather than the engine's direct commands; its text is accepted or returned by review.

## User Stories

- As the owner I want to send a message in Forgel Code and see the agent's streamed reply and live progress as it happens, so that work stays visible without me asking.
- As the owner I want to answer an agent's question by picking an option, selecting several options or typing my own text, and to interrupt a run, so that I keep control of the work.
- As the owner I want my chosen project, or no project at all, to shape what I see, so that I never mix tasks of different projects.
- As the owner I want a clear message when my client and my daemon do not speak compatible versions, so that I know what to update instead of seeing an obscure failure.
- As a third-party developer I want the documented daemon contract to describe every operation, result, error, live event, question, interruption and version, so that I can build my own client without reading engine code.

## Acceptance Criteria

- **AC-1**: In a real-terminal session against a running daemon, input typed in the client reaches the engine and its reply and live progress appear in the client while the work is still running.
- **AC-2**: In the same session the owner can answer an agent question by picking an option, by selecting several options or by typing free text, and can interrupt a request in progress; the visible result matches the behaviour before the change.
- **AC-3**: Project selection set by command, project selection taken from the folder and the case where no project is set, together with the task list, task detail and the client's startup identity, appear exactly as before the change.
- **AC-4**: Review finds that every operation of the client that faces the daemon is carried out through the SDK, with no use of the engine's direct commands and no use of the daemon contract outside the SDK.
- **AC-5**: Against a running daemon, every operation the client performs completes through the published daemon contract without the client using the engine's direct commands.
- **AC-6**: An operator can still start, stop and check the daemon directly, and other operations the engine accepts are handled inside the daemon's single processing loop.
- **AC-7**: A client whose protocol version the daemon does not accept receives an explicit incompatibility answer naming the supported version, and the client reports that condition to the owner.
- **AC-8**: Review of the documentation confirms that the published daemon contract is sufficient for a third-party implementer of the same client operations without engine internals, and that the client is described as working over that contract through the SDK; no automated check reads documentation.
- **AC-9**: The declared real-terminal scenarios for the client — input, commands and suggestions, streamed replies and live progress, questions and answers, interruption, project modes, task and release views, session exit — pass against a real running daemon on the new path and fail when any of these behaviours regresses.
- **AC-10**: The real-terminal run uses the real client interface and the real daemon with neither replaced by a stand-in, and resets state between scenarios or related groups so that scenario order cannot change an outcome.
- **AC-11**: Review confirms the client remains a thin interface holding no model access, sandbox, independent checks, review or release approval.

## Work Packages

### 1. Client operations carried out through the SDK
- Every operation the client performs on the owner's behalf — submitting input, receiving replies and live progress, receiving and answering agent questions, interrupting work in progress, choosing or inspecting a project, and viewing tasks and releases — is carried out through the daemon via the SDK, and the client has no other route to the engine.
- The client stays a thin interface: model access, the sandbox, independent checks, review and release approval remain in the engine, and the client depends on no engine internals.
- While the daemon runs, every operation the client needs is available through the published, versioned daemon contract to a client that holds the SDK alone, so no client operation depends on the engine's direct commands.
- Review finds that every operation of the client that faces the daemon is carried out through the SDK, with no use of the engine's direct commands and no use of the daemon contract outside the SDK.
- Against a running daemon, every operation the client performs completes through the published daemon contract without the client using the engine's direct commands.
- Review confirms the client remains a thin interface holding no model access, sandbox, independent checks, review or release approval.

### 2. Unchanged client experience on the new path
- For the operations carried out on the new path the client's user-visible behaviour is identical to before: the same input, the same visible results in the same screen regions, replies shown as they arrive, questions with single choice, multiple choice and free text, interruption, the two project modes, and the same terminal rendering.
- In a real-terminal session against a running daemon, input typed in the client reaches the engine and its reply and live progress appear in the client while the work is still running.
- In the same session the owner can answer an agent question by picking an option, by selecting several options or by typing free text, and can interrupt a request in progress; the visible result matches the behaviour before the change.
- Project selection set by command, project selection taken from the folder and the case where no project is set, together with the task list, task detail and the client's startup identity, appear exactly as before the change.

### 3. Daemon life cycle and protocol compatibility
- The engine's direct operations keep the daemon's own life cycle — starting, stopping and reporting status — and every other parameterised operation the engine accepts is handled inside the daemon's single processing loop for an operator; no shipped client uses that surface.
- A client whose protocol version the running daemon does not accept receives an explicit answer naming the version the daemon supports, and the client shows that condition to the owner instead of an obscure failure, a hang or a partial result.
- An operator can still start, stop and check the daemon directly, and other operations the engine accepts are handled inside the daemon's single processing loop.
- A client whose protocol version the daemon does not accept receives an explicit incompatibility answer naming the supported version, and the client reports that condition to the owner.

### 4. Real-terminal end-to-end verification of the client
- The client is exercised as a real interactive session in a real terminal against a real locally running daemon reached through the SDK, with no stand-in, simulated input, recorded transcript or bypass of the client's own interface standing in for either side.
- The client's operations are covered by end-to-end scenarios with deterministic, verifiable outcomes — typed input and commands with suggestions, streamed replies and live progress, questions with options, multiple choice and free text, interruption, project selection and no project, task and release views, session exit — with state fully reset between scenarios or related groups and any regression failing the run.
- The declared real-terminal scenarios for the client — input, commands and suggestions, streamed replies and live progress, questions and answers, interruption, project modes, task and release views, session exit — pass against a real running daemon on the new path and fail when any of these behaviours regresses.
- The real-terminal run uses the real client interface and the real daemon with neither replaced by a stand-in, and resets state between scenarios or related groups so that scenario order cannot change an outcome.

### 5. Documentation of the daemon contract and the client path
- The documentation of the daemon contract and of the client describes the operations, results, errors, live events, questions and answers, interruption and versioning, and describes the client working over that contract through the SDK rather than the engine's direct commands; its text is accepted or returned by review.
- Review of the documentation confirms that the published daemon contract is sufficient for a third-party implementer of the same client operations without engine internals, and that the client is described as working over that contract through the SDK; no automated check reads documentation.

## End-to-end Scope

—

## Scope Boundaries

- Every operation Forgel Code performs is carried out through the daemon via the SDK, with no client operation reaching the engine by another route.
- Forgel Code's user-visible behaviour on the new path is unchanged: submitted input, streamed replies and live progress, agent questions and answers, interruption, project selection and no-project mode, task and release views, terminal rendering.
- The running daemon serves every operation the client needs through its published, versioned contract to a client holding the SDK alone.
- The daemon's own start, stop and status stay direct operations, and the engine's other parameterised operations are handled inside the daemon's single processing loop for an operator; no shipped client uses that surface.
- Protocol version handling between client and daemon, reported clearly to the owner when incompatible.
- Documentation of the daemon contract and of the client working over it through the SDK, judged by review of the text.
- Real-terminal end-to-end verification of the client on the new path against a real locally running daemon, deterministic and with full state reset between scenarios.
- A new Telegram bot or any Telegram behaviour in this work.
- A web interface or any further client surface.
- New client features beyond preserving current behaviour on the new path.
- Changing planning, review or release policy.
- Introducing any counter or hard limit that interrupts the development cycle.
- Presets for test environments or a new progress-reporting layer for tests.
- Automated checks that read documentation files.

## Risks

- Scoping gap: the work is recorded against the engine's repository while the client's own sources live in the client's separate repository; the stated outcome requires the client's behaviour to move onto the SDK, so that side needs an owner in the client's repository, otherwise the outcome cannot be shown from the engine side alone.
- The published daemon contract may lack an operation the client needs today, for example task detail, session history or project listing, which would leave the client dependent on the engine's direct commands and break the single-path goal.
- Without enforced version handling the client and the daemon can drift silently and fail obscurely for the owner.
- Real-terminal scenarios over the new path can become flaky; the determinism and state-reset rules must hold or the declared scenarios lose their value.
- Removing the client's dependency on the direct command surface can break an operator workflow that silently relied on it, even though the engine keeps that surface for an operator.
- Concurrent work of the same release — the single daemon processing loop and step-level preemption — changes the transport while this work runs and can cause rework.
- The client's shipped distribution must include the SDK; otherwise a freshly installed client cannot complete its operations and the completeness of the engine side cannot be observed.

## Open Questions

- None.

## Assumptions

- The published daemon contract and the daemon's serving of client operations are delivered by earlier work of the same release, so this work consumes that contract rather than redefining it.
- The SDK is the single means by which the client may reach the daemon, and the client's operations map onto the contract's operations.
- The client is installed as a real client and launched as an interactive session in a real terminal against a real locally running daemon as part of the same product's end-to-end environment.
- The daemon is reachable by a client running on the same machine in the local end-to-end environment.
- Protocol compatibility is expressed as a version the daemon accepts, and an incompatible client is answered rather than dropped.
- The engine keeps serving an operator its parameterised operations by forwarding them to the daemon, while clients no longer depend on that surface.
- The documentation of the daemon contract and of the client is prose judged by review.

## Related Documents

- docs/daemon-api.md
- docs/install.md
- docs/engine-behaviour.md
- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md
- PLAN.md

## Revision History

- 1.0.0 — initial specification for the task 'Forgel Code on the daemon API SDK'; scoped to the engine's repository with the client's rewrite owned by the client's repository and recorded as a scoping risk.
- 1.1.0 — regrouped requirements and acceptance into five cohesive work packages of at most four acceptance criteria each, and restated requirements, acceptance, constraints, goals, risks and assumptions in observable product terms only.
- 1.2.0 — removed remaining technical wording from the risks and other narrative fields; behaviour and work packages unchanged.


## Summary

task cancelled by the runtime

## Files Changed

This task's own work only; work another task recorded is not part of it.

No change of this task's own work: this task has no change of its own.

## Commands

- none

## Final Test Output

```
not run
```

## Actions

- none
