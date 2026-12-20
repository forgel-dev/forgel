# Agent Run: SDK repository for the daemon API

- Task: `20261220173107_sdk-repository-for-the-daemon-api`
- Status: `failed`
- Repository: `main`
- Steps: 14
- Finished: 2026-12-20T18:13:46+00:00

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
- Model calls: 14
- Estimated input tokens (all calls): 1976421
- Provider input/output tokens: 2065874 / 10326
- Provider cache hit/miss tokens: 1884544 / 181330
- Estimated prompt at the end: 200735 tokens
- State: not needed

## Specification (`docs/program/specs/20261220173107_sdk-repository-for-the-daemon-api.md`)

# Task Spec: SDK repository for the daemon API

## Document Information

| Field | Value |
|-------|-------|
| Feature | SDK repository for the daemon API |
| Project | — |
| Task | `20261220173107_sdk-repository-for-the-daemon-api` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-20T17:34:47+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Every client of Forgel today reaches the engine by invoking its command line and interpreting its text output, which ties clients to the engine's implementation. The owner decided that the engine exposes one documented, versioned daemon API and that clients build on it, and the engine side of that contract is delivered in this same release. Without a client library of its own, each client would reimplement connecting, streaming, questions, interruption, failure handling and protocol version handling, and the engine's command line would remain the de facto client interface. This task delivers the SDK as its own project repository so that the interactive client and any third-party client build on one path.

**Outcome:** A standalone SDK lives in its own project repository, separate from the engine and from the terminal client, and covers every operation the documented daemon API contract defines: connecting, invoking operations and forwarding commands, choosing the acting project and session, inspecting task and release state, following the real-time event stream, presenting and answering agent questions (options, several options at once, free text, one or several questions), interrupting a request in flight, clear reporting of failures and of protocol version incompatibility. The SDK needs nothing of the engine, installs into a clean isolated environment with its dependencies declared, is documented for a client author, reports structured live progress for every test run, and is verified by a client that uses the SDK alone to drive a really running daemon through the whole sequence with the results the daemon serves unchanged.

## Product Intent

Forgel exposes one documented daemon API as the single surface every client builds on. The SDK is the client-side half of that decision: a reusable, documented client library in its own project repository that depends on no engine internals, so the rewritten interactive terminal client and the future standalone Telegram bot reach the daemon the same way and a third-party author can build a client from the documentation alone.

## User Experience

The owner does not use the SDK directly; the owner experiences it through the clients it enables. A client author installs the SDK into an environment created for it, points it at a running daemon and, using the SDK alone, drives the whole journey: sends a message, watches the reply and live progress arrive as they happen, answers an agent's question with an option, several options or free text, interrupts a request that is running, chooses or switches the acting project and session, and reads the task and release state — with the daemon's results unchanged. Starting, stopping and checking the daemon remain what the owner runs directly. Clients arriving in later releases behave as they do now but through this SDK.

## Roadmap

—

## Goals

- An SDK for the documented daemon API exists in its own project repository and needs nothing of the engine but the documented contract.
- A client builds on the SDK to connect, invoke operations and forward commands, choose project and session, read task and release state, follow the live event stream, handle questions and answers, and interrupt a request.
- Protocol version incompatibility, daemon failures and a daemon that stops responding are reported clearly instead of failing obscurely or hanging.
- The SDK installs into an isolated environment with declared dependencies, is documented for a client author, and is checked for each capability.
- A client using the SDK alone against a really running daemon completes the whole sequence with the daemon's results unchanged, in deterministic scenarios with state restoration.
- Every test run of the SDK reports structured progress events through the project's uniform progress reporting.

## Non-Goals

- Rewriting the interactive terminal client on the SDK, or any change inside the terminal client's repository; that is a later roadmap release.
- The new Telegram bot and its repository; that is a later roadmap release.
- Changing the engine's daemon API contract or the daemon's implementation; the contract is delivered by the engine tasks of this release and this task consumes it.
- Wrapping or replacing the daemon's own life cycle operations, which remain the engine's direct user operations.
- Assigning, tagging, publishing or releasing the SDK; the runtime owns publication, and the SDK must not depend on a release that does not exist yet.
- A web interface or any other client surface beyond the terminal client, the SDK and the standalone Telegram bot.
- Presets for test environments, and repeat counters or hard limits that interrupt loop work.
- Removing, weakening or changing any existing engine-side scenario or test.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-113 / D-124: an SDK for the documented daemon API is delivered in a separate new repository of the project, built from the documented contract only. | Owner refactor request, item 3 (recorded in the current request). |
| — | D-112: the daemon's own life cycle (start, stop, status) stays a direct user operation; all client operations work through the daemon API. | Owner refactor request, item 2. |
| — | D-118 / D-127: the machine-readable parameterised command surface is no longer the client entry point; client operations go through the daemon API and the SDK. | Owner refactor request, items 2 and 4. |
| — | D-119 / D-128: the terminal client lives in its own public repository in the same organisation as the engine and is a thin client using nothing of the engine; the SDK follows the same repository separation. | Owner messages recorded earlier. |
| — | D-122: end-to-end rules are binding — a deterministic, reliably verifiable outcome per scenario, and full state reset between scenarios or related groups at a proportionate cost. | Owner message recorded earlier. |
| — | D-123: automated tests that read documentation text are forbidden; documentation correctness is established by review of the text. | Owner messages recorded earlier. |
| — | D-129 / D-130 / D-131: any test at any stage runs only through the single internal test-progress wrapper emitting structured real-time progress events; an adapter for the wrapper comes first, no presets, live output without accumulated buffering, and the project's own test environment is switched to it. | Owner replan request, items 1–4. |
| — | D-085 / D-087: no hard limits or repeat counters that interrupt the development loop may be introduced. | Owner message recorded earlier. |

## Functional Requirements

- **FR-1**: The SDK connects a client to a running daemon of the project and fails clearly when no daemon is reachable, without falling back to any other interface.
- **FR-2**: When a client and a daemon are incompatible by protocol version, the client receives a clear failure naming both versions and no operation is attempted.
- **FR-3**: Failures reported by the daemon reach the client as values that identify the kind of failure and preserve the daemon's own message, so client code tells failure kinds apart without reading prose.
- **FR-4**: When the daemon stops responding or the connection drops, pending and new operations fail within a bound the caller chooses instead of hanging indefinitely.
- **FR-5**: The SDK lets a client invoke every operation the documented daemon API defines and returns each result as data the client uses directly, without building command text or interpreting human-readable output.
- **FR-6**: The SDK lets a client choose the project and the session its operations are carried under, applies that choice to its later operations, shows the choice back to the client, and leaves other clients' choices untouched.
- **FR-7**: The SDK forwards any command the daemon serves together with its arguments in one call and returns the daemon's result or refusal unchanged, without rewriting the command.
- **FR-8**: The SDK offers no daemon life cycle operation — starting, stopping or reporting status — which remains the engine's own direct user operation.
- **FR-9**: The SDK depends only on the documented daemon API, so nothing of the engine is needed alongside a client to reach a running daemon.
- **FR-10**: The SDK lets a client follow the daemon's real-time event stream and delivers each event as it comes and in order, covering projected reply text, live progress and activity, status and stage changes, arriving questions, and completion or failure, without waiting for the operation to finish.
- **FR-11**: Every event delivered is attributed to the request it belongs to, so events of requests running at the same time are never mixed.
- **FR-12**: An unexpected end of the stream or a failure during it is reported to the client rather than appearing as a silent stall, and the client can follow the stream again for later events.
- **FR-13**: The SDK presents a pending set of agent questions, one or several, each with its options, accepts a free-text answer and, for questions that allow it, several options chosen at once, and submits the answers so the waiting request resumes with them.
- **FR-14**: A question left unanswered keeps its request waiting instead of failing it, and answering it later resumes the request.
- **FR-15**: The SDK lets a client interrupt a request in flight; the interruption appears on the stream as that request's terminal state, and the daemon remains usable for later work without being restarted.
- **FR-16**: The SDK is delivered as its own project repository, separate from the engine and from the terminal client, holding its own packaging, tests and documentation, and uses nothing of the engine.
- **FR-17**: The SDK installs into a clean isolated environment created for it from its own repository, with its dependencies declared and satisfied, using no globally installed libraries, and works there without the engine.
- **FR-18**: The SDK's documentation describes connecting, every supported operation, the event stream, questions and answers, interruption, protocol version compatibility and failures, so a client author builds a client from it without reading engine code.
- **FR-19**: Every test run of the SDK and of a client using it reports structured progress events as they happen, through the same progress reporting the project uses at every stage; the SDK brings the reporting for its own test environment with it and no preset is offered.
- **FR-20**: A client built with the SDK alone, run against a really running daemon, completes the whole sequence — connecting, sending a message, receiving the streamed reply and live progress, receiving and answering questions, interrupting a request and continuing, choosing and switching project and session, inspecting task and release state — with the results the daemon serves unchanged.
- **FR-21**: That verification runs the real daemon with real inputs; no fake daemon, recorded transcript or simulated input stands in for it.
- **FR-22**: The verification's scenarios have outcomes that are deterministic and reliably verifiable, and state is restored between scenarios or related groups so run order cannot change an outcome, at a cost proportionate to the goal.

## User Stories

- As a client author (the interactive terminal client or a third party) I want to install the SDK and drive a running daemon — send a message, follow the streamed reply and live progress, answer agent questions, interrupt a request, choose a project and read task and release state — so that I can build a client from the documented contract without reading engine code.
- As the owner of Forgel I want the SDK in its own repository, using nothing of the engine, so that clients and the engine stay separate products.
- As the owner I want a client using the SDK alone against a really running daemon to complete the whole sequence with the daemon's results unchanged, so that the future terminal client and Telegram bot are proven on the same path.
- As a maintainer I want every test run of the SDK to report structured progress as it happens, so that the uniform test-progress rule holds in the new repository.

## Acceptance Criteria

- **AC-1**: Connecting to a really running daemon succeeds, and connecting where no daemon runs fails with a clear unreachable report and no other path is tried — judged by the SDK repository's own checks.
- **AC-2**: A client and a daemon with incompatible protocol versions produce a clear failure naming both versions and no operation is attempted — judged by the SDK repository's own checks.
- **AC-3**: Daemon failures reach the client as values that keep the daemon's own message and are distinguishable by kind — judged by the SDK repository's own checks.
- **AC-4**: With a daemon that stops responding or a dropped connection, pending and new operations fail within the chosen bound instead of hanging — judged by the SDK repository's own checks.
- **AC-5**: Every operation the documented daemon API defines is invoked through the SDK and returns the daemon's result as data, with the whole set of operations covered — judged by the SDK repository's own checks.
- **AC-6**: A project and session chosen through the SDK appear in the daemon's state and govern that client's later operations, while another client's choice stays unchanged — judged by the SDK repository's own checks.
- **AC-7**: A command the daemon serves, forwarded through the SDK with its arguments, returns the daemon's result or refusal, with the daemon still in charge of validation — judged by the SDK repository's own checks.
- **AC-8**: The SDK offers no daemon start, stop or status, and reaches a running daemon with nothing of the engine present alongside the client — judged by the SDK repository's own checks.
- **AC-9**: A client following the stream receives reply text, live progress and activity, status and stage changes, arriving questions, and completion or failure as they happen and in the order produced — judged by the SDK repository's own checks.
- **AC-10**: Events of two requests running at the same time are delivered attributed to their own request and never mixed — judged by the SDK repository's own checks.
- **AC-11**: An unexpected stream end or a failure during the stream is reported to the client, and following the stream again receives later events — judged by the SDK repository's own checks.
- **AC-12**: A pending question set — one or several questions, one option, several options at once and free text — is presented and answered through the SDK, and the waiting request resumes with the given answers — judged by the SDK repository's own checks.
- **AC-13**: An unanswered question keeps its request waiting and does not fail it, and answering it later resumes the request — judged by the SDK repository's own checks.
- **AC-14**: An interrupted request shows its interruption as terminal state on the stream, and later operations succeed against the same daemon without a restart — judged by the SDK repository's own checks.
- **AC-15**: The SDK lives in its own project repository separate from the engine and the terminal client, carries its own packaging, tests and documentation, and uses nothing of the engine — judged by review of the repository contents and by its own checks.
- **AC-16**: The SDK installs into a clean isolated environment created from its own repository with its dependencies declared, uses no globally installed libraries, and runs there without the engine — judged by the SDK repository's own checks.
- **AC-17**: The SDK documentation covers connecting, every supported operation, the event stream, questions and answers, interruption, protocol version compatibility and failures, enough for a client author without engine code — judged by review of the text.
- **AC-18**: Every test run of the SDK reports structured progress events as they happen through the project's uniform progress reporting, with the SDK's own test environment reporting through it and no preset used — judged by the SDK repository's own checks.
- **AC-19**: A client built with the SDK alone against a really running daemon completes the whole sequence with the daemon's results unchanged — judged by the SDK repository's own verification.
- **AC-20**: That verification runs the real daemon with real inputs, with no fake daemon, recorded transcript or simulated input standing in for it — judged by review of the verification and by its own checks.
- **AC-21**: Its scenarios have deterministic, reliably verifiable outcomes and restore state between scenarios or related groups so run order cannot change an outcome, at a proportionate cost — judged by the SDK repository's own checks.

## Work Packages

### 1. Connecting, protocol version agreement and failure reporting
- The SDK connects a client to a running daemon of the project and fails clearly when no daemon is reachable, without falling back to any other interface.
- When a client and a daemon are incompatible by protocol version, the client receives a clear failure naming both versions and no operation is attempted.
- Failures reported by the daemon reach the client as values that identify the kind of failure and preserve the daemon's own message, so client code tells failure kinds apart without reading prose.
- When the daemon stops responding or the connection drops, pending and new operations fail within a bound the caller chooses instead of hanging indefinitely.
- Connecting to a really running daemon succeeds, and connecting where no daemon runs fails with a clear unreachable report and no other path is tried — judged by the SDK repository's own checks.
- A client and a daemon with incompatible protocol versions produce a clear failure naming both versions and no operation is attempted — judged by the SDK repository's own checks.
- Daemon failures reach the client as values that keep the daemon's own message and are distinguishable by kind — judged by the SDK repository's own checks.
- With a daemon that stops responding or a dropped connection, pending and new operations fail within the chosen bound instead of hanging — judged by the SDK repository's own checks.

### 2. Operations, command forwarding and project/session choice
- The SDK lets a client invoke every operation the documented daemon API defines and returns each result as data the client uses directly, without building command text or interpreting human-readable output.
- The SDK lets a client choose the project and the session its operations are carried under, applies that choice to its later operations, shows the choice back to the client, and leaves other clients' choices untouched.
- The SDK forwards any command the daemon serves together with its arguments in one call and returns the daemon's result or refusal unchanged, without rewriting the command.
- The SDK offers no daemon life cycle operation — starting, stopping or reporting status — which remains the engine's own direct user operation.
- The SDK depends only on the documented daemon API, so nothing of the engine is needed alongside a client to reach a running daemon.
- Every operation the documented daemon API defines is invoked through the SDK and returns the daemon's result as data, with the whole set of operations covered — judged by the SDK repository's own checks.
- A project and session chosen through the SDK appear in the daemon's state and govern that client's later operations, while another client's choice stays unchanged — judged by the SDK repository's own checks.
- A command the daemon serves, forwarded through the SDK with its arguments, returns the daemon's result or refusal, with the daemon still in charge of validation — judged by the SDK repository's own checks.
- The SDK offers no daemon start, stop or status, and reaches a running daemon with nothing of the engine present alongside the client — judged by the SDK repository's own checks.

### 3. Real-time event stream
- The SDK lets a client follow the daemon's real-time event stream and delivers each event as it comes and in order, covering projected reply text, live progress and activity, status and stage changes, arriving questions, and completion or failure, without waiting for the operation to finish.
- Every event delivered is attributed to the request it belongs to, so events of requests running at the same time are never mixed.
- An unexpected end of the stream or a failure during it is reported to the client rather than appearing as a silent stall, and the client can follow the stream again for later events.
- A client following the stream receives reply text, live progress and activity, status and stage changes, arriving questions, and completion or failure as they happen and in the order produced — judged by the SDK repository's own checks.
- Events of two requests running at the same time are delivered attributed to their own request and never mixed — judged by the SDK repository's own checks.
- An unexpected stream end or a failure during the stream is reported to the client, and following the stream again receives later events — judged by the SDK repository's own checks.

### 4. Agent questions and interruption
- The SDK presents a pending set of agent questions, one or several, each with its options, accepts a free-text answer and, for questions that allow it, several options chosen at once, and submits the answers so the waiting request resumes with them.
- A question left unanswered keeps its request waiting instead of failing it, and answering it later resumes the request.
- The SDK lets a client interrupt a request in flight; the interruption appears on the stream as that request's terminal state, and the daemon remains usable for later work without being restarted.
- A pending question set — one or several questions, one option, several options at once and free text — is presented and answered through the SDK, and the waiting request resumes with the given answers — judged by the SDK repository's own checks.
- An unanswered question keeps its request waiting and does not fail it, and answering it later resumes the request — judged by the SDK repository's own checks.
- An interrupted request shows its interruption as terminal state on the stream, and later operations succeed against the same daemon without a restart — judged by the SDK repository's own checks.

### 5. Own repository, packaging, documentation and progress reporting
- The SDK is delivered as its own project repository, separate from the engine and from the terminal client, holding its own packaging, tests and documentation, and uses nothing of the engine.
- The SDK installs into a clean isolated environment created for it from its own repository, with its dependencies declared and satisfied, using no globally installed libraries, and works there without the engine.
- The SDK's documentation describes connecting, every supported operation, the event stream, questions and answers, interruption, protocol version compatibility and failures, so a client author builds a client from it without reading engine code.
- Every test run of the SDK and of a client using it reports structured progress events as they happen, through the same progress reporting the project uses at every stage; the SDK brings the reporting for its own test environment with it and no preset is offered.
- The SDK lives in its own project repository separate from the engine and the terminal client, carries its own packaging, tests and documentation, and uses nothing of the engine — judged by review of the repository contents and by its own checks.
- The SDK installs into a clean isolated environment created from its own repository with its dependencies declared, uses no globally installed libraries, and runs there without the engine — judged by the SDK repository's own checks.
- The SDK documentation covers connecting, every supported operation, the event stream, questions and answers, interruption, protocol version compatibility and failures, enough for a client author without engine code — judged by review of the text.
- Every test run of the SDK reports structured progress events as they happen through the project's uniform progress reporting, with the SDK's own test environment reporting through it and no preset used — judged by the SDK repository's own checks.

### 6. Verification against a really running daemon
- A client built with the SDK alone, run against a really running daemon, completes the whole sequence — connecting, sending a message, receiving the streamed reply and live progress, receiving and answering questions, interrupting a request and continuing, choosing and switching project and session, inspecting task and release state — with the results the daemon serves unchanged.
- That verification runs the real daemon with real inputs; no fake daemon, recorded transcript or simulated input stands in for it.
- The verification's scenarios have outcomes that are deterministic and reliably verifiable, and state is restored between scenarios or related groups so run order cannot change an outcome, at a cost proportionate to the goal.
- A client built with the SDK alone against a really running daemon completes the whole sequence with the daemon's results unchanged — judged by the SDK repository's own verification.
- That verification runs the real daemon with real inputs, with no fake daemon, recorded transcript or simulated input standing in for it — judged by review of the verification and by its own checks.
- Its scenarios have deterministic, reliably verifiable outcomes and restore state between scenarios or related groups so run order cannot change an outcome, at a proportionate cost — judged by the SDK repository's own checks.

## End-to-end Scope

—

## Scope Boundaries

- The SDK as its own project repository, separate from the engine and the terminal client, with its own packaging, tests and documentation.
- Connecting to a running daemon, agreeing the protocol version with it, and reporting incompatible versions clearly.
- Reporting daemon failures clearly, and failing within a chosen bound when the daemon stops responding or the connection drops.
- Invoking every operation the documented daemon API contract defines, including forwarding commands the daemon serves with their arguments.
- Choosing and showing the acting project and session for a client, and reading projects, tasks and release state.
- Following the real-time event stream and delivering replies, live progress and activity, status and stage changes, arriving questions and completion or failure as they happen.
- Presenting agent question sets and submitting answers: one option, several options at once, free text, one or several questions.
- Interrupting a request in flight and continuing to use the daemon afterwards.
- Reporting structured live progress for every test run, with the SDK bringing the reporting for its own test environment.
- Verifying the SDK by a client that uses it alone against a really running daemon, in deterministic scenarios with state restored.
- Rewriting the interactive terminal client on the SDK, or any change inside the terminal client's repository; that is a later roadmap release.
- The new Telegram bot and its repository; that is a later roadmap release.
- Changing the engine's daemon API contract or the daemon's implementation; the contract is delivered by the engine tasks of this release and this task consumes it.
- Wrapping or replacing the daemon's own life cycle operations, which remain the engine's direct user operations.
- Assigning, tagging, publishing or releasing the SDK; the runtime owns publication, and the SDK must not depend on a release that does not exist yet.
- A web interface or any other client surface beyond the terminal client, the SDK and the standalone Telegram bot.
- Presets for test environments, and repeat counters or hard limits that interrupt loop work.
- Removing, weakening or changing any existing engine-side scenario or test.

## Risks

- The task record currently names the engine repository while the owner's decision places the SDK in its own new repository; if the task is attached to the engine repository instead of the SDK repository being established, the deliverable contradicts the owner's decision.
- The daemon API contract is delivered in the same release; if it is not final or is incomplete when this task runs, the SDK may cover less than the full operation set or require rework.
- Live delivery only works if the daemon emits events as they happen; if the engine delivers them only after an operation ends, the stream requirement cannot be met and the gap is on the contract side.
- Protocol version incompatibility can be detected only if the daemon reports its version; a contract without that makes the clear-version-failure requirement unsatisfiable.
- A client author's ability to build a client from the documentation alone is a judgement of the text, not something automated checks prove.
- Deterministic verification against a real daemon with state restoration can become slow; a cost out of proportion to the goal would force a different approach.
- Establishing a new project repository needs rights in the organisation, and the owner has not stated a name for the SDK repository.
- The SDK's test environment needs reporting for the progress contract; omitting it would leave the new repository's tests outside that contract.
- The owner's rule is to ask again when a model answer carries no valid verdict; introducing retry counters or hard limits in the SDK would contradict it.

## Open Questions

- None.

## Assumptions

- The runtime establishes the SDK as a new project repository before work on the SDK starts, as it did for the terminal client repository; this specification describes the deliverable in that repository although the task record names the engine repository.
- The SDK repository is public and belongs to the same organisation as the engine and the terminal client, following the earlier pattern of a second public repository; its short name is chosen later.
- The daemon API contract delivered by the engine tasks of this same release is the reference for the operation set, and the engine's daemon is available for the SDK's verification once those tasks land.
- The daemon is reachable on the same machine the client runs on; the means of reaching it and the shape of its results are whatever the documented contract defines.
- Where the contract is silent on a client-side detail such as reconnecting or the default time bound, the SDK decides its own client-side behaviour without changing the contract: a caller-chosen bound and a clearly reported failure.
- The SDK declares its own runtime dependencies and they are satisfied inside its isolated environment without reaching an external package source.
- Starting the daemon for verification is done beforehand as a direct engine operation; the SDK neither starts nor manages the daemon.
- Because the SDK lives in its own repository, this task neither modifies nor adds to the engine repository's declared program end-to-end set; the SDK's verification against a real daemon belongs to the SDK repository's own checks.
- The SDK documentation is prose describing the client-facing contract, judged by review.

## Related Documents

- docs/daemon-api.md
- docs/program/decisions.md
- docs/program/state.md
- PLAN.md

## Revision History

- 1.0.0 — Initial specification for the SDK repository task.
- 1.1.0 — Grouped requirements and acceptance criteria into cohesive work packages and removed implementation detail from the prose.
- 1.2.0 — Work packages given explicit titles.
- 1.3.0 — Removed implementation wording from the excluded client surfaces.


## Summary

The task cannot be completed in its assigned repository. The task record (`docs/program/tasks/20261220173107_sdk-repository-for-the-daemon-api.json`) is attached to repository `main` (the engine repository, `git@github.com:forgel-dev/forgel.git`), and I may implement one task in one repository only. The accepted specification requires the deliverable to be its own project repository, separate from the engine and the terminal client (FR-16, FR-17, FR-20, AC-15 "The SDK lives in its own project repository separate from the engine and the terminal client"). The project manifest `program.yaml` declares only two repositories (`main` and `code`), no SDK repository exists as a sibling directory, and the engine repository contains no SDK source. The specification's own assumption says "The runtime establishes the SDK as a new project repository before work on the SDK starts, as it did for the terminal client repository", and its Risks section states that if the task is attached to the engine repository instead of the SDK repository being established, "the deliverable contradicts the owner's decision". That prerequisite has not been performed: no SDK repository is established or declared, and creating/adding a project repository (`forgel repo create` / `repo add`) is a runtime/controlling-agent operation outside the coding agent's boundary (one repository, no `.git`, no other repository). Building a nested SDK inside `main` instead would violate FR-16/AC-15 and the owner's decision D-113 that the SDK is delivered in its own new repository, and would be rejected at review. Decision needed: (a) establish the SDK as a new project repository, declare it in the project repository manifest with its own test command, and re-create/re-attach this task to that repository (the deliverable then follows the specification as written); or (b) explicitly rewrite the requirements and acceptance to ask for a self-contained SDK project unit delivered inside repository `main` and ready to move into its own repository later. Nothing was changed in the repository.

## Files Changed

This task's own work only; work another task recorded is not part of it.

No change of this task's own work: this task has no change of its own.

## Commands

- `["git", "status", "--short"]` → exit 0
- `["git", "log", "--oneline", "-15"]` → exit 0
- `["ls", "-la"]` → exit 0
- `["ls", "-la", ".."]` → exit 0
- `["git", "show", "--stat", "08b8e778"]` → exit 0
- `["git", "diff", "--", "docs/program/tasks/20261220173107_sdk-repository-for-the-daemon-api.json", "program.yaml"]` → exit 0
- `["ls", "-la", ".forgel"]` → exit 0
- `["git", "remote", "-v"]` → exit 0

## Final Test Output

```
not run
```

## Actions

- run: ['git', 'status', '--short'] — Check whether earlier sessions left changes in the working tree
- run: ['git', 'log', '--oneline', '-15'] — See recent commits to understand what has landed
- run: ['ls', '-la'] — Inspect repository root for an SDK directory or state files
- read_file: program.yaml — Check the project's repository list and state
- read_file: docs/program/tasks/20261220173107_sdk-repository-for-the-daemon-api.json — Inspect the task record and its repository field
- run: ['ls', '-la', '..'] — See whether the SDK repository exists as a sibling directory
- read_file: docs/daemon-api.md — Read the documented daemon API contract the SDK must implement
- read_file: docs/program/agent/20261220155441_sdk-for-the-documented-daemon-api-in-its.md — See the earlier agent report about the SDK repository
- run: ['git', 'show', '--stat', '08b8e778'] — Inspect the earlier agent report commit contents
- run: ['python3', '-c', "import json;lines=open('docs/program/agent/20261220173107_sdk-repository-for-the-daemon-api.transcript.jsonl').read().splitlines();print(len(lines));[print(i, str(json.loads(l))[:300]) for i,l in enumerate(lines)]"] — Review the earlier session transcript for context and conclusions
- read_file: docs/program/agent/20261220173107_sdk-repository-for-the-daemon-api.transcript.jsonl — Read earlier session transcript for pending decisions and state
- run: ['git', 'diff', '--', 'docs/program/tasks/20261220173107_sdk-repository-for-the-daemon-api.json', 'program.yaml'] — See what the runtime changed in the task record and program manifest
- read_file: docs/program/agent/20261220173107_sdk-repository-for-the-daemon-api.transcript.jsonl — Continue reading earlier session transcript
- read_file: docs/program/agent/20261220173107_sdk-repository-for-the-daemon-api.transcript.jsonl — Review the latest earlier-session steps before resuming work
- search_files: create.*repo|add.*repo|new repo|repo.*init @ src/forgel/cli.py — Check whether the engine offers a command to create/add a project repository
- search_files: repos @ src/forgel/program_manifest.py — Inspect how project repositories are declared and whether one can be added
- search_files: second repository|new repository|repos: @ docs/program/decisions.md — Check recorded decisions about establishing the second repository
- search_files: sdk @ docs/program/state.md — Check the recorded program state for any SDK repository entry
- run: ['ls', '-la', '.forgel'] — Check runtime state for a registered SDK repository
- run: ['git', 'remote', '-v'] — Confirm the current repository is the engine repository
- read_file: .forgel/project.json — Confirm the registered project repositories include no SDK repository
- search_files: "repo_id": "code" @ docs/program/tasks — Check whether tasks can be attached to the second repository
- search_files: "repo_id": @ docs/program/tasks — See how tasks are distributed across project repositories
- search_files: repo_id @ docs/program — Find task records and their repository assignments
- search_files: repo_id @ . — Locate task repository assignments across the tree
- read_file: internal/change-backlog.md — Understand the planned runtime behaviour for tasks addressing a new repository id
