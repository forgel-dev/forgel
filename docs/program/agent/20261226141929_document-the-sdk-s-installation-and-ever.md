# Agent Run: Document the SDK's installation and every capability

- Task: `20261226141929_document-the-sdk-s-installation-and-ever`
- Status: `done`
- Repository: `sdk`
- Steps: 22
- Finished: 2026-12-26T15:39:10+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The published package is installed by its declared distribution name `sdk`, as recorded by the repository packaging metadata.
- The documentation describes the shipped library and contract behavior only and states no package version number.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 22
- Estimated input tokens (all calls): 2071862
- Provider input/output tokens: 2420085 / 36669
- Provider cache hit/miss tokens: 2299520 / 120565
- Estimated prompt at the end: 134829 tokens
- State: not needed

## Specification (`docs/program/specs/20261226141929_document-the-sdk-s-installation-and-ever.md`)

# Task Spec: Document the SDK's installation and every capability

## Document Information

| Field | Value |
|-------|-------|
| Feature | Document the SDK's installation and every capability |
| Project | — |
| Task | `20261226141929_document-the-sdk-s-installation-and-ever` |
| Plan | `20261226135237_a-thin-client-library-in-a-separate-new-` |
| Repository | `sdk` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-26T14:19:29+00:00 |
| Source | Plan `20261226135237_a-thin-client-library-in-a-separate-new-` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The SDK repository exists only as a placeholder skeleton: its user-facing documentation says one sentence and nothing more. A developer who wants to use the SDK cannot learn how to install the published package, how to connect it to a daemon on the same machine or to a remote daemon, which contract operations the library performs and what a caller gets back, how failures are reported, how the two real-time channels behave including reconnection and the snapshot that opens a fresh subscription, how owner questions are answered or a running request is interrupted, or what happens when the protocol versions do not match. The library therefore cannot be adopted by the clients that are meant to build on it.

**Outcome:** The SDK repository carries complete, English, user-facing documentation that installs the published package and explains every capability of the library: same-machine automatic access, remote address-and-token access over a protected connection, every operation of the published daemon API contract with its structured result and structured errors, streaming of a running operation's output, the live work-event feed with automatic reconnection and a fresh snapshot first on every fresh subscription, owner questions and answers including the multi-select variant, request interruption, and protocol version compatibility with a clear incompatibility error. Every documented statement matches the shipped library and the published contract, the text describes behaviour and stable contracts only, and it is accepted by reading it.

## Product Intent

Forgel publishes one documented daemon API contract that every client builds on. The SDK is the thin, dependency-free client library over that contract in its own public repository, and its documentation is the entry point for anyone who writes a client on top of Forgel without reading the engine's code. The documentation makes the library's boundary explicit: it works only through the published contract, never through the engine's internals or command line, and never manages the daemon's life cycle.

## User Experience

A developer opens the SDK repository, finds the installation path and the first steps that work after it, and then reads one place per capability: how access works on the same machine without configuring a token and how it works against a remote daemon with an address and a token; which library capability performs which contract operation and what structured result or structured error comes back; how to consume the partial output of a running operation and the live work-event feed, including what happens after a connection loss and what a fresh subscription delivers first; how the owner's questions appear and how they are answered, including a multi-select question; how a running request is interrupted and how an interrupted request is reported; and how protocol version compatibility is checked and what an incompatible daemon produces. Copying any example after the documented installation yields an existing capability, and nothing in the text promises behaviour the library does not have.

## Roadmap

—

## Goals

- Give a developer a complete, honest installation path and first-use path for the published SDK package.
- Describe the library's boundary and dependencies so a reader knows it uses only the published contract, nothing beyond the language's standard library, and never the engine's internals or command line.
- Document both access modes: automatic trusted access from the same machine with no token configured by the caller, and remote access by explicit address and token over a protected connection.
- Document every operation of the published contract with its structured result, and the structured errors through which every failure reaches the caller.
- Document both real-time channels, including reconnection, caller-controlled stop and the fresh snapshot that opens every fresh subscription.
- Document owner questions and answers, including the multi-select variant, and request interruption with its observable outcome.
- Document protocol version checking and the clear incompatibility error on a mismatch.
- Keep every documented statement accurate, in English and free of volatile internals, so that reading the text shows a complete and honest description of the library.

## Non-Goals

- Any change to the SDK's behaviour, implementation or packaging; the library's capabilities are documented as they exist, not extended.
- Any automated verification of the documentation text; the text is judged only by reading it.
- Changes to the engine repository, the client repository, the daemon's implementation, or the published daemon API contract itself.
- Documenting daemon life-cycle handling inside the SDK (starting, stopping or reporting on the daemon); the library reports a clear daemon-unavailable failure instead and the documentation states this.
- Promising capabilities the SDK does not have, such as plaintext remote tokens, a path through the engine's command line, or any behaviour already rejected by the owner.
- Volatile implementation detail in the documentation: internal structure, file layout, algorithm steps, waiting times or other runtime bounds, run durations and local environment specifics.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | An SDK for the daemon API is delivered in a separate new repository of the project, with packaging, documentation and tests covering each capability, including running against a real daemon. | D-113 (recorded user decision log); release sizing and roadmap entry for the Python SDK |
| — | A separate documented daemon API layer exists, covering operations, results, errors, a real-time event stream, user questions and answers, request interruption and protocol versioning; the SDK works only through that published contract. | D-111 and D-137 (recorded user decision log) |
| — | The daemon's own life cycle (start, stop, status) stays a direct engine operation; all client operations work through the daemon API, and the command surface is no longer the client entry point. | D-112, D-138, D-118 and D-139 (recorded user decision log) |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-023, D-123 and D-143 (recorded user decision log) |
| — | For same-machine use the daemon is reached over a local loopback listener with an auto-issued local credential, so the owner configures no token and the trust boundary stays the current operating-system user. | Recorded owner answer to question q-136e7a969092, cited in the plan notes of this task |
| — | Remote access is an explicit protected address behind the owner's transport-terminating proxy; the daemon never terminates transport protection itself, so the SDK verifies the peer before sending the token and never sends the token over plaintext. | Recorded owner answer to question q-054640e167b9, cited in the plan notes of this task |
| — | Remote access token administration (secret shown once, metadata afterwards) is an engine-side concern and out of SDK scope; the SDK only uses a token the owner supplies. | Recorded owner answer to question q-a22cce43658b, cited in the plan notes of this task |
| — | End-to-end rules bind every plan, specification, acceptance criterion, implementation, verification, review and audit: each scenario has a deterministic verifiable outcome and state is fully reset between scenarios or groups. | D-122 and D-142 (recorded user decision log) |
| — | The SDK never calls the engine's command line and never depends on engine internals; with no daemon answering it reports a clear daemon-unavailable failure instead of starting one, because the daemon life cycle stays a direct engine operation. | Plan notes of this task, derived from the recorded owner constraints, D-138 and the product request statement that the SDK works only through the published daemon API contract |

## Functional Requirements

- **FR-1**: The repository's user-facing documentation explains how to install the published SDK package, names the Python versions the package supports, and then shows how a reader gets to a first successful connection and operation; the installation path uses the published package rather than a development checkout and requires nothing installed or configured by hand beyond a Python runtime and a running Forgel daemon.
- **FR-2**: Every name, library entry point, capability name, result shape and error shape shown in the documentation matches what the shipped library and the published daemon API contract actually provide, and every example is usable as written after the documented installation.
- **FR-3**: The documentation states the library's boundary and dependencies: a thin client over the published daemon API contract, no runtime dependency beyond the language's standard library, no dependence on the engine's internals, never invoking the engine's command line as an intermediary, and never starting, stopping or reporting on the daemon — a call made while no daemon answers yields a clear daemon-unavailable failure instead of starting one.
- **FR-4**: The documentation explains connecting to a daemon on the same machine as automatic trusted access for the current operating-system user, with no token and no connection configuration supplied by the caller, names that trust boundary explicitly, and states that the local credential is obtained without any configuration step by the caller.
- **FR-5**: The documentation explains connecting to a remote daemon by an explicit address and an explicit access token, states that the token travels only over a protected connection after the remote daemon's identity has been verified and never in plaintext, and states the clear failure a caller receives when the address or the token is absent or the remote daemon cannot be reached.
- **FR-6**: The documentation presents every operation of the published daemon API contract as a capability of the library, so a reader can map each contract operation to the capability that performs it, and states for each operation the structured result the caller receives.
- **FR-7**: The documentation explains that every failure reaches the caller as a structured error rather than free-form text, and distinguishes the cases a caller must tell apart — failures reported by the daemon itself, failures detected locally before or without a daemon answer, connection failures, and protocol incompatibility — stating what makes each identifiable.
- **FR-8**: The documentation explains how a caller consumes the partial output of a running operation in real time as it is produced, without polling, and how the operation's final outcome is obtained when that stream ends.
- **FR-9**: The documentation explains the live work-event feed as a long-lived subscription that reconnects automatically after a connection loss, gives the caller control to stop waiting and to end the subscription so a lost connection never leaves the caller waiting indefinitely, and states that every fresh subscription opens with a fresh snapshot of the current state followed by subsequent events so missed events never have to be reconstructed.
- **FR-10**: The documentation explains how questions from the owner's side appear to a client — one question or a list of questions, each carrying its offered options and the freedom to answer in free text, plus the multi-select variant in which more than one option may be chosen — and how the caller delivers the answer and what it observes for the running request meanwhile.
- **FR-11**: The documentation explains interrupting a running request: how a caller interrupts it, what happens to the running request and to its output stream, and that an interrupted request is reported as interrupted and remains distinguishable from a request that completed normally.
- **FR-12**: The documentation states the protocol version of the approved daemon API contract that the library implements, explains the compatibility check performed against the daemon, and states that an incompatible daemon yields a clear incompatibility error naming the mismatch and distinguishable from other failures instead of an unexplained failure.
- **FR-13**: The documentation is written in English and describes behaviour and stable contracts only, carrying no volatile implementation detail such as internal structure, file layout, algorithm steps, waiting times or other runtime bounds, run durations or local environment specifics.

## User Stories

- As a developer building a client on top of Forgel, I want the SDK documentation to install the published package and get me to a first working call, so that I do not have to read the engine's code or guess at names.
- As a developer running on the same machine as the daemon, I want the documentation to explain that access is trusted automatically for my user account and needs no token, so that I do not invent a configuration step that does not exist.
- As a developer driving a daemon on another machine, I want the documentation to explain the explicit address and access token and the protected connection they travel over, so that I never send my token in plaintext.
- As a developer writing client code against the contract, I want the documentation to map every contract operation to a library capability with its structured result and structured errors, so that I can handle outcomes without guessing at free-form text.
- As a developer streaming long-running work, I want the documentation to explain both real-time channels and what a fresh subscription delivers, so that my client survives a connection loss without losing state.
- As a developer surfacing owner decisions in my client, I want the documentation to explain how questions and answers work, including a multi-select question, and how to interrupt a running request, so that the owner can act on running work from my client.
- As a developer shipping against a different daemon version, I want the documentation to explain protocol version checking and the incompatibility error, so that a version mismatch is reported clearly instead of failing obscurely.

## Acceptance Criteria

- **AC-1**: A reader following only the documentation can install the published package and reach a first successful connection and operation, the documentation names the Python versions the package supports, and the installation path requires no manual preparation beyond a Python runtime — judged by reading the documentation text.
- **AC-2**: Every name, example, result shape and error shape in the documentation corresponds to what the shipped library and the published contract provide, and no example refers to a capability, argument or result that does not exist — judged by reading the documentation text.
- **AC-3**: The documentation states the library's boundary — no runtime dependency beyond the language's standard library, no engine internals, no intermediary through the engine's command line, no daemon life-cycle handling — and states the clear daemon-unavailable failure produced when no daemon answers — judged by reading the documentation text.
- **AC-4**: The documentation describes same-machine access as automatic and trusted for the current operating-system user, with no token configured and no configuration step by the caller, and names that trust boundary — judged by reading the documentation text.
- **AC-5**: The documentation describes remote access by an explicit address and access token, states that the token travels only over a protected connection after the remote daemon's identity is verified and never in plaintext, and states the clear failure produced when the address or the token is missing — judged by reading the documentation text.
- **AC-6**: Every operation of the published contract is documented together with the structured result a caller receives, and a reader can tell which library capability performs which contract operation — judged by reading the documentation text, operation by operation against the published contract.
- **AC-7**: The documentation explains that failures arrive as structured errors and distinguishes daemon-reported failures, failures detected before or without a daemon answer, connection failures and protocol incompatibility, with the information each carries — judged by reading the documentation text.
- **AC-8**: The documentation explains streaming the partial output of a running operation in real time, without polling, and how the final outcome of that operation is obtained when the stream ends — judged by reading the documentation text.
- **AC-9**: The documentation explains the live work-event subscription, automatic reconnection after a connection loss, the caller-controlled way to stop waiting and to end the subscription, and that a fresh subscription opens with a fresh snapshot followed by subsequent events — judged by reading the documentation text.
- **AC-10**: The documentation covers owner questions as a client sees them — one or several questions, offered options, free-text answers, and the multi-select variant with more than one selectable option — and states how answers are delivered — judged by reading the documentation text.
- **AC-11**: The documentation explains interrupting a running request and states the observable outcome: the request ends as interrupted, distinguishable from a normal completion, and its output stream ends accordingly — judged by reading the documentation text.
- **AC-12**: The documentation names the protocol version the library implements, explains the compatibility check, and states that an incompatible daemon yields a clear incompatibility error naming the mismatch rather than an unexplained failure — judged by reading the documentation text.
- **AC-13**: The documentation is in English and carries no internal structure, file layout, algorithm steps, waiting times or other runtime bounds, run durations or local environment specifics — judged by reading the documentation text.
- **AC-14**: A capability-by-capability reading finds every capability of this specification documented — installation of the published package, same-machine automatic access, remote address-and-token access, every contract operation with its structured result and structured error, streaming of a running operation's output, the live work-event feed with reconnection and a fresh snapshot, owner questions and answers, request interruption, and protocol version compatibility — so that no capability is left undocumented — judged by reading the documentation text.

## Work Packages

### 1. Package installation, first steps and the library's boundary
- The repository's user-facing documentation explains how to install the published SDK package, names the Python versions the package supports, and then shows how a reader gets to a first successful connection and operation; the installation path uses the published package rather than a development checkout and requires nothing installed or configured by hand beyond a Python runtime and a running Forgel daemon.
- Every name, library entry point, capability name, result shape and error shape shown in the documentation matches what the shipped library and the published daemon API contract actually provide, and every example is usable as written after the documented installation.
- The documentation states the library's boundary and dependencies: a thin client over the published daemon API contract, no runtime dependency beyond the language's standard library, no dependence on the engine's internals, never invoking the engine's command line as an intermediary, and never starting, stopping or reporting on the daemon — a call made while no daemon answers yields a clear daemon-unavailable failure instead of starting one.
- A reader following only the documentation can install the published package and reach a first successful connection and operation, the documentation names the Python versions the package supports, and the installation path requires no manual preparation beyond a Python runtime — judged by reading the documentation text.
- Every name, example, result shape and error shape in the documentation corresponds to what the shipped library and the published contract provide, and no example refers to a capability, argument or result that does not exist — judged by reading the documentation text.
- The documentation states the library's boundary — no runtime dependency beyond the language's standard library, no engine internals, no intermediary through the engine's command line, no daemon life-cycle handling — and states the clear daemon-unavailable failure produced when no daemon answers — judged by reading the documentation text.

### 2. Access to a daemon on the same machine and to a remote daemon
- The documentation explains connecting to a daemon on the same machine as automatic trusted access for the current operating-system user, with no token and no connection configuration supplied by the caller, names that trust boundary explicitly, and states that the local credential is obtained without any configuration step by the caller.
- The documentation explains connecting to a remote daemon by an explicit address and an explicit access token, states that the token travels only over a protected connection after the remote daemon's identity has been verified and never in plaintext, and states the clear failure a caller receives when the address or the token is absent or the remote daemon cannot be reached.
- The documentation describes same-machine access as automatic and trusted for the current operating-system user, with no token configured and no configuration step by the caller, and names that trust boundary — judged by reading the documentation text.
- The documentation describes remote access by an explicit address and access token, states that the token travels only over a protected connection after the remote daemon's identity is verified and never in plaintext, and states the clear failure produced when the address or the token is missing — judged by reading the documentation text.

### 3. Contract operations with structured results and structured errors
- The documentation presents every operation of the published daemon API contract as a capability of the library, so a reader can map each contract operation to the capability that performs it, and states for each operation the structured result the caller receives.
- The documentation explains that every failure reaches the caller as a structured error rather than free-form text, and distinguishes the cases a caller must tell apart — failures reported by the daemon itself, failures detected locally before or without a daemon answer, connection failures, and protocol incompatibility — stating what makes each identifiable.
- Every operation of the published contract is documented together with the structured result a caller receives, and a reader can tell which library capability performs which contract operation — judged by reading the documentation text, operation by operation against the published contract.
- The documentation explains that failures arrive as structured errors and distinguishes daemon-reported failures, failures detected before or without a daemon answer, connection failures and protocol incompatibility, with the information each carries — judged by reading the documentation text.

### 4. Real-time streaming of operation output and of the live work-event feed
- The documentation explains how a caller consumes the partial output of a running operation in real time as it is produced, without polling, and how the operation's final outcome is obtained when that stream ends.
- The documentation explains the live work-event feed as a long-lived subscription that reconnects automatically after a connection loss, gives the caller control to stop waiting and to end the subscription so a lost connection never leaves the caller waiting indefinitely, and states that every fresh subscription opens with a fresh snapshot of the current state followed by subsequent events so missed events never have to be reconstructed.
- The documentation explains streaming the partial output of a running operation in real time, without polling, and how the final outcome of that operation is obtained when the stream ends — judged by reading the documentation text.
- The documentation explains the live work-event subscription, automatic reconnection after a connection loss, the caller-controlled way to stop waiting and to end the subscription, and that a fresh subscription opens with a fresh snapshot followed by subsequent events — judged by reading the documentation text.

### 5. Owner questions, request interruption and protocol version compatibility
- The documentation explains how questions from the owner's side appear to a client — one question or a list of questions, each carrying its offered options and the freedom to answer in free text, plus the multi-select variant in which more than one option may be chosen — and how the caller delivers the answer and what it observes for the running request meanwhile.
- The documentation explains interrupting a running request: how a caller interrupts it, what happens to the running request and to its output stream, and that an interrupted request is reported as interrupted and remains distinguishable from a request that completed normally.
- The documentation states the protocol version of the approved daemon API contract that the library implements, explains the compatibility check performed against the daemon, and states that an incompatible daemon yields a clear incompatibility error naming the mismatch and distinguishable from other failures instead of an unexplained failure.
- The documentation covers owner questions as a client sees them — one or several questions, offered options, free-text answers, and the multi-select variant with more than one selectable option — and states how answers are delivered — judged by reading the documentation text.
- The documentation explains interrupting a running request and states the observable outcome: the request ends as interrupted, distinguishable from a normal completion, and its output stream ends accordingly — judged by reading the documentation text.
- The documentation names the protocol version the library implements, explains the compatibility check, and states that an incompatible daemon yields a clear incompatibility error naming the mismatch rather than an unexplained failure — judged by reading the documentation text.

### 6. Documentation language, stable contracts and complete coverage
- The documentation is written in English and describes behaviour and stable contracts only, carrying no volatile implementation detail such as internal structure, file layout, algorithm steps, waiting times or other runtime bounds, run durations or local environment specifics.
- The documentation is in English and carries no internal structure, file layout, algorithm steps, waiting times or other runtime bounds, run durations or local environment specifics — judged by reading the documentation text.
- A capability-by-capability reading finds every capability of this specification documented — installation of the published package, same-machine automatic access, remote address-and-token access, every contract operation with its structured result and structured error, streaming of a running operation's output, the live work-event feed with reconnection and a fresh snapshot, owner questions and answers, request interruption, and protocol version compatibility — so that no capability is left undocumented — judged by reading the documentation text.

## End-to-end Scope

—

## Scope Boundaries

- User-facing documentation of the SDK repository: installation of the published package, the first steps after installation, and the library's boundary and dependencies.
- Documentation of both access modes: same-machine automatic trusted access with no token configured by the caller, and remote access by an explicit address and access token over a protected connection.
- Documentation of every operation of the published daemon API contract, with the structured result a caller receives for each and with structured errors for every failure.
- Documentation of both real-time channels: the partial output of a running operation, and the live work-event feed with automatic reconnection and a fresh snapshot first on each fresh subscription.
- Documentation of owner questions and answers (single and multiple questions, offered options, free-text answers, the multi-select variant) and of interrupting a running request.
- Documentation of protocol version checking and the clear incompatibility error on mismatch.
- The documentation's own quality rules: English, behaviour and stable contracts only, completeness and accuracy established by reading the text.
- Any change to the SDK's behaviour, implementation or packaging; the library's capabilities are documented as they exist, not extended.
- Any automated verification of the documentation text; the text is judged only by reading it.
- Changes to the engine repository, the client repository, the daemon's implementation, or the published daemon API contract itself.
- Documenting daemon life-cycle handling inside the SDK (starting, stopping or reporting on the daemon); the library reports a clear daemon-unavailable failure instead and the documentation states this.
- Promising capabilities the SDK does not have, such as plaintext remote tokens, a path through the engine's command line, or any behaviour already rejected by the owner.
- Volatile implementation detail in the documentation: internal structure, file layout, algorithm steps, waiting times or other runtime bounds, run durations and local environment specifics.

## Risks

- Documentation written against an earlier or later state of the library can drift from the shipped contract; the text must be written against what the repository actually contains at the time of the task.
- Small textual inaccuracies cannot be caught by any mechanism other than close reading, so a reviewer who skims the text could accept a statement that does not match the shipped library.
- Coverage is judged per capability against the published contract; a reviewer working from the text alone could miss an operation that the text silently leaves out, so the operation-by-operation reading is essential.
- Documenting volatile details such as reconnection waiting times, page sizes or run durations violates the documentation rules and is reported as a documentation defect.
- The owner has repeatedly rejected installation instructions that silently demand manual extra steps; an installation section that requires the reader to prepare an environment, activate something or follow several differing recipes risks the same rejection.
- The documentation could promise behaviour the owner already rejected — plaintext remote tokens, a path through the engine's command line, or any client path that bypasses the daemon API — and thereby contradict binding decisions.
- If the published contract changes while this task runs, the list of operations may lag; the operation coverage must be checked against the contract as it stands and any gap reported rather than invented.
- A documentation-only change can be accepted while leaving a reader unable to connect at all if the installation and first-use path is written abstractly; the first-steps part of the text must be concrete enough to follow.

## Open Questions

- None.

## Assumptions

- The names the published package and the library carry are settled by the packaging work of the same release; the documentation uses those names consistently in the installation instructions and in every example, and this specification does not fix them itself. Source: task ordering in the plan notes, where the installable package ships first.
- The library's calling model, the bounded wait before it gives up on a lost event stream, and the caller-controlled stop of that stream are settled by the earlier tasks of the same release; the documentation describes what those tasks deliver, and this specification does not fix their details. Source: task ordering in the plan notes.
- The capabilities documented here already exist in the repository when this task starts, because the documentation task comes after the connection, operations, streaming, and question and interruption tasks of the same release. Source: task ordering in the plan notes.
- The documentation may extend beyond one top-level text into further documentation shipped with the repository; the specification states behaviour, not the number or names of documentation artifacts.
- Where the published contract and the shipped library differ in naming, the documentation follows what the shipped release actually provides and a divergence is reported rather than papered over by inventing a capability.
- The installation path is described against the published package of the SDK, because no published release artifact exists at specification time; the text promises only the package the packaging work delivers. Source: task ordering in the plan notes.

## Related Documents

- `docs/program/decisions.md`

## Revision History

- 1.0.0 — initial specification of the SDK installation and capability documentation task.
- 1.1.0 — grouped every requirement and acceptance criterion into six cohesive work packages of at most four acceptance criteria each.
- 1.2.0 — gave every work package an explicit title, kept indices as integers.
- 1.3.0 — removed every dedicated verification mechanism from requirements, acceptance and constraints so that accuracy and completeness of the written instructions are judged only by reading them, and merged the language and stable-contract rule into a single requirement.


## Summary

Rewrote the SDK's README as complete user-facing documentation of the shipped library and published daemon API contract. It now covers installation of the published `sdk` package for Python 3.11+, the standard-library-only boundary (no engine internals or CLI, no daemon life-cycle handling, daemon-unavailable failure instead of starting a daemon), first connection and operation, same-machine automatic trusted access for the current OS user, remote https address-and-token access with peer verification before token transmission, all 17 documented contract operations with their callables, parameters and structured result fields, structured errors (daemon operation failures, locally detected failures, connection failure categories, and protocol incompatibility), streaming of a running operation's output without polling, the live work-event feed with automatic reconnection and fresh snapshot first, owner questions and answers including multi-select and answer input, request interruption and its observable outcome, and protocol API version 1 compatibility checking with `VersionMismatchError`. Documentation only; no tests were added or changed, per the documentation review rule.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `README.md`

## Commands

- `["wc", "-l", "README.md"]` → exit 0

## Final Test Output

```
not run
```

## Actions

- read_files: 6 file(s) — Read the shipped library and packaging to document its real behavior and contract.
- read_files: 8 file(s) — Read tests and fixtures to confirm documented names, results, and errors.
- read_file: sdk/connection.py — Read connection module to document access modes and failures accurately.
- read_file: sdk/events.py — Read events module to document the work-event subscription accurately.
- read_file: sdk/connection.py — Continue reading connection implementation for connect() and remote rules.
- read_file: sdk/connection.py — Read connection implementation details of local and remote access.
- read_file: sdk/events.py — Read the work-event subscription methods and behavior.
- read_file: sdk/connection.py — Read remote address/token validation and connect entry point.
- read_file: sdk/connection.py — Continue reading connect and handshake logic.
- read_file: sdk/connection.py — Continue reading connection HTTP and TLS details.
- read_file: sdk/connection.py — Read remaining connection helpers.
- read_file: sdk/connection.py — Read tail of connection module.
- read_file: sdk/events.py — Read remaining event stream loop.
- search_files: ^(class |def |    def |    [a-z_]+: |OPERATIONS =) @ sdk/client.py — Map the client module's classes, methods, and operation table.
- search_files: Operation\( @ sdk/client.py — Locate the operation definitions in the contract table.
- read_file: sdk/client.py — Read operation table and parameter definitions.
- read_file: sdk/client.py — Read error classes and version mismatch behavior.
- read_file: sdk/client.py — Read result, output piece, answer input, and stream types.
- read_file: sdk/client.py — Read operation stream iteration and answer input handling.
- read_file: sdk/client.py — Read reply parsing, error construction, and interpretation.
- read_file: sdk/client.py — Read invocation and stream request preparation.
- read_file: sdk/client.py — Read Client methods for operations and streaming.
- read_file: sdk/client.py — Read Client convenience operation methods.
- read_file: sdk/client.py — Read remaining Client operation methods.
- read_file: tests/test_owner_conversation.py — Check tested behavior of questions, answers, and interruption.
- read_file: tests/test_streaming.py — Check tested streaming and answer input behavior.
- read_file: tests/test_work_events.py — Check tested work-event subscription behavior.
- search_files: README|documentation|docstring|__doc__ @ tests — Check whether existing tests read the README or documentation.
- search_files:     def test_ @ tests — List test names to verify documented behavior coverage.
- search_files: multi|options|decline|interrupted|Interrupted|AnswerInputRequest|need_stdin|answer_input @ tests/test_owner_conversation.py — Verify questions, multi-select, answers, and interruption behavior details.
- read_file: tests/test_owner_conversation.py — Read question and answer result shapes from tests.
- read_file: tests/test_owner_conversation.py — Read answer input request behavior from tests.
- read_file: tests/test_owner_conversation.py — Read interruption outcomes from tests.
- read_file: tests/test_operations.py — Read operation result and parameter expectations.
- read_file: tests/test_connection.py — Read local access behavior from tests.
- read_file: tests/test_connection.py — Read remote access validation and refusal behavior.
- read_file: tests/test_owner_conversation.py — Read question settling and project scope behavior.
- read_file: tests/test_owner_conversation.py — Read interruption and waiting question interaction.
- read_file: tests/test_operations.py — Read the documented operation surface used in tests.
- read_file: tests/test_operations.py — Read protocol version behavior expectations.
- read_file: tests/test_streaming.py — Read output piece and progress record behavior.
- read_file: tests/test_work_events.py — Read work-event stream behavior details.
- read_file: tests/test_owner_conversation.py — Check decline and refused answer behavior.
- read_file: tests/test_owner_conversation.py — Check questions scoping and ordering statement.
- read_file: tests/test_work_events.py — Verify reconnection and fresh snapshot statements.
- read_file: tests/test_work_events.py — Verify refusal and version mismatch behavior on work events.
- read_file: tests/test_connection.py — Verify connection failure categories and refusal details.
- read_file: tests/test_packaging.py — Check packaging test expectations about installation and version.
- search_files: api_version|version_mismatch|VersionMismatch @ tests/test_connection.py — Check whether connection handshake checks protocol version compatibility.
- search_files: api_version|VersionMismatch @ sdk/connection.py — Check connection version behavior before documenting it.
- write_file: README.md
- edit_file: README.md — State the token-protection contract without over-promising about unrelated errors.
- edit_file: README.md — Match the refused-local-access failure category to the library's actual rules.
- edit_file: README.md — Refine the question-settling description to match tested behavior exactly.
- edit_file: README.md — Describe OutputPiece text and progress handling as the library implements it.
- run: ['wc', '-l', 'README.md'] — Check README length to review it in complete ranges.
- read_file: README.md — Proofread the documentation's first section against the library.
- read_file: README.md — Proofread access and operations documentation.
- read_file: README.md — Proofread errors and streaming documentation.
- read_file: README.md — Proofread questions, interruption, events and protocol sections.
- edit_file: README.md — Correct the description of refused local access for all material states.
- edit_file: README.md — Separate operation-call validation from connection timeout validation.
- edit_file: README.md — Make the answer example usable as written and state free_text accurately.
- edit_file: README.md — Describe the interrupt result fields consistently with OperationResult.
- edit_file: README.md — Clarify caller-controlled stop while waiting for events or reconnection.
- edit_file: README.md — Limit the protocol version check statement to the replies the library checks.
- edit_file: README.md — Make the questions example executable and accurate for every question variant.
- read_file: README.md — Verify the edited questions example reads correctly.
- edit_file: README.md — Keep the multi-select example safe when a question offers no options.
