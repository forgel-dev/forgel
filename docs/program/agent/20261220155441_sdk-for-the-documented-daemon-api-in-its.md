# Agent Run: SDK for the documented daemon API in its own new repository

- Task: `20261220155441_sdk-for-the-documented-daemon-api-in-its`
- Status: `failed`
- Repository: `main`
- Steps: 0
- Finished: 2026-12-20T16:25:32+00:00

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
- Estimated prompt at the end: 30433 tokens
- State: not needed

## Specification (`docs/program/specs/20261220155441_sdk-for-the-documented-daemon-api-in-its.md`)

# Task Spec: SDK for the documented daemon API in its own new repository

## Document Information

| Field | Value |
|-------|-------|
| Feature | SDK for the documented daemon API in its own new repository |
| Project | — |
| Task | `20261220155441_sdk-for-the-documented-daemon-api-in-its` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-20T16:25:30+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Every client of Forgel (Forgel Code, the replacement Telegram bot, future third parties) would otherwise have to reimplement the daemon exchange from scratch, coupling itself to the engine's internals or to the engine's command line and its text output. The engine now defines a documented daemon API contract, but there is no reusable client library over it, so no client can be built without reading engine code and every client drifts when the contract changes.

**Outcome:** A client SDK for the documented daemon API exists as its own self-contained project unit of the project family. It is installable on its own, depends on nothing inside the engine, reaches a running daemon only through the documented contract, and covers every client operation the contract defines: sending a message, receiving streamed replies and live progress, answering agent questions with options, multi-select and free text (several questions as a list), interrupting an in-flight request, selecting and inspecting projects, and reading task and release state. Failures, version incompatibility and an unreachable daemon are reported clearly. Each supported operation is exercised by a test that drives a genuinely running daemon, the tests have deterministic outcomes and reset state between scenarios, and the test run reports structured test progress in real time through the project's single test-progress wrapper.

## Product Intent

Forgel exposes one stable, documented daemon API as the single surface every client builds on (D-124), and clients stop depending on the engine command line and its text output: client operations go through the daemon API, and the SDK is the only path a client uses to reach the daemon (D-127). The daemon's own life cycle remains a direct command-line operation (D-112). The SDK is delivered in its own new repository of the project (D-113), so it is versioned, installed and released independently of the engine.

## User Experience

A developer who has never read engine code installs the SDK on its own, points it at a running daemon and writes a client: sending a free-text message and watching the reply and the live work progress arrive while the work is still running, answering an agent's questions by picking one offered option, several options where multi-select is offered, or typing free text, interrupting a request that is still in flight, listing and selecting projects, and reading task and release state. When the daemon speaks an incompatible protocol version or is not reachable, the developer is told plainly instead of getting an obscure failure. The Forgel Code client and the replacement Telegram bot are later built on this same library instead of talking to the engine themselves.

## Roadmap

—

## Goals

- Deliver a standalone, independently installable client library over the documented daemon API as its own project unit of the project family.
- Keep the SDK free of any dependency on, or import of, engine code, and make it reach a running daemon only through the documented contract.
- Cover every client operation the contract defines — message sending, streamed replies and live progress, questions with options, multi-select and free text, interruption, project selection and inspection, task and release state — with clear failure and version reporting.
- Prove each supported operation against a genuinely running daemon, with deterministic, order-independent tests that report progress through the project's single test-progress wrapper.
- Document the SDK so a third-party developer can build a client without reading engine code.

## Non-Goals

- Rewriting Forgel Code on the SDK; that is separate later work in the client's own repository.
- Building the replacement Telegram bot; that is separate later work in its own repository.
- Starting, stopping or reporting the daemon's life cycle from the SDK; those stay direct command-line operations of the engine.
- Changing the daemon API contract itself, its operations, its error model or its versioning rules.
- Shipping ready-made adapters or presets for test environments beyond the one adapter the SDK's own test environment needs.
- Adding a web client, a webhook mode, or any other client surface.
- Introducing a hard limit or retry counter that interrupts the development loop.
- Automated checks that read documentation text; documentation correctness is established by review.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | An SDK for the documented daemon API is delivered in a separate new repository of the project. | D-113 — owner refactor request, item 3 |
| — | A separate documented daemon API layer is created from the current client–engine interaction, covering operations, results, errors, a real-time event stream (streaming), user questions and answers, request interruption and protocol versioning; the SDK is a client of exactly that contract. | D-124 / D-117 — owner refactor request, item 2 |
| — | The machine-readable parameterised command surface is no longer the client's entry point: client operations go through the daemon API and the SDK, while the command interface keeps the daemon's life-cycle operations. | D-127 / D-118 — owner refactor request, items 2 and 4, superseding the earlier decision that the client works through the engine's parameterised commands |
| — | The daemon's own life cycle (start, stop, status) stays a direct command-line operation; all client operations work through the daemon API. | D-112 — owner refactor request, item 2 |
| — | Forgel Code lives in its own public repository `code` in the organisation `forgel-dev`, alongside the engine in `main`; it is a thin client that imports nothing from the engine — the same separation pattern the SDK follows as its own project repository. | D-128 / D-119 — owner messages on separating clients into their own public repositories |
| — | End-to-end rules are binding on plans, specifications, acceptance criteria, implementation, QA, review and release audit: every scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | D-122 — owner message introducing the binding end-to-end rules |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-123 — owner messages on the rule prohibiting documentation tests |
| — | Any test at any stage runs only through one internal test-progress wrapper that emits structured real-time progress events suitable for the watchdog. | D-129 — owner replan request, item 1 |
| — | Test environment setup rule: the first step is an adapter for the wrapper; tests stream progress in real time without a buffered accumulation and are converted into the internal format simultaneously; no presets — a missing test environment is created in the required form. | D-130 — owner replan request, item 2 |
| — | A single wrapper invokes any tests at any stage, and the project's own test environment is reconfigured to an adapter for it. | D-131 — owner replan request, items 3 and 4 |
| — | No hard limits or retry counters that interrupt the development loop may be introduced. | D-085 / D-100 — owner messages on native tool calling work |

## Functional Requirements

- **FR-1**: The SDK is a standalone library project unit of the project family: its sources, its distribution metadata, its version, its tests and its documentation form a complete unit that can be placed into a new project repository without change.
- **FR-2**: The SDK declares its own dependencies and none of them belongs to the engine; it neither imports nor otherwise leans on engine internals.
- **FR-3**: The SDK's public surface covers every client operation the documented daemon API contract defines: sending a message and receiving the reply, receiving streamed replies and live work-progress events, answering agent questions (several questions at once as a list, each offering options, a multi-select variant where offered, and a free-text answer), interrupting an in-flight request, selecting and inspecting projects, and reading task and release state.
- **FR-4**: The SDK reaches a running daemon only through the documented contract: it never drives the engine's command surface, never parses command output and never reads engine state directly.
- **FR-5**: The SDK does not start, stop or report the daemon's life cycle; those remain direct command-line operations of the engine.
- **FR-6**: A consumer using the SDK receives reply text and live work-progress events while the operation is still in flight, not only after it completes.
- **FR-7**: A consumer can interrupt an in-flight request through the SDK and observes the interrupted outcome.
- **FR-8**: A consumer can answer agent questions through the SDK: a list of several questions presented at once, choosing one offered option, choosing several options where the multi-select variant is offered, and answering with free text.
- **FR-9**: The SDK reports failures plainly to its caller: an incompatible protocol version between SDK and daemon is reported as a version incompatibility naming the mismatch; a daemon that cannot be reached is reported as such; an error the daemon returns for a client operation reaches the caller with the failure information the contract carries.
- **FR-10**: The SDK is installable on its own from its own project unit with no engine sources present and no manual environment preparation, and carries its own version independent of the engine and client versions.
- **FR-11**: Every supported operation is covered by a test that drives a genuinely running daemon of the product reached only through the documented contract; a stand-in, fake or recorded daemon is never evidence, and the suite fails when no daemon is reachable.
- **FR-12**: The SDK's tests yield the same outcome regardless of the order in which they run, resetting the daemon state they depend on between scenarios or related groups while keeping the reset cost proportionate to the goal.
- **FR-13**: The SDK's test run reports structured test progress as it happens through the project's single test-progress wrapper, after an adapter for the SDK's own test environment has been created first; progress is exposed as it happens, never as an accumulated buffer.
- **FR-14**: The SDK ships its own documentation of installation, the use of each supported operation, version expectations and failure reporting, sufficient for a third-party developer to build a client without engine code; its correctness is established by review of the text and no automated check reads it.

## User Stories

- As a third-party developer, I want a client library over the documented daemon API so that I can build a Forgel client without reading engine code or parsing command output.
- As the developer of the Forgel Code client, I want streamed replies, live progress, agent questions with options, multi-select and free text, and interruption available in one library so that my client keeps its current behaviour after leaving the engine command line.
- As the developer of the replacement Telegram bot, I want to send user messages and commands to a running daemon and stream the answers back through one library so that the bot carries no engine logic of its own.
- As the owner, I want the SDK to be its own independently installed and versioned project so that it can be released and consumed without dragging the engine along.
- As an operator, I want an incompatible protocol version or an unreachable daemon to be reported plainly so that I know whether to install a matching SDK or start the daemon.

## Acceptance Criteria

- **AC-1**: Operation coverage: every client operation the documented contract defines — message sending and reply, streamed replies and live progress, questions with options, multi-select and free text, interruption, project selection and inspection, task and release state — is reachable through the SDK and exercised against a real daemon. Judged by the repository test gate and by review.
- **AC-2**: Independence: the SDK installs and works on its own with no engine sources present, and its declared dependencies contain nothing belonging to the engine. Judged by the repository test gate and by review, which confirms no engine internals are imported.
- **AC-3**: Contract-only access: no SDK operation drives the engine's command surface or parses command output, and daemon start, stop and status are not part of the SDK. Judged by review and by the repository test gate.
- **AC-4**: Clear failures: an incompatible protocol version produces a report naming the incompatibility; an unreachable daemon and a daemon-returned operation error reach the caller with the information the contract carries. Judged by the repository test gate and by review of the wording.
- **AC-5**: Live delivery: a test against a genuinely running daemon shows reply text and work-progress events arriving before the operation completes. Judged by the repository test gate.
- **AC-6**: Questions: a test against a genuinely running daemon exercises several questions presented at once, the choice of one offered option, the multi-select variant and a free-text answer. Judged by the repository test gate.
- **AC-7**: Interruption: a test against a genuinely running daemon interrupts an in-flight request and observes the interrupted outcome. Judged by the repository test gate.
- **AC-8**: Projects and state: a test against a genuinely running daemon lists and selects projects and reads task and release state through the SDK. Judged by the repository test gate.
- **AC-9**: Real daemon only: every SDK test drives the real product daemon; no fake or recorded daemon serves as evidence, and the suite fails when no daemon is reachable. Judged by the repository test gate and by review.
- **AC-10**: Order independence: the SDK's tests give the same outcome whatever order they run in, with state reset between scenarios or related groups at a cost proportionate to the goal. Judged by the repository test gate and by review.
- **AC-11**: Test progress: the SDK's test run emits structured test progress as it happens through the project's single test-progress wrapper via an adapter created for its test environment, with no buffered accumulation and no ready-made preset relied on. Judged by the repository test gate and by review.
- **AC-12**: Documentation: the SDK's documentation is sufficient for a third-party developer to build a client without engine code and is accepted or returned by review of its text; no acceptance run includes an automated check that reads documentation text. Judged by review.

## Work Packages

### 1. Standalone, independently installable library
- The SDK is a standalone library project unit of the project family: its sources, its distribution metadata, its version, its tests and its documentation form a complete unit that can be placed into a new project repository without change.
- The SDK declares its own dependencies and none of them belongs to the engine; it neither imports nor otherwise leans on engine internals.
- The SDK is installable on its own from its own project unit with no engine sources present and no manual environment preparation, and carries its own version independent of the engine and client versions.
- Independence: the SDK installs and works on its own with no engine sources present, and its declared dependencies contain nothing belonging to the engine. Judged by the repository test gate and by review, which confirms no engine internals are imported.

### 2. Contract-only surface covering every client operation
- The SDK's public surface covers every client operation the documented daemon API contract defines: sending a message and receiving the reply, receiving streamed replies and live work-progress events, answering agent questions (several questions at once as a list, each offering options, a multi-select variant where offered, and a free-text answer), interrupting an in-flight request, selecting and inspecting projects, and reading task and release state.
- The SDK reaches a running daemon only through the documented contract: it never drives the engine's command surface, never parses command output and never reads engine state directly.
- The SDK does not start, stop or report the daemon's life cycle; those remain direct command-line operations of the engine.
- Operation coverage: every client operation the documented contract defines — message sending and reply, streamed replies and live progress, questions with options, multi-select and free text, interruption, project selection and inspection, task and release state — is reachable through the SDK and exercised against a real daemon. Judged by the repository test gate and by review.
- Contract-only access: no SDK operation drives the engine's command surface or parses command output, and daemon start, stop and status are not part of the SDK. Judged by review and by the repository test gate.

### 3. Live conversation: streamed replies and progress, questions, interruption, projects and state
- A consumer using the SDK receives reply text and live work-progress events while the operation is still in flight, not only after it completes.
- A consumer can interrupt an in-flight request through the SDK and observes the interrupted outcome.
- A consumer can answer agent questions through the SDK: a list of several questions presented at once, choosing one offered option, choosing several options where the multi-select variant is offered, and answering with free text.
- Live delivery: a test against a genuinely running daemon shows reply text and work-progress events arriving before the operation completes. Judged by the repository test gate.
- Questions: a test against a genuinely running daemon exercises several questions presented at once, the choice of one offered option, the multi-select variant and a free-text answer. Judged by the repository test gate.
- Interruption: a test against a genuinely running daemon interrupts an in-flight request and observes the interrupted outcome. Judged by the repository test gate.
- Projects and state: a test against a genuinely running daemon lists and selects projects and reads task and release state through the SDK. Judged by the repository test gate.

### 4. Clear failure and version reporting
- The SDK reports failures plainly to its caller: an incompatible protocol version between SDK and daemon is reported as a version incompatibility naming the mismatch; a daemon that cannot be reached is reported as such; an error the daemon returns for a client operation reaches the caller with the failure information the contract carries.
- Clear failures: an incompatible protocol version produces a report naming the incompatibility; an unreachable daemon and a daemon-returned operation error reach the caller with the information the contract carries. Judged by the repository test gate and by review of the wording.

### 5. Proof against a genuinely running daemon
- Every supported operation is covered by a test that drives a genuinely running daemon of the product reached only through the documented contract; a stand-in, fake or recorded daemon is never evidence, and the suite fails when no daemon is reachable.
- The SDK's tests yield the same outcome regardless of the order in which they run, resetting the daemon state they depend on between scenarios or related groups while keeping the reset cost proportionate to the goal.
- The SDK's test run reports structured test progress as it happens through the project's single test-progress wrapper, after an adapter for the SDK's own test environment has been created first; progress is exposed as it happens, never as an accumulated buffer.
- Real daemon only: every SDK test drives the real product daemon; no fake or recorded daemon serves as evidence, and the suite fails when no daemon is reachable. Judged by the repository test gate and by review.
- Order independence: the SDK's tests give the same outcome whatever order they run in, with state reset between scenarios or related groups at a cost proportionate to the goal. Judged by the repository test gate and by review.
- Test progress: the SDK's test run emits structured test progress as it happens through the project's single test-progress wrapper via an adapter created for its test environment, with no buffered accumulation and no ready-made preset relied on. Judged by the repository test gate and by review.

### 6. Documentation verified by review
- The SDK ships its own documentation of installation, the use of each supported operation, version expectations and failure reporting, sufficient for a third-party developer to build a client without engine code; its correctness is established by review of the text and no automated check reads it.
- Documentation: the SDK's documentation is sufficient for a third-party developer to build a client without engine code and is accepted or returned by review of its text; no acceptance run includes an automated check that reads documentation text. Judged by review.

## End-to-end Scope

—

## Scope Boundaries

- A standalone client library over the documented daemon API delivered as its own self-contained project unit of the project family, installable on its own.
- Coverage of every client operation the documented daemon API contract defines: sending a message, streamed replies and live progress, user questions and answers, interruption, project selection and inspection, task and release state.
- Clear reporting to the SDK's caller of protocol version incompatibility, an unreachable daemon and daemon-returned operation errors.
- Own documentation of the SDK's installation, usage of each supported operation, version expectations and failure reporting.
- Tests for each supported operation that run against a genuinely running daemon of the product, deterministic in outcome and isolated in state, reporting progress through the project's single test-progress wrapper.
- The SDK's own version, independent of the engine and client versions.
- Rewriting Forgel Code on the SDK; that is separate later work in the client's own repository.
- Building the replacement Telegram bot; that is separate later work in its own repository.
- Starting, stopping or reporting the daemon's life cycle from the SDK; those stay direct command-line operations of the engine.
- Changing the daemon API contract itself, its operations, its error model or its versioning rules.
- Shipping ready-made adapters or presets for test environments beyond the one adapter the SDK's own test environment needs.
- Adding a web client, a webhook mode, or any other client surface.
- Introducing a hard limit or retry counter that interrupts the development loop.
- Automated checks that read documentation text; documentation correctness is established by review.

## Risks

- The physical creation of the new SDK repository, its name and its visibility are not stated; the runtime owns repository creation, so inside this one-repository task the deliverable can only be a self-contained project unit ready for that repository. If the owner wants a name or visibility other than the organisation-consistent public repository, that must be said before publication.
- The declared end-to-end set of the engine repository contains no scenario that drives a daemon through an SDK client; the SDK's real-daemon proof lives in its own test suite, and the release audit runs the engine's declared set once. A missing declared scenario leaves the SDK's real-client behaviour unproven by the release audit itself.
- The SDK depends on the daemon API work of the same release being served by the running daemon; an operation not yet served blocks the matching SDK capability and its real-daemon test rather than being stubbed.
- A real daemon inside the SDK test suite is stateful and may be slow; if resetting state between scenarios grows out of proportion to the goal the approach must change rather than the cost being accepted.
- If the SDK's project unit is temporarily kept inside the engine's own sources, the engine's shipping unit could accidentally include it, contradicting the independence requirement; the boundary must be judged at review.
- Protocol version handling must be enforced from the first delivery; without it the SDK and the daemon drift silently and the mismatch surfaces only as obscure failures.
- Documentation of the SDK is verified by review only; a stale or vague text is not caught by any automated check, so the review must read it against the delivered behaviour.

## Open Questions

- None.

## Assumptions

- The documented daemon API contract produced in the same release — operations, results, errors, real-time event stream, user questions and answers, interruption, protocol versioning — is the single input the SDK is built from; the SDK's behaviour follows that contract and not the engine's implementation.
- The SDK's tests may obtain their daemon by starting the product's daemon as an ordinary local process or by connecting to one already running locally; either way the daemon is the real product reached only through the documented contract.
- The SDK follows the organisation pattern already used for the client repository: its own project repository of the project family, public, alongside the engine.
- The SDK is a library installed by third parties as an ordinary package from its own project unit; an interactive or scripted installer beyond that is not required by this task.
- The SDK does not manage the daemon process and does not know how the daemon was started.
- The SDK is exercised as a real program with real inputs: a program using only the SDK drives a real locally running daemon and its real results are checked.

## Related Documents

- docs/daemon-api.md
- docs/program/decisions.md
- docs/program/state.md
- PLAN.md
- AGENTS.md
- FORGEL.md
- docs/install.md

## Revision History

- 1.0.0 — 2026-12-20 — Initial specification for the standalone SDK over the documented daemon API, derived from the owner's client–daemon refactor request and the recorded decisions D-112, D-113, D-124, D-127, D-122, D-123 and D-129…D-131.
- 1.0.1 — 2026-12-20 — Grouped requirements and acceptance into six cohesive work packages (at most four acceptance criteria each), removed implementation wording from requirements, acceptance, constraints, goals, risks and assumptions.
- 1.0.2 — 2026-12-20 — Gave every work package a title and kept requirement and acceptance indices integers.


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
